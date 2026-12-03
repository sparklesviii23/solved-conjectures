"""Render the fixed-visibility hard cohort, zero-bias penalty and geodesic census."""
from atlas_io import *
os.environ.setdefault("MPLCONFIGDIR",str(ROOT/".mpl-cache"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

def plot():
    rows=[json.loads(l) for l in (DATA/"atlas_50.jsonl").read_text().splitlines()]
    corpus=[r for r in rows if not r["path"]]
    nine=[r for r in corpus if r["n"]==9]
    threshold=(1+4*np.cos(np.pi/9))/6
    hard=[r for r in nine if r["v_true"]<=threshold+.0005]
    easy=[r for r in nine if r["v_true"]>threshold+.0005]
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
        "axes.edgecolor":"#607080","axes.labelcolor":"#233448","text.color":"#182c40",
        "xtick.color":"#33465a","ytick.color":"#33465a","legend.frameon":False})
    fig,axes=plt.subplots(2,2,figsize=(12,8),layout="constrained")
    def scatter(ax,sample,x,y,**kw):
        ax.scatter([r[x] for r in sample],[r[y] for r in sample],**kw)
    def style(ax,title,x,y):
        ax.set(title=title,xlabel=x,ylabel=y)
        ax.title.set_fontweight("bold"); ax.title.set_ha("left"); ax.title.set_position((0,1))
        ax.grid(alpha=.16); ax.set_axisbelow(True)
    for ax in axes[0]:
        scatter(ax,easy,"triple_det_max","v_true",s=13,alpha=.39,color="#46869e",edgecolors="none",label="Other nine-label frames")
        scatter(ax,hard,"triple_det_max","v_true",s=18,alpha=.8,color="#a43e20",edgecolors="none",label="Within 0.0005 of Hesse")
    style(axes[0,0],"A   Nine-label corpus","Maximum triple Gram determinant","Fixed-POVM visibility")
    axes[0,0].legend(loc="upper left",fontsize=9)
    ax=axes[0,1]
    style(ax,"B   Detail near Hesse","Maximum triple Gram determinant","Fixed-POVM visibility")
    ax.set_xlim(.368,.435);ax.set_ylim(threshold-.0001,threshold+.0027)
    ax.axhline(threshold+.0005,color="#a43e20",linestyle="--",lw=1)
    ax.axvline(.4025,color="#526377",linestyle=":",lw=1.5)
    ax.text(.4032,threshold+.00245,"0.4025",fontsize=9)
    ax.yaxis.set_major_locator(MaxNLocator(5));ax.ticklabel_format(axis="y",style="plain",useOffset=False)
    ax=axes[1,0]
    style(ax,"C   Cost of forcing zero tangent bias","Relabelled polar + pair visibility","Zero-bias polar + pair visibility")
    valid=[r for r in corpus if r.get("v_120_zero_bias") is not None and r.get("v_120_polar_pair_relabel") is not None]
    if valid:
        scatter(ax,valid,"v_120_polar_pair_relabel","v_120_zero_bias",s=13,alpha=.45,color="#396b8d",edgecolors="none")
        ax.plot([.75,1],[.75,1],color="#525967",ls="--",lw=1,label="Equal visibility")
        gap=max(valid,key=lambda r:r["zero_bias_gap"])
        ax.annotate(f"Largest gap  {gap['frame_id']}",(gap["v_120_polar_pair_relabel"],gap["v_120_zero_bias"]),(.88,.769),fontsize=9,arrowprops={"arrowstyle":"->","lw":.8})
        ax.legend(fontsize=9,loc="upper left")
    ax=axes[1,1]
    style(ax,"D   Fixed-POVM visibility along each path","Grassmann path parameter","Fixed-POVM visibility")
    paths=json.loads((DATA/"geodesic_support_refinements.json").read_text())["paths"]
    for p,label,color in zip(("G1","G2","G3","G4"),("Flagged tetrahedron","Reducible 1 + 2","Jointly real","Two-pair collision"),("#a43e20","#216e78","#7156a0","#aa7419")):
        path=[r for r in rows if r["path"]==p]
        tt=[r["t"] for r in path]; vv=[r["v_true"] for r in path]
        ax.plot(tt,vv,lw=1.8,label=label,color=color)
        for change in paths[p]:
            t=(change["t_left"]+change["t_right"])/2
            ax.plot(t,np.interp(t,tt,vv),"o",ms=4,color=color)
    ax.legend(fontsize=8,loc="upper left")
    fig.savefig(DATA/"atlas_overview.png",dpi=160)
    plt.close(fig)

if __name__=="__main__": plot()
