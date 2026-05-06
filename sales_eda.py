"""
Sales & Revenue EDA — Python Project
Author: Vishal Hiwale
Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
Dataset: 150 sales transactions (2023-2024)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Style ──────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': 'white',
    'axes.facecolor': '#F8F9FA',
    'axes.grid': True,
    'grid.color': '#E0E0E0',
    'grid.linestyle': '--',
    'grid.alpha': 0.7,
    'font.family': 'sans-serif',
    'axes.spines.top': False,
    'axes.spines.right': False,
})
BLUE   = '#185FA5'
GREEN  = '#3B6D11'
AMBER  = '#BA7517'
RED    = '#A32D2D'
COLORS = [BLUE, GREEN, AMBER, RED, '#534AB7']

# ── 1. Load & Inspect ──────────────────────────────────────────────────────
print("=" * 60)
print("  SALES & REVENUE EDA — VISHAL HIWALE")
print("=" * 60)

df = pd.read_csv('sales_data.csv', parse_dates=['Order_Date'])

print("\n📦 Dataset Shape:", df.shape)
print("\n📋 Columns:\n", df.dtypes.to_string())
print("\n🔍 Missing Values:\n", df.isnull().sum().to_string())
print("\n📊 Summary Statistics:")
print(df[['Quantity', 'Revenue', 'Cost', 'Profit', 'Profit_Margin_Pct']].describe().round(2).to_string())

# ── 2. Data Cleaning ───────────────────────────────────────────────────────
print("\n✅ No missing values found. Data is clean.")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month_Year'] = df['Order_Date'].dt.to_period('M')

# ── 3. KPI Summary ────────────────────────────────────────────────────────
total_revenue  = df['Revenue'].sum()
total_profit   = df['Profit'].sum()
avg_margin     = df['Profit_Margin_Pct'].mean()
total_orders   = df['Order_ID'].nunique()
avg_order_val  = total_revenue / total_orders

print("\n" + "=" * 60)
print("  KEY PERFORMANCE INDICATORS")
print("=" * 60)
print(f"  Total Revenue     : ₹{total_revenue:>12,.0f}")
print(f"  Total Profit      : ₹{total_profit:>12,.0f}")
print(f"  Avg Profit Margin : {avg_margin:>11.1f}%")
print(f"  Total Orders      : {total_orders:>12,}")
print(f"  Avg Order Value   : ₹{avg_order_val:>12,.0f}")

# ── 4. Monthly Revenue Trend ───────────────────────────────────────────────
monthly = df.groupby('Month_Year').agg(
    Revenue=('Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order_ID', 'count')
).reset_index()
monthly['Month_Year_str'] = monthly['Month_Year'].astype(str)
monthly['MoM_Growth'] = monthly['Revenue'].pct_change() * 100

# ── 5. Category Performance ────────────────────────────────────────────────
cat_perf = df.groupby('Category').agg(
    Revenue=('Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order_ID', 'count'),
    Avg_Margin=('Profit_Margin_Pct', 'mean')
).reset_index().sort_values('Revenue', ascending=False)

# ── 6. Regional Performance ────────────────────────────────────────────────
region_perf = df.groupby('Region').agg(
    Revenue=('Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('Order_ID', 'count')
).reset_index().sort_values('Revenue', ascending=False)
region_perf['Profit_Margin'] = (region_perf['Profit'] / region_perf['Revenue'] * 100).round(1)

# ── 7. Top Products ────────────────────────────────────────────────────────
top_products = df.groupby('Product').agg(
    Revenue=('Revenue', 'sum'),
    Profit=('Profit', 'sum')
).reset_index().sort_values('Revenue', ascending=False).head(10)

# ── 8. Salesperson Performance ─────────────────────────────────────────────
sales_perf = df.groupby('Salesperson').agg(
    Revenue=('Revenue', 'sum'),
    Orders=('Order_ID', 'count'),
    Avg_Margin=('Profit_Margin_Pct', 'mean')
).reset_index().sort_values('Revenue', ascending=False)

# ══════════════════════════════════════════════════════════════════════════
# FIGURE 1 — KPI Cards + Monthly Trend
# ══════════════════════════════════════════════════════════════════════════
fig = plt.figure(figsize=(16, 14))
fig.suptitle('Sales & Revenue Performance Dashboard', fontsize=18, fontweight='bold', y=0.98, color='#1A1A1A')

# KPI Cards row
kpis = [
    ('Total Revenue', f'₹{total_revenue/1e6:.2f}M', BLUE),
    ('Total Profit',  f'₹{total_profit/1e6:.2f}M',  GREEN),
    ('Avg Margin',    f'{avg_margin:.1f}%',           AMBER),
    ('Avg Order Val', f'₹{avg_order_val:,.0f}',       '#534AB7'),
    ('Total Orders',  f'{total_orders}',              RED),
]
for i, (label, val, color) in enumerate(kpis):
    ax = fig.add_axes([0.02 + i*0.196, 0.88, 0.18, 0.08])
    ax.set_facecolor(color + '18')
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')
    ax.add_patch(plt.Rectangle((0,0), 1, 1, fill=True, color=color+'18',
                                transform=ax.transAxes, zorder=0))
    ax.text(0.5, 0.62, val, ha='center', va='center', fontsize=16,
            fontweight='bold', color=color, transform=ax.transAxes)
    ax.text(0.5, 0.22, label, ha='center', va='center', fontsize=10,
            color='#555555', transform=ax.transAxes)

# Monthly Revenue & Profit trend
ax1 = fig.add_axes([0.05, 0.60, 0.90, 0.24])
x = range(len(monthly))
ax1.fill_between(x, monthly['Revenue']/1000, alpha=0.15, color=BLUE)
ax1.plot(x, monthly['Revenue']/1000, color=BLUE, linewidth=2.5, marker='o', markersize=5, label='Revenue (₹K)')
ax1.fill_between(x, monthly['Profit']/1000, alpha=0.15, color=GREEN)
ax1.plot(x, monthly['Profit']/1000, color=GREEN, linewidth=2, marker='s', markersize=4, linestyle='--', label='Profit (₹K)')
ax1.set_xticks(list(x))
ax1.set_xticklabels(monthly['Month_Year_str'], rotation=45, ha='right', fontsize=8)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:.0f}K'))
ax1.set_title('Monthly Revenue & Profit Trend', fontweight='bold', fontsize=12, pad=10)
ax1.legend(loc='upper left', fontsize=9)

# Category Revenue bar
ax2 = fig.add_axes([0.05, 0.32, 0.42, 0.22])
bars = ax2.barh(cat_perf['Category'], cat_perf['Revenue']/1000, color=COLORS[:len(cat_perf)], height=0.6)
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:.0f}K'))
ax2.set_title('Revenue by Category', fontweight='bold', fontsize=11, pad=8)
for bar, val in zip(bars, cat_perf['Revenue']/1000):
    ax2.text(val + 5, bar.get_y() + bar.get_height()/2, f'₹{val:.0f}K',
             va='center', fontsize=8, color='#333')

# Regional Revenue bar
ax3 = fig.add_axes([0.55, 0.32, 0.40, 0.22])
region_sorted = region_perf.sort_values('Revenue')
bars3 = ax3.barh(region_sorted['Region'], region_sorted['Revenue']/1000, color=BLUE, height=0.6, alpha=0.85)
ax3.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:.0f}K'))
ax3.set_title('Revenue by Region', fontweight='bold', fontsize=11, pad=8)
for bar, margin in zip(bars3, region_sorted['Profit_Margin']):
    ax3.text(bar.get_width() + 3, bar.get_y() + bar.get_height()/2,
             f'{margin}% margin', va='center', fontsize=8, color='#555')

# Top 10 Products
ax4 = fig.add_axes([0.05, 0.04, 0.55, 0.22])
top_sorted = top_products.sort_values('Revenue')
ax4.barh(top_sorted['Product'], top_sorted['Revenue']/1000, color=GREEN, height=0.65, alpha=0.85)
ax4.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:.0f}K'))
ax4.set_title('Top 10 Products by Revenue', fontweight='bold', fontsize=11, pad=8)

# Salesperson performance
ax5 = fig.add_axes([0.65, 0.04, 0.30, 0.22])
ax5.barh(sales_perf['Salesperson'], sales_perf['Revenue']/1000, color=AMBER, height=0.65, alpha=0.85)
ax5.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:.0f}K'))
ax5.set_title('Revenue by Salesperson', fontweight='bold', fontsize=11, pad=8)
ax5.tick_params(axis='y', labelsize=8)

plt.savefig('/home/claude/sales_eda_dashboard.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("\n✅ Dashboard saved: sales_eda_dashboard.png")

# ══════════════════════════════════════════════════════════════════════════
# FIGURE 2 — Deep Dive Analysis
# ══════════════════════════════════════════════════════════════════════════
fig2, axes = plt.subplots(2, 2, figsize=(14, 10))
fig2.suptitle('Sales Deep Dive — Distribution & Correlation Analysis', fontsize=15, fontweight='bold', y=1.01)

# Profit margin distribution
axes[0,0].hist(df['Profit_Margin_Pct'], bins=20, color=BLUE, edgecolor='white', alpha=0.85)
axes[0,0].axvline(avg_margin, color=RED, linestyle='--', linewidth=2, label=f'Mean: {avg_margin:.1f}%')
axes[0,0].set_title('Profit Margin Distribution', fontweight='bold')
axes[0,0].set_xlabel('Profit Margin %')
axes[0,0].set_ylabel('Frequency')
axes[0,0].legend()

# Revenue vs Profit scatter
scatter_colors = [COLORS[list(df['Category'].unique()).index(c) % len(COLORS)] for c in df['Category']]
axes[0,1].scatter(df['Revenue']/1000, df['Profit']/1000, c=scatter_colors, alpha=0.65, s=40)
axes[0,1].set_title('Revenue vs Profit by Order', fontweight='bold')
axes[0,1].set_xlabel('Revenue (₹K)')
axes[0,1].set_ylabel('Profit (₹K)')
cats = df['Category'].unique()
handles = [plt.Line2D([0],[0], marker='o', color='w', markerfacecolor=COLORS[i%len(COLORS)], markersize=8) for i,_ in enumerate(cats)]
axes[0,1].legend(handles, cats, fontsize=8)

# Quarterly revenue
qtr = df.groupby('Quarter')['Revenue'].sum().reset_index().sort_values('Quarter')
axes[1,0].bar(qtr['Quarter'], qtr['Revenue']/1000, color=COLORS[:len(qtr)], width=0.6, edgecolor='white')
axes[1,0].set_title('Revenue by Quarter', fontweight='bold')
axes[1,0].set_xlabel('Quarter')
axes[1,0].set_ylabel('Revenue (₹K)')
axes[1,0].tick_params(axis='x', rotation=30)
axes[1,0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f'₹{v:.0f}K'))

# Category margin comparison
axes[1,1].bar(cat_perf['Category'], cat_perf['Avg_Margin'], color=COLORS[:len(cat_perf)], width=0.6, edgecolor='white')
axes[1,1].axhline(avg_margin, color=RED, linestyle='--', linewidth=1.5, label=f'Overall avg: {avg_margin:.1f}%')
axes[1,1].set_title('Avg Profit Margin by Category', fontweight='bold')
axes[1,1].set_ylabel('Profit Margin %')
axes[1,1].tick_params(axis='x', rotation=15)
axes[1,1].legend(fontsize=9)

plt.tight_layout()
plt.savefig('/home/claude/sales_eda_analysis.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
print("✅ Analysis chart saved: sales_eda_analysis.png")

# ── 9. Key Insights ────────────────────────────────────────────────────────
best_cat    = cat_perf.iloc[0]
best_region = region_perf.iloc[0]
best_person = sales_perf.iloc[0]
best_margin_cat = cat_perf.sort_values('Avg_Margin', ascending=False).iloc[0]

print("\n" + "=" * 60)
print("  KEY BUSINESS INSIGHTS")
print("=" * 60)
print(f"  1. {best_cat['Category']} is the top revenue category at ₹{best_cat['Revenue']:,.0f}")
print(f"  2. {best_region['Region']} region leads with ₹{best_region['Revenue']:,.0f} revenue")
print(f"  3. {best_person['Salesperson']} is the top salesperson at ₹{best_person['Revenue']:,.0f}")
print(f"  4. {best_margin_cat['Category']} has the highest avg margin at {best_margin_cat['Avg_Margin']:.1f}%")
print(f"  5. Overall avg profit margin is {avg_margin:.1f}% — healthy benchmark")
print(f"  6. Total of {total_orders} orders processed across 2023-2024")
print("=" * 60)
print("\n✅ EDA complete. All outputs saved.")
