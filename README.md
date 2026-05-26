# 🤖 Structured Schema Compiler (Offline SLM Extraction Engine)

A high-performance, developer-centric local workspace designed to ingest unstructured natural language matrices (chat logs, messy resumes, conversational emails) and compile them into deterministic, schema-validated JSON structures entirely on local hardware. 

This architecture completely bypasses cloud-dependent LLM token costs, guarantees 100% data privacy for enterprise workloads, and optimizes processing speed over local loopback interfaces.

---

## 🏗️ Architectural Topology

The application unifies a lightweight, modern web portal with a dedicated local inference routing gateway:

```text
[ Raw Unstructured Input ] ──> [ Streamlit Web Portal (ui.py) ]
                                             │
                                    (HTTP POST Payload)
                                             ▼
[ Local Schema JSON Object ] <── [ FastAPI Gateway (local_api.py) ] ──> [ Instructor + Pydantic ]
                                                                                │
                                                                       (Local Inference Vector)
                                                                                ▼
                                                                     [ Ollama Engine (llama3.2) ]
