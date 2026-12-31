import re
from transformers import AutoTokenizer
from langchain_core.documents import Document
from src.config.settings import get_settings
'''
For this project, we selected BAAI/bge-small-en-v1.5, a lightweight, English-language 
sentence embedding model developed by BAAI (Beijing Academy of Artificial Intelligence).

- Semantic retrieval: The model captures semantic relationships between sentences and passages, 
  helping retrieve relevant regulations even when the user's wording differs from the original document.
- Suitable for English documents: The FIFA World Cup 2026 regulations used in this project are written in English.
- Lightweight and efficient: Its relatively small size makes it suitable for local execution.
- 384-dimensional embeddings: It provides a compact vector representation, helping keep vector storage and similarity searches efficient.
- Compatibility with ChromaDB: Its output can be stored in ChromaDB and compared using cosine similarity.
- Model: BAAI/bge-small-en-v1.5
- Embedding dimension: 384
- Maximum sequence length: 512 tokens
'''


tokenizer = AutoTokenizer.from_pretrained(get_settings().TOKENIZER_NAME)

CHUNK_SIZE = get_settings().CHUNK_SIZE
CHUNK_OVERLAP = get_settings().CHUNK_OVERLAP


def extract_article_title(text: str) -> str:
    heading_match = re.search(
        r"(?im)^[ \t]*ARTICLE\s+\d+\s*:\s*(.*)$",
        text
    )

    if not heading_match:
        return ""

    title_parts = [heading_match.group(1).strip()]
    remaining_text = text[heading_match.end():]

    for line in remaining_text.splitlines():
        line = line.strip()

        if not line:
            continue

        if re.match(r"^\d+\.\d+\b", line):
            break

        title_parts.append(line)

    return " ".join(title_parts).strip()

def extract_articles(documents: list[Document]) -> list[Document]:
    articles = []

    current_article = None
    current_text = ""
    current_pages = []

    for document in documents:

        text = document.page_content
        page_number = document.metadata["page"]

        matches = list(
            re.finditer(
                r"(?m)^[ \t]*ARTICLE\s+(\d+)\s*:",
                text
            )
        )

        if not matches:
            if current_article is not None:
                current_text += "\n" + text
                current_pages.append(page_number)

            continue

        prefix = text[:matches[0].start()]

        if current_article is not None and prefix.strip():
            current_text += "\n" + prefix
            current_pages.append(page_number)

        for i, match in enumerate(matches):
            article_number = match.group(1)
            start = match.start()

            if current_article is not None:
                articles.append(
                    Document(
                        page_content=current_text.strip(),
                        metadata={
                            "article": current_article,
                            "title": extract_article_title(current_text),
                            "pages": current_pages
                        }
                    )
                )

            if i + 1 < len(matches):
                end = matches[i + 1].start()
            else:
                end = len(text)

            current_text = text[start:end]
            current_article = article_number
            current_pages = [page_number]

    if current_article is not None:
        articles.append(
            Document(
                page_content=current_text.strip(),
                metadata={
                    "article": current_article,
                    "title": extract_article_title(current_text),
                    "pages": current_pages
                }
            )
        )

    return articles


def split_article_into_chunks(article: Document) -> list[Document]:

    tokens = tokenizer.tokenize(article.page_content)
    token_ids = tokenizer.convert_tokens_to_ids(tokens)

    chunks = []


    step = CHUNK_SIZE - CHUNK_OVERLAP

    for start in range(0, len(token_ids), step):

        chunk_tokens = token_ids[start:start + CHUNK_SIZE]

        chunk_text = tokenizer.decode(
            chunk_tokens,
            skip_special_tokens=True
        )

        chunk_metadata = article.metadata.copy()
        chunk_metadata["chunk_index"] = len(chunks)
        chunk_metadata["token_count"] = len(chunk_tokens)

        chunks.append(
            Document(
                page_content=chunk_text,
                metadata=chunk_metadata
            )
        )

        if start + CHUNK_SIZE >= len(token_ids):
            break

    return chunks


def chunk_articles(articles: list[Document]) -> list[Document]:
    chunks = []

    for article in articles:
        article_chunks = split_article_into_chunks(article)

        chunks.extend(article_chunks)

    return chunks