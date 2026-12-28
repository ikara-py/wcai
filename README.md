# WorldCup AI

WorldCup AI is a document assistant for querying the official FIFA World Cup 2026 regulations. It answers questions in context and cites the passages it relies on.


## Goals

- Load, clean and index the regulations in a vector database.
- Retrieve the passages relevant to a question.
- Generate grounded answers with page and article references.
- Say so when the available information is insufficient.
- Keep the architecture modular, maintainable and reproducible.

## Tech stack

| Component | Choice |
|---|---|
| Language | Python |
| Dependency management | uv |
| RAG framework | LangChain (LCEL) |
| Vector database | ChromaDB, cosine distance |
| Embeddings | Pretrained embedding model |
| LLM | Accessed through an external API |
| Evaluation | RAGAS |
| Interface | Command line |

## How it works

The system uses Retrieval-Augmented Generation (RAG): instead of fine-tuning a model on the regulations, it retrieves relevant passages at question time and gives them to the LLM as context.

```mermaid
flowchart TD
    subgraph Indexing
        A[PDF] --> B[Load and clean] --> C[Chunk] --> D[Embed] --> E[(ChromaDB)]
    end
    subgraph Answering
        Q[Question] --> R[Retrieve Top-K]
        E --> R
        R --> T{Passes relevance threshold?}
        T -- No --> X[Refusal message]
        T -- Yes --> L[LLM with context]
        L --> S{Context sufficient?}
        S -- No --> X
        S -- Yes --> O[Answer with references]
    end
```

## Answering rules

- Only passages that meet the relevance threshold are sent to the LLM.
- If no passage meets it, the system refuses without calling the LLM.
- If the context is insufficient, the LLM returns the same refusal message.
- Refusals never include document references.

## Configuration

The LLM API key is stored in a `.env` file, which must never be committed. Other settings are centralised in the application configuration.

## Evaluation

The system is evaluated with RAGAS on 10 to 15 questions with expected answers, including questions the document cannot answer.

| Metric | What it measures |
|---|---|
| Context Precision | Whether relevant passages are ranked above irrelevant ones |
| Context Recall | Whether the retrieved context covers the expected answer |
| Faithfulness | Whether the answer's claims are supported by the context |
| Answer Relevancy | Whether the answer addresses the question |
| Answer Correctness | How well the answer matches the expected answer |

