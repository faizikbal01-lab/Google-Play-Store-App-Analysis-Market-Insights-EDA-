import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('/mnt/user-data/uploads/googleplaystore.csv')

# ── Clean data ──────────────────────────────────────────────────────────────
df = df[df['Category'] != '1.9']  # remove anomaly row
df = df[df['Type'].isin(['Free', 'Paid'])]

def clean_size(s):
    if isinstance(s, str):
        if 'M' in s: return float(s.replace('M', ''))
        if 'k' in s: return float(s.replace('k', '')) / 1000
    return np.nan

def clean_installs(s):
    if isinstance(s, str) and '+' in s:
        return int(s.replace('+', '').replace(',', ''))
    return np.nan

df['Size_MB']    = df['Size'].apply(clean_size)
df['Installs_n'] = df['Installs'].apply(clean_installs)
df['Reviews_n']  = pd.to_numeric(df['Reviews'], errors='coerce')
df['Rating']     = pd.to_numeric(df['Rating'], errors='coerce')
df = df[df['Rating'] <= 5]

# ── Palette ──────────────────────────────────────────────────────────────────
BG        = '#0F1117'
CARD      = '#1A1D27'
ACCENT1   = '#4F8EF7'   # blue
ACCENT2   = '#34D399'   # green
ACCENT3   = '#F87171'   # red
ACCENT4   = '#FBBF24'   # amber
ACCENT5   = '#A78BFA'   # purple
TEXT_PRI  = '#F1F5F9'
TEXT_SEC  = '#94A3B8'
GRID_CLR  = '#252837'

CAT_COLORS = [ACCENT1, ACCENT2, ACCENT3, ACCENT4, ACCENT5,
              '#38BDF8', '#FB923C', '#E879F9', '#4ADE80', '#F472B6']

# ── Figure layout ────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(20, 24), facecolor=BG)
gs  = gridspec.GridSpec(5, 3, figure=fig,
                        hspace=0.55, wspace=0.35,
                        top=0.94, bottom=0.04,
                        left=0.06, right=0.97)

# ── Helper: metric card ───────────────────────────────────────────────────────
def metric_card(ax, value, label, color=ACCENT1):
    ax.set_facecolor(CARD)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')
    ax.text(0.5, 0.62, value, ha='center', va='center',
            fontsize=26, fontweight='bold', color=color,
            transform=ax.transAxes)
    ax.text(0.5, 0.28, label, ha='center', va='center',
            fontsize=11, color=TEXT_SEC, transform=ax.transAxes)
    for sp in ax.spines.values():
        sp.set_visible(False)

def style_ax(ax, title=''):
    ax.set_facecolor(CARD)
    ax.tick_params(colors=TEXT_SEC, labelsize=9)
    ax.xaxis.label.set_color(TEXT_SEC)
    ax.yaxis.label.set_color(TEXT_SEC)
    for sp in ['top', 'right']:
        ax.spines[sp].set_visible(False)
    for sp in ['bottom', 'left']:
        ax.spines[sp].set_color(GRID_CLR)
    ax.set_facecolor(CARD)
    ax.yaxis.grid(True, color=GRID_CLR, linewidth=0.6, linestyle='--')
    ax.set_axisbelow(True)
    if title:
        ax.set_title(title, color=TEXT_PRI, fontsize=12,
                     fontweight='bold', pad=12, loc='left')

# ═══════════════════════════════════════════════════════════════════════════
# Title
# ═══════════════════════════════════════════════════════════════════════════
fig.text(0.06, 0.965, 'Google Play Store — Market Insights Dashboard',
         fontsize=22, fontweight='bold', color=TEXT_PRI, va='top')
fig.text(0.06, 0.952, f'Based on {len(df):,} apps  •  10,840 rows after cleaning  •  13 features',
         fontsize=11, color=TEXT_SEC, va='top')

# ═══════════════════════════════════════════════════════════════════════════
# Row 0 — Metric cards
# ═══════════════════════════════════════════════════════════════════════════
ax_m1 = fig.add_subplot(gs[0, 0]); metric_card(ax_m1, '4.19',  'Mean rating',       ACCENT2)
ax_m2 = fig.add_subplot(gs[0, 1]); metric_card(ax_m2, '10,840','Total apps',        ACCENT1)
ax_m3 = fig.add_subplot(gs[0, 2]); metric_card(ax_m3, '92.6%', 'Free apps',         ACCENT4)

# ═══════════════════════════════════════════════════════════════════════════
# Row 1 — Top categories (bar) + Free vs Paid (donut)
# ═══════════════════════════════════════════════════════════════════════════
ax1 = fig.add_subplot(gs[1, :2])
cat_counts = df['Category'].value_counts().head(10)
cats  = [c.replace('_', ' ').title() for c in cat_counts.index]
vals  = cat_counts.values
bars  = ax1.barh(cats[::-1], vals[::-1], color=CAT_COLORS[::-1],
                 height=0.65, edgecolor='none')
for bar, v in zip(bars, vals[::-1]):
    ax1.text(v + 15, bar.get_y() + bar.get_height()/2,
             f'{v:,}', va='center', color=TEXT_SEC, fontsize=9)
style_ax(ax1, 'Top 10 categories by app count')
ax1.set_xlabel('Number of apps', color=TEXT_SEC)
ax1.tick_params(axis='y', labelsize=9.5, colors=TEXT_PRI)
ax1.xaxis.grid(True, color=GRID_CLR, linewidth=0.6, linestyle='--')
ax1.yaxis.grid(False)

ax2 = fig.add_subplot(gs[1, 2])
type_counts = df['Type'].value_counts()
wedge_colors = [ACCENT2, ACCENT3]
wedges, texts, autotexts = ax2.pie(
    type_counts.values,
    labels=None,
    autopct='%1.1f%%',
    colors=wedge_colors,
    startangle=90,
    wedgeprops=dict(width=0.55, edgecolor=BG, linewidth=2),
    pctdistance=0.75
)
for at in autotexts:
    at.set_color(BG); at.set_fontsize(11); at.set_fontweight('bold')
ax2.set_facecolor(CARD)
ax2.set_title('Free vs Paid', color=TEXT_PRI, fontsize=12,
              fontweight='bold', pad=12, loc='left')
legend_patches = [mpatches.Patch(color=wedge_colors[i], label=f'{type_counts.index[i]}  {type_counts.values[i]:,}')
                  for i in range(len(type_counts))]
ax2.legend(handles=legend_patches, loc='lower center',
           bbox_to_anchor=(0.5, -0.08), ncol=2,
           frameon=False, labelcolor=TEXT_SEC, fontsize=9)

# ═══════════════════════════════════════════════════════════════════════════
# Row 2 — Rating distribution + Content rating
# ═══════════════════════════════════════════════════════════════════════════
ax3 = fig.add_subplot(gs[2, :2])
n, bins_out, patches = ax3.hist(df['Rating'].dropna(), bins=40,
                                color=ACCENT5, edgecolor='none', alpha=0.9)
# colour gradient by height
max_n = n.max()
for patch, height in zip(patches, n):
    frac = height / max_n
    patch.set_facecolor(plt.cm.plasma(0.2 + frac * 0.6))
ax3.axvline(df['Rating'].mean(), color=ACCENT4, linewidth=1.8,
            linestyle='--', label=f'Mean: {df["Rating"].mean():.2f}')
ax3.axvline(df['Rating'].median(), color=ACCENT2, linewidth=1.8,
            linestyle=':', label=f'Median: {df["Rating"].median():.2f}')
style_ax(ax3, 'Rating distribution')
ax3.set_xlabel('Rating'); ax3.set_ylabel('Number of apps')
ax3.legend(frameon=False, labelcolor=TEXT_SEC, fontsize=9)

ax4 = fig.add_subplot(gs[2, 2])
cr = df['Content Rating'].value_counts()
cr_colors = [ACCENT1, ACCENT2, ACCENT4, ACCENT3, ACCENT5, '#38BDF8']
ax4.bar(range(len(cr)), cr.values, color=cr_colors[:len(cr)],
        edgecolor='none', width=0.65)
ax4.set_xticks(range(len(cr)))
ax4.set_xticklabels([x.replace(' ', '\n') for x in cr.index],
                    fontsize=8, color=TEXT_PRI)
for i, v in enumerate(cr.values):
    ax4.text(i, v + 50, f'{v:,}', ha='center', fontsize=8, color=TEXT_SEC)
style_ax(ax4, 'Content rating')
ax4.set_ylabel('Apps')

# ═══════════════════════════════════════════════════════════════════════════
# Row 3 — Size distribution + Mean reviews by type
# ═══════════════════════════════════════════════════════════════════════════
ax5 = fig.add_subplot(gs[3, :2])
size_data = df['Size_MB'].dropna()
bins_size = [0, 5, 10, 20, 30, 50, 75, 100]
labels_s  = ['0–5', '5–10', '10–20', '20–30', '30–50', '50–75', '75–100']
counts_s  = pd.cut(size_data, bins=bins_size, labels=labels_s).value_counts().sort_index()
bar_colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(counts_s)))
brs = ax5.bar(range(len(counts_s)), counts_s.values,
              color=bar_colors, edgecolor='none', width=0.7)
ax5.set_xticks(range(len(counts_s)))
ax5.set_xticklabels([f'{l} MB' for l in labels_s], color=TEXT_PRI, fontsize=9.5)
for bar, v in zip(brs, counts_s.values):
    ax5.text(bar.get_x() + bar.get_width()/2, v + 20,
             f'{v:,}', ha='center', fontsize=8.5, color=TEXT_SEC)
style_ax(ax5, 'App size distribution (MB)')
ax5.set_ylabel('Number of apps')

ax6 = fig.add_subplot(gs[3, 2])
mean_rev = df.groupby('Type')['Reviews_n'].mean().reindex(['Free', 'Paid'])
colors_rv = [ACCENT2, ACCENT3]
b = ax6.bar(['Free', 'Paid'], mean_rev.values,
            color=colors_rv, edgecolor='none', width=0.5)
for bar, v in zip(b, mean_rev.values):
    ax6.text(bar.get_x() + bar.get_width()/2, v + 3000,
             f'{int(v):,}', ha='center', fontsize=10,
             color=TEXT_PRI, fontweight='bold')
style_ax(ax6, 'Mean reviews by type')
ax6.set_ylabel('Avg reviews')
ax6.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{int(x/1000)}K'))
ax6.tick_params(axis='x', colors=TEXT_PRI, labelsize=11)

# ═══════════════════════════════════════════════════════════════════════════
# Row 4 — Top 5 apps table
# ═══════════════════════════════════════════════════════════════════════════
ax7 = fig.add_subplot(gs[4, :])
ax7.set_facecolor(CARD)
ax7.axis('off')
ax7.set_title('Top 5 apps by number of installs', color=TEXT_PRI,
              fontsize=12, fontweight='bold', pad=14, loc='left')

top5 = (df[df['Installs_n'].notna()]
        .nlargest(5, 'Installs_n')
        [['App', 'Category', 'Type', 'Rating', 'Installs']]
        .reset_index(drop=True))
top5['Category'] = top5['Category'].str.replace('_', ' ').str.title()
top5['Rating']   = top5['Rating'].round(1)

col_labels = ['#', 'App', 'Category', 'Type', 'Rating', 'Installs']
col_widths  = [0.03, 0.36, 0.22, 0.09, 0.09, 0.18]
header_y    = 0.82
row_h       = 0.12
x_start     = 0.01

# header
x = x_start
for col, w in zip(col_labels, col_widths):
    ax7.text(x, header_y, col, color=TEXT_SEC,
             fontsize=10, fontweight='bold', va='center',
             transform=ax7.transAxes)
    x += w

# divider
ax7.plot([x_start, 0.99], [header_y - 0.07, header_y - 0.07],
         color=GRID_CLR, linewidth=1, transform=ax7.transAxes, clip_on=False)

# rows
row_colors = [CARD, '#1F2333']
for i, row in top5.iterrows():
    y = header_y - 0.1 - i * row_h
    bg_color = row_colors[i % 2]
    rect = FancyBboxPatch((x_start - 0.01, y - 0.04), 0.99, row_h - 0.01,
                          boxstyle='round,pad=0.01',
                          linewidth=0, facecolor=bg_color,
                          transform=ax7.transAxes, clip_on=False)
    ax7.add_patch(rect)

    cells = [str(i + 1), row['App'], row['Category'],
             row['Type'], str(row['Rating']), row['Installs']]
    x = x_start
    for cell, w in zip(cells, col_widths):
        color = TEXT_PRI
        if cell == 'Free':  color = ACCENT2
        if cell == 'Paid':  color = ACCENT3
        ax7.text(x, y, cell, color=color, fontsize=9.5,
                 va='center', transform=ax7.transAxes,
                 clip_on=True)
        x += w

plt.savefig('/mnt/user-data/outputs/google_playstore_dashboard.png',
            dpi=160, bbox_inches='tight', facecolor=BG)
print("Dashboard saved!")
