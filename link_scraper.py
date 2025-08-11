import requests
from bs4 import BeautifulSoup
import os

# === CONFIGURATION (easy to edit) ===
MAIN_URL = "https://www.oliveandivyrestaurant.com/"

# HTML selectors each one which search for what ever is entered
# If there needs to be more or less make sure to remove and 
# Add them HERE AND IN THE MAIN FUNCTION
LINK_SELECTOR_1 = "header div.locations-menu li a"  
LINK_SELECTOR_2 = "footer a[href*='/contact/']"
LINK_SELECTOR_3 = "footer a[href*='/ebites-email-signup/']"

OUTPUT_FILE = "scraped_links.txt" #name of output file change if needed it WILL overwrite duplicates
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

    # Extracting these links -- their qualifiers are at the top
    # Add more or remove more HERE AND at the TOP
    all_links.update(extract_links(soup, LINK_SELECTOR_1))
    all_links.update(extract_links(soup, LINK_SELECTOR_2))
    all_links.update(extract_links(soup, LINK_SELECTOR_3))

    save_links(all_links, OUTPUT_FILE)

if __name__ == "__main__":
    main()
