# Job Scraper

> A scalable, config-driven Python tool that scrapes job listings from multiple websites, filters them by keyword, and saves relevant results locally — automatically, on a schedule.

---

## Overview

Job Scraper is built around a **config-driven architecture**, meaning new job platforms can be added without modifying any core logic. Simply define a site's CSS selectors in `sites_config.py` and the scraper handles fetching, parsing, filtering, and saving.

---

## Features

- **Multi-site scraping** — scrape multiple job boards in a single run
- **Config-based architecture** — add new sites without touching core logic
- **Keyword filtering** — matches keywords across job title, company name, and description
- **Early applicant detection** — skips listings without an early access badge (site-dependent)
- **Structured local storage** — each matching job saved as an individual `.txt` file under `jobs/`
- **Resilient error handling** — HTTP failures are caught per-site and logged without crashing the run
- **Scheduled execution** — loops automatically every 10 minutes

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| `requests` | HTTP requests |
| `BeautifulSoup` (bs4) | HTML parsing |
| `lxml` | HTML/XML parser backend |

---

## Project Structure

```
job-scraper/
├── jobs/               # Output directory for saved job listings (auto-created)
├── main.py             # Scraper entry point and orchestration logic
├── sites_config.py     # Per-site CSS selector configurations
├── requirements.txt    # Python dependencies
└── README.md
```

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/job-scraper.git
cd job-scraper
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

---

## Usage

```bash
python main.py
```

On each run, the scraper will:

1. Fetch the jobs page for each configured site
2. If the site has `early_access` configured, skip any listing without a matching early access badge
3. Match the remaining listings against `KEYWORDS` across title, company, and description
4. Save each match to `jobs/{site_name}_job_{index}.txt`
5. Sleep for 10 minutes, then repeat

---

## Output Format

Each saved file follows this structure:

```
Site: site_name
Job Title: Senior Backend Engineer
Company Name: Acme Corp
Description: We are looking for a Django developer...
Matched Keywords: django, backend, api, rest, flask
```

> **Note:** The `Matched Keywords` line currently lists all configured keywords, not only those found in the listing.

---

## Configuration

### Keyword Filtering

Edit the `KEYWORDS` list in `main.py` to match your target roles and stack:

```python
KEYWORDS = ["django", "backend", "api", "rest", "flask"]
```

A listing is saved if **at least one** keyword appears anywhere in the job title, company name, or description (case-insensitive).

---

### Adding a New Site

Open `sites_config.py` and add a new entry following this schema:

```python
'site_name': {
    "url": "https://example.com/jobs",
    "job_card": "div.job-card",       # Container element wrapping each listing
    "title": "h2.title",              # Job title element
    "company": "span.company",        # Company name element
    "description": "p.description",  # Job description element
    "early_access": None,             # CSS selector for the early access badge (or None to disable)
    "early_access_text": None         # Expected text inside that badge (or None)
}
```

When `early_access` is set to a selector, **only listings that have a matching badge will be scraped**. Listings without the badge are skipped entirely.

**Finding CSS selectors:**

1. Open the target site in your browser
2. Right-click a job listing → **Inspect**
3. Identify the elements for the container, title, company, and description
4. Copy their CSS selectors into the config

---

## Roadmap

- **Duplicate detection** — track seen listings via JSON or SQLite to avoid re-saving
- **Job URL extraction** — capture and save the direct link to each listing
- **Accurate keyword reporting** — log only the keywords that actually matched
- **Export formats** — CSV and Excel output in addition to `.txt`
- **Location filtering** — narrow results by city or region
- **Salary filtering** — filter by compensation range or stipend
- **Notifications** — Telegram or email alerts for new matches
- **Web dashboard** — Streamlit-based UI for browsing and searching saved listings
- **External config file** — move `KEYWORDS`, polling interval, and output path out of source code

---

## Contributing

Contributions are welcome. Please open an issue to discuss significant changes before submitting a pull request.

---

## License

This project is licensed under the [MIT License](LICENSE).