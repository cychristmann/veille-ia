# Veille Outils & code 2026-12-31 : Prompt Engineering & Agents

Région : Outils & code · Date : 2026-12-31

Les articles explorent les nouvelles méthodes de prompting (self‑consistency, least‑to‑most) et les architectures d’agents (plan‑and‑execute, ReAct) ainsi que des compétences spécialisées comme DesignX ou GPT‑code‑video.

- **What is a plan-and-execute agent? How it works and how it differs from ReAct** (dev.to, note 7/10)
  A plan-and-execute agent is an AI agent that writes a plan for the whole task first, then carries out the steps one by one. A planner model turns the request into an ordered list of steps. An executor works through the list, calling tools as it goes. When a step fails or a result changes what makes
- **Google Cloud Open-Sources SpannerCG, a Code Graph for Coding Agents** (MarkTechPost, note 7/10)
  SpannerCG is an open-source code graph from Google Cloud that AI coding agents query over MCP instead of searching files. Google claims up to 50% fewer tokens, but outside tests are mixed. The post Google Cloud Open-Sources SpannerCG, a Code Graph for Coding Agents appeared first on MarkTechPost .
- **What is self-consistency prompting? How it works, with examples** (dev.to, note 6/10)
  Self-consistency is a way of prompting a language model where you ask the same question several times, let each run reason its own way, and keep the final answer that most runs agree on. It builds on chain-of-thought prompting : instead of trusting one line of reasoning, you sample many and take a m
- **What is least-to-most prompting? How it works, with examples** (dev.to, note 6/10)
  Least-to-most prompting is a way of prompting a language model where it first splits a hard problem into simpler subproblems, then solves them one at a time, with each answer feeding into the next. The name describes the order: start with the least difficult piece and work up to the most difficult,
- **DesignX: An Agent Skill With 36,306 Design Templates That Turns Flat Images Into Editable Slides** (explainx.ai, note 6/10)
  DesignX pairs a 36,306-template library for coding agents with a model that splits flat designs into editable PowerPoint layers. The reported results come from the authors, not independent tests.
- **GPT-code-video-skills: A Trending Agent Skill That Reverse-Engineers Videos and Rebuilds Them as Code** (explainx.ai, note 6/10)
  GPT-code-video-skills is an MIT-licensed agent skill with about 2,000 stars: local video analysis with ffmpeg, prompt reverse-engineering, and a code-only video workflow.
- **How Senpex built a logistics MCP server on Amazon Bedrock AgentCore** (AWS Machine Learning, note 6/10)
  Senpex, a last-mile delivery platform across the US and Canada, built a self-serve logistics agent on Amazon Bedrock AgentCore. Dispatchers now query live operational data in plain language, often in under 60 seconds, and driver performance reports generate automatically. See how New Math Data built
- **Alibaba Qwen Releases Qwen-Image-3.5 for 100+ Round Image Editing** (MarkTechPost, note 6/10)
  Alibaba's Qwen team released Qwen-Image-3.5, a hosted image generation and editing model. It scores 1,481 on Arena's single image edit board, accepts 10 reference images, and charges $0.012 per 1K output. No weights are available. The post Alibaba Qwen Releases Qwen-Image-3.5 for 100+ Round Image Ed
- **Preventing Keyhole Answers in AI Agents With Completeness Attestations** (HackerNoon, note 5/10)
  Row-level security can make AI agents report partial numbers as complete. Why keyhole answers happen and how completeness attestations can flag them.
- **A Grid Prompt Made Gemini Storyboard Shots 1.57x More Distinct** (Towards Data Science, note 5/10)
  Testing a storyboard product at three layers — the model, the task, and the agent — exposed retries that hid a 57% first-draw failure rate. The post A Grid Prompt Made Gemini Storyboard Shots 1.57x More Distinct appeared first on Towards Data Science .
- **Jarvis** (Simon Willison, note 3/10)
  Using OpenAI's Skydive to voice control Bambu Studio on my Mac, describing a simple 3D object out loud which it then models and sends to the printer , is the most Tony Stark Jarvis experience I've ever had. Tags: generative-ai , openai , 3d-printing , ai , llms
