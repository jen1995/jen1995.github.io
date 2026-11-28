# -*- coding: utf-8 -*-
# States Are Vectors: two ways to blend, one figure each.
#   mixture_bars.png — in a mixture the probabilities of the two paths add
#   amplitude_waves.png — amplitudes add like waves, a crest and a trough cancel
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; BLUE="#2a78d6"; ORANGE="#eb6834"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
D="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/"

# a mixture
fig=plt.figure(figsize=(7.2,4.6),facecolor=BG)
ax=fig.add_axes([0.04,0.16,0.92,0.62]); ax.set_facecolor(BG); ax.axis("off")
w=0.5
ax.bar([0],[0.25],width=w,color=BLUE,edgecolor=BG,lw=2)
ax.bar([1],[0.25],width=w,color=ORANGE,edgecolor=BG,lw=2)
ax.bar([2.4],[0.25],width=w,color=BLUE,edgecolor=BG,lw=2)
ax.bar([2.4],[0.25],bottom=[0.25],width=w,color=ORANGE,edgecolor=BG,lw=2)
for x,t in [(0,"path $+1$\nalong $x$"),(1,"path $-1$\nalong $x$"),(2.4,"both paths")]:
    ax.text(x,-0.04,t,ha="center",va="top",fontsize=11.5,color=SEC)
ax.text(0,0.27,"$\\frac{1}{4}$",ha="center",va="bottom",fontsize=14); ax.text(1,0.27,"$\\frac{1}{4}$",ha="center",va="bottom",fontsize=14)
ax.text(2.4,0.52,"$\\frac{1}{4} + \\frac{1}{4} = \\frac{1}{2}$",ha="center",va="bottom",fontsize=14)
ax.text(0.5,0.12,"+",ha="center",va="center",fontsize=18,color=SEC); ax.text(1.7,0.25,"=",ha="center",va="center",fontsize=22,color=SEC)
ax.set_xlim(-0.6,3.0); ax.set_ylim(0,0.68); ax.axhline(0,color=GREY,lw=1)
fig.text(0.5,0.92,"a mixture: probabilities add",ha="center",fontsize=14.5,fontweight="bold")
fig.text(0.5,0.85,"each contribution is ≥ 0, so a second path can only add",ha="center",fontsize=12,color=SEC)
fig.savefig(D+"mixture_bars.png",dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)

# amplitudes, like waves
fig=plt.figure(figsize=(9.2,4.6),facecolor=BG)
x=np.linspace(0,4*np.pi,400)
for k,(y,c,lab,val) in enumerate([(0.5*np.sin(x),BLUE,"path $+1$ along $x$","amplitude $+\\frac{1}{2}$"),
                                   (-0.5*np.sin(x),ORANGE,"path $-1$ along $x$","amplitude $-\\frac{1}{2}$"),
                                   (0*x,INK,"both paths: the sum","amplitude $0$, probability $0$")]):
    ax=fig.add_axes([0.28,0.58-0.25*k,0.44,0.19]); ax.set_facecolor(BG); ax.axis("off")
    ax.axhline(0,color=FAINT,lw=0.8); ax.plot(x,y,color=c,lw=2.4)
    ax.set_ylim(-0.75,0.75); ax.set_xlim(0,4*np.pi)
    ax.text(-0.3,0,lab,ha="right",va="center",fontsize=11.5,color=SEC)
    ax.text(4*np.pi+0.3,0,val,ha="left",va="center",fontsize=12.5,color=INK)
fig.text(0.5,0.92,"amplitudes: they add like waves",ha="center",fontsize=14.5,fontweight="bold")
fig.text(0.5,0.85,"a crest meets a trough; the probability is the square of the sum",ha="center",fontsize=12,color=SEC)
fig.savefig(D+"amplitude_waves.png",dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
