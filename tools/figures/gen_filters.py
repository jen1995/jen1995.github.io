# -*- coding: utf-8 -*-
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; BLUE="#2a78d6"; ORANGE="#eb6834"; BOXF="#f1f0ed"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
OUT="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/filters_interference.png"

fig,axs=plt.subplots(2,1,figsize=(12,6.2),facecolor=BG)
def box(ax,x,w,label,sub):
    ax.add_patch(FancyBboxPatch((x,-0.55),w,1.1,boxstyle="round,pad=0.02,rounding_size=0.12",fc=BOXF,ec=INK,lw=1.8,zorder=3))
    ax.text(x+w/2,0.0,label,ha="center",va="center",fontsize=13,zorder=4)
    ax.text(x+w/2,-0.85,sub,ha="center",va="top",fontsize=11.5,color=SEC)
for k,ax in enumerate(axs):
    ax.set_facecolor(BG); ax.axis("off"); ax.set_xlim(-0.6,12.6); ax.set_ylim(-1.6,1.6)
    blocked=(k==1)
    ax.plot([0,1.2],[0,0],color=BLUE,lw=2.4); ax.text(-0.1,0,"electrons",ha="right",va="center",fontsize=12,color=SEC)
    box(ax,1.2,1.6,"filter\n$+1$ along $z$","passes only $+1$")
    ax.plot([2.8,4.0],[0,0],color=BLUE,lw=2.4)
    # the x apparatus: split, two paths, rejoin
    ax.add_patch(Rectangle((4.0,-1.15),3.6,2.3,fc="none",ec=GREY,lw=1.2,ls="--"))
    ax.text(5.8,1.28,"apparatus along $x$, the two beams brought together again",ha="center",fontsize=11.5,color=SEC)
    up=np.array([[4.0,0],[4.7,0.6],[6.9,0.6],[7.6,0]]); dn=np.array([[4.0,0],[4.7,-0.6],[6.9,-0.6],[7.6,0]])
    ax.plot(up[:,0],up[:,1],color=BLUE,lw=2.4); ax.text(5.8,0.75,"$+1$ along $x$",ha="center",fontsize=11.5,color=SEC)
    if blocked:
        ax.plot(dn[:2,0],dn[:2,1],color=BLUE,lw=2.4); ax.plot([4.7,5.5],[-0.6,-0.6],color=BLUE,lw=2.4)
        ax.add_patch(Rectangle((5.5,-0.85),0.18,0.5,fc=INK,ec=INK,zorder=4))
        ax.text(5.8,-1.0,"blocked",ha="left",va="center",fontsize=11.5,color=INK)
    else:
        ax.plot(dn[:,0],dn[:,1],color=BLUE,lw=2.4); ax.text(5.8,-0.82,"$-1$ along $x$",ha="center",fontsize=11.5,color=SEC)
    ax.plot([7.6,8.6],[0,0],color=BLUE,lw=2.4)
    box(ax,8.6,1.6,"filter\n$-1$ along $z$","passes only $-1$")
    frac="$\\frac{1}{4}$" if blocked else "$0$"
    ax.plot([10.2,10.9],[0,0],color=BLUE if blocked else FAINT,lw=2.4)
    ax.add_patch(FancyBboxPatch((10.9,-0.45),1.4,0.9,boxstyle="round,pad=0.02,rounding_size=0.1",fc="white",ec=INK,lw=1.6))
    ax.text(11.6,0.0,frac,ha="center",va="center",fontsize=20,color=ORANGE if not blocked else INK)
    ax.text(11.6,-0.85,"reach the counter",ha="center",va="top",fontsize=11.5,color=SEC)
    ax.text(-0.5,1.45,["both paths open","one path blocked"][k],fontsize=14,fontweight="bold",va="center")
fig.text(0.5,0.01,"blocking one of the paths raises the count from zero to a quarter",ha="center",fontsize=12.5,color=SEC)
plt.subplots_adjust(hspace=0.15)
fig.savefig(OUT,dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
