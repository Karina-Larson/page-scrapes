import requests
from bs4 import BeautifulSoup
import os

# === CONFIGURATION (easy to edit) ===
MAIN_URL = "https://www.oliveandivyrestaurant.com/"

# HTML selectors (CSS style) — change these per site
HEADER_LOCATION_SELECTOR = "header div.locations-menu li a"   # for location pages
FOOTER_CONTACT_SELECTOR = "footer a[href*='/contact/']"
FOOTER_EXTRA_SELECTOR = "footer a[href*='/ebites-email-signup/']"

OUTPUT_FILE = "scraped_links.txt"
HEADERS = {"User-Agent": "Mozilla/5.0"}  # helps avoid blocking

# === FUNCTIONS ===
def fetch_html(url):
    """Fetch page HTML."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        print(f"[ERROR] Could not fetch {url}: {e}")
        return None

def extract_links(soup, selector):
    """Extract absolute links from CSS selector."""
    links = set()
    for tag in soup.select(selector):
        href = tag.get("href")
        if not href:
            continue
        if href.startswith("http"):
            links.add(href)
        elif href.startswith("/"):
            links.add(MAIN_URL.rstrip("/") + href)
    return links

def save_links(links, file_path):
    """Save links to file."""
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for link in sorted(links):
            f.write(link + "\n")
    print(f"[INFO] Saved {len(links)} links to {file_path}")

def main():
    html = fetch_html(MAIN_URL)
    if not html:
        return
    soup = BeautifulSoup(html, "html.parser")

    all_links = set()
    all_links.add(MAIN_URL)

    # Extract from header
    all_links.update(extract_links(soup, HEADER_LOCATION_SELECTOR))

    # Extract from footer
    all_links.update(extract_links(soup, FOOTER_CONTACT_SELECTOR))
    all_links.update(extract_links(soup, FOOTER_EXTRA_SELECTOR))

    save_links(all_links, OUTPUT_FILE)

if __name__ == "__main__":
    main()
