# Tamizha Jobs — Growth & Marketing Analytics Pipeline

**Author:** B.L. Akash Narayan (B.Tech CSE — AI & Data Science)  
**Domain:** Consumer App Growth, Content Hook Attribution & Search Engine Optimization (`tamizhajobs.com`)

---

## Project Overview
This repository packages an end-to-end marketing analytics workflow built to evaluate user acquisition across short-form video platforms (Instagram Reels, Facebook, YouTube Shorts) and organic Google Search for the **Tamizha Jobs** mobile app.

### Verified Campaign Highlights (Aug – Nov 2026)
- **3M+ Cross-Platform Video Views** and **22.5K+ followers** built organically across Tamil Nadu job-seeker audiences.
- **6,543 Verified App Sign-Ups** (~50 new registrations/day, peaking at 2,078 sign-ups in October 2026).
- **29.7K Google Search Impressions**, **1.08K organic clicks**, **3.6% CTR**, and **6.6 average search position** via Google Search Console.

---

## Repository Structure
```text
├── index.html                   # Interactive web dashboard (ready for GitHub Pages)
├── analyze_tamizha_jobs.py      # Python (Pandas) ETL, hook classifier & SEO analysis script
├── data/
│   ├── daily_funnel.csv         # Multi-channel reach and app registration dataset
│   └── gsc_queries.csv          # Google Search Console keyword performance export
└── output/
    └── analytics_summary.json   # Generated KPI, correlation, and SEO opportunity report
```

---

## How to Run Locally or Host on GitHub Pages
1. **Run the Python Pipeline:**
   ```bash
   pip install pandas
   python analyze_tamizha_jobs.py
   ```
2. **Deploy Live Dashboard on GitHub Pages:**
   - Upload all files in this folder to a public GitHub repository.
   - Go to **Settings > Pages**, set Source to **Deploy from a branch (`main` / `/root`)**, and click **Save**.
   - Your interactive dashboard will go live automatically at `https://<your-username>.github.io/<repo-name>/`.
