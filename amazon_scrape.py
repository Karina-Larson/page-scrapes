import csv
from bs4 import BeautifulSoup
from urllib.parse import urljoin


# Path to your saved Amazon HTML file
html_file = "/Users/klarson/Desktop/Current Project/page-scrapes/Amazon.com_ MANIC PANIC_ Shop All.html"

# Load file
with open(html_file, "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

# Collect product titles + links
products = []
for a in soup.select("a[href*='/dp/']"):
    link = a["href"].split("?")[0]
    if '#customerReviews' in link:
        continue

# Extract product slug (title from URL)
    parts = link.split("/")
    if len(parts) < 5 or "dp" not in parts:
        continue  # skip malformed links
    dp_index = parts.index("dp")
    if dp_index < 1 or dp_index + 1 >= len(parts):
        continue  # skip if no slug or ASIN

    # Extract slug and ASIN
    title = parts[dp_index - 1].replace("-", " ")
    p_code = parts[dp_index + 1]

    products.append({"title": title, "p_code":p_code, "url": link})

# Remove duplicates
unique_products = {(p["title"], p["p_code"]): p for p in products}.values()

# Save to CSV
output_file = "/Users/klarson/Desktop/Current Project/page-scrapes/manicpanic_products.csv"
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title","p_code", "url"])
    writer.writeheader()
    writer.writerows(unique_products)

print(f"✅ Saved {len(unique_products)} products to {output_file}")
