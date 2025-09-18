import csv
import glob
from bs4 import BeautifulSoup

# Folder where your saved HTML files live
html_files = glob.glob("/Users/klarson/Desktop/Current Project/page-scrapes/Amazon_pages/*.html")

products = []
file_count=0

for html_file in html_files:
    file_count+=1
    print(f"{file_count}. Processing {html_file}...")

    # Load each HTML file
    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")

    # Collect product links
    for a in soup.select("a[href*='/dp/']"):
        link = a["href"].split("?")[0]
        if "#customerReviews" in link:
            continue

        parts = link.split("/")
        if len(parts) >= 6 and parts[2] == "www.amazon.com" and parts[4] == "dp":
            title = parts[3].replace("-", " ")
            p_code = parts[5]
            products.append({"title": title, "url": link, "p_code": p_code})

# Deduplicate by (title + p_code)
unique_products = {(p["title"], p["p_code"]): p for p in products}.values()

# Save to CSV
output_file = "/Users/klarson/Desktop/Current Project/page-scrapes/manicpanic_products.csv"
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["p_code", "title", "url"])
    writer.writeheader()
    writer.writerows(unique_products)

print(f"✅ Saved {len(unique_products)} unique products to {output_file}")
