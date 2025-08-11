import csv
import requests
from bs4 import BeautifulSoup

# === CONFIGURATION ===
INPUT_FILE = "scraped_links.txt"        # from the first scraper
OUTPUT_FILE = "olive_page_data.csv"           # CSV output file
HEADERS = {"User-Agent": "Mozilla/5.0"} # helps avoid blocking

#name. property. 

# === FUNCTIONS ===
def fetch_html(url):
    """Fetch HTML for a given URL."""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        print(f"[ERROR] Could not fetch {url}: {e}")
        return None

def extract_title_and_description(html):
    """Return (title, meta_description) from HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.string.strip() if soup.title and soup.title.string else ""

    meta_tag = soup.find("meta", attrs={"name": "description"})
    description = meta_tag["content"].strip() if meta_tag and "content" in meta_tag.attrs else ""

    return title, description

def main():
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[ERROR] File not found: {INPUT_FILE}")
        return

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["URL", "Title", "Meta Description"])  # CSV headers

        for url in urls:
            print(f"[INFO] Processing {url}")
            html = fetch_html(url)
            if not html:
                continue

            title, description = extract_title_and_description(html)
            writer.writerow([url, title, description])

    print(f"[INFO] Done! Data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
