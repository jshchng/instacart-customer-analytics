<div align="center">
  <h1>Instacart Product Recommendation Engine</h1>
  <p>
    <img src="https://img.shields.io/badge/python-3.9+-red.svg" />
    <img src="https://img.shields.io/badge/Tableau-Dashboard-blue" />
    <img src="https://img.shields.io/badge/license-MIT-green.svg" />
  </p>
  <em>End-to-end analytics pipeline transforming 3M+ orders into actionable cross-sell strategies and revenue optimization recommendations.</em>
  <p align="center"><a href="https://public.tableau.com/app/profile/joshua.chang6606/viz/InstacartProductRecommendation/Dashboard1">👉 Live Tableau Dashboard</a> | <a href="https://www.kaggle.com/datasets/yasserh/instacart-online-grocery-basket-analysis-dataset">📊 Dataset Source</a></p>
</div>

---

## Project Overview

Instacart processes millions of grocery orders from customers with diverse shopping behaviors. This project leverages transactional data from **3.4M orders across 200K+ users and 50K products** to uncover high-value product relationships and customer patterns that drive revenue growth.

### Business Challenge
**How can Instacart increase average order value while improving customer experience?**

Without data-driven recommendations, customers miss relevant products they are likely to want, and the business loses cross-sell opportunities. This analysis identifies high-confidence product pairings that can be surfaced at checkout or via email to increase basket value.

### Analytical Approach
Built a **multi-stage analytics framework** combining:

- **Exploratory Data Analysis** → Understanding order patterns, customer behavior, and department trends
- **Customer Segmentation** → Identifying distinct shopper profiles using RFM and clustering
- **Market Basket Analysis** → Mining product affinities with Apriori algorithm to discover high-lift pairings
- **Predictive Modeling** → Forecasting customer churn to prioritize retention efforts

<h3>Business Impact</h3>

<table style="width:100%;table-layout:fixed;border-collapse:collapse;">
  <tr>
    <th style="width:33%;">Metric</th>
    <th style="width:27%;">Value</th>
    <th style="width:40%;">Insight</th>
  </tr>
  <tr>
    <td><b>High-Confidence Rules</b></td>
    <td>6 pairs</td>
    <td>Lift &gt;1.5×, confidence 30–38%</td>
  </tr>
  <tr>
    <td><b>Top Product Pairing</b></td>
    <td>Organic Fuji Apple → Banana</td>
    <td>1.90× lift, 38.3% confidence</td>
  </tr>
  <tr>
    <td><b>Avg. Association Strength</b></td>
    <td><b>1.71× lift</b></td>
    <td>71% stronger than random co-occurrence</td>
  </tr>
  <tr>
    <td><b>Cross-Sell Revenue</b></td>
    <td><b>$648K annually*</b></td>
    <td>From implementing top 6 recommendations</td>
  </tr>
  <tr>
    <td><b>Customer Segmentation</b></td>
    <td><b>3 segments</b></td>
    <td>206K customers, silhouette score 0.29</td>
  </tr>
  <tr>
    <td><b>Recommendation Conversion</b></td>
    <td><b>33.5% avg confidence</b></td>
    <td>1 in 3 customers who buy product A also buy B</td>
  <tr>
    <td><b>Churn Prediction Model</b></td>
    <td><b>F1: 0.73, ROC-AUC: 0.97</b></td>
    <td>95% recall—captures most at-risk customers</td>
  </tr>
</table>

<p style="font-size:0.9em;margin-top:6px;">
  <sub>
    *Revenue estimate methodology: Σ(<span style="white-space:nowrap;">support × confidence × (lift−1) × avg_basket_value × customer_base</span>)
    across top 6 association rules
  </sub>
</p>

These 6 product pairings demonstrate **71% stronger co-purchase patterns** than random chance. When a customer purchases the first item, there is a 33.5% average probability they will also want the paired product. Notably, **5 of 6 rules recommend Banana as a cross-sell**, revealing it as a universal basket anchor.

**Revenue Impact:** Implementing "Frequently Bought Together" modules can generate **$648K in incremental annual revenue** with minimal development cost and immediate deployment potential.

---

## Live Dashboard Highlights

### Key Visualizations
1. **Executive KPI Cards** — Revenue opportunity, basket lift, rule confidence at-a-glance
2. **Product Affinity Heatmap** — Color-coded matrix showing lift strength between top products
3. **Top Product Bundles** — Ranked recommendations with confidence intervals
4. **Department Cross-Shopping Flows** — Sankey diagram revealing how customers shop across categories
5. **Implementation Priority Table** — Actionable rules ranked by revenue impact and ease of deployment

[**→ Explore the interactive dashboard**](https://public.tableau.com/app/profile/joshua.chang6606/viz/InstacartProductRecommendation/Dashboard1)

### Preview
![Tableau preview](assets/tableau_preview_1.png)
_Executive dashboard showing KPIs and product affinity matrix_
![Tableau preview](assets/tableau_preview_2.png)
_Product bundles, cross-shopping patterns, and implementation priority table with actionable recommendations ranked by impact_

---

## Key Findings

### 1. High-Impact Product Associations
| Product Pair | Lift | Confidence | Business Insight |
|--------------|------|------------|------------------|
| **Organic Fuji Apple → Banana** | 1.90x | 38.3% | **Highest confidence**—nearly 4 in 10 convert |
| **Organic Large Extra Fancy Fuji Apple → Bag of Organic Bananas** | 2.05x | 32.9% | **Highest lift**—strongest association |
| **Organic Avocado → Banana** | 1.52x | 30.5% | **Highest support**—most frequent pairing |
| **Honeycrisp Apple → Banana** | 1.76x | 35.4% | Premium apple variety drives banana sales |
| **Cucumber Kirby → Banana** | 1.67x | 33.5% | Cross-department affinity (produce diversity) |
| **Seedless Red Grapes → Banana** | 1.51x | 30.4% | Fruit bundle completion behavior |

When a customer adds Organic Fuji Apple to their cart, there is a **38.3% probability** they will also purchase Banana—**90% higher than random chance**. The dominance of Banana across all rules suggests it is a "staple completion" product that customers add to round out produce purchases.

**Strategic Recommendation:** Rather than showing 6 separate recommendations, implement a **single "Complete Your Produce Order"** prompt featuring Banana when customers add any apple, avocado, cucumber, or grape variety. This simplifies UX while capturing 83% (5/6) of high-value associations.

### 2. Customer Segmentation Insights
Using K-Means clustering (k=4, silhouette score: 0.29) on RFM and behavioral features across **206,209 customers**, three primary segments emerged with distinct value propositions:

| Segment | Size | Customers | Median Orders | Reorder Rate | CLV Share | Profile |
|---------|------|-----------|---------------|--------------|-----------|---------|
| **Loyal Regulars** | 55.5% | 114,463 | 17 orders | 52% | **83.7%** | High-value core |
| **Casual Shoppers** | 41.3% | 85,260 | 7 orders | 36% | 15.4% | Growth opportunity |
| **At Risk** | 3.1% | 6,486 | 4 orders | 27% | 0.9% | Churn risk |

**Loyal Regulars (55.5% of customers → 83.7% of value)**
- **Profile:** Core customer base with 17 median orders and 52% reorder rate
- **Behavior:** Consistent purchasing patterns, high product familiarity, cross-department shopping
- **Value Concentration:** Over half the customer base drives 84% of total value—**classic Pareto distribution (55/84 rule)**
- **Strategy:** Premium retention focus—loyalty rewards, VIP early access, personalized bundles based on reorder patterns

**Casual Shoppers (41.3% of customers → 15.4% of value)**
- **Profile:** Infrequent purchasers (7 median orders) with 36% reorder rate—**16 pts below Loyal Regulars**
- **Opportunity:** Largest untapped growth segment. If reorder rate increases by just 9 percentage points (36% → 45%), this could add significant incremental value
- **Barrier Hypothesis:** May lack product discovery, have competitive alternatives, or experience friction in reordering
- **Strategy:** Engagement & conversion—targeted email with past-purchase recommendations, simplified reorder UI, first-order discount on complementary items. **Goal: migrate 10-15% to Loyal tier.**

**At Risk (3.1% of customers → 0.9% of value)**
- **Profile:** Low engagement (4 median orders, 27% reorder rate) with declining activity signals
- **Customer Count:** 6,486 customers showing churn risk based on XGBoost prediction model (F1: 0.73, Recall: 0.95)
- **Root Cause:** Likely poor initial experience or unmet expectations. Low reorder rate (27%) suggests these are not churning loyalists—they are **failed onboarding cases who never engaged deeply. 73% of products are not repurchased.**
- **Comparative Gap:** 25 percentage points lower reorder rate than Loyal Regulars (27% vs 52%)
- **Strategy:** Triage approach—automated win-back series, exit survey to understand friction, special reactivation incentive. Cost-effective: focus on highest historical spenders first.

### 3. Temporal Shopping Patterns
- **Peak Hours:** 10am-4pm (57% of orders)
- **Peak Days:** Sunday & Monday (35% of weekly volume)
- **Reorder Cycle:** Median 7 days, with spikes at 14 and 30 days
- **Strategic Insight:** Schedule recommendation emails for **Day 6 post-purchase** to capture customers before their natural reorder window. Target the 10am-2pm delivery window for maximum engagement.

---

## Technical Implementation

### Tech Stack
| Category | Tools |
|----------|-------|
| **Languages** | Python 3.9+, SQL (SQLite3)|
| **Data Processing** | `pandas`, `numpy` |
| **Machine Learning** | `scikit-learn`, `XGBoost`, `mlxtend` |
| **Visualization** | Tableau Public, Plotly |
| **Environment** | Jupyter Notebook, Git, VSCode |

### Methodology & Algorithms
#### 1. Data Pipeline
- **ETL Process:** Merged 6 relational CSV files into normalized SQLite database
- **Data Quality:** Validated 32M+ rows, enforced referential integrity, handled missing values in temporal fields
- **Feature Engineering:** Created 45+ features including RFM scores, product velocity metrics, basket composition ratios

#### 2. Market Basket Analysis
- **Algorithm:** Apriori with dynamic thresholds
    - `min_support = 0.01` (products in ≥1% of orders)
    - `min_confidence = 0.30` (30% conditional probability)
    - `min_lift = 1.5` (50% above random chance)
- **Output:** 130 frequent itemsets → 58 association rules → 6 high-impact recommendations

#### 3. Customer Segmentation
- **Methods:** K-Means clustering on RFM features, validated with silhouette score (0.29)
- **Features:** 
  - Temporal: `log_recency`, `log_orders`, `order_regularity`
  - Behavioral: `log_items`, `avg_basket_size`, `reorder_rate`, `items_per_order`
  - Diversity: `unique_departments`, `dept_diversity_score`
- **Log Transformation:** Applied to skewed features (recency, orders, items) for better clustering
- **Optimal K:** 4 clusters identified via silhouette analysis, consolidated into 3 business segments (2 high-value clusters merged into "Loyal Regulars" based on similar behavior: 50%+ reorder rates, 15+ median orders)

#### 4. Churn Prediction
- **Model:** XGBoost Classifier
- **Performance:** 
  - **F1-Score:** 0.73
  - **Precision:** 0.59
  - **Recall:** 0.95
  - **ROC-AUC:** 0.97
- **Features:**
  - Volume: `total_items`, `avg_basket_size`, `items_per_order`
  - Engagement: `recency_days`, `order_regularity`, `reorder_rate`
  - Exploration: `unique_products`, `unique_departments`, `variety_ratio`, `dept_coverage`
- **Target Definition:** Temporal behavior change
  - Split customer history: First 60% (baseline) vs Last 40% (recent behavior)
  - **Churned** = 50%+ decline in order frequency OR 50%+ increase in days between orders
  - Requires minimum 5 orders for reliable temporal split
  - **Why:** Captures true behavior change vs. simple recency thresholds; identifies gradual churn, not just sudden stops
- **Optimization:** Threshold tuning to maximize F1-score, balancing precision-recall for optimal business impact (high recall minimizes missed at-risk customers)

---

## Project Structure
```
instacart-customer-analytics/
│
├── notebooks/
│   ├── 01_initial_eda.ipynb              # Data exploration & quality checks
│   ├── 02_customer_segmentation.ipynb    # RFM analysis & K-means clustering
│   ├── 03_market_basket_analysis.ipynb   # Apriori & association rules
│   └── 04_predictive_modeling.ipynb      # Churn prediction & model evaluation
│
├── scripts/
│   ├── build_db.py                       # Automated database creation from CSVs
|   └── sample_data.py                    # Sample data generation for quick testing
│
├── data/
│   ├── raw/                              # Original Kaggle dataset (gitignored)
│   ├── processed/                        # Cleaned CSVs for Tableau
│   └── sample/                           # 1K-row subset for quick testing
│
├── assets/
│   ├── tableau_preview_1.png
│   └── tableau_preview_2.png
│
├── requirements.txt                      # Python dependencies
├── README.md
└── LICENSE
```

---

## Quick Start

**Prerequisite:** Python 3.9+

```bash
# Clone repository
git clone https://github.com/jshchng/instacart-customer-analytics.git
cd instacart-customer-analytics

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Option 1: Full Dataset (Recommended for Complete Analysis)
1. Download the [Instacart dataset](https://www.kaggle.com/datasets/yasserh/instacart-online-grocery-basket-analysis-dataset).

2. Extract files into `data/raw/`.

3. Build database:

```bash
python scripts/build_db.py
```

4. Open notebooks in order (01 → 04), or explore the Tableau dashboard directly.

### Option 2: Sample Data

```bash
# Copy sample data to raw folder
mkdir -p data/raw
cp data/sample/*.csv data/raw/

# Build database
python scripts/build_db.py
```
Open notebooks in order (01 → 04).

**Note:** Sample data (1K orders) is sufficient for exploring code logic but will produce different statistics than the dashboard.

---

## Future Enhancements
- [ ] **Real-Time API:** Flask endpoint for live recommendation serving at checkout
- [ ] **Seasonal Patterns:** Detect holiday/event-driven affinity shifts (Thanksgiving basket analysis)
- [ ] **Multi-Item Bundles:** Extend Apriori from 2-item to 3-4 item sets
- [ ] **A/B Test Framework:** Built-in experiment tracking for recommendation performance
- [ ] **Deep Learning:** Product embeddings (Word2Vec/BERT) for similarity-based recommendations

---

## License
This project is licensed under the MIT License - see [LICENSE](LICENSE). 
The Instacart dataset is subject to Instacart's Terms and Conditions and is available for non-commercial, educational use only.
