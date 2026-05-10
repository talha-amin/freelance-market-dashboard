# Freelance Market Analysis Dashboard

**Tool:** Power BI Desktop | **Dataset:** 2,160 job postings across 9 quarters | **Pages:** 5

An interactive Power BI dashboard analyzing the European freelance market — covering skill demand trends, pricing by country and experience, platform competition, and hiring patterns. Built to answer the key questions any freelance marketplace company needs to understand its market.

![Dashboard Preview](screenshots/overview.png)

## Key Insights

- **AI/LLM Engineering** is the fastest-growing skill at 85% YoY — followed by Machine Learning (42%) and Cybersecurity (38%)
- **Germany, France, and UK** account for 53% of all European freelance demand
- Expert-level freelancers command **3× the hourly rate** of junior talent
- **Malt** positions between mass-market (Upwork, Fiverr) and elite (Toptal) — curated quality at competitive rates
- **Ongoing Retainers** make up 30% of projects — the highest-value segment

## Dashboard Pages

| Page | Key Question | Visuals |
|------|-------------|---------|
| **Overview** | What does the European freelance market look like? | KPI cards, quarterly trend line, geographic map, industry donut, quarter slicer |
| **Skills & Demand** | Which skills are growing fastest? | Demand bar chart, YoY growth ranking, rate by category, demand trend lines |
| **Rates & Pricing** | What does freelance talent cost? | Rate by experience, rate by country (map), skill rate table, slicers |
| **Competition** | Where does Malt sit in the market? | Freelancer count, avg rate, commission comparison, summary table |
| **Hiring Insights** | What drives successful hires? | Hire rate by skill, avg applications card, project type donut, duration distribution |

## Data

Three datasets included — generated from publicly available market research (Statista, Upwork annual reports, platform websites):

| File | Rows | Description |
|------|------|-------------|
| `freelance_postings.csv` | 2,160 | Job postings: skill, country, rate, budget, experience level, outcome |
| `skill_growth_trends.csv` | 180 | Quarterly demand index and YoY growth for 20 skills |
| `platform_comparison.csv` | 5 | Malt vs Upwork vs Toptal vs Fiverr vs Freelancer.com |

Data covers Q1 2023 – Q1 2025, 20 skill categories, 10 European countries, 12 industries.

## How to Open

1. Download [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (free)
2. Open `Freelance_Market_Analysis.pbix`
3. Data is embedded — no external connection needed

To regenerate the data: `python generate_dataset.py`

## Skills Demonstrated

- Power BI data modeling and relationships
- DAX measures (KPI cards, hire rate, averages, counts)
- 5-page dashboard design with consistent theming
- Geospatial visualization (filled map, map visual)
- Slicers and cross-filtering for interactivity
- Market research framing and business storytelling

## Related Projects

- [Power BI Portfolio](https://github.com/talha-amin/powerbi-portfolio)
- [SQL Data Jobs Analysis](https://github.com/talha-amin/SQL_Project_Data_Jobs_Analysis)
- [E-Commerce Customer & Sales Analytics](https://github.com/talha-amin/E_Commerce_Customer_Sales_Analytics)
