from app.ingestion.crawler import crawl_docs
from app.ingestion.cleaner import clean_html
from app.utils.chunker import chunk_text

def ingest_source(source):

    pages = crawl_docs(
        source["base_url"],
        source["allowed_domains"],
        source["max_pages"]
    )

    chunks_with_metadata = []

    for page in pages:

        cleaned_text = clean_html(
            page["html"]
        )

        chunks = chunk_text(
            cleaned_text
        )

        for chunk in chunks:

            enriched_chunk = f"""
Source: {source['name']}
Language: {source['language']}
Framework: {source['framework']}
Category: {source['category']}
URL: {page['url']}

Content:
{chunk}
"""

            chunks_with_metadata.append({
                "content": enriched_chunk,
                "metadata": {
                    "url": page["url"],
                    "language": source["language"],
                    "framework": source["framework"],
                    "category": source["category"],
                    "source": source["name"]
                }
            })

    return chunks_with_metadata