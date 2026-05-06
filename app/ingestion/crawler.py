from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def crawl_docs(base_url, allowed_domains, max_pages=20):

    visited = set()

    to_visit = [base_url]

    pages = []

    while to_visit and len(visited) < max_pages:

        url = to_visit.pop(0)

        if url in visited:
            continue

        try:

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=15
            )

            html = response.text

            pages.append({
                "url": url,
                "html": html
            })

            visited.add(url)

            soup = BeautifulSoup(html, "lxml")

            for link in soup.find_all("a", href=True):

                href = link["href"]

                full_url = urljoin(url, href)

                parsed = urlparse(full_url)

                if parsed.netloc not in allowed_domains:
                    continue

                # Avoid anchors/mailto
                if "#" in full_url:
                    continue

                if "mailto:" in full_url:
                    continue

                if full_url not in visited:
                    to_visit.append(full_url)

        except Exception as e:

            print(f"Failed: {url}")
            print(e)

    return pages