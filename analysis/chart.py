import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
S="/tmp/claude-0/s/177082623890/scratchpad/"
cases=[("A","As offered: ₹50.5 Cr, no lock-in"),("B","₹50.5 Cr + new 3-yr lock-in"),
       ("C","₹43 Cr, no lock-in"),("D","₹43 Cr + new 3-yr lock-in")]
BLUE,TXT,TXT2,GRID="#257de0","#191919","#666666","#e5e5e5"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11})
fig,ax=plt.subplots(figsize=(9,4.4),dpi=200)
for i,(k,lbl) in enumerate(cases):
    irr=np.load(S+f"irr_{k}.npy")*100
    p5,p25,p50,p75,p95=np.percentile(irr,[5,25,50,75,95]); y=len(cases)-1-i
    ax.plot([p5,p95],[y,y],color=BLUE,lw=2,solid_capstyle="round")
    ax.add_patch(plt.Rectangle((p25,y-0.16),p75-p25,0.32,color=BLUE,alpha=0.35,lw=0))
    ax.plot(p50,y,"o",ms=9,color=BLUE,mec="white",mew=2)
    ax.text(p50,y+0.27,f"median {p50:.1f}%",ha="center",va="bottom",color=TXT,fontsize=10,bbox=dict(fc="white",ec="none",pad=1.5))
    ax.text(p95+0.3,y,f"P(beat G-sec) {np.mean(irr>6.5):.0%}",va="center",color=TXT2,fontsize=9.5)
ax.axvline(6.5,color=TXT2,lw=1,ls=(0,(4,3)))
ax.text(6.5,-0.75,"10-yr G-sec ~6.5%",ha="center",color=TXT2,fontsize=9.5,bbox=dict(fc="white",ec="none",pad=1.5))
ax.set_yticks(range(4)); ax.set_yticklabels([c[1] for c in cases][::-1],color=TXT)
ax.set_xlim(-1,19); ax.set_ylim(-0.95,3.6)
ax.set_xlabel("5-year pre-tax IRR (% a year)",color=TXT2)
ax.xaxis.grid(True,color=GRID,lw=0.8); ax.set_axisbelow(True)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID); ax.tick_params(colors=TXT2,length=0)
fig.suptitle("Simulated 5-year returns, 100,000 Monte Carlo paths",x=0.01,y=0.985,ha="left",fontsize=13,color=TXT,weight="bold")
fig.text(0.01,0.895,"Dot = median · bar = middle 50% · line = 90% range (5th–95th percentile)",ha="left",color=TXT2,fontsize=9.5)
fig.tight_layout(rect=(0,0,1,0.89)); fig.savefig("/home/user/desktop-tutorial/analysis/monte_carlo_irr.png")
