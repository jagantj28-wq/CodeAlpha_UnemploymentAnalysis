"""
CodeAlpha Data Science Internship - Task 2: Unemployment Analysis with Python
Author: CodeAlpha Intern
Description: Comprehensive Exploratory Data Analysis, Covid-19 Lockdown Impact Study,
             and Regional/Urban-Rural Unemployment Analytics across India.
"""

import os
import sys
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure UTF-8 output encoding for cross-platform terminals
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

warnings.filterwarnings('ignore')

# Set visual styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
sns.set_palette("Set2")


def print_banner(title: str):
    """Prints a formatted terminal banner."""
    line = "=" * 75
    print(f"\n{line}")
    print(f"  {title.center(71)}")
    print(f"{line}\n")


def clean_and_prepare_data(file_urban_rural: str, file_monthly_2020: str):
    """
    Loads, cleans, and standardizes column names and dates across datasets.
    """
    print_banner("1. DATA LOADING, CLEANING & PREPROCESSING")
    
    # 1. Load datasets
    df_ur = pd.read_csv(file_urban_rural)
    df_2020 = pd.read_csv(file_monthly_2020)

    # Strip column whitespaces
    df_ur.columns = df_ur.columns.str.strip()
    df_2020.columns = df_2020.columns.str.strip()

    # Standardize column names
    col_rename = {
        'Region': 'State',
        'Region.1': 'Zone',
        'Date': 'Date',
        'Estimated Unemployment Rate (%)': 'Unemployment_Rate',
        'Estimated Employed': 'Employed',
        'Estimated Labour Participation Rate (%)': 'Labour_Participation_Rate',
        'Area': 'Area',
        'longitude': 'Longitude',
        'latitude': 'Latitude'
    }
    df_ur = df_ur.rename(columns=col_rename)
    df_2020 = df_2020.rename(columns=col_rename)

    # Clean string values
    for col in ['State', 'Area']:
        if col in df_ur.columns:
            df_ur[col] = df_ur[col].str.strip()
    for col in ['State', 'Zone']:
        if col in df_2020.columns:
            df_2020[col] = df_2020[col].str.strip()

    # Parse Dates
    df_ur['Date'] = pd.to_datetime(df_ur['Date'].str.strip(), format='%d-%m-%Y', errors='coerce')
    df_2020['Date'] = pd.to_datetime(df_2020['Date'].str.strip(), format='%d-%m-%Y', errors='coerce')

    # Drop null records if any
    df_ur = df_ur.dropna().reset_index(drop=True)
    df_2020 = df_2020.dropna().reset_index(drop=True)

    # Add temporal columns
    for df in [df_ur, df_2020]:
        df['Year'] = df['Date'].dt.year
        df['Month'] = df['Date'].dt.month
        df['Month_Name'] = df['Date'].dt.strftime('%b %Y')
        
        # Categorize Covid-19 Pandemic Period
        # Pre-Lockdown: before March 2020
        # Lockdown: March - May 2020
        # Recovery/Unlock: June 2020 onwards
        conditions = [
            (df['Date'] < '2020-03-01'),
            (df['Date'] >= '2020-03-01') & (df['Date'] <= '2020-05-31'),
            (df['Date'] > '2020-05-31')
        ]
        choices = ['Pre-Lockdown', 'Lockdown Peak', 'Unlock / Recovery']
        df['Covid_Period'] = np.select(conditions, choices, default='Other')

    print(f"Urban/Rural Dataset Shape : {df_ur.shape[0]} rows, {df_ur.shape[1]} columns")
    print(f"2020 Monthly Dataset Shape: {df_2020.shape[0]} rows, {df_2020.shape[1]} columns")
    print("\nSample Cleaned Records:")
    print(df_2020[['State', 'Date', 'Unemployment_Rate', 'Employed', 'Labour_Participation_Rate', 'Zone', 'Covid_Period']].head().to_string())

    return df_ur, df_2020


def generate_visualizations(df_ur: pd.DataFrame, df_2020: pd.DataFrame, output_dir: str):
    """
    Generates high-impact analytical visualizations and saves them to outputs/figures/.
    """
    print_banner("2. GENERATING ANALYTICAL VISUALIZATIONS")
    os.makedirs(output_dir, exist_ok=True)

    # -------------------------------------------------------------
    # 1. National Unemployment Timeline with Covid-19 Lockdown Annotation
    # -------------------------------------------------------------
    plt.figure(figsize=(13, 6))
    monthly_trend = df_ur.groupby('Date')['Unemployment_Rate'].mean().reset_index()

    plt.plot(monthly_trend['Date'], monthly_trend['Unemployment_Rate'], 
             color='#D95F02', marker='o', linewidth=2.8, markersize=7, label='National Average Unemployment Rate (%)')
    
    # Highlight Lockdown phase
    plt.axvspan(pd.to_datetime('2020-03-24'), pd.to_datetime('2020-05-31'), 
                color='#FC8D62', alpha=0.3, label='COVID-19 National Lockdown Phase (Mar - May 2020)')

    # Peak annotation
    peak_row = monthly_trend.loc[monthly_trend['Unemployment_Rate'].idxmax()]
    plt.annotate(f"Lockdown Peak: {peak_row['Unemployment_Rate']:.1f}%",
                 xy=(peak_row['Date'], peak_row['Unemployment_Rate']),
                 xytext=(peak_row['Date'] - pd.Timedelta(days=60), peak_row['Unemployment_Rate'] + 4),
                 arrowprops=dict(facecolor='black', shrink=0.08, width=1.5, headwidth=8),
                 fontsize=11, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="#FFFFCC", ec="orange", lw=1.5))

    plt.title('National Unemployment Rate Trend in India (2019 - 2020)', fontsize=15, fontweight='bold', pad=15)
    plt.xlabel('Date / Timeline', fontsize=12, fontweight='bold')
    plt.ylabel('Unemployment Rate (%)', fontsize=12, fontweight='bold')
    plt.ylim(0, max(monthly_trend['Unemployment_Rate']) + 8)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, loc='upper left')
    plt.tight_layout()
    p1 = os.path.join(output_dir, 'unemployment_trend_timeline.png')
    plt.savefig(p1, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[OK] Saved: {p1}")

    # -------------------------------------------------------------
    # 2. Covid-19 Lockdown Impact: Pre-Lockdown vs. During Lockdown by State
    # -------------------------------------------------------------
    pre_vs_during = df_2020.groupby(['State', 'Covid_Period'])['Unemployment_Rate'].mean().unstack()
    if 'Pre-Lockdown' in pre_vs_during.columns and 'Lockdown Peak' in pre_vs_during.columns:
        pre_vs_during['Impact_Increase'] = pre_vs_during['Lockdown Peak'] - pre_vs_during['Pre-Lockdown']
        top_impacted = pre_vs_during.sort_values(by='Lockdown Peak', ascending=False).head(14)

        fig, ax = plt.subplots(figsize=(14, 7))
        x = np.arange(len(top_impacted))
        width = 0.38

        r1 = ax.bar(x - width/2, top_impacted['Pre-Lockdown'], width, label='Pre-Lockdown (Jan - Feb 2020)', color='#66C2A5')
        r2 = ax.bar(x + width/2, top_impacted['Lockdown Peak'], width, label='Lockdown Peak (Mar - May 2020)', color='#E78AC3')

        ax.set_ylabel('Average Unemployment Rate (%)', fontsize=12, fontweight='bold')
        ax.set_title('Top Impacted States: Pre-Lockdown vs. Lockdown Unemployment Rates', fontsize=14, fontweight='bold', pad=15)
        ax.set_xticks(x)
        ax.set_xticklabels(top_impacted.index, rotation=35, ha='right', fontsize=10, fontweight='semibold')
        ax.legend(frameon=True, facecolor='white', framealpha=0.9)

        # Label values
        for rect in r2:
            h = rect.get_height()
            ax.annotate(f'{h:.1f}%', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 3),
                        textcoords="offset points", ha='center', va='bottom', fontsize=8.5, fontweight='bold')

        plt.tight_layout()
        p2 = os.path.join(output_dir, 'covid_lockdown_impact.png')
        plt.savefig(p2, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"[OK] Saved: {p2}")

    # -------------------------------------------------------------
    # 3. Overall State-wise Ranked Unemployment Rate
    # -------------------------------------------------------------
    plt.figure(figsize=(11, 10))
    state_rank = df_2020.groupby('State')['Unemployment_Rate'].mean().sort_values(ascending=True)
    
    colors = plt.cm.plasma(np.linspace(0.2, 0.9, len(state_rank)))
    bars = plt.barh(state_rank.index, state_rank.values, color=colors, height=0.65)
    
    for bar in bars:
        w = bar.get_width()
        plt.text(w + 0.3, bar.get_y() + bar.get_height()/2, f'{w:.1f}%', 
                 va='center', ha='left', fontsize=8.5, fontweight='bold')

    plt.title('Overall Average Unemployment Rate Across Indian States (2020)', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Average Unemployment Rate (%)', fontsize=12, fontweight='bold')
    plt.xlim(0, max(state_rank.values) + 5)
    plt.tight_layout()
    p3 = os.path.join(output_dir, 'state_wise_unemployment.png')
    plt.savefig(p3, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[OK] Saved: {p3}")

    # -------------------------------------------------------------
    # 4. Urban vs. Rural Unemployment and Labour Dynamics
    # -------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Unemployment rate Urban vs Rural
    ur_trend = df_ur.groupby(['Date', 'Area'])['Unemployment_Rate'].mean().reset_index()
    sns.lineplot(data=ur_trend, x='Date', y='Unemployment_Rate', hue='Area', 
                 marker='o', linewidth=2.5, palette=['#8DA0CB', '#E78AC3'], ax=axes[0])
    axes[0].set_title('Urban vs. Rural Unemployment Rate Over Time', fontsize=13, fontweight='bold')
    axes[0].set_ylabel('Unemployment Rate (%)', fontsize=11, fontweight='bold')
    axes[0].set_xlabel('Date', fontsize=11, fontweight='bold')

    # Labour Participation Rate Urban vs Rural
    lpr_trend = df_ur.groupby(['Date', 'Area'])['Labour_Participation_Rate'].mean().reset_index()
    sns.lineplot(data=lpr_trend, x='Date', y='Labour_Participation_Rate', hue='Area', 
                 marker='s', linewidth=2.5, palette=['#8DA0CB', '#E78AC3'], ax=axes[1])
    axes[1].set_title('Urban vs. Rural Labour Participation Rate (LPR)', fontsize=13, fontweight='bold')
    axes[1].set_ylabel('Labour Participation Rate (%)', fontsize=11, fontweight='bold')
    axes[1].set_xlabel('Date', fontsize=11, fontweight='bold')

    plt.suptitle('Urban vs. Rural Economic Vulnerability Comparison', fontsize=15, fontweight='bold', y=0.98)
    plt.tight_layout()
    p4 = os.path.join(output_dir, 'urban_vs_rural_comparison.png')
    plt.savefig(p4, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[OK] Saved: {p4}")

    # -------------------------------------------------------------
    # 5. Correlation Heatmap
    # -------------------------------------------------------------
    plt.figure(figsize=(8, 6))
    num_cols = ['Unemployment_Rate', 'Employed', 'Labour_Participation_Rate', 'Longitude', 'Latitude']
    corr = df_2020[num_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.3f', square=True, linewidths=1.2, cbar_kws={'shrink': 0.8})
    plt.title('Correlation Matrix of Macroeconomic Indicators', fontsize=14, fontweight='bold', pad=12)
    plt.tight_layout()
    p5 = os.path.join(output_dir, 'regional_correlation_heatmap.png')
    plt.savefig(p5, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[OK] Saved: {p5}")

    # -------------------------------------------------------------
    # 6. Labour Participation Rate vs. Unemployment Rate Scatter
    # -------------------------------------------------------------
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df_2020, x='Labour_Participation_Rate', y='Unemployment_Rate', 
                    hue='Zone', size='Employed', sizes=(40, 300), alpha=0.75, palette='tab10')
    sns.regplot(data=df_2020, x='Labour_Participation_Rate', y='Unemployment_Rate', 
                scatter=False, color='red', line_kws={'linestyle': '--', 'linewidth': 1.8})
    plt.title('Labour Participation Rate (LPR) vs. Unemployment Rate', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Labour Participation Rate (%)', fontsize=12, fontweight='bold')
    plt.ylabel('Unemployment Rate (%)', fontsize=12, fontweight='bold')
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=True)
    plt.tight_layout()
    p6 = os.path.join(output_dir, 'labour_participation_vs_unemployment.png')
    plt.savefig(p6, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[OK] Saved: {p6}")


def analyze_insights_and_policies(df_ur: pd.DataFrame, df_2020: pd.DataFrame):
    """
    Summarizes quantitative findings and synthesizes economic policy insights.
    """
    print_banner("3. QUANTITATIVE FINDINGS & POLICY INSIGHTS")

    # 1. Covid Impact Numbers
    pre_mean = df_2020[df_2020['Covid_Period'] == 'Pre-Lockdown']['Unemployment_Rate'].mean()
    lock_mean = df_2020[df_2020['Covid_Period'] == 'Lockdown Peak']['Unemployment_Rate'].mean()
    post_mean = df_2020[df_2020['Covid_Period'] == 'Unlock / Recovery']['Unemployment_Rate'].mean()

    print(f"• Pre-Lockdown National Average Unemployment  : {pre_mean:.2f}%")
    print(f"• Lockdown Peak National Average Unemployment : {lock_mean:.2f}% (Spike of +{lock_mean - pre_mean:.2f}%)")
    print(f"• Unlock / Recovery Phase Unemployment Rate   : {post_mean:.2f}%")

    # 2. Area comparison
    urban_mean = df_ur[df_ur['Area'] == 'Urban']['Unemployment_Rate'].mean()
    rural_mean = df_ur[df_ur['Area'] == 'Rural']['Unemployment_Rate'].mean()
    print(f"\n• Urban Average Unemployment Rate: {urban_mean:.2f}%")
    print(f"• Rural Average Unemployment Rate: {rural_mean:.2f}%")

    # 3. Top Affected States
    top_5_states = df_2020.groupby('State')['Unemployment_Rate'].mean().sort_values(ascending=False).head(5)
    print("\n• Top 5 Highest Average Unemployment States in 2020:")
    for state, rate in top_5_states.items():
        print(f"    - {state:<20}: {rate:.2f}%")

    # 4. Regional Zone comparison
    zone_stats = df_2020.groupby('Zone')['Unemployment_Rate'].agg(['mean', 'max']).sort_values(by='mean', ascending=False)
    print("\n• Regional Zone Performance:")
    print(zone_stats.round(2).to_string())

    print("\n" + "=" * 75)
    print("KEY ECONOMIC & SOCIAL POLICY RECOMMENDATIONS:")
    print("=" * 75)
    print("""
1. Urban Employment Guarantee Scheme:
   - While MGNREGS provided a critical buffer for rural workers, urban informal 
     and daily-wage workers suffered severely during lockdown with no equivalent safety net.
   - Recommendation: Institute a national Urban Employment Guarantee Scheme (UEGS).

2. MSME Liquidity & Wage Subsidies:
   - Small businesses faced immediate insolvency during lockdowns.
   - Recommendation: Provide targeted emergency credit lines and temporary wage-share subsidies.

3. Skilling & Digital Transition for Migrant Labor:
   - Large-scale reverse migration from industrial hubs to rural areas highlighted workforce vulnerability.
   - Recommendation: Strengthen state-level migrant worker tracking registries and decentralized skill centers.

4. Resilient Social Security Infrastructure:
   - Direct Benefit Transfers (DBT) and portable ration cards (One Nation, One Ration Card) 
     must be permanently reinforced for all informal sector laborers.
    """)


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_ur = os.path.join(base_dir, 'data', 'Unemployment_in_India.csv')
    file_2020 = os.path.join(base_dir, 'data', 'Unemployment_Rate_upto_11_2020.csv')
    output_dir = os.path.join(base_dir, 'outputs', 'figures')

    print_banner("CODEALPHA DATA SCIENCE INTERNSHIP - TASK 2")
    print("Project: Unemployment Analysis with Python")
    print(f"Working Directory: {base_dir}")

    df_ur, df_2020 = clean_and_prepare_data(file_ur, file_2020)
    generate_visualizations(df_ur, df_2020, output_dir)
    analyze_insights_and_policies(df_ur, df_2020)

    print_banner("TASK 2 ANALYSIS & VISUALIZATIONS COMPLETED SUCCESSFULLY")
    print(f"All generated charts saved in: {output_dir}")


if __name__ == '__main__':
    main()
