from bs4 import BeautifulSoup

REMOVE_TAGS = [
    "script",
    "style",
    "nav",
    "footer",
    "header",
    "aside",
    "form",
    "button"
]

def clean_html(html):

    soup = BeautifulSoup(html, "lxml")

    for tag in soup(REMOVE_TAGS):
        tag.decompose()

    text = soup.get_text(separator="\n")

    lines = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        if len(line.split()) < 2:
            continue

        lines.append(line)

    cleaned = "\n".join(lines)

    return cleaned