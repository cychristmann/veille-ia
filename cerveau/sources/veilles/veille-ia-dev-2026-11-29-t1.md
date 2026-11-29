# Veille Outils & code 2026-11-29 : Modèles et frameworks IA

Région : Outils & code · Date : 2026-11-29

Des publications annoncent de nouveaux modèles, frameworks ou bibliothèques open‑source, comme l’OCR nano‑1 de LlamaIndex, le framework MaxText de Google, le modèle LingSante‑3.1‑flash d’Ant Group, ou encore Azure AI Gateway. D’autres articles portent sur des outils de bas niveau, comme Verified Garbage qui utilise des LLM pour du code cryptographique, ou des projets d’infrastructure comme OpenCrawl et Stacktrace.

- **Google Enhances its Open-Source MaxText Training Framework for Long-Context Training** (InfoQ, note 8/10)
  To address the computational, memory, and communication bottlenecks of long-context training, Google has integrated four context-parallelism strategies into MaxText, its open-source JAX training framework, enabling LLM training with context lengths up to 14 million tokens on Cloud TPUs. By Sergio De
- **Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total Parameters and 25B Activations per Token** (MarkTechPost, note 8/10)
  Ant Group's Afu team open-sourced LingSante-3.1-flash, a 560B-parameter MoE medical AI model with 25B active parameters, a 1M-token context and an MIT license. It ranks first among open models on InclusionMed. The post Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total
- **LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs** (MarkTechPost, note 7/10)
  LlamaIndex released OCRia-nano-1, an 8.1M-parameter open-weights OCR model that runs inside LiteParse on CPU. It reads text, rebuilds tables and recovers layout, scoring 59.2 on ParseBench-2 at 426 ms per page. The post LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs appeared fir
- **Verified Garbage uses proof-backed assembly and LLMs to build a cryptography library** (news.lavx.hu, note 7/10)
  Verified Garbage is an experimental cryptography library that implements algorithms in assembly and proves those implementations match Lean specifications. Its maintainers, who also maintain pyca/cryptography, report performance against OpenSSL and AWS-LC across several algorithms and architectures.
- **Azure AI Gateway Reaches General Availability as a Standalone Service** (InfoQ, note 7/10)
  Microsoft has made Azure AI Gateway generally available as a standalone Azure service for governing access to AI models and MCP tools across providers. A free tier covers 10,000 requests per gateway per month; paid billing starts January 1, 2027; and private networking remains in preview. By Steef-J
- **Meta Brings Code Review Auto-Approval More Mainstream with PyTorch GreenLight** (InfoQ, note 6/10)
  PyTorch now lets an AI reviewer approve pull requests from its own maintainers. GreenLight is an open-source take on RADAR, the system Meta uses to auto-land low-risk diffs after safety checks, a risk score and an LLM review. OpenAI, Anthropic and Sonar describe similar ways to automate approval whi
- **Claude’s AI-Built Tools Move to the Desktop, and IT Inherits a New Software Supply Chain** (DevOps.com, note 6/10)
  Anthropic’s installable Claude desktop apps bring new opportunities for AI-powered software creation, alongside security, governance and supply chain risks.
- **Anthropic’s Rust Rewrite Shows Where the Real Work in AI-Driven Migrations Lives** (DevOps.com, note 6/10)
  Anthropic’s migration of its Messages API from Python to Rust delivered significant performance gains, but exposed a fundamental challenge in AI-assisted software development: generating code is becoming easier than proving it works. For DevOps teams, production verification is emerging as the criti
- **New agent framework facilitates biological database retrieval and integration** (Phys.org, note 5/10)
  Biological research questions often span multiple bioinformatics databases, which differ in data structures, access interfaces and coverage. To retrieve and integrate data across databases, ...
- **Claude Code Creator's 28-Min Talk: 10 Tips, Explained** (explainx.ai, note 5/10)
- **deepset Owns Extractive QA: 102 Question-Answering Models Ranked by Downloads** (HackerNoon, note 4/10)
  102 question-answering models from the TextModels directory, ranked by 30-day Hugging Face downloads, led by roberta-base-squad2.
- **OpenCrawl** (Product Hunt, note 4/10)
  Multiplayer for your coding agents Discussion | Link
- **Stacktrace** (Product Hunt, note 4/10)
  Real-time steering and guardrails for AI agents Discussion | Link
- **datasette-charts-pie 0.1a0** (Simon Willison, note 3/10)
  Release: datasette-charts-pie 0.1a0 I don't like pie charts or donut charts, so I left them out of datasette-charts - but then I needed to build a plugin to exercise the ability to add new chart types... and here we are! Here are live demos (in Datasette Lite) of Pie , Donut , Sunburst , Rose . Tags
- **datasette-charts 0.4a0** (Simon Willison, note 3/10)
  Release: datasette-charts 0.4a0 The new datasette-charts plugin has its own plugin hook to allow other plugins to define new chart types, but I hadn't actually used it for anything yet. I had Claude Opus 5.5 build an experimental plugins just to try out the hook and it came up with a bunch of fricti
