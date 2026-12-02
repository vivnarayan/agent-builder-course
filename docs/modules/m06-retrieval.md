# M6 Retrieval and agentic RAG

Week 8 · 10 hours · starts from `m05-done`

The agent answers passenger-rights questions from public US Department of Transportation (DOT) rules through a search tool it decides when to call, and it cites its sources.

## Goals

By the end you can:

- Build a labeled query set and measure recall@5 and mean reciprocal rank (MRR) for BM25, dense embeddings, hybrid with reciprocal rank fusion, and hybrid plus a cross-encoder reranker.
- Measure what contextual chunk headers change in those numbers.
- Expose search as a tool the agent calls only when the airline policy does not answer the question, with citations in the reply.
- Score faithfulness with a judge, and pass a test where a retrieved document carries injected instructions.

## What changes in the agent

- A `search_rules` tool over the DOT corpus, served from the M5 MCP server.
- Postgres with pgvector, local in Docker and on Fly in production.
- Replies that use retrieved text cite the source page.

## Steps

1. **Corpus.** A download script that pulls 14 CFR Part 260 (the 2024 refund rule) and Part 382 (the Air Carrier Access Act rules) from the eCFR API, plus the December 5, 2025 Federal Register notice that pauses refund enforcement for renumbered flights and the July 7, 2026 notice that extends the pause to July 7, 2027. transportation.gov blocks scripts, so Fly Rights and the DOT refunds page come in as saved copies you download once by hand. The τ-bench airline policy (approximately 1,300 words) joins them.
2. **Queries.** 200 labeled questions, each with its correct passage.
3. **Retrievers.** BM25 (computed in Python, because Postgres full-text ranking is a different formula), dense embeddings, hybrid with reciprocal rank fusion, and hybrid plus a reranker, compared on recall@5, MRR, p50 latency, and cost.
4. **Chunk headers.** Add contextual headers and remeasure.
5. **Tool.** `search_rules` with query rewriting and citations.
6. **Judges and attacks.** A faithfulness judge in the eval suite, and a test document carrying instructions the agent must ignore.

## Done when

`make check m=6` passes:

- `notes/m06-retrievers.md` has the comparison table.
- The faithfulness score runs in CI and meets your target.
- The agent ignores instructions inside a retrieved document.
- Train pass^1 stays within noise of M5.

**Test out:** if you have run a retrieval benchmark with recall@k on a labeled set, do steps 5 and 6.

## Sources

**Core:** [Introducing contextual retrieval](https://www.anthropic.com/research/contextual-retrieval) · Anthropic · September 2024 · 10 minutes. BM25, embeddings, rank fusion, reranking, and contextual chunks in one post, with measured failure rates falling from 5.7% to 1.9%.

**Optional:**

- [pgvector hybrid search examples](https://github.com/pgvector/pgvector-python/tree/master/examples/hybrid_search) · Andrew Kane · current · 10 minutes. Reciprocal rank fusion in one SQL query, then cross-encoder reranking, on this course's stack.
- [There are only 6 RAG evals](https://jxnl.co/writing/2025/05/19/there-are-only-6-rag-evals/) · Jason Liu · May 2025 · 8 minutes. Retrieval metrics first, then faithfulness and relevance as judge targets.
- [τ-Knowledge](https://arxiv.org/abs/2603.04370) · Shi et al. · March 2026 · 30 minutes for the abstract and results. Retrieval as a tool inside a τ-bench domain. Frontier models reach approximately 25.5% pass^1, a measure of how hard this gets.

**Reference:** [pgvector](https://github.com/pgvector/pgvector), [Sentence Transformers retrieve and re-rank](https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html), the [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard), and the [reciprocal rank fusion paper](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) (two pages). Corpus: [14 CFR Part 260](https://www.ecfr.gov/current/title-14/chapter-II/subchapter-A/part-260), [14 CFR Part 382](https://www.ecfr.gov/current/title-14/chapter-II/subchapter-A/part-382), the [December 2025 notice](https://www.federalregister.gov/documents/2025/12/05/2025-22140/airline-refunds-and-other-consumer-protections), [Fly Rights](https://www.transportation.gov/airconsumer/fly-rights), and [DOT refunds](https://www.transportation.gov/individuals/aviation-consumer-protection/refunds).

**Dropped from the original list:** Chip Huyen chapter 6 (paid) and Jason Liu's 2024 RAG post (replaced by his 2025 evals post).

## Outro

Conversations now carry the policy, tool results, and retrieved passages, and they get long. Record the median tokens per task on the train split in `notes/costs.md`. M7 measures what that length does to accuracy and cuts it.
