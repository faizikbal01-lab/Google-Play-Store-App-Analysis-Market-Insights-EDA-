#  Google Play Store — App Insights Dashboard (EDA)

A Python-based **Exploratory Data Analysis (EDA)** project built in Jupyter Notebook, analyzing the Google Play Store dataset to uncover app market trends, category performance, rating patterns, pricing strategy, and install behaviour. Structured across 7 sections with Basic, Medium, and Advanced analysis tiers — plus a 2-page visual dashboard.

---

## Key KPIs

| Metric | Value |
|---|---|
| Total Apps Analyzed | Full cleaned dataset |
| Average App Rating | **4.17 / 5.0** |
| Apps Rated ≥ 4.0 | Majority of the store |
| Free Apps | ~92%+ of all apps |
| Most Common Content Rating | **Everyone** (81.8% of apps) |
| Avg Reviews — Free Apps | ~15× higher than paid apps |
| Top Install Categories | **GAME & COMMUNICATION** |
| Highest Rated Categories | **Events & Education** |
| App Size Sweet Spot | **10 – 50 MB** |
| Peak Update Year | **2018** (Jan & Jul peaks) |

---

##  Notebook Structure

The notebook is organized into **7 clearly labeled sections**:

```
Google_Play_Store_App_Analysis___Market_Insights__EDA_.ipynb
│
├── Section 1 — Setup & Installation         (libraries, dark theme config)
├── Section 2 — Load & Preview Dataset       (CSV upload / Kaggle download)
├── Section 3 — Data Cleaning & Preprocessing
│               (duplicate removal, rating/size/installs cleaning,
│                bad-row fix, feature engineering)
├── Section 4 — KPI Summary                  (printed metrics block)
├── Section 5 — Full Analytics Dashboard     (2-page multi-panel visual output)
├── Section 6 — Detailed Analysis            (Basic + Medium + Advanced questions)
└── Section 7 — Key Insights & Recommendations
```

---

## 🔍 Analysis Questions Covered

**Basic Level**
- Average rating across all apps
- Number of unique categories
- Free vs Paid app counts
- Most common content rating
- Top 5 most installed apps
- Apps with rating ≥ 4.0
- Average reviews: Free vs Paid
- Average app size per category
- Apps last updated in 2018

**Medium Level**
- Pearson correlation between installs and rating
- Genres with the most apps exceeding 1M installs
- Top 5 categories by total installs

**Advanced Level**
- Top 10 highest rated apps (min 1,000 reviews filter)
- Genre vs average rating — mean, median, and count breakdown (top 15)

---

##  Tech Stack

| Tool | Purpose |
|---|---|
| Python 3 | Core language |
| Pandas | Data cleaning, aggregation, EDA |
| NumPy | Numerical operations |
| Matplotlib | Multi-panel dashboard charts |
| Seaborn | Statistical plots & heatmaps |
| Plotly | Interactive visualizations |
| Jupyter Notebook | Development & presentation |

---

##  Key Findings

**Free apps dominate review volume** — Free apps receive approximately 15× more reviews than paid apps, meaning they gather far more social proof and ranking signals in the store algorithm.

**GAME & COMMUNICATION lead installs** — These two categories account for the highest total install counts, making them the most competitive but also highest-reach segments on the platform.

**Ratings cluster high** — The average app rating sits at 4.17/5, with most apps bunched above 4.0. This means being rated ≥ 4.2 is the real threshold to stand out from the crowd.

**App size matters** — The 10–50 MB range is the install sweet spot. Larger apps see reduced install rates, likely due to data and storage friction for users.

**Update seasonality** — Update activity peaked in 2018 with notable spikes in January and July, suggesting developers align major releases with post-holiday and mid-year windows.

**Everyone content rating dominates** — At 81.8% of all apps, targeting an all-ages audience gives the broadest possible market reach with no content filtering barriers.

**Installs and ratings have a slight positive link** — Pearson correlation confirms a marginal positive relationship between install count and rating, meaning that user acquisition itself can help build rating momentum over time.

**Events & Education are high-satisfaction niches** — These categories have the highest average ratings on the store, indicating underserved, engaged audiences with appetite for premium offerings.

---

##  Dashboard Pages

The notebook generates **2 multi-panel dark-theme dashboard figures**:

| Output File | Contents |
|---|---|
| `dashboard_page1.png` | Rating distribution, category breakdown, free vs paid split, top categories by installs, size distribution, content rating share |
| `dashboard_page2.png` | Advanced insights — genre ratings, install vs rating correlation, update trends, top apps leaderboard |

---

##  Recommendations

1. **Launch free with in-app purchases, not paid** — Free apps generate ~15× more reviews, accelerating store ranking, social proof, and organic discovery far faster than any paid model at launch.

2. **Target GAME or COMMUNICATION for maximum reach** — These categories have the largest install bases. New apps in adjacent niches (e.g., casual games, productivity tools with messaging) can leverage the same audience intent.

3. **Aim for a 4.2+ rating as your benchmark** — With the store average at 4.17, anything below 4.2 risks appearing below-average. Prioritise post-install feedback prompts and fix low-rated issues quickly.

4. **Keep app size between 10–50 MB** — Large app bundles are a friction point at install. Use on-demand asset loading, modular features, or progressive download to stay lean without sacrificing content.

5. **Schedule major updates in January and July** — These are the peak update windows. Aligning releases and feature drops with these periods ensures visibility during periods when users are most actively exploring new apps.

6. **Build for "Everyone" content rating from day one** — Unless your niche specifically requires age-gating, designing for the Everyone rating removes algorithmic and parental-filter barriers that restrict 81.8% of the store's opportunity.

7. **Explore Events & Education as premium app niches** — High average ratings signal highly engaged, satisfied users. These segments are undermonetised relative to GAME/COMMUNICATION, making them strong candidates for premium or subscription pricing.
9. **Use install count as a lever for rating improvement** — Given the positive correlation between installs and ratings, early-stage user acquisition campaigns (even small scale) can seed the review pipeline and create an upward rating spiral.

## Author

**[Mohd Faiz]**

- **Role:** Business and Data Analyst
- **GitHub:** [https://github.com/faizikbal01-lab](https://github.com/your-github-handle)






