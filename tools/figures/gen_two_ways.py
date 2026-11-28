# -*- coding: utf-8 -*-
# States Are Vectors: two ways to blend — probabilities add, amplitudes (like waves) can cancel
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; BLUE="#2a78d6"; ORANGE="#eb6834"; BOXF="#f1f0ed"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
OUT="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/two_ways.png"

fig=plt.figure(figsize=(12.5,5.2),facecolor=BG)
# left: a mixture — the contributions of the two paths are probabilities, they stack
ax=fig.add_axes([0.05,0.16,0.36,0.66]); ax.set_facecolor(BG)
w=0.5
ax.bar([0],[0.25],width=w,color=BLUE,edgecolor=BG,lw=2)
ax.bar([1],[0.25],width=w,color=ORANGE,edgecolor=BG,lw=2)
ax.bar([2.4],[0.25],width=w,color=BLUE,edgecolor=BG,lw=2)
ax.bar([2.4],[0.25],bottom=[0.25],width=w,color=ORANGE,edgecolor=BG,lw=2)
for x,t in [(0,"path $+1$\nalong $x$"),(1,"path $-1$\nalong $x$"),(2.4,"both paths")]:
    ax.text(x,-0.04,t,ha="center",va="top",fontsize=11.5,color=SEC)
ax.text(0,0.27,"$\\frac{1}{4}$",ha="center",va="bottom",fontsize=14); ax.text(1,0.27,"$\\frac{1}{4}$",ha="center",va="bottom",fontsize=14)
ax.text(2.4,0.52,"$\\frac{1}{4} + \\frac{1}{4} = \\frac{1}{2}$",ha="center",va="bottom",fontsize=14)
ax.text(1.7,0.25,"=",ha="center",va="center",fontsize=22,color=SEC); ax.text(0.5,0.12,"+",ha="center",va="center",fontsize=18,color=SEC)
ax.set_xlim(-0.6,3.0); ax.set_ylim(0,0.68); ax.axis("off")
ax.axhline(0,color=GREY,lw=1)
fig.text(0.23,0.9,"a mixture: probabilities add",ha="center",fontsize=14.5,fontweight="bold")
fig.text(0.23,0.84,"each contribution is ≥ 0, so a second path can only add",ha="center",fontsize=12,color=SEC)
# right: amplitudes, like waves — heights add, a crest and a trough cancel
x=np.linspace(0,4*np.pi,400)
for k,(y,c,lab,val) in enumerate([(0.5*np.sin(x),BLUE,"path $+1$ along $x$","amplitude $+\\frac{1}{2}$"),
                                   (-0.5*np.sin(x),ORANGE,"path $-1$ along $x$","amplitude $-\\frac{1}{2}$"),
                                   (0*x,INK,"both paths: the sum","amplitude $0$, probability $0$")]):
    ax=fig.add_axes([0.62,0.62-0.24*k,0.33,0.18]); ax.set_facecolor(BG); ax.axis("off")
    ax.axhline(0,color=FAINT,lw=0.8)
    ax.plot(x,y,color=c,lw=2.4)
    ax.set_ylim(-0.75,0.75); ax.set_xlim(0,4*np.pi)
    ax.text(-0.3,0,lab,ha="right",va="center",fontsize=11.5,color=SEC,transform=ax.transData)
    ax.text(4*np.pi+0.3,0,val,ha="left",va="center",fontsize=12.5,color=INK)
fig.text(0.74,0.9,"amplitudes: they add like waves",ha="center",fontsize=14.5,fontweight="bold")
fig.text(0.74,0.84,"a crest meets a trough; the probability is the square of the sum",ha="center",fontsize=12,color=SEC)
fig.add_artist(plt.Line2D([0.45,0.45],[0.12,0.92],color=FAINT,lw=1))
fig.savefig(OUT,dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
