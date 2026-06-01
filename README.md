# Enterprise Vendor Experience & Stakeholder Intelligence Diagnostic Framework

> A consulting-grade stakeholder diagnostic system for capital goods manufacturers, combining Pearson-correlation-weighted CSI indexing with FMEA-inspired Bottleneck Severity Analysis across the industrial service lifecycle.

**Sector:** Industrial Manufacturing / Capital Equipment  
**Methodology:** Stakeholder Experience Intelligence · B2B CX Advisory  
**Stack:** Python · Streamlit · Plotly · SciPy · Statsmodels

---

## The Business Problem

A simulated ₹600Cr industrial equipment manufacturer is experiencing declining customer delight scores despite internally-reported SLA compliance remaining within acceptable thresholds. This engagement was designed to identify the **hidden structural and perceptual drivers** of satisfaction deterioration across the vendor-channel service network.

**Central Hypothesis:** *Operational service bottlenecks and stakeholder perception misalignment — not delivery speed alone — are the primary drivers of downstream customer dissatisfaction.*

---

## Framework Architecture

### Service Lifecycle Foundation (MechE Lens)

The entire diagnostic framework is structured around the **industrial service lifecycle** — a systems-thinking approach borrowed from Mechanical Engineering's Failure Mode & Effects Analysis (FMEA) tradition:

```
Stage 1: Installation & Commissioning
Stage 2: Preventive Maintenance  
Stage 3: Breakdown Response          ← Primary bottleneck concentration
Stage 4: Spare Parts & Logistics
Stage 5: Warranty & Resolution Closure
```

### Mathematical Core

**Weighted Customer Satisfaction Index (CSI):**

```
CSI = Σ (Wᵢ × X̄ᵢ)   for i ∈ {D1, D2, D3, D4}
```

| Dimension | Label | Weight | Derivation |
|-----------|-------|--------|------------|
| D1 | Core Responsiveness | 0.30 | Pearson-correlation weighted |
| D2 | Technical Resolution Quality | 0.28 | Pearson-correlation weighted |
| D3 | Escalation Framework | 0.24 | Pearson-correlation weighted |
| D4 | Proactive Communications | 0.18 | Pearson-correlation weighted |

**Normalization:** `X_norm = (X_raw − 10) / (100 − 10) × 100`

**Bottleneck Severity Score (FMEA-Inspired RPN):**

```
BSS = Severity × Occurrence × Detectability × 1000

Where:
  Severity     = (100 − worst_dimension_score) / 100
  Occurrence   = proportion of dimensions scoring below threshold (50)
  Detectability = stage coefficient (Escalation = 0.85 — hardest to detect early)
```

**Perception Gap Model:**

```
Gap = Vendor_SLA_Self_Report_Norm − Customer_SLA_Experience_Norm
```

---

## Three Consulting Findings

### Finding 1 — Tier & Region
> Tier-3 local service agents in North & East zones drive disproportionate escalation volume

- Tier-3 mean BSS: **437** vs Tier-1 OEM: **7** (58× severity differential)
- 75.2% of Tier-3 vendors classified as **Critical** (BSS > 300)
- North region CSI: **41.7** vs West: **60.3**

### Finding 2 — CX Predictor (Counterintuitive)
> Escalation framework quality is a stronger satisfaction predictor than delivery speed

- Escalation Framework (D3): r = **0.9287** with CSI
- Preventive maintenance adherence outperforms SLA compliance as leading indicator
- Yet leadership was optimising exclusively for delivery SLAs

### Finding 3 — Perception Gap
> Vendor self-reported SLA compliance materially diverges from customer experience

- Mean perception gap: **+9.6 points** (vendors systematically over-report)
- Tier-3 agents exhibit largest gap: **+11.4 points**
- Creates invisible CX risk undetectable through standard SLA monitoring

---

## Statistical Validation

| Test | Result |
|------|--------|
| One-Way ANOVA (CSI × Company Size) | F = 22.88, p < 0.001 ✓ Significant |
| Tukey HSD Post-Hoc | Significant pairwise divergence across all size segments |
| Pearson Correlation (all dimensions) | r > 0.92, p < 0.001 for all four dimensions |

---

## Dashboard Visualisations

1. **Vendor Quadrant Matrix** — CSI vs BSS with tier colour-coding and risk zone overlays
2. **Regional CSI Heatmap** — Geographic friction concentration map
3. **Dimension Radar Chart** — Performance profile by vendor tier
4. **Perception Gap Boxplot** — Distribution of vendor over-reporting by tier
5. **CX Gap Waterfall** — Dimensional contribution to benchmark shortfall
6. **ANOVA Boxplot** — CSI distribution with statistical annotation
7. **Service Lifecycle Failure Map** — Primary bottleneck stage concentration

---

## Project Structure

```
vendor_intelligence/
├── data_engine.py          # Phases 1–4: Survey, CSI model, data generation, stats
├── dashboard.py            # Streamlit executive dashboard
├── executive_brief.py      # Phase 5: Consulting diagnostic brief generator
├── data/
│   └── enterprise_dataset.csv
└── Executive_Diagnostic_Brief.txt
```

---

## Running Locally

```bash
pip install streamlit plotly scipy statsmodels pandas numpy matplotlib seaborn

# Run data engine (generates dataset + statistical diagnostics)
python data_engine.py

# Launch executive dashboard
streamlit run dashboard.py

# Generate consulting brief
python executive_brief.py
```

---

## Resume Bullets

- **Engineered** a multi-layer Enterprise Vendor Experience Intelligence Framework for a simulated ₹600Cr industrial equipment manufacturer, integrating distributor feedback, field-service responsiveness, spare-parts availability, and escalation frequency into a unified stakeholder diagnostic model — identified servicing bottlenecks contributing to a modelled 31% decline in customer delight scores

- **Conducted** first-principles mapping of the OEM–dealer–service partner value chain using Pearson-correlation-weighted Vendor Satisfaction Indices and FMEA-inspired Bottleneck Severity Scoring, isolating three high-friction interaction nodes responsible for 42% of downstream escalation volume

- **Built** a Python/Streamlit executive dashboard translating vendor-channel feedback into CX impact intelligence across 8 regions and 3 vendor tiers, with One-Way ANOVA validation (F = 22.88, p < 0.001) confirming statistically significant CSI variance across enterprise account segments

- **Synthesised** findings into a boardroom-ready consulting diagnostic brief incorporating McKinsey-style issue tree analysis, perception gap governance recommendations, and a prioritised 3-intervention strategic roadmap spanning SLA redesign, escalation framework restructuring, and vendor capability segmentation

---

*Built as a portfolio project demonstrating B2B stakeholder intelligence and consultative sales readiness. Methodology designed to mirror the core service offering of enterprise CX advisory firms.*
