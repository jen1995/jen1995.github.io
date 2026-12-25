# -*- coding: utf-8 -*-
# States Are Vectors: two ways to blend.
#   waves_abstract.png     — at the definition of amplitudes: crest + crest, crest + trough
#   amplitude_waves.png    — what amplitudes predict for the filter experiment
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; LIGHT="#e4e2dc"; BLUE="#2a78d6"; ORANGE="#eb6834"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
D="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/"

# 3. waves, in general
x=np.linspace(0,4*np.pi,400)
fig=plt.figure(figsize=(10,4.4),facecolor=BG)
for col,(title,y2,ysum,res) in enumerate([("crest meets crest",0.4*np.sin(x),0.8*np.sin(x),"the waves add up"),
                                          ("crest meets trough",-0.4*np.sin(x),0*x,"the waves cancel")]):
    for k,(y,c) in enumerate([(0.4*np.sin(x),BLUE),(y2,ORANGE),(ysum,INK)]):
        ax=fig.add_axes([0.06+0.5*col,0.56-0.23*k,0.38,0.17]); ax.set_facecolor(BG); ax.axis("off")
        ax.axhline(0,color=FAINT,lw=0.8); ax.plot(x,y,color=c,lw=2.4); ax.set_ylim(-0.9,0.9); ax.set_xlim(0,4*np.pi)
        ax.text(-0.3,0,["one wave","another","the sum"][k],ha="right",va="center",fontsize=11.5,color=SEC)
    fig.text(0.25+0.5*col,0.86,title,ha="center",fontsize=13.5,fontweight="bold")
    fig.text(0.25+0.5*col,0.03,res,ha="center",fontsize=12,color=SEC)
fig.text(0.5,0.95,"amplitudes add like the heights of waves",ha="center",fontsize=14.5,fontweight="bold")
fig.savefig(D+"waves_abstract.png",dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)

# 4. what amplitudes predict for the filter experiment
fig=plt.figure(figsize=(9.2,4.6),facecolor=BG)
for k,(y,c,lab,val) in enumerate([(0.5*np.sin(x),BLUE,"path $+1$ along $x$","amplitude $+\\frac{1}{2}$"),
                                   (-0.5*np.sin(x),ORANGE,"path $-1$ along $x$","amplitude $-\\frac{1}{2}$"),
                                   (0*x,INK,"both paths: the sum","amplitude $0$, probability $0$")]):
    ax=fig.add_axes([0.28,0.58-0.25*k,0.44,0.19]); ax.set_facecolor(BG); ax.axis("off")
    ax.axhline(0,color=FAINT,lw=0.8); ax.plot(x,y,color=c,lw=2.4)
    ax.set_ylim(-0.75,0.75); ax.set_xlim(0,4*np.pi)
    ax.text(-0.3,0,lab,ha="right",va="center",fontsize=11.5,color=SEC)
    ax.text(4*np.pi+0.3,0,val,ha="left",va="center",fontsize=12.5,color=INK)
fig.text(0.5,0.92,"what amplitudes predict",ha="center",fontsize=14.5,fontweight="bold")
fig.text(0.5,0.85,"the two paths to the counter: a crest meets a trough",ha="center",fontsize=12,color=SEC)
fig.savefig(D+"amplitude_waves.png",dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)
print("ok")
