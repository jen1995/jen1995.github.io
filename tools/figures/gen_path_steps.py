# -*- coding: utf-8 -*-
# States Are Vectors: each path of the filter experiment has two steps; the amplitude of a path is the product
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; BLUE="#2a78d6"; ORANGE="#eb6834"; VIOLET="#4a3aa7"; BOXF="#f1f0ed"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
OUT="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/path_steps.png"

fig,ax=plt.subplots(figsize=(13,5.2),facecolor=BG)
ax.set_facecolor(BG); ax.axis("off"); ax.set_xlim(-0.3,13.4); ax.set_ylim(-2.4,2.3)
def box(x,w,label):
    ax.add_patch(FancyBboxPatch((x,-0.55),w,1.1,boxstyle="round,pad=0.02,rounding_size=0.12",fc=BOXF,ec=INK,lw=1.8,zorder=3))
    ax.text(x+w/2,0,label,ha="center",va="center",fontsize=12.5,zorder=4)
box(0.0,1.7,"filter\n$+1$ along $z$")
box(8.6,1.7,"filter\n$-1$ along $z$")
for sgn,lab in [(1,"path $+1$ along $x$"),(-1,"path $-1$ along $x$")]:
    y=1.15*sgn
    # step 1: from the first filter into the path
    ax.plot([1.7,3.4],[0.3*sgn,y],color=ORANGE,lw=4,solid_capstyle="round")
    # the path itself
    ax.plot([3.4,6.8],[y,y],color=GREY,lw=2.2)
    ax.text(5.1,y+0.22*sgn,lab,ha="center",va="center",fontsize=12,color=SEC)
    # step 2: from the path through the last filter
    ax.plot([6.8,8.6],[y,0.3*sgn],color=VIOLET,lw=4,solid_capstyle="round")
    # labels of the steps
    ax.text(2.45,y*0.78+0.28*sgn,"step 1: $\\frac{1}{\\sqrt{2}}$",ha="right",va="center",fontsize=12.5,color=ORANGE)
    ax.text(7.85,y*0.78+0.28*sgn,"step 2: $\\frac{1}{\\sqrt{2}}$",ha="left",va="center",fontsize=12.5,color=VIOLET)
    # the product for this path
    ax.text(5.1,y-0.32*sgn,"amplitude of the path: size $\\frac{1}{2}$",ha="center",va="center",fontsize=12.5)
ax.plot([10.3,10.8],[0,0],color=GREY,lw=2.2)
ax.text(11.0,0,"counter",ha="left",va="center",fontsize=12,color=SEC)
ax.text(6.6,-1.95,"each step has probability $\\frac{1}{2}$, so its amplitude has size $\\frac{1}{\\sqrt{2}}$; a path multiplies its two steps, $\\frac{1}{\\sqrt{2}}\\cdot\\frac{1}{\\sqrt{2}} = \\frac{1}{2}$",
        ha="center",va="center",fontsize=12,color=SEC)
fig.savefig(OUT,dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
