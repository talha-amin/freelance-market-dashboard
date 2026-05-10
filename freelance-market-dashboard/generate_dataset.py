"""
generate_dataset.py — Creates a realistic freelance market dataset for Power BI analysis.

Based on publicly available market research from Statista, Upwork reports, and
industry surveys. Numbers are representative ranges, not proprietary data.

Run: python generate_dataset.py
Output: data/freelance_market_data.csv, data/platform_comparison.csv
"""

import csv
import random
import os
from datetime import datetime, timedelta

random.seed(42)

# ─── Dataset 1: Freelance Job Postings (simulated from market trends) ────────

SKILLS = {
    "Web Development": {"avg_rate": 65, "growth": 12, "category": "Technology"},
    "Mobile App Development": {"avg_rate": 75, "growth": 18, "category": "Technology"},
    "Data Analysis": {"avg_rate": 70, "growth": 35, "category": "Data & AI"},
    "Machine Learning": {"avg_rate": 95, "growth": 42, "category": "Data & AI"},
    "AI/LLM Engineering": {"avg_rate": 110, "growth": 85, "category": "Data & AI"},
    "UI/UX Design": {"avg_rate": 60, "growth": 22, "category": "Design"},
    "Graphic Design": {"avg_rate": 45, "growth": 5, "category": "Design"},
    "Content Writing": {"avg_rate": 35, "growth": 8, "category": "Content"},
    "SEO/SEM": {"avg_rate": 55, "growth": 15, "category": "Marketing"},
    "Social Media Marketing": {"avg_rate": 40, "growth": 20, "category": "Marketing"},
    "Digital Marketing": {"avg_rate": 50, "growth": 18, "category": "Marketing"},
    "Video Editing": {"avg_rate": 45, "growth": 25, "category": "Content"},
    "Cloud/DevOps": {"avg_rate": 90, "growth": 30, "category": "Technology"},
    "Cybersecurity": {"avg_rate": 100, "growth": 38, "category": "Technology"},
    "Project Management": {"avg_rate": 65, "growth": 10, "category": "Business"},
    "Financial Consulting": {"avg_rate": 85, "growth": 12, "category": "Business"},
    "Legal Consulting": {"avg_rate": 95, "growth": 8, "category": "Business"},
    "Translation": {"avg_rate": 30, "growth": -5, "category": "Content"},
    "3D Modeling": {"avg_rate": 55, "growth": 28, "category": "Design"},
    "Blockchain Development": {"avg_rate": 100, "growth": 15, "category": "Technology"},
}

INDUSTRIES = [
    "Technology", "Finance & Banking", "Healthcare", "E-Commerce",
    "Media & Entertainment", "Education", "Automotive", "Energy",
    "Real Estate", "Manufacturing", "Consulting", "Telecommunications",
]

COUNTRIES = {
    "Germany": {"weight": 20, "multiplier": 1.1},
    "France": {"weight": 18, "multiplier": 1.0},
    "United Kingdom": {"weight": 15, "multiplier": 1.2},
    "Netherlands": {"weight": 10, "multiplier": 1.15},
    "Spain": {"weight": 12, "multiplier": 0.85},
    "Italy": {"weight": 10, "multiplier": 0.9},
    "Belgium": {"weight": 5, "multiplier": 1.05},
    "Portugal": {"weight": 4, "multiplier": 0.75},
    "Sweden": {"weight": 3, "multiplier": 1.2},
    "Poland": {"weight": 3, "multiplier": 0.6},
}

EXPERIENCE_LEVELS = ["Junior", "Mid-Level", "Senior", "Expert"]
PROJECT_TYPES = ["One-time Project", "Ongoing Retainer", "Part-time Contract", "Full-time Contract"]

QUARTERS = [
    ("2023-Q1", "2023-01"), ("2023-Q2", "2023-04"), ("2023-Q3", "2023-07"), ("2023-Q4", "2023-10"),
    ("2024-Q1", "2024-01"), ("2024-Q2", "2024-04"), ("2024-Q3", "2024-07"), ("2024-Q4", "2024-10"),
    ("2025-Q1", "2025-01"),
]


def generate_freelance_postings():
    """Generate ~2000 freelance job postings with realistic distributions."""
    rows = []
    posting_id = 1

    for quarter, date_prefix in QUARTERS:
        # More postings in later quarters (market growth)
        quarter_idx = QUARTERS.index((quarter, date_prefix))
        base_count = 180 + quarter_idx * 15

        for _ in range(base_count):
            skill = random.choice(list(SKILLS.keys()))
            skill_data = SKILLS[skill]
            country = random.choices(
                list(COUNTRIES.keys()),
                weights=[c["weight"] for c in COUNTRIES.values()],
            )[0]
            country_data = COUNTRIES[country]

            exp = random.choices(
                EXPERIENCE_LEVELS,
                weights=[15, 35, 35, 15],
            )[0]

            exp_multiplier = {"Junior": 0.6, "Mid-Level": 1.0, "Senior": 1.4, "Expert": 1.8}[exp]

            rate = round(
                skill_data["avg_rate"]
                * country_data["multiplier"]
                * exp_multiplier
                * random.uniform(0.8, 1.2),
                2,
            )

            duration_days = random.choices(
                [7, 14, 30, 60, 90, 180],
                weights=[10, 15, 30, 25, 15, 5],
            )[0]

            budget = round(rate * random.randint(20, 160), 2)

            day = random.randint(1, 28)
            month = int(date_prefix.split("-")[1])
            year = int(date_prefix.split("-")[0])
            post_date = f"{year}-{month:02d}-{day:02d}"

            rows.append({
                "posting_id": posting_id,
                "quarter": quarter,
                "post_date": post_date,
                "skill": skill,
                "category": skill_data["category"],
                "industry": random.choice(INDUSTRIES),
                "country": country,
                "experience_level": exp,
                "hourly_rate_eur": rate,
                "project_budget_eur": budget,
                "project_duration_days": duration_days,
                "project_type": random.choices(
                    PROJECT_TYPES,
                    weights=[40, 30, 20, 10],
                )[0],
                "applications_received": random.randint(3, 45),
                "hired": random.choices([1, 0], weights=[65, 35])[0],
            })
            posting_id += 1

    return rows


def generate_platform_comparison():
    """Generate platform comparison data."""
    platforms = [
        {
            "platform": "Malt",
            "headquarters": "France",
            "markets": "6 EU countries",
            "freelancers": 850000,
            "companies": 90000,
            "avg_hourly_rate_eur": 65,
            "commission_pct": 10,
            "vetting": "Profile review + verification",
            "focus": "European enterprise",
            "founded": 2013,
            "funding_eur_m": 115,
        },
        {
            "platform": "Upwork",
            "headquarters": "USA",
            "markets": "Global",
            "freelancers": 18000000,
            "companies": 5000000,
            "avg_hourly_rate_eur": 35,
            "commission_pct": 10,
            "vetting": "Open marketplace",
            "focus": "Global volume",
            "founded": 2015,
            "funding_eur_m": 168,
        },
        {
            "platform": "Toptal",
            "headquarters": "USA",
            "markets": "Global",
            "freelancers": 10000,
            "companies": 22000,
            "avg_hourly_rate_eur": 120,
            "commission_pct": 0,
            "vetting": "Top 3% screening",
            "focus": "Elite talent",
            "founded": 2010,
            "funding_eur_m": 102,
        },
        {
            "platform": "Fiverr",
            "headquarters": "Israel",
            "markets": "Global",
            "freelancers": 4000000,
            "companies": 4000000,
            "avg_hourly_rate_eur": 25,
            "commission_pct": 20,
            "vetting": "Open marketplace",
            "focus": "SMB / quick tasks",
            "founded": 2010,
            "funding_eur_m": 111,
        },
        {
            "platform": "Freelancer.com",
            "headquarters": "Australia",
            "markets": "Global",
            "freelancers": 65000000,
            "companies": 25000000,
            "avg_hourly_rate_eur": 20,
            "commission_pct": 10,
            "vetting": "Open marketplace",
            "focus": "Global budget",
            "founded": 2009,
            "funding_eur_m": 45,
        },
    ]
    return platforms


def generate_skill_growth():
    """Generate quarterly skill demand data for trend analysis."""
    rows = []
    for quarter, _ in QUARTERS:
        quarter_idx = QUARTERS.index((quarter, _))
        for skill, data in SKILLS.items():
            base_demand = random.randint(50, 200)
            growth_factor = 1 + (data["growth"] / 100) * (quarter_idx / len(QUARTERS))
            demand = int(base_demand * growth_factor * random.uniform(0.9, 1.1))

            rows.append({
                "quarter": quarter,
                "skill": skill,
                "category": data["category"],
                "demand_index": demand,
                "avg_hourly_rate_eur": round(data["avg_rate"] * (1 + quarter_idx * 0.02) * random.uniform(0.95, 1.05), 2),
                "yoy_growth_pct": round(data["growth"] * random.uniform(0.8, 1.2), 1),
            })
    return rows


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)

    # Dataset 1: Job postings
    postings = generate_freelance_postings()
    with open("data/freelance_postings.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=postings[0].keys())
        writer.writeheader()
        writer.writerows(postings)
    print(f"Generated {len(postings)} freelance postings → data/freelance_postings.csv")

    # Dataset 2: Platform comparison
    platforms = generate_platform_comparison()
    with open("data/platform_comparison.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=platforms[0].keys())
        writer.writeheader()
        writer.writerows(platforms)
    print(f"Generated {len(platforms)} platform comparisons → data/platform_comparison.csv")

    # Dataset 3: Skill growth trends
    growth = generate_skill_growth()
    with open("data/skill_growth_trends.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=growth[0].keys())
        writer.writeheader()
        writer.writerows(growth)
    print(f"Generated {len(growth)} skill trend records → data/skill_growth_trends.csv")
