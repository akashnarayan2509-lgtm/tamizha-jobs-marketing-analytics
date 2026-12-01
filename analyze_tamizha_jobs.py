"""
Tamizha Jobs — Growth & Marketing Analytics Pipeline
Author: B.L. Akash Narayan
Description:
    Cleans multi-channel acquisition exports (Instagram, Facebook, YouTube,
    Google Search Console, and App Sign-Ups), classifies Tamil/English video
    hooks, runs channel-to-signup correlation analysis, and flags high-opportunity
    SEO keywords.
"""

import json
import re
import pandas as pd


HOOK_RULES = {
    "Salary-First": r"(salary|₹|rs\.?|20k|25k|15k|pay|package|சம்பளம்)",
    "Fresher / Entry-Level": r"(fresher|10th|12th|any degree|no experience|diploma|புதியவர்கள்)",
    "Location-Specific": r"(chennai|coimbatore|madurai|tiruppur|trichy|salem|சென்னை|கோவை)",
    "Perks & Urgent": r"(free food|accommodation|urgent|immediate|walk-in|தங்குமிடம்|உடனடி)",
}


def classify_hook(caption: str) -> str:
    text = str(caption).lower()
    for category, pattern in HOOK_RULES.items():
        if re.search(pattern, text):
            return category
    return "General Recruitment"


def run_pipeline(funnel_path: str = "data/daily_funnel.csv", gsc_path: str = "data/gsc_queries.csv") -> dict:
    funnel = pd.read_csv(funnel_path)
    gsc = pd.read_csv(gsc_path)

    funnel["total_social_views"] = (
        funnel["instagram_views"] + funnel["facebook_views"] + funnel["youtube_views"]
    )
    funnel["bio_to_signup_rate_pct"] = (
        (funnel["app_signups"] / funnel["bio_taps"]).round(2)
    )

    # Correlation between acquisition channels and app sign-ups
    corr_matrix = funnel[
        ["instagram_views", "facebook_views", "youtube_views", "search_clicks", "app_signups"]
    ].corr()["app_signups"].round(3).to_dict()

    # Hook cluster aggregation
    hook_summary = (
        funnel.groupby("top_hook_category", as_index=False)
        .agg(
            periods=("period", "count"),
            total_views=("total_social_views", "sum"),
            total_signups=("app_signups", "sum"),
        )
        .sort_values(by="total_signups", ascending=False)
    )

    # Striking-distance SEO opportunities (Position 4.0 to 10.0)
    striking_distance = gsc[
        (gsc["avg_position"] >= 4.0) & (gsc["avg_position"] <= 10.0)
    ].sort_values(by="impressions", ascending=False)

    summary = {
        "kpis": {
            "total_social_views": int(funnel["total_social_views"].sum()),
            "total_app_signups": int(funnel["app_signups"].sum()),
            "total_gsc_clicks": int(gsc["clicks"].sum()),
            "total_gsc_impressions": int(gsc["impressions"].sum()),
            "avg_gsc_ctr_pct": round((gsc["clicks"].sum() / gsc["impressions"].sum()) * 100, 2),
            "avg_gsc_position": round(gsc["avg_position"].mean(), 1),
        },
        "signup_correlations": corr_matrix,
        "hook_performance": hook_summary.to_dict(orient="records"),
        "striking_distance_seo": striking_distance.to_dict(orient="records"),
    }

    with open("output/analytics_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("=== Tamizha Jobs Analytics Pipeline Complete ===")
    print(f"Total Social Views : {summary['kpis']['total_social_views']:,}")
    print(f"Total App Sign-Ups : {summary['kpis']['total_app_signups']:,}")
    print(f"GSC Impressions    : {summary['kpis']['total_gsc_impressions']:,}")
    print(f"Striking-Distance Keywords Found: {len(striking_distance)}")
    return summary


if __name__ == "__main__":
    run_pipeline()
