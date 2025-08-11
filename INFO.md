

## **Project Name:**

**Cloud-Connected Research & Workflow AI Agent**

---

## **Beginner Version – RAG-Powered Research Assistant (Local + GCP AI)**

**Real-world problem solved:**
People waste time searching through large sets of documents (reports, meeting notes, research papers). This agent lets you upload docs, ask questions, and get answers with sources.

**Core features:**

1. **Upload & store documents** → Stored in **Google Cloud Storage (GCS)**.
2. **Text extraction** → Use `PyPDF2` or `pdfplumber` locally.
3. **Embeddings generation** → **Vertex AI Embeddings API**.
4. **Vector search** → FAISS (local) or **Vertex AI Matching Engine**.
5. **Answer generation** → **Vertex AI (Gemini 1.5)** for final response synthesis.
6. **Basic memory** → Short-term context tracking in local DB (SQLite/Postgres).
7. **UI** → Simple Streamlit or FastAPI web app.

**Google Cloud used here:**

* Vertex AI (Embeddings + Gemini)
* Cloud Storage
* Vertex AI Matching Engine (optional)

---

## **Intermediate Version – Tool-Using Agent with MCP Connectors**

**New problem solved:**
User can not only *find* answers but also **act** on them — for example:

> “Summarize the latest GitHub issues and email me the report.”

**New features:**

1. **MCP-style connectors** to external tools:

   * GitHub (issues, PRs)
   * Google Drive (read docs)
   * Gmail (send emails)
   * BigQuery (query structured data)
2. **Action planner** → LLM decides which tools to call and in what order.
3. **Secure execution** → Use **Cloud Functions** or **Cloud Run** to host connectors.
4. **Async job handling** → **Cloud Pub/Sub** for long-running tasks.
5. **Improved RAG** → Hybrid search (dense + keyword) via **Vertex AI Search**.
6. **Persistent memory** → Firestore or PostgreSQL on **Cloud SQL**.

**Google Cloud used here:**

* Cloud Functions / Cloud Run (for MCP servers)
* Cloud Pub/Sub (async communication)
* Firestore or Cloud SQL (memory)
* Vertex AI Search (enterprise-level RAG)

---

## **Advanced Version – Autonomous, Scalable Cloud Agent**

**New problem solved:**
Full autonomous multi-step task execution across different cloud services with human oversight, production-level infra, and custom AI models.

**New features:**

1. **Autonomous multi-step planning** with human approval steps.
2. **GCP Agent Builder** → Integrate with Vertex AI Agent Builder for native action capabilities.
3. **Orchestration** → Use **Cloud Workflows** or **Cloud Composer** for multi-step tasks.
4. **Scalable deployment** → **GKE (Kubernetes)** hosting agent + MCP connectors.
5. **Custom fine-tuned models** → Train/fine-tune with **Vertex AI Model Garden**.
6. **Security & monitoring** →

   * Cloud IAM for permissions
   * Secret Manager for API keys
   * Cloud Logging & Monitoring for metrics
7. **Multi-modal input** → **Gemini Pro Vision** for images + text in tasks.

**Google Cloud used here:**

* Vertex AI Agent Builder
* Cloud Workflows / Composer
* GKE
* Vertex AI Model Garden
* Secret Manager
* Cloud Logging & Monitoring

---

## **Why this project works for your goal**

* **Beginner:** You get a working RAG agent in under 2–3 weeks.
* **Intermediate:** You gain MCP + tool integration skills.
* **Advanced:** You prove you can **design, scale, and secure** a cloud-native AI agent using GCP.
* **Resume-ready:** “Designed and deployed an autonomous AI Agent system using Google Cloud’s Vertex AI, Cloud Run, GKE, and Model Context Protocol for real-world research & workflow automation.”

---

Perfect — here’s your **feature-to-GCP mapping table** for the AI Agent project, showing exactly what Google Cloud services to use at **Beginner → Intermediate → Advanced** stages.

---

## **AI Agent – GCP Feature Mapping Roadmap**

| Stage            | Feature                       | GCP Service(s)                               | Why use it                                                           |
| ---------------- | ----------------------------- | -------------------------------------------- | -------------------------------------------------------------------- |
| **Beginner**     | Document storage              | **Google Cloud Storage (GCS)**               | Secure, scalable storage for PDFs, DOCX, text files.                 |
|                  | Text extraction               | Local Python libs (`pdfplumber`, `PyPDF2`)   | Cheaper/faster for local extraction at start.                        |
|                  | Embeddings generation         | **Vertex AI Embeddings API**                 | Generates high-quality vector embeddings for semantic search.        |
|                  | Vector search                 | Local FAISS or **Vertex AI Matching Engine** | Matching Engine gives enterprise-level low-latency vector retrieval. |
|                  | Answer generation             | **Vertex AI – Gemini 1.5**                   | GCP's LLM for text summarization, Q\&A.                              |
|                  | UI                            | Local (Streamlit/FastAPI)                    | Fast prototyping before scaling.                                     |
| **Intermediate** | Tool connectors (MCP servers) | **Cloud Functions** or **Cloud Run**         | Serverless hosting for your connectors (GitHub, Drive, Gmail).       |
|                  | Async job handling            | **Cloud Pub/Sub**                            | Queue for handling long-running or batched agent tasks.              |
|                  | Structured data queries       | **BigQuery**                                 | Powerful SQL engine for large datasets.                              |
|                  | Persistent memory             | **Firestore** or **Cloud SQL**               | Firestore for NoSQL, Cloud SQL for relational state tracking.        |
|                  | Improved RAG search           | **Vertex AI Search**                         | Combines keyword + semantic search with GCP indexing.                |
| **Advanced**     | Multi-step orchestration      | **Cloud Workflows** or **Cloud Composer**    | Automates complex workflows with multiple connectors.                |
|                  | Scalable deployment           | **GKE (Kubernetes Engine)**                  | Run the entire agent system at scale with container orchestration.   |
|                  | Custom model fine-tuning      | **Vertex AI Model Garden**                   | Train or fine-tune models for domain-specific tasks.                 |
|                  | Security                      | **Cloud IAM**, **Secret Manager**            | Role-based access, secure key management.                            |
|                  | Monitoring                    | **Cloud Logging & Monitoring**               | Track usage, errors, performance in production.                      |
|                  | Multi-modal inputs            | **Gemini Pro Vision**                        | Handle both text + images in queries.                                |
|                  | Pre-built agent capabilities  | **Vertex AI Agent Builder**                  | Native GCP agent framework for action-enabled conversational agents. |

---

## **How to use this table as a roadmap**

* **Start with Beginner column** → get basic RAG running with Vertex AI + GCS.
* **Move to Intermediate** → replace local FAISS with Matching Engine, add MCP connectors via Cloud Functions/Run, and integrate BigQuery/Firestore.
* **End with Advanced** → deploy on GKE, add Workflows, fine-tune models in Model Garden, and integrate multi-modal + advanced orchestration.

---

