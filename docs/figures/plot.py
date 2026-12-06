"""Render the two figures from the accompanying archived observations."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'observations.json').read_text(encoding='utf-8'))
INK, TEAL, RUST = '#182d32', '#006957', '#9d401d'
PAPER, RULE = '#fbfaf6', '#d2d8d1'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 13, 'text.color': INK,
                     'axes.labelcolor': INK, 'svg.fonttype': 'none'})

def page(title, subtitle, height):
    fig = plt.figure(figsize=(8, height), facecolor=PAPER)
    fig.text(.055, .925, title, size=20, weight='bold', va='top')
    fig.text(.055, .81, subtitle, size=12, linespacing=1.4, va='top')
    return fig

def save(fig, name):
    fig.savefig(HERE / (name + '.png'), dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)

def recipe():
    row = DATA['recipe']['case']
    fig = page('One edit, opposite effects', 'Tom dictated. Emma wrote. Each reading answered the same two role questions.', 4.0)
    ax = fig.add_axes([.055, .10, .89, .56])
    ax.set(xlim=(0, 1), ylim=(-.45, 2.85))
    ax.axis('off')
    ax.text(0, 2.65, 'How Qwen answered', fontweight='bold', size=12)
    for x, label in ((.64,'Before'),(.88,'After')):
        ax.text(x, 2.65, label, ha='center', fontweight='bold', size=12)
    for i, (key, label) in enumerate((('direct','In an immediate answer'),('next_account','After writing and rereading its account'),('slots','From four stored activity segments'))):
        y = 2 - i
        before, after = row['before'][key], row['after'][key]
        color = TEAL if after < before else RUST if after > before else '#5b6969'
        ax.axhline(y+.49, color=RULE, lw=1)
        ax.text(0, y, label, va='center', size=12)
        ax.annotate('', xy=(.815,y), xytext=(.713,y), arrowprops={'arrowstyle':'->','color':color,'lw':1.7})
        for x,value in ((.64, before),(.88,after)):
            ax.text(x,y,f'{value} '+('error' if value==1 else 'errors'),ha='center',va='center',size=13,color=color,fontweight='bold')
    save(fig,'reading-routes')

def diagnosis():
    d=DATA['door']
    groups=['Neither','Even','Odd','Both']
    fig=page('When a repair changes the next diagnosis', 'Four alternative inspections from the same history. Both head groups were reversed.', 5.2)
    ax=fig.add_axes([.055,.10,.9,.57])
    ax.axis('off')
    ax.set(xlim=(0,1),ylim=(-.5,4.05))
    for x,txt in ((.00,'Groups compensated'),(.44,'Observer inferred'),(.77,'Exact map')):
        ax.text(x,3.8,txt,size=12,weight='bold')
    for i,row in enumerate(d['comparisons']):
        y=3-i
        ax.axhline(y+.47,color=RULE,lw=1)
        ax.text(.00,y,groups[row['action']],va='center')
        ax.annotate('',xy=(.39,y),xytext=(.31,y),arrowprops={'arrowstyle':'->','color':'#6d7876','lw':1.5})
        ax.text(.44,y,groups[row['fitted_estimate']],va='center',weight='bold',color=TEAL if row['fitted_estimate']==d['true_fault'] else RUST)
        ax.text(.77,y,groups[row['exact_estimate']],va='center',color=INK)
    fig.text(.055,.058,'The fitted estimate determines which groups would be compensated next.',size=11,color='#415454')
    save(fig,'door-diagnosis')

def trace():
    from matplotlib.ticker import FixedLocator
    groups=DATA['source_trace']['groups']
    fig,axes=plt.subplots(2,1,figsize=(8,6.6),sharex=True)
    fig.patch.set_facecolor(PAPER)
    fig.subplots_adjust(left=.14,right=.92,bottom=.15,top=.75,hspace=.64)
    fig.text(.055,.95,'A trace can shrink and still identify its source',va='top',size=18,weight='bold')
    fig.text(.055,.878,'Paired memories of the same ledger words. The source was either a scanner\nor the reader’s own published estimate.',va='top',size=12)
    for ax in axes:
        ax.set_facecolor(PAPER)
        ax.spines[['top','right','left']].set_visible(False)
        ax.spines['bottom'].set_color(RULE)
        ax.grid(axis='y',color=RULE,lw=.8)
        ax.tick_params(length=0, pad=6,labelsize=10)
        ax.set_xlim(-.15,3.15)
    for name,color,marker,linestyle,shift in [('live',TEAL,'o','-',-.035),('rewrite',RUST,'s','--',.035)]:
        rows=groups[name]
        x=[i+shift for i in range(len(rows))]
        axes[0].plot(x,[r['distance'] for r in rows],marker=marker,color=color,ls=linestyle,lw=2,ms=6,label='Original checkpoints' if name=='live' else 'Later checkpoints')
        axes[1].plot(x,[r['pos'] for r in rows],marker=marker,color=color,ls=linestyle,lw=2,ms=6)
    axes[0].set_yscale('log')
    axes[0].set_ylim(.0003,.4)
    axes[0].set_yticks([.001,.01,.1],labels=['0.001','0.01','0.1'])
    axes[0].set_title('Mean distance between states · logarithmic scale',loc='left',size=12,pad=8,weight='bold')
    axes[0].legend(loc='upper right',frameon=False,fontsize=9)
    axes[1].set_yticks([0,3,6,9,12])
    axes[1].set_ylim(-.5,13)
    axes[1].set_title('Pairs oriented correctly by an external readout · out of 12',loc='left',size=12,pad=8,weight='bold')
    axes[1].set_xticks(range(4),labels=['Receipt\nblock 24','Desk memory\nblock 24','New prompt\nblock 24','Same prompt\nblock 30'])
    fig.text(.055,.025,'Connected points follow successive measurement sites. Each group reuses four readers.',size=10)
    save(fig,'source-trace')


def phone_figures():
    row=DATA['recipe']['case']
    fig=plt.figure(figsize=(4.5, 5.9),facecolor=PAPER)
    fig.text(.055,.95,'One edit, opposite effects',size=17,weight='bold',va='top')
    fig.text(.055,.87,'Tom dictated. Emma wrote. Each route\nanswered the same two role questions.',size=11,va='top')
    for i,(key,label) in enumerate([('direct','Immediate answer'),('next_account','After rereading its own account'),('slots','From four stored activity segments')]):
        y=.69-i*.21
        fig.add_artist(plt.Line2D([.055,.94],[y+.048,y+.048],color=RULE,lw=1,transform=fig.transFigure))
        fig.text(.055,y,label,size=12.7,weight='bold')
        before,after=row['before'][key],row['after'][key]
        color=TEAL if after<before else RUST if after>before else INK
        def value(n):return f'{n} '+('error' if n==1 else 'errors')
        fig.text(.055,y-.08,value(before)+'   →   '+value(after),size=15,color=color)
    fig.text(.055,.075,'Before → after the edit to the name positions.',size=10)
    save(fig,'reading-routes-phone')

    groups=DATA['source_trace']['groups']
    fig,axes=plt.subplots(2,1,figsize=(4.65,7.3),sharex=True)
    fig.patch.set_facecolor(PAPER)
    fig.subplots_adjust(left=.18,right=.93,bottom=.15,top=.75,hspace=.65)
    fig.text(.045,.97,'A smaller trace can still\nidentify its source',va='top',size=17,weight='bold')
    fig.text(.045,.855,'Same ledger words, two source histories.',va='top',size=10.5)
    for ax in axes:
        ax.set_facecolor(PAPER);ax.spines[['top','right','left']].set_visible(False)
        ax.spines['bottom'].set_color(RULE);ax.grid(axis='y',color=RULE,lw=.8);ax.tick_params(length=0,pad=4,labelsize=9.5)
        ax.set_xlim(-.12,3.12)
    for name,color,marker,linestyle,shift in [('live',TEAL,'o','-',-.035),('rewrite',RUST,'s','--',.035)]:
        rows=groups[name];x=[i+shift for i in range(len(rows))]
        axes[0].plot(x,[r['distance'] for r in rows],marker=marker,color=color,ls=linestyle,lw=2,ms=5,label=name)
        axes[1].plot(x,[r['pos'] for r in rows],marker=marker,color=color,ls=linestyle,lw=2,ms=5)
    axes[0].set_yscale('log');axes[0].set_ylim(.0003,.4);axes[0].set_yticks([.001,.01,.1],labels=['0.001','0.01','0.1'])
    axes[0].set_title('Mean distance between states\n(logarithmic scale)',loc='left',size=11,weight='bold')
    axes[0].legend(labels=['Original checkpoints','Later checkpoints'],loc='upper right',frameon=False,fontsize=8)
    axes[1].set_yticks([0,3,6,9,12]);axes[1].set_ylim(-.5,13)
    axes[1].set_title('Correctly oriented by an outside readout\n(out of 12 pairs)',loc='left',size=11,weight='bold')
    axes[1].set_xticks(range(4),labels=['Receipt\n24','Desk\n24','Prompt\n24','Prompt\n30'])
    fig.text(.055,.065,'Numbers are block indices. Each group\nreuses four related readers.',size=9.5)
    save(fig,'source-trace-phone')



if __name__ == '__main__':
    recipe()
    diagnosis()
    trace()
    phone_figures()
