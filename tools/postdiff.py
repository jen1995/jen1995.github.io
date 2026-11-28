#!/usr/bin/env python3
"""Show how a post changed, as rendered pages: old and new side by side.

Builds the site twice with Hugo, once from a git ref (by default the
version on GitHub, origin/main) and once from the working tree, takes
the post's rendered content from both, and writes an HTML page in which
every changed block appears as a pair "was / now", with the changed
words highlighted. Formulas are rendered by KaTeX, images come from the
build they belong to.

Usage:
    python tools/postdiff.py quantum/the-apparatus-and-the-arrow
    python tools/postdiff.py quantum/states-are-vectors --base HEAD~3
"""
import argparse
import difflib
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from bs4 import BeautifulSoup

REPO = Path(__file__).resolve().parent.parent
HUGO = shutil.which("hugo") or str(Path.home() / ".local/bin/hugo")
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.22/dist"


def build(src: Path, out: Path):
    subprocess.run([HUGO, "--quiet", "-D", "-s", str(src), "-d", str(out)], check=True)


def build_ref(ref: str, work: Path) -> Path:
    src = work / "src"
    src.mkdir(parents=True)
    archive = subprocess.run(["git", "-C", str(REPO), "archive", ref], check=True, capture_output=True).stdout
    subprocess.run(["tar", "-x", "-C", str(src)], input=archive, check=True)
    # the theme is a submodule, which git archive leaves out
    theme = src / "themes" / "PaperMod"
    if theme.exists():
        shutil.rmtree(theme)
    theme.parent.mkdir(parents=True, exist_ok=True)
    theme.symlink_to(REPO / "themes" / "PaperMod")
    out = work / "out"
    build(src, out)
    return out


def content(out: Path, post: str):
    page = out / post / "index.html"
    if not page.exists():
        return None, []
    soup = BeautifulSoup(page.read_text(encoding="utf-8"), "html.parser")
    title = soup.find("h1")
    div = soup.find("div", class_="post-content")
    blocks = []
    for el in div.children if div else []:
        if getattr(el, "name", None) is None:
            if str(el).strip():
                blocks.append(html.escape(str(el)))
            continue
        for img in el.find_all("img") if el.name != "img" else [el]:
            src = img.get("src", "")
            if src.startswith("/"):
                path = out / src.lstrip("/")
            elif src and not re.match(r"^[a-z]+:", src):
                path = out / post / src
            else:
                continue
            img["src"] = path.as_uri()
            # a redrawn figure keeps its file name; its bytes tell the change
            if path.exists():
                img["data-hash"] = hashlib.md5(path.read_bytes()).hexdigest()[:10]
        blocks.append(str(el))
    return (title.get_text(" ", strip=True) if title else post), blocks


TOKEN = re.compile(r"<[^>]+>|\$\$.*?\$\$|\$[^$]+\$|&[#\w]+;|\w+|\s+|.", re.S)


def tokens(s):
    return TOKEN.findall(s)


def mark(toks, spans, cls):
    """Wrap the text tokens inside the given index spans; tags pass untouched."""
    inside = set()
    for a, b in spans:
        inside.update(range(a, b))
    out, run = [], []

    def flush():
        # a run of changed text becomes one span; spaces at its edges stay outside
        text = "".join(run)
        core = text.strip()
        if core:
            lead = text[: len(text) - len(text.lstrip())]
            trail = text[len(text.rstrip()):]
            out.append(f'{lead}<span class="{cls}">{core}</span>{trail}')
        else:
            out.append(text)
        run.clear()

    for i, t in enumerate(toks):
        if i in inside and not t.startswith("<"):
            run.append(t)
        elif t.isspace() and run and i + 1 in inside:
            run.append(t)
        else:
            flush()
            out.append(t)
    flush()
    return "".join(out)


def word_diff(old, new):
    a, b = tokens(old), tokens(new)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    da, db = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op in ("delete", "replace"):
            da.append((i1, i2))
        if op in ("insert", "replace"):
            db.append((j1, j2))
    return mark(a, da, "del"), mark(b, db, "ins")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def words(s):
    return re.findall(r"\w+", re.sub(r"<[^>]+>", " ", s).lower())


def align(olds, news, threshold=0.35):
    """Pair similar blocks inside a changed stretch, keeping their order.

    A dynamic programme over the two lists: pairing two blocks scores their
    word similarity, leaving a block unpaired scores nothing. Pairs below the
    threshold are not allowed, so unrelated blocks show as removed and added.
    """
    wa, wb = [words(x) for x in olds], [words(x) for x in news]
    sim = [[difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() for b in wb] for a in wa]
    n, m = len(olds), len(news)
    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            pair = sim[i][j] + best[i + 1][j + 1] if sim[i][j] >= threshold else -1
            best[i][j] = max(pair, best[i + 1][j], best[i][j + 1])
    out, i, j = [], 0, 0
    while i < n or j < m:
        if i < n and j < m and sim[i][j] >= threshold and best[i][j] == sim[i][j] + best[i + 1][j + 1]:
            out.append((olds[i], news[j])); i += 1; j += 1
        elif i < n and (j == m or best[i][j] == best[i + 1][j]):
            out.append((olds[i], "")); i += 1
        else:
            out.append(("", news[j])); j += 1
    return out


def render(title, post, base_ref, old, new):
    sm = difflib.SequenceMatcher(None, [norm(x) for x in old], [norm(x) for x in new], autojunk=False)
    parts, n = [], 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for blk in new[j1:j2]:
                parts.append(f'<div class="same">{blk}</div>')
            continue
        n += 1
        pairs = []
        for o, w in align(old[i1:i2], new[j1:j2]):
            if o and w:
                o, w = word_diff(o, w)
            pairs.append((o, w))
        rows = "".join(
            f'<div class="pair"><div class="was">{o or "<em class=none>— nothing —</em>"}</div>'
            f'<div class="now">{w or "<em class=none>— removed —</em>"}</div></div>'
            for o, w in pairs)
        parts.append(f'<section class="change" id="c{n}"><div class="tag">change {n}</div>{rows}</section>')
    body = "\n".join(parts)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Diff · {html.escape(title)}</title>
<link rel="stylesheet" href="{KATEX}/katex.min.css">
<script defer src="{KATEX}/katex.min.js"></script>
<script defer src="{KATEX}/contrib/auto-render.min.js"></script>
<style>
:root {{ --ink:#1d1d1b; --sec:#6b6a65; --rule:#e3e1da; --bg:#fbfaf7;
  --was:#fbeceb; --wasline:#d9534f; --now:#e9f5ec; --nowline:#2e9b57;
  --del:#f3b9b5; --ins:#a9e0bb; }}
* {{ box-sizing:border-box }}
body {{ margin:0; background:var(--bg); color:var(--ink);
  font:16px/1.6 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; }}
header {{ position:sticky; top:0; z-index:5; background:var(--bg);
  border-bottom:1px solid var(--rule); padding:10px 16px; display:flex;
  gap:16px; align-items:center; flex-wrap:wrap; }}
header h1 {{ font-size:17px; margin:0; }}
header .meta {{ color:var(--sec); font-size:13px; }}
header button {{ font:inherit; font-size:13px; padding:4px 10px; border:1px solid var(--rule);
  background:white; border-radius:6px; cursor:pointer; }}
main {{ max-width:1180px; margin:0 auto; padding:16px; }}
.same {{ max-width:760px; margin:0 auto; opacity:.55; }}
body.only .same {{ display:none; }}
.change {{ margin:18px 0; border-top:1px dashed var(--rule); padding-top:8px; }}
.tag {{ font-size:12px; letter-spacing:.06em; text-transform:uppercase; color:var(--sec); }}
.pair {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; margin-top:6px; }}
@media (max-width:820px) {{ .pair {{ grid-template-columns:1fr; }} }}
.was, .now {{ padding:6px 14px; border-radius:6px; overflow-x:auto; min-width:0; }}
.was {{ background:var(--was); border-left:4px solid var(--wasline); }}
.now {{ background:var(--now); border-left:4px solid var(--nowline); }}
.was::before, .now::before {{ display:block; font-size:11px; letter-spacing:.06em;
  text-transform:uppercase; color:var(--sec); margin-top:2px; }}
.was::before {{ content:"was"; }} .now::before {{ content:"now"; }}
span.del {{ background:var(--del); text-decoration:line-through; text-decoration-color:#a33; }}
span.ins {{ background:var(--ins); }}
em.none {{ color:var(--sec); }}
img {{ max-width:100%; }}
blockquote {{ border-left:3px solid var(--rule); margin-left:0; padding-left:12px; }}
table {{ border-collapse:collapse; }} td, th {{ border-bottom:1px solid var(--rule); padding:3px 8px; }}
.current {{ outline:2px solid #e0a800; outline-offset:4px; }}
</style></head>
<body class="only">
<header>
  <h1>{html.escape(title)}</h1>
  <span class="meta">{post} · {html.escape(base_ref)} → working tree · {n} change{'s' if n != 1 else ''}</span>
  <button id="toggle">show the whole post</button>
  <button id="prev">↑ previous</button><button id="next">↓ next</button>
  <span class="meta">keys: n / p</span>
</header>
<main>
{body if n else '<p>No changes.</p>'}
</main>
<script>
document.addEventListener("DOMContentLoaded", () => {{
  renderMathInElement(document.body, {{delimiters:[{{left:"$$",right:"$$",display:true}},{{left:"$",right:"$",display:false}}], throwOnError:false}});
  const b = document.body, t = document.getElementById("toggle");
  t.onclick = () => {{ b.classList.toggle("only"); t.textContent = b.classList.contains("only") ? "show the whole post" : "show only the changes"; }};
  const cs = [...document.querySelectorAll(".change")]; let i = -1;
  const go = d => {{ if (!cs.length) return; i = (i + d + cs.length) % cs.length;
    cs.forEach(c => c.classList.remove("current")); cs[i].classList.add("current");
    cs[i].scrollIntoView({{behavior:"smooth", block:"start"}}); window.scrollBy(0, -70); }};
  document.getElementById("next").onclick = () => go(1);
  document.getElementById("prev").onclick = () => go(-1);
  document.addEventListener("keydown", e => {{ if (e.key === "n") go(1); if (e.key === "p") go(-1); }});
}});
</script>
</body></html>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("post", help="section/slug, e.g. quantum/states-are-vectors")
    ap.add_argument("--base", default="origin/main", help="git ref to compare with (default: origin/main)")
    ap.add_argument("--out", help="where to write the page (default: a temporary folder)")
    ap.add_argument("--no-open", action="store_true", help="do not open the page in the browser")
    args = ap.parse_args()
    post = args.post.strip("/")

    work = Path(tempfile.mkdtemp(prefix="postdiff-"))
    old_out = build_ref(args.base, work / "base")
    new_out = work / "head"
    build(REPO, new_out)

    _, old = content(old_out, post)
    title, new = content(new_out, post)
    if title is None:
        sys.exit(f"no rendered page for {post} in the working tree")

    page = render(title, post, args.base, old, new)
    target = Path(args.out) if args.out else work / (post.replace("/", "__") + ".html")
    target.write_text(page, encoding="utf-8")
    print(target)
    if not args.no_open and sys.platform == "darwin":
        subprocess.run(["open", str(target)])


if __name__ == "__main__":
    main()
