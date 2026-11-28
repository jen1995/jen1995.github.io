# -*- coding: utf-8 -*-
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, FancyBboxPatch
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; BLUE="#2a78d6"; ORANGE="#eb6834"; BOXF="#f1f0ed"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
OUT="/Users/eelistr/git_repos/my_blog/content/quantum/the-apparatus-and-the-arrow/two_pictures.png"

fig=plt.figure(figsize=(12,5.6),facecolor=BG)
def panel(x0):
    ax=fig.add_axes([x0,0.24,0.44,0.66]); ax.set_facecolor(BG); ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-2.2,2.2); ax.set_ylim(-1.4,2.0); return ax
# left: the answer is there, the measurement lifts the cup
ax=panel(0.03)
ax.plot([-1.6,1.6],[-0.95,-0.95],color=GREY,lw=1.4)                       # table
ax.add_patch(Circle((0,-0.62),0.33,fc=BOXF,ec=INK,lw=2,zorder=3))
ax.text(0,-0.62,"+1",ha="center",va="center",fontsize=15,fontweight="bold",color=BLUE,zorder=4)
cup=Polygon([(-0.75,0.15),(0.75,0.15),(0.48,1.25),(-0.48,1.25)],closed=True,fc="#e9e7e1",ec=INK,lw=2,zorder=2)
ax.add_patch(cup)
ax.annotate("",xy=(1.05,1.15),xytext=(1.05,0.35),arrowprops=dict(arrowstyle="-|>",color=SEC,lw=1.5))   # lift
ax.text(0,1.75,"the answer is there before the measurement",ha="center",fontsize=13.5,fontweight="bold")
ax.text(0,-1.3,"measuring lifts the cup and shows it",ha="center",fontsize=12.5,color=SEC)
# right: no answer yet, the measurement tosses the coin
ax=panel(0.53)
ax.plot([-1.6,1.6],[-0.95,-0.95],color=GREY,lw=1.4)
ax.add_patch(Ellipse((0,0.45),0.66,0.16,angle=18,fc=BOXF,ec=INK,lw=2,zorder=3))   # coin seen edge-on, spinning
for r,a1,a2 in [(0.62,40,150),(0.8,200,320)]:
    ax.add_patch(Arc((0,0.45),2*r,2*r*0.7,angle=18,theta1=a1,theta2=a2,color=SEC,lw=1.3))
ax.annotate("",xy=(0.55,0.95),xytext=(0.25,0.75),arrowprops=dict(arrowstyle="-|>",color=SEC,lw=1.2))
ax.annotate("",xy=(-0.55,-0.05),xytext=(-0.25,0.15),arrowprops=dict(arrowstyle="-|>",color=SEC,lw=1.2))
ax.text(0,1.75,"the answer appears at the measurement",ha="center",fontsize=13.5,fontweight="bold")
ax.text(0,-1.3,"measuring tosses the coin",ha="center",fontsize=12.5,color=SEC)
# the shared record
seq=[+1,-1,-1,+1,-1,+1,+1,-1,+1,-1,-1,+1]
s="   ".join("+1" if v>0 else "−1" for v in seq)
fig.text(0.5,0.12,"both give the same readings:   "+s+"   …",ha="center",fontsize=13,color=INK)
fig.text(0.5,0.05,"for one electron, no experiment tells the two pictures apart",ha="center",fontsize=12.5,color=SEC)
fig.add_artist(plt.Line2D([0.5,0.5],[0.26,0.9],color=FAINT,lw=1))
fig.savefig(OUT,dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
