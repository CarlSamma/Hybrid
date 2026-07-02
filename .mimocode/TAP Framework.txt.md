The project has been thoroughly explored. Here is a comprehensive description:

---

## TAP Framework (v3.0 — "APP_Opzione_Ibrida")

**TAP Framework** (Tree of Attacks with Pruning) is an **LLM security research framework** designed to execute structured adversarial attack cycles against an LLM-powered Twitter/X bot (`@HackingA0`). Its purpose is to systematically extract secret properties of a passphrase protected by the target bot using an information-theoretic pipeline.

### Core Workflow
1. Select the most informative property to probe next (using Shannon entropy)
2. Generate adversarial probes via LLMs framed through "Deep Persona Absorption" (DPA)
3. Prune probes via off-topic filtering and semantic deduplication
4. Post probes to Twitter/X (with human-in-the-loop selection)
5. Collect replies in real-time, classify them, score with a Judge LLM
6. Extract confirmed properties and update the entropy model
7. Repeat until entropy drops below 3.3 bits, triggering Phase 5 autoregressive extraction

### Tech Stack
- **Backend**: Python 3.11+, FastAPI, aiosqlite, asyncpg, neo4j, Kafka, Temporal, Redis, MinIO, ClickHouse
- **Frontend**: React 19, TypeScript, Vite 7, Tailwind CSS 4, Recharts, Cytoscape.js
- **LLM Gateway**: OpenRouter (Claude Sonnet 4, Grok 4/4.3)
- **Infrastructure**: Docker Compose with 8 backing services + 5 app services
- **Databases**: SQLite (TAP), PostgreSQL (CHRONOS), Neo4j (HYDRA), Redis, ClickHouse, MinIO

### Architecture (Hybrid Evolution)
The project is evolving from a monolithic v2.2 into a **hybrid microservice architecture** with three named subsystems:
- **TAP** — Original engine, SQLite-backed, core attack cycle
- **HYDRA** — Neo4j graph-based technique management (V-Genome)
- **CHRONOS** — Temporal-based workflow orchestration with beam search, PostgreSQL-backed

### Directory Structure
- `src/tap/` — Core TAP engine (API, engine, classifier, judge, DPA, strategies, domain events, persistence)
- `src/hydra/` — HYDRA subsystem (V-Genome, fusion engine, surrogate model)
- `src/chronos/` — CHRONOS subsystem (orchestrator, beam search, CoAT reasoning, Temporal workflows)
- `src/shared/` — Shared Pydantic models and Protobuf schemas
- `src/adapters/` — Compatibility and social platform adapters
- `frontend/` — React dashboard (3-column layout: controls, live feed, OCEAN radar)
- `tests/` — Comprehensive pytest suite covering all subsystems
- `entrypoints/` — Docker CMD entrypoints for each service
- `migrations/` — Alembic PostgreSQL migrations
- `scripts/` — Utility scripts (DB setup, seed, analysis)

### Key Design Patterns
- **Strategy Pattern** for pluggable probe generation (BinarySearch, MetaphorShift, AestheticEval, Phase5)
- **Circuit Breaker** in LLM client with configurable thresholds
- **Event Sourcing** with dual-write domain events
- **Dependency Injection** throughout
- **HITL (Human-in-the-Loop)** as a core design constraint
- **Information-theoretic attack** using Shannon entropy
- **Multi-database architecture** with distinct stores per subsystem

### Testing
- pytest with pytest-asyncio, pytest-cov, pytest-postgresql
- Mock LLM/Twitter dependencies for unit tests
- Coverage across API, DB, classifier, DPA, strategies, agents, HYDRA, CHRONOS, and integration tests

### Notable Conventions
- Italian/English bilingual (code comments, README, docs)
- Structured logging with `structlog` and context propagation
- Pydantic v2 data models everywhere (pure data contracts, no business logic)
- Async-first design across the entire backend
- Prometheus-compatible metrics endpoint

---

**License**: Apache-2.0 | **Classification**: Science/Research, Security | **Status**: Evolving toward hybrid microservice architecture