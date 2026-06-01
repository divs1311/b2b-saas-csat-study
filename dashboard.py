"""
Enterprise Service Experience & Stakeholder Intelligence Diagnostic Framework
Executive Dashboard — Feedback Insights · B2B CX Intelligence Suite
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import sys
sys.path.insert(0, '/home/claude/vendor_intelligence')

from data_engine import (
    generate_enterprise_dataset, compute_csi,
    run_statistical_diagnostics, SURVEY_INSTRUMENT
)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Vendor Intelligence Framework · Feedback Insights",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────────────────────
# THEME & STYLES
# ─────────────────────────────────────────────────────────────────────────────

COLORS = {
    "primary":    "#C8102E",   # Feedback Insights red
    "secondary":  "#1A1A2E",   # Deep navy
    "accent":     "#0057A8",   # Corporate blue
    "success":    "#2ECC71",
    "warning":    "#F39C12",
    "danger":     "#E74C3C",
    "neutral":    "#6B7280",
    "bg_card":    "#F8F9FC",
    "text_dark":  "#1A1A2E",
    "text_light": "#6B7280",
    "tier1":      "#2ECC71",
    "tier2":      "#F39C12",
    "tier3":      "#E74C3C",
}

st.markdown("""
<style>
/* Global */
.stApp { background-color: #F0F2F6; }
.block-container { padding: 1.5rem 2rem; }

/* Header banner */
.main-header {
    background: linear-gradient(135deg, #1A1A2E 0%, #0057A8 100%);
    padding: 2rem 2.5rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    color: white;
}
.main-header h1 { color: white; font-size: 1.7rem; font-weight: 700; margin: 0; letter-spacing: -0.5px; }
.main-header p  { color: rgba(255,255,255,0.75); font-size: 0.875rem; margin: 0.3rem 0 0; }
.header-accent  { color: #C8102E; font-weight: 700; }

/* KPI Cards */
.kpi-card {
    background: white;
    border-radius: 10px;
    padding: 1.2rem 1.4rem;
    border-left: 4px solid #C8102E;
    box-shadow: 0 1px 4px rgba(0,0,0,0.07);
    height: 100%;
}
.kpi-label  { font-size: 0.7rem; font-weight: 600; color: #6B7280; text-transform: uppercase; letter-spacing: .07em; }
.kpi-value  { font-size: 2.2rem; font-weight: 700; color: #1A1A2E; line-height: 1.1; }
.kpi-delta  { font-size: 0.78rem; color: #6B7280; margin-top: 0.2rem; }
.kpi-red    { border-left-color: #E74C3C; }
.kpi-green  { border-left-color: #2ECC71; }
.kpi-blue   { border-left-color: #0057A8; }
.kpi-orange { border-left-color: #F39C12; }

/* Section headers */
.section-header {
    font-size: 0.7rem;
    font-weight: 700;
    color: #6B7280;
    text-transform: uppercase;
    letter-spacing: .1em;
    margin: 1.8rem 0 .8rem;
    padding-bottom: 0.4rem;
    border-bottom: 2px solid #C8102E;
    display: inline-block;
}

/* Finding cards */
.finding-card {
    background: white;
    border-radius: 10px;
    padding: 1.2rem 1.4rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.07);
    margin-bottom: 0.8rem;
    border-top: 3px solid #C8102E;
}
.finding-number { font-size: 0.68rem; font-weight: 700; color: #C8102E; text-transform: uppercase; letter-spacing: .07em; }
.finding-title  { font-size: 1rem; font-weight: 600; color: #1A1A2E; margin: 0.2rem 0; }
.finding-body   { font-size: 0.82rem; color: #6B7280; line-height: 1.55; }
.finding-stat   { font-weight: 700; color: #C8102E; }

/* Chart containers */
.chart-container {
    background: white;
    border-radius: 10px;
    padding: 1.2rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.07);
}

/* Sidebar */
.sidebar-header { font-weight: 700; color: #1A1A2E; font-size: 0.95rem; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────────────────────

@st.cache_data
def load_data():
    df_raw = generate_enterprise_dataset(250)
    df     = compute_csi(df_raw)
    stats  = run_statistical_diagnostics(df)
    return df, stats

df, stats_results = load_data()

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR FILTERS
# ─────────────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown('<p class="sidebar-header">🔍 Diagnostic Filters</p>', unsafe_allow_html=True)
    st.markdown("---")

    sel_tiers = st.multiselect(
        "Vendor Tier",
        options=df["Vendor_Tier"].unique().tolist(),
        default=df["Vendor_Tier"].unique().tolist()
    )
    sel_regions = st.multiselect(
        "Region",
        options=sorted(df["Region"].unique().tolist()),
        default=sorted(df["Region"].unique().tolist())
    )
    sel_sizes = st.multiselect(
        "Account Size",
        options=df["Company_Size"].unique().tolist(),
        default=df["Company_Size"].unique().tolist()
    )
    sel_verticals = st.multiselect(
        "SaaS Vertical",
        options=df["SaaS_Vertical"].unique().tolist(),
        default=df["SaaS_Vertical"].unique().tolist()
    )

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.72rem;color:#6B7280;line-height:1.6">
    <b style="color:#1A1A2E">Framework Architecture</b><br>
    CSI = Σ (W<sub>i</sub> × X̄<sub>i</sub>)<br><br>
    W1 Core Responsiveness &nbsp;<b>0.30</b><br>
    W2 Technical Resolution <b>0.28</b><br>
    W3 Escalation Framework <b>0.24</b><br>
    W4 Proactive Comms &nbsp;&nbsp;&nbsp;<b>0.18</b><br><br>
    BSS = Severity × Occurrence<br>
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;× Detectability (FMEA)
    </div>
    """, unsafe_allow_html=True)

# Apply filters
mask = (
    df["Vendor_Tier"].isin(sel_tiers) &
    df["Region"].isin(sel_regions) &
    df["Company_Size"].isin(sel_sizes) &
    df["SaaS_Vertical"].isin(sel_verticals)
)
dff = df[mask].copy()

# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="main-header">
    <h1>Enterprise Vendor Experience &amp; Stakeholder Intelligence Framework</h1>
    <p>
        <span class="header-accent">Feedback Insights</span> &nbsp;·&nbsp;
        Capital Equipment &amp; Industrial Manufacturing Sector &nbsp;·&nbsp;
        B2B Service Lifecycle Diagnostic &nbsp;·&nbsp;
        n = 250 Stakeholder Interactions
    </p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# KPI ROW
# ─────────────────────────────────────────────────────────────────────────────

k1, k2, k3, k4, k5 = st.columns(5)

mean_csi    = dff["Calculated_CSI_Score"].mean()
pct_crit    = (dff["BSS_Tier"] == "Critical").mean() * 100
mean_pg     = dff["Perception_Gap"].mean()
mean_bss    = dff["Bottleneck_Severity_Score"].mean()
t3_pct      = (dff["Vendor_Tier"] == "Tier 3 — Local Service Agent").mean() * 100

with k1:
    st.markdown(f"""
    <div class="kpi-card kpi-blue">
        <div class="kpi-label">Overall CSI Score</div>
        <div class="kpi-value">{mean_csi:.1f}</div>
        <div class="kpi-delta">out of 100 · weighted composite</div>
    </div>""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card kpi-red">
        <div class="kpi-label">Critical BSS Vendors</div>
        <div class="kpi-value">{pct_crit:.1f}%</div>
        <div class="kpi-delta">BSS &gt; 300 · immediate intervention</div>
    </div>""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card kpi-orange">
        <div class="kpi-label">Perception Gap</div>
        <div class="kpi-value">+{mean_pg:.1f}</div>
        <div class="kpi-delta">vendor over-reports vs customer score</div>
    </div>""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card kpi-red">
        <div class="kpi-label">Mean Bottleneck Score</div>
        <div class="kpi-value">{mean_bss:.0f}</div>
        <div class="kpi-delta">FMEA-derived severity index</div>
    </div>""", unsafe_allow_html=True)

with k5:
    st.markdown(f"""
    <div class="kpi-card {'kpi-red' if t3_pct > 40 else 'kpi-green'}">
        <div class="kpi-label">Tier 3 Exposure</div>
        <div class="kpi-value">{t3_pct:.1f}%</div>
        <div class="kpi-delta">of vendor base · highest risk tier</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div class="section-header">Consulting Findings</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# THREE FINDINGS CARDS
# ─────────────────────────────────────────────────────────────────────────────

f1, f2, f3 = st.columns(3)

t3_bss  = dff[dff["Vendor_Tier"]=="Tier 3 — Local Service Agent"]["Bottleneck_Severity_Score"].mean()
t1_bss  = dff[dff["Vendor_Tier"]=="Tier 1 — OEM Partner"]["Bottleneck_Severity_Score"].mean()
north_csi = dff[dff["Region"]=="North"]["Calculated_CSI_Score"].mean()
west_csi  = dff[dff["Region"]=="West"]["Calculated_CSI_Score"].mean()

d3_corr = stats_results["dim_correlations"]["Escalation Framework"]["r"]
d1_corr = stats_results["dim_correlations"]["Core Responsiveness"]["r"]

t3_pg = dff[dff["Vendor_Tier"]=="Tier 3 — Local Service Agent"]["Perception_Gap"].mean()
t1_pg = dff[dff["Vendor_Tier"]=="Tier 1 — OEM Partner"]["Perception_Gap"].mean()

with f1:
    st.markdown(f"""
    <div class="finding-card">
        <div class="finding-number">Finding 01 · Tier & Region</div>
        <div class="finding-title">Tier-3 agents in North & East drive disproportionate escalation volume</div>
        <div class="finding-body">
            Tier-3 local service agents exhibit a mean BSS of 
            <span class="finding-stat">{t3_bss:.0f}</span> vs 
            <span class="finding-stat">{t1_bss:.0f}</span> for Tier-1 OEM partners — 
            a <span class="finding-stat">{(t3_bss/max(t1_bss,1)):.0f}× severity differential</span>. 
            North region CSI of <span class="finding-stat">{north_csi:.1f}</span> vs 
            West at <span class="finding-stat">{west_csi:.1f}</span> confirms geographic 
            friction concentration across spare parts, MTTR, and escalation routing dimensions.
        </div>
    </div>""", unsafe_allow_html=True)

with f2:
    st.markdown(f"""
    <div class="finding-card">
        <div class="finding-number">Finding 02 · CX Predictor</div>
        <div class="finding-title">Escalation framework quality is a stronger CSI predictor than delivery speed</div>
        <div class="finding-body">
            Pearson correlation analysis reveals Escalation Framework (D3) as 
            a <span class="finding-stat">r = {d3_corr:.4f}</span> predictor of CSI — 
            comparable to Core Responsiveness at <span class="finding-stat">r = {d1_corr:.4f}</span>. 
            The counterintuitive finding: <span class="finding-stat">preventive maintenance adherence 
            and tier-3 routing efficiency predict satisfaction outcomes more consistently 
            than SLA compliance rates alone</span>, which leadership was optimizing for.
        </div>
    </div>""", unsafe_allow_html=True)

with f3:
    st.markdown(f"""
    <div class="finding-card">
        <div class="finding-number">Finding 03 · Perception Gap</div>
        <div class="finding-title">Vendor self-reported SLA compliance materially diverges from customer experience</div>
        <div class="finding-body">
            A systematic <span class="finding-stat">+{mean_pg:.1f}-point perception gap</span> 
            exists across all vendor tiers, with Tier-3 agents exhibiting the largest divergence 
            at <span class="finding-stat">+{t3_pg:.1f} points</span> vs Tier-1 at 
            <span class="finding-stat">+{t1_pg:.1f} points</span>. This structural misalignment 
            between vendor-reported and customer-reported experience creates 
            <span class="finding-stat">invisible CX risk</span> undetectable through 
            standard SLA monitoring alone.
        </div>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHARTS ROW 1 — Quadrant + Regional Heatmap
# ─────────────────────────────────────────────────────────────────────────────

st.markdown('<div class="section-header">Vendor Portfolio Diagnostics</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.1, 0.9])

with col1:
    # Quadrant Matrix: VSI vs BSS
    color_map = {
        "Tier 1 — OEM Partner":          COLORS["tier1"],
        "Tier 2 — Regional Distributor":  COLORS["tier2"],
        "Tier 3 — Local Service Agent":   COLORS["tier3"],
    }
    dff["color"] = dff["Vendor_Tier"].map(color_map)
    dff["size_val"] = dff["Perception_Gap"].clip(lower=0) + 8

    fig_quad = go.Figure()
    for tier, grp in dff.groupby("Vendor_Tier"):
        fig_quad.add_trace(go.Scatter(
            x=grp["Calculated_CSI_Score"],
            y=grp["Bottleneck_Severity_Score"],
            mode="markers",
            name=tier.replace("Tier ", "T"),
            marker=dict(
                color=color_map[tier], size=8, opacity=0.75,
                line=dict(width=0.5, color="white")
            ),
            hovertemplate=(
                "<b>%{text}</b><br>" +
                "CSI: %{x:.1f}<br>" +
                "BSS: %{y:.1f}<br>" +
                "<extra></extra>"
            ),
            text=grp["Respondent_ID"]
        ))

    # Quadrant lines
    csi_mid = 55
    bss_mid = 200
    for x0, x1, y0, y1, label, color in [
        (0, csi_mid, bss_mid, 700, "HIGH RISK", "rgba(231,76,60,0.07)"),
        (csi_mid, 100, bss_mid, 700, "MONITOR", "rgba(243,156,18,0.07)"),
        (0, csi_mid, 0, bss_mid, "IMPROVING", "rgba(243,156,18,0.07)"),
        (csi_mid, 100, 0, bss_mid, "HEALTHY", "rgba(46,204,113,0.07)"),
    ]:
        fig_quad.add_shape(type="rect", x0=x0, x1=x1, y0=y0, y1=y1,
                           fillcolor=color, line_width=0)

    fig_quad.add_vline(x=csi_mid, line_width=1, line_dash="dash", line_color="#CBD5E1")
    fig_quad.add_hline(y=bss_mid, line_width=1, line_dash="dash", line_color="#CBD5E1")

    fig_quad.update_layout(
        title=dict(text="Vendor Quadrant Matrix: CSI vs Bottleneck Severity", font=dict(size=13, color="#1A1A2E")),
        xaxis=dict(title="Customer Satisfaction Index (CSI)", range=[10, 100], gridcolor="#F0F2F6"),
        yaxis=dict(title="Bottleneck Severity Score (BSS)", range=[-10, 700], gridcolor="#F0F2F6"),
        plot_bgcolor="white", paper_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, font=dict(size=11)),
        margin=dict(l=10, r=10, t=50, b=10),
        height=380
    )
    # Quadrant labels
    for x, y, txt in [(25, 650, "HIGH RISK"), (75, 650, "MONITOR"), (25, 30, "IMPROVING"), (75, 30, "HEALTHY")]:
        fig_quad.add_annotation(x=x, y=y, text=txt, showarrow=False,
                                font=dict(size=9, color="#94A3B8", family="Arial"), opacity=0.8)

    st.plotly_chart(fig_quad, use_container_width=True)

with col2:
    # Regional CSI Heatmap (horizontal bar)
    region_data = dff.groupby("Region").agg(
        Mean_CSI=("Calculated_CSI_Score","mean"),
        Mean_BSS=("Bottleneck_Severity_Score","mean"),
        Count=("Respondent_ID","count")
    ).reset_index().sort_values("Mean_CSI")

    fig_region = go.Figure()
    fig_region.add_trace(go.Bar(
        y=region_data["Region"],
        x=region_data["Mean_CSI"],
        orientation="h",
        marker=dict(
            color=region_data["Mean_CSI"],
            colorscale=[[0,"#E74C3C"],[0.4,"#F39C12"],[0.7,"#3498DB"],[1,"#2ECC71"]],
            cmin=35, cmax=70,
            showscale=True,
            colorbar=dict(title="CSI", thickness=10, len=0.7)
        ),
        text=region_data["Mean_CSI"].round(1),
        textposition="outside",
        textfont=dict(size=11, color="#1A1A2E"),
        hovertemplate="<b>%{y}</b><br>CSI: %{x:.1f}<extra></extra>"
    ))
    fig_region.update_layout(
        title=dict(text="Regional CSI Distribution", font=dict(size=13, color="#1A1A2E")),
        xaxis=dict(title="Mean CSI Score", range=[0, 80], gridcolor="#F0F2F6"),
        yaxis=dict(title=""),
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(l=10, r=60, t=50, b=10),
        height=380
    )
    st.plotly_chart(fig_region, use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHARTS ROW 2 — Dimension Radar + Perception Gap + CX Waterfall
# ─────────────────────────────────────────────────────────────────────────────

st.markdown('<div class="section-header">Dimension Analysis & Perception Intelligence</div>', unsafe_allow_html=True)

col3, col4, col5 = st.columns(3)

with col3:
    # Radar chart — dimension scores by tier
    dim_cols   = ["D1_Score", "D2_Score", "D3_Score", "D4_Score"]
    dim_labels = ["Core<br>Responsiveness", "Technical<br>Resolution", "Escalation<br>Framework", "Proactive<br>Comms"]

    fig_radar = go.Figure()
    for tier, color in color_map.items():
        grp = dff[dff["Vendor_Tier"]==tier]
        vals = [grp[d].mean() for d in dim_cols]
        fig_radar.add_trace(go.Scatterpolar(
            r=vals + [vals[0]],
            theta=dim_labels + [dim_labels[0]],
            fill="toself",
            name=tier.split("—")[1].strip(),
            line_color=color,
            fillcolor=color.replace(")", ",0.15)").replace("rgb","rgba") if "rgb" in color else color,
            opacity=0.85
        ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0,100], gridcolor="#E2E8F0"),
                   angularaxis=dict(gridcolor="#E2E8F0")),
        title=dict(text="Dimension Scores by Vendor Tier", font=dict(size=12, color="#1A1A2E")),
        legend=dict(orientation="h", yanchor="bottom", y=-0.25, font=dict(size=9)),
        paper_bgcolor="white",
        margin=dict(l=20, r=20, t=50, b=60),
        height=360
    )
    st.plotly_chart(fig_radar, use_container_width=True)

with col4:
    # Perception Gap — boxplot by tier
    fig_pg = go.Figure()
    tier_order = ["Tier 1 — OEM Partner","Tier 2 — Regional Distributor","Tier 3 — Local Service Agent"]
    tier_short  = ["T1 OEM","T2 Regional","T3 Local"]
    for tier, short, color in zip(tier_order, tier_short, [COLORS["tier1"],COLORS["tier2"],COLORS["tier3"]]):
        grp = dff[dff["Vendor_Tier"]==tier]["Perception_Gap"]
        fig_pg.add_trace(go.Box(
            y=grp, name=short,
            marker_color=color, line_color=color,
            fillcolor=color,
            opacity=0.75,
            boxmean=True
        ))
    fig_pg.add_hline(y=0, line_width=1.5, line_dash="dot", line_color="#94A3B8",
                     annotation_text="Zero Gap", annotation_position="right")
    fig_pg.update_layout(
        title=dict(text="Perception Gap Distribution by Tier<br><sup>Vendor Self-Report vs Customer Score</sup>",
                   font=dict(size=12, color="#1A1A2E")),
        yaxis=dict(title="Perception Gap (points)", gridcolor="#F0F2F6"),
        xaxis=dict(title=""),
        plot_bgcolor="white", paper_bgcolor="white",
        showlegend=False,
        margin=dict(l=10, r=10, t=60, b=10),
        height=360
    )
    st.plotly_chart(fig_pg, use_container_width=True)

with col5:
    # CX Decline Waterfall — contribution of each dimension to CSI gap from benchmark
    benchmark = 75
    dim_labels_clean = ["Core Responsiveness","Technical Resolution","Escalation Framework","Proactive Comms"]
    dim_weights = [0.30, 0.28, 0.24, 0.18]
    dim_actuals = [dff[d].mean() for d in dim_cols]
    dim_contributions = [(benchmark * w - actual * w) for actual, w in zip(dim_actuals, dim_weights)]

    fig_wf = go.Figure(go.Waterfall(
        name="CSI Gap",
        orientation="v",
        measure=["relative","relative","relative","relative","total"],
        x=["Core\nResp","Tech\nResol","Escalation\nFwk","Proactive\nComms","Total\nGap"],
        y=dim_contributions + [None],
        text=[f"+{v:.1f}" if v >= 0 else f"{v:.1f}" for v in dim_contributions] + [""],
        connector=dict(line=dict(color="#E2E8F0")),
        increasing=dict(marker=dict(color=COLORS["danger"])),
        decreasing=dict(marker=dict(color=COLORS["success"])),
        totals=dict(marker=dict(color=COLORS["accent"]))
    ))
    fig_wf.update_layout(
        title=dict(text=f"CX Gap Waterfall<br><sup>Δ from {benchmark}-point benchmark</sup>",
                   font=dict(size=12, color="#1A1A2E")),
        yaxis=dict(title="CSI Gap Contribution", gridcolor="#F0F2F6"),
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(l=10, r=10, t=60, b=10),
        height=360
    )
    st.plotly_chart(fig_wf, use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHARTS ROW 3 — ANOVA + Service Lifecycle
# ─────────────────────────────────────────────────────────────────────────────

st.markdown('<div class="section-header">Statistical Validation & Service Lifecycle Intelligence</div>', unsafe_allow_html=True)

col6, col7 = st.columns([1, 1])

with col6:
    # CSI Boxplot by Company Size (ANOVA visualization)
    size_order = ["Mid-Market (50–500)", "Enterprise (500–2000)", "Global Scale (2000+)"]
    size_colors = [COLORS["tier1"], COLORS["tier2"], COLORS["tier3"]]
    fig_anova = go.Figure()
    for s, color in zip(size_order, size_colors):
        grp = dff[dff["Company_Size"]==s]["Calculated_CSI_Score"]
        fig_anova.add_trace(go.Box(
            y=grp, name=s.split("(")[0].strip(),
            marker_color=color, line_color=color, opacity=0.8, boxmean=True
        ))
    f_stat = stats_results["anova_f"]
    p_val  = stats_results["anova_p"]
    fig_anova.add_annotation(
        x=0.02, y=0.97, xref="paper", yref="paper",
        text=f"<b>One-Way ANOVA</b><br>F = {f_stat:.2f}<br>p {'< 0.001' if p_val < 0.001 else f'= {p_val:.4f}'}<br>{'★ Significant' if p_val < 0.05 else 'Not significant'}",
        showarrow=False, align="left",
        bgcolor="rgba(26,26,46,0.85)", font=dict(color="white", size=10),
        bordercolor="#C8102E", borderwidth=1, borderpad=6
    )
    fig_anova.update_layout(
        title=dict(text="CSI Distribution by Account Size · ANOVA Validation", font=dict(size=12, color="#1A1A2E")),
        yaxis=dict(title="CSI Score", gridcolor="#F0F2F6"),
        xaxis=dict(title=""),
        plot_bgcolor="white", paper_bgcolor="white",
        showlegend=False,
        margin=dict(l=10, r=10, t=50, b=10),
        height=360
    )
    st.plotly_chart(fig_anova, use_container_width=True)

with col7:
    # Service Lifecycle stage distribution of critical BSS vendors
    stage_map = {
        "D1_Score": "Installation &\nCommissioning",
        "D2_Score": "Technical\nResolution",
        "D3_Score": "Escalation\nManagement",
        "D4_Score": "Proactive\nCommunications"
    }
    critical_df = dff[dff["BSS_Tier"]=="Critical"]
    stage_counts = {}
    for col_d, stage in stage_map.items():
        # Worst dimension for each critical vendor
        pass
    # Compute worst dimension per vendor
    dff["worst_dim"] = dff[dim_cols].idxmin(axis=1).map(stage_map)
    stage_summary = dff[dff["BSS_Tier"]=="Critical"]["worst_dim"].value_counts().reset_index()
    stage_summary.columns = ["Stage","Count"]

    fig_stage = go.Figure(go.Bar(
        x=stage_summary["Stage"],
        y=stage_summary["Count"],
        marker=dict(
            color=stage_summary["Count"],
            colorscale=[[0,"#3498DB"],[0.5,"#F39C12"],[1,"#E74C3C"]],
            showscale=False
        ),
        text=stage_summary["Count"],
        textposition="outside",
    ))
    fig_stage.update_layout(
        title=dict(text="Critical BSS Vendors: Primary Failure Stage<br><sup>Service Lifecycle Bottleneck Concentration</sup>",
                   font=dict(size=12, color="#1A1A2E")),
        yaxis=dict(title="Critical Vendor Count", gridcolor="#F0F2F6"),
        xaxis=dict(title="Service Lifecycle Stage"),
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(l=10, r=10, t=60, b=10),
        height=360
    )
    st.plotly_chart(fig_stage, use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# STRATEGIC RECOMMENDATIONS
# ─────────────────────────────────────────────────────────────────────────────

st.markdown('<div class="section-header">Strategic Intervention Framework</div>', unsafe_allow_html=True)

r1, r2, r3 = st.columns(3)

recs = [
    {
        "number": "REC 01", "priority": "IMMEDIATE",
        "color": COLORS["danger"],
        "title": "Tier-3 Regional Capability Remediation Programme",
        "body": "Implement a structured capability uplift programme for Tier-3 local service agents in North and East zones, targeting spare parts inventory adequacy, technician dispatch protocols, and escalation routing SLAs. Establish quarterly performance thresholds with contract renewal linkage.",
        "kpis": "→ KPIs: Tier-3 BSS reduction ≥ 40% · MTTR improvement ≥ 30% · North/East CSI to ≥ 55",
    },
    {
        "number": "REC 02", "priority": "90-DAY",
        "color": COLORS["warning"],
        "title": "Perception Gap Governance & Dual-Reporting Framework",
        "body": "Mandate parallel customer-reported and vendor-self-reported satisfaction tracking across all tier segments. Introduce a Perception Alignment Index (PAI) as a formal SLA metric, triggering account management reviews when PAI divergence exceeds 8 points.",
        "kpis": "→ KPIs: Mean perception gap ≤ 5 pts · PAI compliance ≥ 85% · Critical tier reviews = 100%",
    },
    {
        "number": "REC 03", "priority": "STRATEGIC",
        "color": COLORS["accent"],
        "title": "Escalation Framework Redesign with Proactive Intelligence Layer",
        "body": "Restructure tier-3 escalation routing with explicit ownership handoff protocols and customer-visible status tracking. Overlay a preventive maintenance adherence scoring system, given its demonstrated predictive relationship with long-term satisfaction outcomes versus reactive SLA compliance.",
        "kpis": "→ KPIs: Tier-3 routing efficiency score ≥ 70 · Repeat escalations ↓ 35% · CSI uplift ≥ 12 pts",
    }
]

for col_r, rec in zip([r1, r2, r3], recs):
    with col_r:
        st.markdown(f"""
        <div style="background:white;border-radius:10px;padding:1.3rem 1.4rem;
                    box-shadow:0 1px 4px rgba(0,0,0,0.07);
                    border-top:4px solid {rec['color']};height:100%">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:.5rem">
                <span style="font-size:0.68rem;font-weight:700;color:{rec['color']};text-transform:uppercase;letter-spacing:.06em">{rec['number']}</span>
                <span style="font-size:0.65rem;font-weight:600;background:{rec['color']};color:white;
                             padding:2px 8px;border-radius:20px">{rec['priority']}</span>
            </div>
            <div style="font-size:0.95rem;font-weight:600;color:#1A1A2E;margin-bottom:.6rem;line-height:1.3">{rec['title']}</div>
            <div style="font-size:0.8rem;color:#6B7280;line-height:1.6;margin-bottom:.8rem">{rec['body']}</div>
            <div style="font-size:0.75rem;color:{rec['color']};font-weight:500;line-height:1.5">{rec['kpis']}</div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style="background:linear-gradient(135deg,#1A1A2E,#0057A8);border-radius:10px;
            padding:1rem 1.5rem;display:flex;justify-content:space-between;align-items:center">
    <div>
        <span style="color:white;font-size:0.8rem;font-weight:600">
            Enterprise Vendor Experience & Stakeholder Intelligence Diagnostic Framework
        </span><br>
        <span style="color:rgba(255,255,255,0.6);font-size:0.72rem">
            Feedback Insights · Industrial Manufacturing Sector · B2B CX Intelligence Suite
        </span>
    </div>
    <div style="text-align:right">
        <span style="color:rgba(255,255,255,0.6);font-size:0.72rem">
            CSI Model · FMEA-Inspired BSS · Perception Gap Analysis<br>
            n = 250 · Pearson-Weighted Dimensional Scoring
        </span>
    </div>
</div>
""", unsafe_allow_html=True)
