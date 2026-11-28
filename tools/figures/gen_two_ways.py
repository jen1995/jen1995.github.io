# -*- coding: utf-8 -*-
# States Are Vectors: two ways to blend.
#   mixture_abstract.png   — at the definition of a mixture: probabilities of ways add, every bar sums to one
#   waves_abstract.png     — at the definition of amplitudes: crest + crest, crest + trough
#   mixture_prediction.png — what a mixture predicts for the filter experiment
#   amplitude_waves.png    — what amplitudes predict for the filter experiment
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#0b0b0b"; SEC="#52514e"; GREY="#8a8983"; FAINT="#c9c8c2"; LIGHT="#e4e2dc"; BLUE="#2a78d6"; ORANGE="#eb6834"; BG="#fcfcfb"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":INK})
D="/Users/eelistr/git_repos/my_blog/content/quantum/states-are-vectors/"

def stacked(ax,x,parts,w=0.84):
    b=0
    for v,c,t in parts:
        ax.bar([x],[v],bottom=[b],width=w,color=c,edgecolor=BG,lw=2)
        if t: ax.text(x,b+v/2,t,ha="center",va="center",fontsize=11,color="white" if c!=LIGHT else SEC,linespacing=1.5)
        b+=v

def bars(fname,title,sub,cols,legend,ylab,width=10.0):
    fig=plt.figure(figsize=(width,5.2),facecolor=BG)
    ax=fig.add_axes([0.08,0.2,0.64,0.6]); ax.set_facecolor(BG)
    for k,(lab,parts) in enumerate(cols):
        stacked(ax,k,parts); ax.text(k,-0.05,lab,ha="center",va="top",fontsize=11.5,color=SEC)
    ax.set_xlim(-0.55,len(cols)-0.45); ax.set_ylim(0,1.0)
    ax.set_xticks([]); ax.set_yticks([0,0.5,1]); ax.set_yticklabels(["0","½","1"])
    for sp in ("top","right","bottom"): ax.spines[sp].set_visible(False)
    ax.spines["left"].set_color(GREY); ax.tick_params(colors=SEC)
    ax.set_ylabel(ylab,color=SEC,fontsize=11.5)
    for i,(c,t) in enumerate(legend):
        fig.patches.append(plt.Rectangle((0.76,0.66-0.09*i),0.025,0.045,transform=fig.transFigure,color=c))
        fig.text(0.795,0.682-0.09*i,t,va="center",fontsize=11.5,color=SEC)
    fig.text(0.5,0.93,title,ha="center",fontsize=14.5,fontweight="bold")
    fig.text(0.5,0.86,sub,ha="center",fontsize=12,color=SEC)
    fig.savefig(D+fname,dpi=160,bbox_inches="tight",facecolor=BG); plt.close(fig)

# 1. a mixture, in general
bars("mixture_abstract.png","a mixture: probabilities of the ways add",
     "the coloured part is $P(A)$, the sum of the terms of the open ways; it can only grow",
     [("only way 1 open\n$P(A) = 0.3$",[(0.3,BLUE,"$P(1)\\,P(A\\mid 1)$\n$= 0.3$"),(0.7,LIGHT,"$1 - P(A)$\n$= 0.7$")]),
      ("only way 2 open\n$P(A) = 0.2$",[(0.2,ORANGE,"$P(2)\\,P(A\\mid 2)$\n$= 0.2$"),(0.8,LIGHT,"$1 - P(A)$\n$= 0.8$")]),
      ("both ways open\n$P(A) = 0.5$",[(0.3,BLUE,"$P(1)\\,P(A\\mid 1)$\n$= 0.3$"),(0.2,ORANGE,"$P(2)\\,P(A\\mid 2)$\n$= 0.2$"),(0.5,LIGHT,"$1 - P(A)$\n$= 0.5$")])],
     [(BLUE,"$A$ happens by way 1"),(ORANGE,"$A$ happens by way 2"),(LIGHT,"$A$ does not happen")],
     "probability")

# 2. what a mixture predicts for the filter experiment
bars("mixture_prediction.png","what a mixture predicts",
     "of the electrons leaving the first filter",
     [("path $-1$ blocked\n$P(\\mathrm{pass}) = ¼$",[(0.25,BLUE,"$P(+1)\\,P(\\mathrm{pass}\\mid {+1})$\n= ½ · ½ = ¼"),(0.75,LIGHT,"$1 - P(\\mathrm{pass})$\n= ¾")]),
      ("both paths open\n$P(\\mathrm{pass}) = ½$",[(0.25,BLUE,"$P(+1)\\,P(\\mathrm{pass}\\mid {+1})$\n= ¼"),(0.25,ORANGE,"$P(-1)\\,P(\\mathrm{pass}\\mid {-1})$\n= ¼"),(0.5,LIGHT,"$1 - P(\\mathrm{pass})$\n= ½")])],
     [(BLUE,"reach the counter by path $+1$"),(ORANGE,"reach the counter by path $-1$"),(LIGHT,"do not reach it")],
     "probability")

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
