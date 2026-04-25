import os
import time
import requests
from bs4 import BeautifulSoup
from sites_config import SITES

HEADERS = {"User-Agent": "Mozilla/5.0"}
SAVE_DIR = "jobs"

KEYWORDS = ["django", "backend", "api", "rest", "flask"]


def get_text(tag, default="Not available"):
    return tag.get_text(" ", strip=True) if tag else default


def matches_keywords(text, keywords):
    text = text.lower()
    return any(keyword.lower() in text for keyword in keywords)


def scrape_site(site_name, config):
    print(f"\n🔍 Scraping: {site_name}")

    os.makedirs(SAVE_DIR, exist_ok=True)

    try:
        response = requests.get(config["url"], headers=HEADERS, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"❌ Request failed for {site_name}: {e}")
        return

    soup = BeautifulSoup(response.text, "lxml")
    jobs = soup.select(config["job_card"])

    print(f"Found {len(jobs)} job listings")

    for index, job in enumerate(jobs):
        # 🔹 Early applicant filter (if exists)
        if config.get("early_access"):
            early_tag = job.select_one(config["early_access"])

            if not early_tag:
                continue

            if config.get("early_access_text") not in early_tag.get_text(strip=True):
                continue

        # 🔹 Extract data using config
        title = get_text(job.select_one(config["title"]))
        company = get_text(job.select_one(config["company"]))
        description = get_text(job.select_one(config["description"]))

        combined_text = f"{title} {company} {description}"

        # 🔹 Keyword filtering
        if not matches_keywords(combined_text, KEYWORDS):
            continue

        filename = f"{SAVE_DIR}/{site_name}_job_{index}.txt"

        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Site: {site_name}\n")
            f.write(f"Job Title: {title}\n")
            f.write(f"Company Name: {company}\n")
            f.write(f"Description: {description}\n")
            f.write(f"Matched Keywords: {', '.join(KEYWORDS)}\n")

        print(f"✅ Saved: {filename}")


def main():
    while True:
        for site_name, config in SITES.items():
            scrape_site(site_name, config)

        print("\n⏳ Waiting 10 minutes...\n")
        time.sleep(10 * 60)


if __name__ == "__main__":
    main()