# Veille Outils & code 2026-11-30 : Infrastructure, frameworks et outils IA

Région : Outils & code · Date : 2026-11-30

On retrouve des annonces de frameworks et extensions open‑source (MaxText, Vector Search pour PostgreSQL, OCRia‑nano), des solutions d’observabilité d’agents (AgentSight) et des réflexions sur la construction de systèmes de vision fiables ainsi que des implémentations proches du matériel.

- **Google Enhances its Open-Source MaxText Training Framework for Long-Context Training** (InfoQ, note 7/10)
  To address the computational, memory, and communication bottlenecks of long-context training, Google has integrated four context-parallelism strategies into MaxText, its open-source JAX training framework, enabling LLM training with context lengths up to 14 million tokens on Cloud TPUs. By Sergio De
- **Pinecone Introduces Open Source Vector Search Extension for PostgreSQL** (InfoQ, note 6/10)
  Pinecone has announced pg_pinecone, an open source PostgreSQL extension that adds vector search to existing pgvector columns without requiring a Pinecone account. Its native engine uses an IVF index with RaBitQ quantization and applies filters during search rather than after candidate retrieval, add
- **LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs** (MarkTechPost, note 6/10)
  LlamaIndex released OCRia-nano-1, an 8.1M-parameter open-weights OCR model that runs inside LiteParse on CPU. It reads text, rebuilds tables and recovers layout, scoring 59.2 on ParseBench-2 at 426 ms per page. The post LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs appeared fir
- **Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total Parameters and 25B Activations per Token** (MarkTechPost, note 6/10)
  Ant Group's Afu team open-sourced LingSante-3.1-flash, a 560B-parameter MoE medical AI model with 25B active parameters, a 1M-token context and an MIT license. It ranks first among open models on InclusionMed. The post Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total
- **alesha-pro/llm.asm: Runs language models close to the hardware** (news.lavx.hu, note 5/10)
  llm.asm runs language-model inference, trains a compact GPT-style model and brings machine learning into bare-metal and kernel projects through low-level code. Systems developers can study inference and training without a standard runtime.
- **Tanium launches AgentSight to boost visibility and control of AI agents** (디지털투데이, note 5/10)
- **What It Takes to Build Reliable Vision Systems for Real-World Physical AI** (IT Brief Australia, note 5/10)
  Millimetre-level depth errors can cause grasp failures or collisions, making camera testing and synchronisation vital before robots reach production.
- **Vibe coding tools ranked: Top AI platforms that make app development easier in 2026** (ET Now, note 4/10)
