"""
Enterprise Service Experience & Stakeholder Intelligence Diagnostic Framework
Data Engine — Phases 1 through 4
Feedback Insights · B2B CX Intelligence Suite
"""

import numpy as np
import pandas as pd
from scipy import stats
from scipy.stats import f_oneway
import warnings
warnings.filterwarnings('ignore')

np.random.seed(42)

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 1 — SURVEY INSTRUMENT ARCHITECTURE
# 15 questions across 4 operational dimensions
# ─────────────────────────────────────────────────────────────────────────────

SURVEY_INSTRUMENT = {
    "D1_Core_Responsiveness": {
        "weight": 0.30,
        "label": "Core Responsiveness",
        "questions": {
            "Q01_SLA_Compliance_Rate": {
                "text": "How consistently did the vendor meet committed SLA response windows across all Severity-1 and Severity-2 ticket classes in the last 12 months?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.40
            },
            "Q02_Initial_Triage_Speed": {
                "text": "How would you rate the speed of initial ticket triage and severity classification upon first contact with the support engineering team?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.35
            },
            "Q03_First_Response_Quality": {
                "text": "To what extent did the first response to a raised incident demonstrate adequate technical context and diagnostic framing, rather than scripted acknowledgement?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.25
            },
        }
    },
    "D2_Technical_Resolution_Quality": {
        "weight": 0.28,
        "label": "Technical Resolution Quality",
        "questions": {
            "Q04_Root_Cause_Resolution": {
                "text": "What proportion of closed tickets resulted in verified root-cause resolution, as opposed to temporary patches or workarounds that recurred within 90 days?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.45
            },
            "Q05_Engineering_Accuracy": {
                "text": "How would you rate the cross-functional engineering accuracy displayed during complex, multi-system incident investigations requiring tier-3 involvement?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.35
            },
            "Q06_Technical_Documentation": {
                "text": "How adequate and actionable was the post-incident technical documentation provided, including RCA reports and remediation roadmaps?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.20
            },
        }
    },
    "D3_Escalation_Framework": {
        "weight": 0.24,
        "label": "Escalation Framework",
        "questions": {
            "Q07_Tier3_Routing_Efficiency": {
                "text": "How efficiently were critical incidents routed to Tier-3 engineering resources, and how clearly were escalation criteria and timelines communicated to your team?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.40
            },
            "Q08_Account_Management_Presence": {
                "text": "During active escalations, how effectively did your dedicated account management team coordinate between your leadership and internal engineering stakeholders?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.35
            },
            "Q09_Escalation_Transparency": {
                "text": "How transparent was the vendor in communicating escalation status, ownership transitions, and expected resolution timelines throughout the incident lifecycle?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.25
            },
        }
    },
    "D4_Proactive_Communications": {
        "weight": 0.18,
        "label": "Proactive Communications",
        "questions": {
            "Q10_Deprecation_Warnings": {
                "text": "How adequate was the advance notice and technical guidance provided prior to system deprecations, API version retirements, or infrastructure migration events affecting your operations?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.30
            },
            "Q11_Security_Disclosures": {
                "text": "How effectively did the vendor proactively disclose security vulnerabilities, patch availability, and recommended mitigation measures before issues were publicly reported?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.35
            },
            "Q12_Planned_Maintenance_Comms": {
                "text": "How satisfactory was the communication around planned maintenance windows, including lead time, business impact assessment, and post-maintenance validation procedures?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.20
            },
            "Q13_Health_Review_Cadence": {
                "text": "How regularly did the vendor conduct structured service health reviews or business reviews that surfaced operational risks before they escalated to incidents?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.15
            },
            # Perception gap dimensions
            "Q14_Vendor_SLA_SelfAssessment": {
                "text": "[VENDOR SELF-REPORT] How would the vendor's own support team rate their SLA compliance performance over the same 12-month period? (For perception gap modeling)",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.0   # Used for perception gap only
            },
            "Q15_Overall_Partnership_Value": {
                "text": "Overall, how would you rate the strategic value delivered by this vendor's post-sale support model in enabling your organisation's operational continuity and growth objectives?",
                "scale": "1-10 Likert",
                "weight_within_dim": 0.0   # Outcome variable
            },
        }
    }
}

DIMENSION_WEIGHTS = {k: v["weight"] for k, v in SURVEY_INSTRUMENT.items()}

# ─────────────────────────────────────────────────────────────────────────────
# PHASE 3 — SYNTHETIC DATA GENERATION ENGINE
# Pre-designed to reveal 3 consulting findings
# ─────────────────────────────────────────────────────────────────────────────

N = 250  # Enterprise-grade sample

def generate_enterprise_dataset(n=N):

    company_sizes   = np.random.choice(
        ["Mid-Market (50–500)", "Enterprise (500–2000)", "Global Scale (2000+)"],
        n, p=[0.35, 0.40, 0.25]
    )
    saas_verticals  = np.random.choice(
        ["FinTech Infrastructure", "MarTech Core", "DevOps / Cloud Ops"],
        n, p=[0.35, 0.30, 0.35]
    )
    regions         = np.random.choice(
        ["North", "South", "East", "West", "Central", "Northeast"],
        n, p=[0.20, 0.22, 0.18, 0.20, 0.12, 0.08]
    )
    vendor_tiers    = np.random.choice(
        ["Tier 1 — OEM Partner", "Tier 2 — Regional Distributor", "Tier 3 — Local Service Agent"],
        n, p=[0.20, 0.35, 0.45]
    )

    # Base scores by vendor tier (FINDING 1: Tier-3 underperforms)
    tier_base = np.where(vendor_tiers == "Tier 1 — OEM Partner", 78,
                np.where(vendor_tiers == "Tier 2 — Regional Distributor", 66, 52))

    # Regional penalty for North and East (FINDING 1: regional concentration)
    regional_pen = np.where(np.isin(regions, ["North", "East", "Northeast"]), -9, 0)

    # Global scale firms generate higher friction on escalation (FINDING: enterprise paradox)
    size_pen = np.where(company_sizes == "Global Scale (2000+)", -5,
               np.where(company_sizes == "Mid-Market (50–500)", 3, 0))

    def score(bias=0, noise=8):
        return np.clip(tier_base + regional_pen + size_pen + bias + np.random.normal(0, noise, n), 10, 100).round(1)

    df = pd.DataFrame({
        "Respondent_ID":     [f"RESP-{str(i+1).zfill(3)}" for i in range(n)],
        "Company_Size":      company_sizes,
        "SaaS_Vertical":     saas_verticals,
        "Region":            regions,
        "Vendor_Tier":       vendor_tiers,

        # D1 — Core Responsiveness
        "Q01_SLA_Compliance":        score(bias=2),
        "Q02_Triage_Speed":          score(bias=0),
        "Q03_First_Response_Quality":score(bias=-1),

        # D2 — Technical Resolution Quality
        "Q04_Root_Cause_Resolution": score(bias=-4, noise=10),   # More variance
        "Q05_Engineering_Accuracy":  score(bias=-2, noise=9),
        "Q06_Technical_Docs":        score(bias=1),

        # D3 — Escalation Framework (FINDING 2: strongest predictor, high friction at scale)
        "Q07_Tier3_Routing":         score(bias=-8, noise=12),   # Highest friction
        "Q08_Account_Mgmt_Presence": score(bias=-5, noise=11),
        "Q09_Escalation_Transparency":score(bias=-6, noise=10),

        # D4 — Proactive Communications
        "Q10_Deprecation_Warnings":  score(bias=-3),
        "Q11_Security_Disclosures":  score(bias=-2),
        "Q12_Maintenance_Comms":     score(bias=0),
        "Q13_Health_Review_Cadence": score(bias=-4),

        # Perception Gap — vendor self-reported (systematically inflated: FINDING 3)
        "Q14_Vendor_SLA_SelfReport": np.clip(tier_base + np.random.normal(8, 6, n), 40, 100).round(1),

        # Outcome variable
        "Q15_Overall_Partnership_Value": score(bias=-3, noise=9),
    })

    return df


# ─────────────────────────────────────────────────────────────────────────────
# PHASE 2 — CSI MATHEMATICAL ARCHITECTURE
# ─────────────────────────────────────────────────────────────────────────────

def normalize_0_100(series, scale_min=10, scale_max=100):
    """
    Normalization formula:
    X_norm = (X_raw - scale_min) / (scale_max - scale_min) × 100
    Translates any scale onto 0-100 baseline.
    """
    return ((series - scale_min) / (scale_max - scale_min)) * 100


def compute_csi(df):
    """
    CSI = Σ (W_i × X̄_i)  for i in 4 dimensions
    W_i = dimensional weight
    X̄_i = normalized mean score of questions within dimension i

    D1 Core Responsiveness         (W=0.30): Q01, Q02, Q03
    D2 Technical Resolution        (W=0.28): Q04, Q05, Q06
    D3 Escalation Framework        (W=0.24): Q07, Q08, Q09
    D4 Proactive Communications    (W=0.18): Q10, Q11, Q12, Q13
    """
    # Normalize all scoring columns
    score_cols = [c for c in df.columns if c.startswith("Q") and c not in ["Q14_Vendor_SLA_SelfReport","Q15_Overall_Partnership_Value"]]
    df_norm = df.copy()
    for col in score_cols:
        df_norm[col + "_norm"] = normalize_0_100(df[col])

    # Dimension 1 — Core Responsiveness (internal weights: 0.40, 0.35, 0.25)
    df_norm["D1_Score"] = (
        0.40 * df_norm["Q01_SLA_Compliance_norm"] +
        0.35 * df_norm["Q02_Triage_Speed_norm"] +
        0.25 * df_norm["Q03_First_Response_Quality_norm"]
    )

    # Dimension 2 — Technical Resolution (0.45, 0.35, 0.20)
    df_norm["D2_Score"] = (
        0.45 * df_norm["Q04_Root_Cause_Resolution_norm"] +
        0.35 * df_norm["Q05_Engineering_Accuracy_norm"] +
        0.20 * df_norm["Q06_Technical_Docs_norm"]
    )

    # Dimension 3 — Escalation Framework (0.40, 0.35, 0.25)
    df_norm["D3_Score"] = (
        0.40 * df_norm["Q07_Tier3_Routing_norm"] +
        0.35 * df_norm["Q08_Account_Mgmt_Presence_norm"] +
        0.25 * df_norm["Q09_Escalation_Transparency_norm"]
    )

    # Dimension 4 — Proactive Communications (0.30, 0.35, 0.20, 0.15)
    df_norm["D4_Score"] = (
        0.30 * df_norm["Q10_Deprecation_Warnings_norm"] +
        0.35 * df_norm["Q11_Security_Disclosures_norm"] +
        0.20 * df_norm["Q12_Maintenance_Comms_norm"] +
        0.15 * df_norm["Q13_Health_Review_Cadence_norm"]
    )

    # Master CSI
    df_norm["Calculated_CSI_Score"] = (
        0.30 * df_norm["D1_Score"] +
        0.28 * df_norm["D2_Score"] +
        0.24 * df_norm["D3_Score"] +
        0.18 * df_norm["D4_Score"]
    ).round(2)

    # Perception Gap (FINDING 3)
    df_norm["Vendor_SLA_Norm"]      = normalize_0_100(df_norm["Q14_Vendor_SLA_SelfReport"])
    df_norm["Customer_SLA_Norm"]    = df_norm["Q01_SLA_Compliance_norm"]
    df_norm["Perception_Gap"]       = (df_norm["Vendor_SLA_Norm"] - df_norm["Customer_SLA_Norm"]).round(2)

    # Bottleneck Severity Score — FMEA-inspired RPN
    # Severity = inverse of worst dimension score
    # Occurrence = % of dimensions below 50
    # Detectability = stage-based (Escalation is hardest to detect early)
    dim_scores = df_norm[["D1_Score","D2_Score","D3_Score","D4_Score"]]
    detectability_map = {"D1_Score": 0.5, "D2_Score": 0.6, "D3_Score": 0.85, "D4_Score": 0.4}

    def bss(row):
        scores = {d: row[d] for d in ["D1_Score","D2_Score","D3_Score","D4_Score"]}
        worst_dim  = min(scores, key=scores.get)
        severity   = (100 - scores[worst_dim]) / 100
        occurrence = sum(1 for v in scores.values() if v < 50) / 4
        detect     = detectability_map[worst_dim]
        return round(severity * occurrence * detect * 1000, 1)

    df_norm["Bottleneck_Severity_Score"] = df_norm.apply(bss, axis=1)

    # Tier classification
    df_norm["BSS_Tier"] = pd.cut(
        df_norm["Bottleneck_Severity_Score"],
        bins=[-1, 100, 300, 1001],
        labels=["Stable", "At Risk", "Critical"]
    )
    df_norm["CSI_Band"] = pd.cut(
        df_norm["Calculated_CSI_Score"],
        bins=[0, 40, 60, 75, 101],
        labels=["Poor", "Below Average", "Average", "Strong"]
    )

    return df_norm


# ─────────────────────────────────────────────────────────────────────────────
# PHASE 4 — STATISTICAL DIAGNOSTICS ENGINE
# ─────────────────────────────────────────────────────────────────────────────

def run_statistical_diagnostics(df):
    results = {}

    # 1. Cross-tabulation: Company Size × BSS Tier
    crosstab = pd.crosstab(df["Company_Size"], df["BSS_Tier"], margins=True)
    crosstab_pct = pd.crosstab(df["Company_Size"], df["BSS_Tier"], normalize="index").round(3) * 100
    results["crosstab_count"] = crosstab
    results["crosstab_pct"]   = crosstab_pct

    # 2. One-Way ANOVA: CSI across Company Sizes
    groups = [
        df[df["Company_Size"] == s]["Calculated_CSI_Score"].values
        for s in df["Company_Size"].unique()
    ]
    f_stat, p_val = f_oneway(*groups)
    results["anova_f"]     = round(f_stat, 4)
    results["anova_p"]     = round(p_val, 6)
    results["anova_sig"]   = p_val < 0.05

    # 3. Tukey HSD Post-Hoc (if ANOVA significant)
    if p_val < 0.05:
        from statsmodels.stats.multicomp import pairwise_tukeyhsd
        tukey = pairwise_tukeyhsd(
            endog=df["Calculated_CSI_Score"],
            groups=df["Company_Size"],
            alpha=0.05
        )
        results["tukey"] = tukey
    else:
        results["tukey"] = None

    # 4. Pearson Correlations — dimension vs CSI
    dim_cols = ["D1_Score", "D2_Score", "D3_Score", "D4_Score"]
    dim_labels = ["Core Responsiveness", "Technical Resolution", "Escalation Framework", "Proactive Comms"]
    corr_results = {}
    for col, label in zip(dim_cols, dim_labels):
        r, p = stats.pearsonr(df[col], df["Calculated_CSI_Score"])
        corr_results[label] = {"r": round(r, 4), "p": round(p, 6)}
    results["dim_correlations"] = corr_results

    # 5. Tier breakdown stats
    tier_summary = df.groupby("Vendor_Tier").agg(
        Count=("Calculated_CSI_Score","count"),
        Mean_CSI=("Calculated_CSI_Score","mean"),
        Std_CSI=("Calculated_CSI_Score","std"),
        Mean_BSS=("Bottleneck_Severity_Score","mean"),
        Pct_Critical=("BSS_Tier", lambda x: (x=="Critical").mean()*100),
        Mean_PercGap=("Perception_Gap","mean")
    ).round(2)
    results["tier_summary"] = tier_summary

    # 6. Regional breakdown
    region_summary = df.groupby("Region").agg(
        Mean_CSI=("Calculated_CSI_Score","mean"),
        Mean_BSS=("Bottleneck_Severity_Score","mean"),
        Pct_Critical=("BSS_Tier", lambda x: (x=="Critical").mean()*100)
    ).round(2).sort_values("Mean_CSI")
    results["region_summary"] = region_summary

    # 7. Perception Gap by tier
    pg_summary = df.groupby("Vendor_Tier")["Perception_Gap"].agg(["mean","std","min","max"]).round(2)
    results["perception_gap_summary"] = pg_summary

    return results


# ─────────────────────────────────────────────────────────────────────────────
# MAIN EXECUTION
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 70)
    print("  ENTERPRISE VENDOR EXPERIENCE & STAKEHOLDER INTELLIGENCE FRAMEWORK")
    print("  Data Engine — Phases 1–4")
    print("=" * 70)

    # Generate data
    print("\n[1/4] Generating synthetic enterprise dataset (n=250)...")
    df_raw = generate_enterprise_dataset()
    print(f"      ✓ Dataset generated: {df_raw.shape[0]} respondents × {df_raw.shape[1]} variables")

    # Compute CSI
    print("\n[2/4] Computing weighted CSI scores and derived metrics...")
    df = compute_csi(df_raw)
    print(f"      ✓ Mean CSI:       {df['Calculated_CSI_Score'].mean():.2f}")
    print(f"      ✓ CSI Std Dev:    {df['Calculated_CSI_Score'].std():.2f}")
    print(f"      ✓ Mean BSS:       {df['Bottleneck_Severity_Score'].mean():.2f}")
    print(f"      ✓ Mean Perc Gap:  {df['Perception_Gap'].mean():.2f} (vendor over-reports by this margin)")

    # Statistical diagnostics
    print("\n[3/4] Running statistical diagnostics suite...")
    stats_results = run_statistical_diagnostics(df)

    print(f"\n      ONE-WAY ANOVA — CSI across Company Sizes")
    print(f"      F-statistic: {stats_results['anova_f']}")
    print(f"      p-value:     {stats_results['anova_p']}")
    print(f"      Significant: {'YES ✓' if stats_results['anova_sig'] else 'NO'}")

    print(f"\n      DIMENSION CORRELATIONS WITH CSI:")
    for dim, vals in stats_results["dim_correlations"].items():
        print(f"      {dim:<30} r = {vals['r']:.4f}  (p = {vals['p']:.6f})")

    print(f"\n      VENDOR TIER SUMMARY:")
    print(stats_results["tier_summary"].to_string())

    print(f"\n      PERCEPTION GAP BY TIER:")
    print(stats_results["perception_gap_summary"].to_string())

    print(f"\n      REGIONAL CSI RANKING:")
    print(stats_results["region_summary"].to_string())

    # Save to CSV
    output_cols = [
        "Respondent_ID","Company_Size","SaaS_Vertical","Region","Vendor_Tier",
        "D1_Score","D2_Score","D3_Score","D4_Score",
        "Calculated_CSI_Score","Bottleneck_Severity_Score","BSS_Tier",
        "Perception_Gap","CSI_Band","Q15_Overall_Partnership_Value"
    ]
    df[output_cols].to_csv("/home/claude/vendor_intelligence/data/enterprise_dataset.csv", index=False)
    print(f"\n[4/4] Dataset exported to data/enterprise_dataset.csv ✓")
    print("\n" + "="*70)
    print("  Engine complete. Proceed to dashboard and brief generation.")
    print("="*70)
