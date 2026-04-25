"""
sites_config.py

This file contains scraping configurations for different websites.
Each site defines how to locate job elements using CSS selectors.

To add a new website, follow the TEMPLATE at the bottom.
"""

# ==============================
#  TEMPLATE FOR ADDING NEW SITE
# ==============================

"""
How to add a new site:

1. Open the website in your browser
2. Right-click → Inspect (DevTools)
3. Find:
   - Job container (card)
   - Job title
   - Company name
   - Description

4. Copy CSS selectors and fill below

Example:

"new_site_name": {
    "url": "https://newsite.com/jobs",

    "job_card": "div.job-container",

    "title": "h2.job-title",
    "company": "span.company",
    "description": "p.desc",

    # If the site has "early applicant" type filter
    "early_access": None,
    "early_access_text": None
}
"""

SITES = {
    # Example Site (for learning purpose)
    "example_site": {
        "url": "https://example.com/jobs",
        "job_card": "div.job-card",
        "title": "h2.title",
        "company": "span.company-name",
        "description": "p.description",
        # Set to None if not applicable
        "early_access": None,
        "early_access_text": None
    },

    # Internshala Configuration
    "internshala": {
        "url": "https://internshala.com/jobs/python-django-jobs",

        # CSS selector for each job card
        "job_card": "div.individual_internship",

        # Selectors inside each job card
        "title": "h2.job-internship-name",
        "company": "p.company-name",
        "description": "div.about_job",

        # Optional: early applicant filter
        "early_access": "div.early_applicant_wrapper",
        "early_access_text": "Be an early applicant"
    },
}
