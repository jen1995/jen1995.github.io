# -*- coding: utf-8 -*-
# States Are Vectors: amplitudes as arrows — added head to tail, probability = squared length of the sum
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Arc
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; BLUE="#2a78d6"; ORANGE="#eb6834"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
OUT="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/amplitude_arrows.png"

def arrow(ax,p,q,c,lw=3):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=18,color=c,lw=lw,shrinkA=0,shrinkB=0,zorder=3))

fig,axs=plt.subplots(1,3,figsize=(13,3.6),facecolor=BG)
cases=[("same direction",(1.0,0.0),(0.8,0.0),"the sum is long:\n$(a_1+a_2)^2 > a_1^2 + a_2^2$"),
       ("opposite directions",(1.0,0.0),(-1.0,0.0),"the sum is zero:\nprobability $0$"),
       ("at an angle $\\delta$",(1.0,0.0),(0.55*np.cos(np.deg2rad(115)),0.55*np.sin(np.deg2rad(115))),
        "$|a_1+a_2|^2 = |a_1|^2+|a_2|^2$\n$+\\,2|a_1||a_2|\\cos\\delta$")]
for ax,(title,a1,a2,res) in zip(axs,cases):
    ax.set_facecolor(BG); ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.4,2.1); ax.set_ylim(-0.75,0.72)
    a1=np.array(a1); a2=np.array(a2); o=np.array([0.0,0.0])
    arrow(ax,o,a1,BLUE)
    if title.startswith("opposite"):
        # draw the second arrow slightly lifted so both are visible, its tail at the head of the first
        arrow(ax,a1+np.array([0,0.12]),a1+a2+np.array([0,0.12]),ORANGE)
        ax.plot([0],[0],"o",color=INK,ms=7,zorder=4)
        ax.text(0.5,-0.18,"$a_1$",ha="center",va="top",color=BLUE,fontsize=15)
        ax.text(0.5,0.3,"$a_2 = -a_1$",ha="center",va="bottom",color=ORANGE,fontsize=15)
        ax.text(-0.08,-0.05,"sum",ha="right",va="top",color=INK,fontsize=12)
    else:
        arrow(ax,a1,a1+a2,ORANGE)
        s=a1+a2
        if title.startswith("same"):
            arrow(ax,o+np.array([0,-0.25]),s+np.array([0,-0.25]),INK,lw=2.4)
            ax.text(0.5,0.08,"$a_1$",ha="center",va="bottom",color=BLUE,fontsize=15)
            ax.text(1.4,0.08,"$a_2$",ha="center",va="bottom",color=ORANGE,fontsize=15)
            ax.text(0.9,-0.33,"$a_1 + a_2$",ha="center",va="top",color=INK,fontsize=15)
        else:
            arrow(ax,o,s,INK,lw=2.4)
            ax.text(0.5,-0.1,"$a_1$",ha="center",va="top",color=BLUE,fontsize=15)
            ax.text(a1[0]+a2[0]/2-0.1,a2[1]/2-0.02,"$a_2$",ha="right",va="center",color=ORANGE,fontsize=15)
            ax.text(s[0]/2-0.12,s[1]/2+0.05,"$a_1 + a_2$",ha="right",va="bottom",color=INK,fontsize=15)
            ax.plot([a1[0],a1[0]+0.45],[0,0],color=FAINT,lw=1.2,ls="--")
            ax.add_patch(Arc(a1,0.5,0.5,theta1=0,theta2=115,color=SEC,lw=1.3))
            ax.text(a1[0]+0.22,0.27,"$\\delta$",color=SEC,fontsize=15)
    ax.set_title(title,fontsize=14,fontweight="bold")
    ax.text(0.85,-0.62,res,ha="center",va="top",fontsize=12.5,color=SEC,linespacing=1.5)
fig.suptitle("amplitudes as arrows: added head to tail, the probability is the squared length of the sum",fontsize=13.5,color=INK,y=0.97)
fig.savefig(OUT,dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
