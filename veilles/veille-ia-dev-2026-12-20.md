# Veille IA outils & code du 20/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 05:57).

## Synthèse du jour

Cette veille montre une activité intense autour des modèles open‑weight, avec de nouvelles versions comme Mistral 5, DeepSeek v4.1 ou GLM 5.4 qui promettent plus de puissance à moindre coût. Parallèlement, les agents d’assistance au code se multiplient : Gemini Helium, Perplexity AI Coding Agent, Muse Glimmer ou les évolutions de GitHub Copilot offrent des fonctionnalités avancées pour les développeurs. Le côté technique progresse aussi grâce à des langages et frameworks dédiés à la vérification et à l’optimisation du code IA, tels que Rattle, Rust‑blender‑mcp ou ParaTTT. Enfin, on observe une diversification des plateformes, avec des solutions de "vibe coding" pour Samsung, des plugins Smartsheet pour ChatGPT, ou encore des outils d’identité IA comme HeyGen Identity Vault, reflétant une volonté d’intégrer l’IA dans des environnements de production variés.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Un ingénieur a reconstruit la revue de code autour de ses pannes d’IA. Voici pourquoi c’est important pour les reviewers](https://thenewstack.io/ai-code-review-rubric-2/) — *The New Stack*, 19/12 17:30 · **8/10** (Reconstruction revue code autour d'IA, retours d'expérience concrets)
  *Titre original : One engineer just rebuilt code review around his AI outages. Here’s why it matters for reviewers.*
  > When AI writes most of the syntax, the scarce skill on an engineering team changes. Producing a working endpoint is The post One engineer just rebuilt code review around his AI outages. Here’s why it matters for reviewers. appeared first on The New Stack .
- [Anthropic a créé un langage de programmation pour vérifier le code généré par l’IA — mais il y a un piège](https://thenewstack.io/anthropic-rattle-verified-language/) — *The New Stack*, 19/12 16:30 · **8/10** (Anthropic crée langage de vérification code, avancée majeure)
  *Titre original : Anthropic built a programming language to verify AI-generated code — but there’s a catch*
  > Anthropic has released Rattle, a Rust-like programming language that incorporates formal verification into the build process, potentially changing how engineering The post Anthropic built a programming language to verify AI-generated code — but there’s a catch appeared first on The New Stack .
- [OpenAI lance Skydive pour permettre à ChatGPT de contrôler des ordinateurs via vidéo en direct](https://the-decoder.com/openai-launches-skydive-to-let-chatgpt-control-computers-via-live-video/) — *The Decoder*, 19/12 15:30 · **8/10** (OpenAI Skydive contrôle vidéo en temps réel, forte nouveauté)
  *Titre original : OpenAI launches Skydive to let ChatGPT control computers via live video*
  > With Skydive, OpenAI is bringing much faster computer control to the ChatGPT macOS and Windows apps. Instead of working from individual screenshots, the AI now processes a live video feed of the screen. Pro users in Europe, however, are locked out at launch. The article OpenAI launches Skydive to le
- [Anthropic développe Rattle, un langage inspiré de Rust qui vérifie formellement le code jusqu’au niveau machine](https://the-decoder.com/anthropic-built-rattle-a-rust-inspired-language-that-formally-verifies-code-down-to-machine-level/) — *The Decoder*, 19/12 15:17 · **8/10** (Anthropic Rattle vérification bas‑niveau, impact technique important)
  *Titre original : Anthropic built Rattle, a Rust-inspired language that formally verifies code down to machine level*
  > Anthropic has released Rattle, a Rust-inspired programming language designed to formally verify correctness all the way down to machine code. The research project targets a future where AI models write most of the code and its safety needs to be provable. Rattle is explicitly not intended for produc
- [DeepSeek v4.1 1214 Flash – le plus économique et rapide non censuré : 812 tokens/s](https://compute.cheap/models/deepseek-v4-1-flash) — *Hacker News*, 20/12 03:44 · **7/10** (DeepSeek v4.1 très rapide, pertinent pour développeurs IA)
  *Titre original : Cheapest/Fastest Uncensored DeepSeek v4.1 1214 Flash – 812 token/s*
  > Article URL: https://compute.cheap/models/deepseek-v4-1-flash Comments URL: https://news.ycombinator.com/item?id=50972876 Points: 79 # Comments: 26

## Modèles open‑weight et performances (13)

De nombreux titres annoncent la sortie ou l’évaluation de nouveaux grands modèles open‑weight (Mistral 5, DeepSeek v4.1, Qwen 3.8 Flash, GLM 5.4, etc.) ainsi que des comparaisons de coûts et de performances.

- [DeepSeek v4.1 1214 Flash – le plus économique et rapide non censuré : 812 tokens/s](https://compute.cheap/models/deepseek-v4-1-flash) — *Hacker News*, 20/12 03:44 · **7/10** (DeepSeek v4.1 très rapide, pertinent pour développeurs IA)
  *Titre original : Cheapest/Fastest Uncensored DeepSeek v4.1 1214 Flash – 812 token/s*
  > Article URL: https://compute.cheap/models/deepseek-v4-1-flash Comments URL: https://news.ycombinator.com/item?id=50972876 Points: 79 # Comments: 26
- [Explication du mélange d’experts : pourquoi un modèle de 1,1 T n’utilise que 55 B paramètres](https://www.marktechpost.com/2026/12/19/mixture-of-experts-explained/) — *MarkTechPost*, 19/12 20:11 · **7/10** (Explication Mixture of Experts, clarifie modèle 1.1T, pertinent technique)
  *Titre original : Mixture of Experts Explained: Why a 1.1T Model Only Uses 55B Parameters*
  > A complete guide to mixture of experts (MoE). Learn how routers, shared experts and load balancing let Amazon Ergo run 55B of its 1.1T parameters per token, and why memory still scales with the full model. The post Mixture of Experts Explained: Why a 1.1T Model Only Uses 55B Parameters appeared firs
- [Google open‑source SpannerCG pour réduire de jusqu’à 50 % la consommation de tokens des agents de codage IA](https://news.google.com/rss/articles/CBMimwFBVV95cUxQS0RpVzd1bXpoY2NqZTA0ZVhQWFEyM2w2QWc2NEVqTExMRzVOV1Nzck90STB3eEJmU3p1NWo4RldFSHUzOW4ydXNhRzl3eW1zRnNQUmQtNERfbGpydzdzaEFWZ1FaSVBwZnNZYnl5aUd0SkE0UzFCelFmUEFkVXdJNkRFbktVblY0UlhiWWVQYTJjeUhhVVlxaGE1WQ?oc=5) — *MLQ.ai*, 19/12 19:53 · **7/10** (Google open‑source SpannerCG, réduit consommation tokens, très utile)
  *Titre original : Google open-sources SpannerCG to cut AI coding agent token use by up to 50%*
- [Google open‑source SpannerCG, affirme que les agents utilisent 50 % de tokens en moins](https://news.google.com/rss/articles/CBMikgFBVV95cUxNSHY3bzY2YkpPendfMDFEb1JtbHNMX2tQd1ZmcS1VN2pLUkR6UHVyYzRwYXk0OHl3NnpJOU51UG1YOXR2NjdwRXlzYW5nTVkwX0xoWFJ0SmlFVnRZX2Q5RldDdE5vUkVmcnoxRk5DWVVSZ0FWWWFkdmVPVFNzSTdud0NQZXZFZU5Ydi1GY0JTVkVSZw?oc=5) — *AI Weekly*, 19/12 19:29 · **7/10** (Rediffusion Google SpannerCG, confirme importance de la réduction de tokens)
  *Titre original : Google open-sources SpannerCG, says agents use 50% fewer tokens*
- [Google SpannerCG, l’outil open source qui réduit de jusqu’à 50 % la consommation de tokens des agents de codage](https://news.google.com/rss/articles/CBMiogFBVV95cUxPdXRRSU81ajdRZC1HNHd5ekZsZ0NCX1VKX056QzZrODZueDVTcVNBSGpReUFGQnlLckV2amx6OG1qU0k3d25NN3hDd25OSy1JemNObUVxaEJsUnBWTnFyZ0FVNVF4SXloa1kwWUt4U2xyVUEwU1JZOGpsNElManExeWhaSUt6V3dzSk9QUng5VXJlQkdheGprN3FkWDd4VWJyVmc?oc=5) — *Meteora Web*, 19/12 19:15 · **7/10** (Meteora Web reprend SpannerCG, montre large diffusion de l'outil)
  *Titre original : Google SpannerCG, the open source tool that cuts coding agent token use by up to 50%*
- [Qwen3.8 Flash d’Alibaba surpasse Qwen4 Max et Claude Fable 5.1 au benchmark DualEntry Accounting AI](https://www.01net.it/alibabas-qwen3-8-flash-beats-qwen4-max-and-claude-fable-5-1-on-the-dualentry-accounting-ai-benchmark/) — *01net*, 19/12 16:07 · **6/10** (Benchmark Qwen vs Claude, données utiles pour choix de modèle)
  *Titre original : Alibaba’s Qwen3.8 Flash Beats Qwen4 Max and Claude Fable 5.1 on the DualEntry Accounting AI Benchmark*
  > NEW YORK--(BUSINESS WIRE)--Alibaba’s Qwen3.8 Flash scored 87.1% on the DualEntry Accounting AI Benchmark, getting 88 of 101 accounting tasks right and placing sixth among [37] leading AI models tested, level with DeepSeek’s V4.1 Flash 1214. Only five m... L'articolo Alibaba’s Qwen3.8 Flash Beats Qwe
- [Présentation de GLM 5.4 sur Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/introducing-glm-5-4-on-amazon-bedrock/) — *AWS Machine Learning*, 18/12 20:10 · **6/10** (GLM 5.4 sur Bedrock, nouvelle version LLM accessible)
  *Titre original : Introducing GLM 5.4 on Amazon Bedrock*
  > GLM 5.4, the latest flagship model from Z.ai, is now available on Amazon Bedrock. In this post, we show you how to try it on the Amazon Bedrock console, call it through APIs from Python, and connect it to OpenCode for AI-assisted coding.
- [Mistral lance Mistral 5 Nano et Flash, deux modèles à poids ouverts conçus pour les agents](https://www.blogdumoderateur.com/mistral-5-nano-flash-deux-modeles-open-weight/) — *Blog du Modérateur*, 18/12 10:10 · **6/10** (Mistral 5 Nano/Flash open‑weight, ciblés agents, nouveauté notable)
  *Titre original : Mistral lance Mistral 5 Nano et Flash, deux modèles open weight pensés pour les agents*
  > Le Français Mistral AI publie en préversion deux modèles à poids ouverts, entraînés avec NVIDIA. Le plus petit tourne sur un seul GPU.
- [Gemini Helium intégré à GitHub Copilot](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/) — *GitHub Changelog*, 18/12 19:58 · **6/10** (Gemini Helium intégré à Copilot, renforce offre coding IA)
  *Titre original : Gemini Helium in GitHub Copilot*
  > Google's Gemini Helium is now generally available in GitHub Copilot. Its intended use includes agentic coding, working through a task using a sequence of tool calls. Try it for tool-assisted, multist… The post Gemini Helium in GitHub Copilot appeared first on The GitHub Blog .
- [Mistral 5 Flash 2026 : deux prix pour un même modèle, ce que paient les étudiants](https://dev.to/programmer_arnab_96fb057e/mistral-5-flash-2026-two-prices-for-one-model-what-students-pay-noi) — *dev.to*, 20/12 05:45 · **5/10** (Annonce modèle Mistral, mais peu de détails techniques)
  *Titre original : Mistral 5 Flash 2026: Two Prices for One Model, What Students Pay*
  > Mistral 5 Flash is an open-weight coding and reasoning model from Mistral, released in preview on December 17, 2026. Most students should call it through OpenRouter at $0.084 per million input tokens and $0.24 per million output tokens. The rule is simple: call it on OpenRouter, but budget at Mistra
- [Mistral 5 GGUF : quel fichier choisir selon la RAM](https://www.neoteo.com/es/mistral-5-gguf-que-archivo-elegir-segun-la-ram) — *NeoTeo*, 20/12 03:44 · **5/10** (Guide choix GGUF selon RAM, utile mais très niche)
  *Titre original : Mistral 5 GGUF: qué archivo elegir según la RAM*
  > Compara los siete GGUF de Mistral 5 Nano y Flash: tamaños, formatos y recomendaciones de DwarfStar para un Mac de 64 GB y un equipo de 128 GB.
- [Reconnaissance vocale arabe avec NVIDIA Nemotron 3.5 Transcribe : pourquoi la langue du prompt compte](https://huggingface.co/blog/nvidia/nemotron-transcribe-arabic-prompts) — *Hugging Face*, 18/12 06:00 · **5/10** (ASR arabe avec Nemotron, insight sur prompt language)
  *Titre original : Arabic ASR with NVIDIA Nemotron 3.5 Transcribe: Why the Prompt Language Matters*
- [OpenAI : Codex prend 16 fois plus de décisions de conception](https://news.google.com/rss/articles/CBMilwFBVV95cUxPdGZ2QTBGakJodlZJYmMtWm1JRkdhblN2MWZ1bEJJX3J1ZUExdmpNanBtN2RrQ2JBbDljY21reUhTUElTbHFhUlUwUnBUMlQ3WGJOVVpZOFRocXpiQ3drTTlqRzRhN0pPTUd4c2xWaWtoZjlmUXJZdHRXMzIxN3FOd3lLRnF2djdyTkNVWWhwZFM0cTRrdVNr?oc=5) — *Brief IA*, 19/12 20:05 · **4/10** (OpenAI Codex décisions design, plus marketing que nouveauté)
  *Titre original : OpenAI: Codex Makes 16 Times More Design Decisions*

## Agents IA et assistance au codage (22)

Une série d’annonces porte sur des agents capables de coder ou d’assister les développeurs : Gemini Helium, Perplexity AI Coding Agent, Muse Glimmer, Copilot évolué, ainsi que des projets d’intégration d’agents dans des plateformes.

- [Un ingénieur a reconstruit la revue de code autour de ses pannes d’IA. Voici pourquoi c’est important pour les reviewers](https://thenewstack.io/ai-code-review-rubric-2/) — *The New Stack*, 19/12 17:30 · **8/10** (Reconstruction revue code autour d'IA, retours d'expérience concrets)
  *Titre original : One engineer just rebuilt code review around his AI outages. Here’s why it matters for reviewers.*
  > When AI writes most of the syntax, the scarce skill on an engineering team changes. Producing a working endpoint is The post One engineer just rebuilt code review around his AI outages. Here’s why it matters for reviewers. appeared first on The New Stack .
- [OpenAI lance Skydive pour permettre à ChatGPT de contrôler des ordinateurs via vidéo en direct](https://the-decoder.com/openai-launches-skydive-to-let-chatgpt-control-computers-via-live-video/) — *The Decoder*, 19/12 15:30 · **8/10** (OpenAI Skydive contrôle vidéo en temps réel, forte nouveauté)
  *Titre original : OpenAI launches Skydive to let ChatGPT control computers via live video*
  > With Skydive, OpenAI is bringing much faster computer control to the ChatGPT macOS and Windows apps. Instead of working from individual screenshots, the AI now processes a live video feed of the screen. Pro users in Europe, however, are locked out at launch. The article OpenAI launches Skydive to le
- [GitHub Copilot sépare les instructions personnalisées et les configurations d’agents en quatre couches](https://news.google.com/rss/articles/CBMi_AFBVV95cUxPX3VpVEJJNkxveGZDaWxUQlFzQXdZQ29yUmc5SmhRNkFxdGVhajhWZUpJTUtUUENTdDNRYlV5M3RWSXVud0U2TTYzcVlTREtISDVPaV9HYXZTXzgyZVN4bFVzd0pndXUtZ2ZKVGxZM3BScGdTa19GQ2ZaM3JUdkNnd2ZtaWI1M2NXbjMyWjFpZHZMUWZSNHV0N3ZCdDk3dlQybi1fUmcyejB5a2NsSkYwZVJPTU5weUtrS3lJU3JtQUZqUXh1cjFyNHVsMjBMaDhpNXhqc2pFVDVScDdOdVV6V2JfZWZiNHpuUzJnaENabUY0UnZ3Q21ZWVh1dXHSAcYBQVVfeXFMTVNxTTk0eTZYSWZVMnlKUVpEUmdDaDBqOVpTNVd6enlrVU5lR1gzQ3NkelJ3bEEzTlhlRlZUa1J0TWMya1dBS3JOU2tMVVpYZTBRWFdZcFVaQkZTRWs0eVdhVlRNdVpZcFFxdndUSUE4RjFyWGpRWkpXQ1ltZDR3Q25QQ0lkLUIyNFlDRXJMcGZyeWpfVjFYWk5iUEFvd1RDRVhMZ2RheVdvN1I5dTl2SVhNWHVNc3Q1V2wxd3pPVDdfUXZvb1N3?oc=5) — *TechGig*, 20/12 01:04 · **7/10** (GitHub Copilot sépare instructions et agents, améliore flexibilité)
  *Titre original : GitHub Copilot splits custom instructions and agent configurations across four layers*
- [La réponse de votre agent était erronée. Tous les tableaux de bord affichaient du vert.](https://thenewstack.io/ai-agent-observability-decisions/) — *The New Stack*, 19/12 16:30 · **7/10** (Analyse tableau de bord IA erroné, leçon pour monitoring)
  *Titre original : Your agent’s answer was wrong. Every dashboard showed green.*
  > Your agent answers a question. The answer is wrong. Every dashboard shows green. By every traditional measure, it worked. The The post Your agent’s answer was wrong. Every dashboard showed green. appeared first on The New Stack .
- [Google déploie l’agent Gemini pour les entreprises du monde entier](https://itbrief.com.au/story/google-rolls-out-gemini-agent-for-businesses-worldwide) — *IT Brief Australia*, 18/12 20:49 · **7/10** (Google Gemini agent entreprise, déploiement large)
  *Titre original : Google rolls out Gemini agent for businesses worldwide*
  > The new rollout lets businesses automate multi-step work across Workspace, Slack and other tools, with stronger controls for IT teams.
- [Meta publie Muse Glimmer 1.5 pour le codage IA local](https://news.google.com/rss/articles/CBMijAFBVV95cUxQVW9GSm12SmpjWjFHTkdaZlkwNmxsQmc3Y0Noa21jOFI3LUo3TlpxUlZXUWNPX0hqS0NITEpjRDgtX1RZdFdST0FLTkh2ZWJOcXFDRjdkMXdyY3lIazJiV1pRQUljNll6X0hPYTdpUVI5WEgtX3NuNVVoRV9RV0ZzdHMybFd5a3NHRFJJYg?oc=5) — *The Defiant*, 20/12 01:14 · **6/10** (Meta Muse Glimmer 1.5 pour IA locale, nouvelle version exploitable)
  *Titre original : Meta Releases Muse Glimmer 1.5 for Local AI Coding*
- [Perplexity lance un agent de codage IA pour Mac [Vidéo]](https://www.iclarified.com/104625/perplexity-launches-ai-coding-agent-for-mac-video) — *iClarified*, 19/12 23:07 · **6/10** (Perplexity agent de codage Mac, ajout pratique pour développeurs)
  *Titre original : Perplexity Launches AI Coding Agent for Mac [Video]*
  > Perplexity for Engineering can switch AI models mid-task, run jobs across multiple machines, and import Codex and Claude Code setups on Mac.
- [Tests de résistance à la dépréciation du modèle GitHub Copilot : flux de travail IA codés en dur et pipelines DevSecOps + Vidéo](https://news.google.com/rss/articles/CBMiO0FVX3lxTE1WODE5dWFONldudUc3V3B6U2VZa3NEeEU5OGMwSUVFVHlZZzVqX1V0RzlwY2kwSGxNQUc4?oc=5) — *Howl.link*, 19/12 21:13 · **6/10** (Stress‑test dépréciation Copilot, utile pour pipelines DevSecOps)
  *Titre original : GitHub Copilot Model Deprecation Stress-Tests Hardcoded AI Workflows and DevSecOps Pipelines + Video*
- [Inworld AI publie Realtime STT‑1.5 : reconnaissance vocale à 58 ms pour 0,10 $ de l’heure](https://www.marktechpost.com/2026/12/19/inworld-realtime-stt-1-5-speech-to-text/) — *MarkTechPost*, 19/12 19:34 · **6/10** (Inworld STT‑1.5 temps réel, tarif attractif, impact voix IA)
  *Titre original : Inworld AI Releases Realtime STT-1.5: 58 ms Speech-to-Text at $0.10 an Hour*
  > Inworld AI released Realtime STT-1.5, a streaming speech-to-text model for voice agents. It cuts conversational English errors 34%, adds SAVA turn detection, and costs $0.10 per audio hour on every plan. The post Inworld AI Releases Realtime STT-1.5: 58 ms Speech-to-Text at $0.10 an Hour appeared fi
- [Agentic Mail : Teamily AI réinvente l’email pour la collaboration multi‑utilisateurs et multi‑agents en entreprise](https://www.01net.it/agentic-mail-teamily-ai-reinvents-email-for-multi-user-multi-agent-collaboration-in-business/) — *01net*, 19/12 06:00 · **6/10** (Agentic Mail réinvente email collaboratif, application métier)
  *Titre original : Agentic Mail: Teamily AI Reinvents Email for Multi-User, Multi-Agent Collaboration in Business*
  > Agent mail gives an AI agent an inbox. Agentic Mail puts an entire human-agent team behind it, turning everyday emails into conversations, decisions and completed work.PALO ALTO, Calif.--(BUSINESS WIRE)--Giving an AI agent an email address is easy. Get... L'articolo Agentic Mail: Teamily AI Reinvent
- [Meta publie Muse Realtime Voice : modèle speech‑to‑speech à 0,02 $ la minute](https://www.marktechpost.com/2026/12/18/meta-muse-realtime-voice-speech-to-speech/) — *MarkTechPost*, 19/12 02:33 · **6/10** (Meta Muse Realtime Voice tarif, nouvelle offre voix‑à‑voix)
  *Titre original : Meta Releases Muse Realtime Voice: Speech-to-Speech Model at $0.02 per Minute*
  > Meta has released Muse Realtime Voice, a speech-to-speech model on the Meta Model API. It talks while a Muse model or your own agent works in the background, costs $0.02 per minute, and scores 87 on the AA index. The post Meta Releases Muse Realtime Voice: Speech-to-Speech Model at $0.02 per Minute 
- [Le nouvel agent de Perplexity collabore avec un ensemble de modèles](https://www.theregister.com/ai-and-ml/2026/12/18/perplexitys-new-agent-collaborates-with-a-medley-of-models/5317816) — *The Register*, 18/12 22:24 · **6/10** (Perplexity agent multi‑modèles, améliore capacités collaboratives)
  *Titre original : Perplexity's new agent collaborates with a medley of models*
  > Perplexity for Engineering adds to its namesake company's confusing product lineup
- [Modèles GitHub Copilot dépréciés le 18 décembre 2026](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/) — *GitHub Changelog*, 18/12 20:18 · **6/10** (Dépréciation Copilot modèles, impact direct sur utilisateurs)
  *Titre original : GitHub Copilot models deprecated on December 18, 2026*
  > As of today, December 18, 2026, we have deprecated the following models across all GitHub Copilot experiences (including Copilot Chat, inline edits, ask and agent modes, and code completions). The post GitHub Copilot models deprecated on December 18, 2026 appeared first on The GitHub Blog .
- [Robinhood connecte des agents IA à son serveur de trading MCP](https://www.tokenpost.com/news/technology/78948) — *TOKENPOST*, 20/12 01:24 · **5/10** (Intégration agents IA dans Robinhood, intéressant pour fintech)
  *Titre original : Robinhood Connects AI Agents to Its Trading MCP Server*
  > Agents can research assets, analyze portfolios and propose or execute trades. More than 250,000 customers have opened agent trading accounts since the service launched in May.
- [Fonctionnalité « Vibe Coding » à venir sur les téléphones Samsung, permettant aux non‑programmeurs de créer leurs propres applications](https://news.google.com/rss/articles/CBMie0FVX3lxTFBVNGRXZC11ZmhFTm42aTVvRnlVaE1rbDBpMHlsWDduMkVHTmkydS1wQ0cwRnNhNWZHZjNXeHloZWhzcDN5WlBWY241Z3NuV0sxVF9xQ1l2aDFBRVl6UWlseVlCQzc2Y3JpazBLWk9hNS03aTJxTjd6ZzdfVQ?oc=5) — *TechPana*, 19/12 22:29 · **5/10** (Vibe Coding sur Samsung, cible grand public non‑codeurs)
  *Titre original : ‘Vibe Coding’ feature coming to Samsung phones, allowing even non-coders to create their own apps*
- [Perplexity apporte les projets Codex et Claude Code sur Mac](https://news.google.com/rss/articles/CBMimAFBVV95cUxQTUZXU25qRWdHM2E0ZC1kUDc1RVJTWlU4b1V3bmpFUUdyZWtvaUFnT2NORVo4QUV4ZnotWjV2eVNNNjRVbEwyYUhtS0tCQndsWHpuRk5jbE9xdHprZlRUOGtFTzhvQ1FjQ2djRlByYUUydXdORFI1V2Zjdi1jTU1pSF9oRlYtYjgtZGhFdVd5M0t0YXA0WWF3eg?oc=5) — *Brief IA*, 19/12 19:04 · **5/10** (Perplexity porte Codex/Claude sur Mac, fonctionnalité pratique)
  *Titre original : Perplexity Brings Codex and Claude Code Projects to Mac*
- [Perplexity pour Mac peut désormais importer votre configuration Codex et Claude Code](https://9to5mac.com/2026/12/19/perplexity-for-mac-import-codex-claude-code/) — *9to5Mac*, 19/12 18:55 · **5/10** (9to5Mac détaille import Codex/Claude, intérêt limité aux Mac users)
  *Titre original : Perplexity for Mac can now import your Codex and Claude Code setup*
  > Perplexity for Mac can import projects and skills from Codex and Claude Code. Here’s what comes over and what stays behind.
- [Muse Glimmer 1.5 disponible sur AI Gateway](https://vercel.com/changelog/muse-glimmer-1-5-now-available-on-ai-gateway) — *Vercel*, 19/12 01:00 · **5/10** (Muse Glimmer 1.5 sur AI Gateway, diffusion mais peu de nouveauté)
  *Titre original : Muse Glimmer 1.5 now available on AI Gateway*
- [Smartsheet lance des plugins qui intègrent le cycle complet du marketing et les actifs approuvés dans ChatGPT pour le marketing](https://www.01net.it/smartsheet-launches-plugins-that-bring-the-full-marketing-lifecycle-and-approved-assets-into-chatgpt-for-marketing/) — *01net*, 18/12 23:00 · **5/10** (Smartsheet plugins ChatGPT marketing, intégration pratique)
  *Titre original : Smartsheet Launches Plugins That Bring the Full Marketing Lifecycle and Approved Assets into ChatGPT for Marketing*
  > Marketers can run work across the full marketing lifecycle from Smartsheet and Brandfolder in ChatGPT, with no switching between tools so nothing drifts from the plan or the brandBELLEVUE, Wash.--(BUSINESS WIRE)--Smartsheet, the AI-powered enterprise ... L'articolo Smartsheet Launches Plugins That B
- [Des modèles à poids ouverts aussi performants que les LLM de pointe pour diagnostiquer les pannes](https://www.theregister.com/ai-and-ml/2026/12/18/open-weight-models-as-good-as-frontier-llms-for-diagnosing-outages/5317820) — *The Register*, 18/12 21:47 · **5/10** (Modèles open‑weight pour diagnostics, pertinence technique)
  *Titre original : Open-weight models as good as frontier LLMs for diagnosing outages*
  > Turns out LLMs are far better at pinning down problems when the clues are already in context
- [Alphabet (GOOGL) lance Gemini Helium pour pousser davantage le codage IA](https://news.google.com/rss/articles/CBMiwwFBVV95cUxOQnFnV0s3YlJYdW1PSVlIWGV2VGkydllOQlJDVWIyMWRzTDNlYV9wUVlnWXh4bzdVOVR2WHFLVWxOa2JnTk90VVFkN0FzZ2hING5EeXh0c2xhQ0pxZWR3SHZFeHFPeEZYNjkzUm9yNE9SNXB2MnNsSnpBT2E4Q2FkRXNXQjI2NGN6RldaWDAwRXI4aEY4TnJoVzZYUlNQd0ZIZ0UtYUwwQ3hqZDVaVUJfVmNxVTRhZFRXa19mSnBkdkJ6eVXSAcgBQVVfeXFMT2taLTA4UjB5QlRTYWRCclZDU3RCbTlWeXNhQUpUTGJnalc0b3p2RTRpZEQ1Z0hFZmYtbDMwY21hbjY5OVdiSFlsVnRNYjU1NEswNkxqVGVZX0U4aXc3OUlCekVuc1B3c3ltd1hOREV3ZXRUYXE5U0lua1V6MnRkOXpXd0FKLUxaT2pLRG5yQUlNZWVwQWVjMFgyU1lNSXc1RjlVN0c1SC1WMHc0R0d2T2lzY1F3REhhUjkzejNwbFBVcE9vOTFtZ04?oc=5) — *Simply Wall St*, 20/12 03:10 · **4/10** (Lancement Gemini Helium, davantage marketing que fonctionnalité concrète)
  *Titre original : Alphabet (GOOGL) Launches Gemini Helium To Push Harder Into AI Coding*
- [Zenity ajoute une chambre de détonation pour sécuriser les agents IA](https://itbrief.com.au/story/zenity-adds-detonation-chamber-to-secure-ai-agents) — *IT Brief Australia*, 18/12 20:45 · **4/10** (Zenity sécurise agents IA, fonctionnalité de niche)
  *Titre original : Zenity adds detonation chamber to secure AI agents*
  > Security teams may now catch harmful AI agent behaviour that slips past static scans, as Zenity adds isolated testing and tighter package controls.

## Langages et frameworks de vérification / optimisation du code IA (4)

Plusieurs publications présentent des langages ou des outils dédiés à la vérification formelle ou à l’optimisation des appels d’IA, comme Rattle, Rust‑blender‑mcp, ParaTTT ou SpannerCG.

- [Anthropic a créé un langage de programmation pour vérifier le code généré par l’IA — mais il y a un piège](https://thenewstack.io/anthropic-rattle-verified-language/) — *The New Stack*, 19/12 16:30 · **8/10** (Anthropic crée langage de vérification code, avancée majeure)
  *Titre original : Anthropic built a programming language to verify AI-generated code — but there’s a catch*
  > Anthropic has released Rattle, a Rust-like programming language that incorporates formal verification into the build process, potentially changing how engineering The post Anthropic built a programming language to verify AI-generated code — but there’s a catch appeared first on The New Stack .
- [Anthropic développe Rattle, un langage inspiré de Rust qui vérifie formellement le code jusqu’au niveau machine](https://the-decoder.com/anthropic-built-rattle-a-rust-inspired-language-that-formally-verifies-code-down-to-machine-level/) — *The Decoder*, 19/12 15:17 · **8/10** (Anthropic Rattle vérification bas‑niveau, impact technique important)
  *Titre original : Anthropic built Rattle, a Rust-inspired language that formally verifies code down to machine level*
  > Anthropic has released Rattle, a Rust-inspired programming language designed to formally verify correctness all the way down to machine code. The research project targets a future where AI models write most of the code and its safety needs to be provable. Rattle is explicitly not intended for produc
- [ParaTTT de Liquid AI s’entraîne 7,3 fois plus vite que TTT‑MLP avec un rappel plus fort](https://www.marktechpost.com/2026/12/19/liquid-ai-parattt-parallel-test-time-training/) — *MarkTechPost*, 19/12 10:26 · **6/10** (Liquid AI ParaTTT accélère entraînement, amélioration performance)
  *Titre original : Liquid AI’s ParaTTT Trains 7.3× Faster Than TTT-MLP With Stronger Recall*
  > Liquid AI released ParaTTT, a method that parallelizes test-time training layers with deep MLP memories. Its 340M model trains 7.3× faster than TTT-MLP and beats Gated DeltaNet and Mamba-2 on SWDE and FDA document extraction. The post Liquid AI’s ParaTTT Trains 7.3× Faster Than TTT-MLP With Stronger
- [rust-blender-mcp : serveur Rust Blender MCP promettant des appels d’outils 20 à 30 fois plus rapides, vérifié](https://explainx.ai/blog/rust-blender-mcp-github-trending-20x-30x-faster-tool-calls-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 20/12 01:00 · **5/10** (Rust Blender MCP claim de vitesse, besoin de validation indépendante)
  *Titre original : rust-blender-mcp: A Rust Blender MCP Server Claiming 20x to 30x Faster Tool Calls, Checked*
  > rust-blender-mcp is an Apache-2.0 Rust MCP server for Blender with 21 typed tools and transactional edits; its own benchmark rows range from 2x to 212x, so no single speedup figure describes it.

## Intégrations et plateformes spécialisées (3)

Des plateformes ciblées sont lancées ou enrichies pour faciliter le développement IA : Resquad AI (vibe coding), Samsung Vibe Coding, Smartsheet plugins pour ChatGPT, HeyGen Identity Vault, ainsi que des solutions de voix et de transcription.

- [Resquad AI lance une plateforme de codage « vibe » prioritaire pour l’arabe](https://www.wamda.com/2026/12/resquad-ai-launches-arabic-vibe-coding-platform) — *Wamda*, 20/12 00:39 · **5/10** (Resquad AI plateforme arabe, première du genre, potentiel local)
  *Titre original : Resquad AI launches Arabic-first vibe coding platform*
  > Resquad AI, a technology marketplace connecting businesses with pre-vetted software engineering teams, today announced the launch of Idea to Market, an Arabic-first vibe coding platform designed to ...
- [HeyGen Identity Vault](https://www.producthunt.com/products/heygen) — *Product Hunt*, 18/12 15:53 · **3/10** (HeyGen Identity Vault, produit promotionnel sans lien code IA)
  *Titre original : HeyGen Identity Vault*
  > Protect your likeness from unauthorized AI avatar creation Discussion | Link
- [datasette-import-from-url 0.1a1](https://simonwillison.net/2026/Dec/18/datasette-import-from-url/) — *Simon Willison*, 18/12 20:58 · **3/10** (Mise à jour datasette‑import, amélioration mineure)
  *Titre original : datasette-import-from-url 0.1a1*
  > Release: datasette-import-from-url 0.1a1 The other of the two new plugins demonstrated in today's advent video . Tags: datasette

## Analyse de coûts et accessibilité des APIs IA (1)

Plusieurs titres traitent du coût d’utilisation des APIs (Claude, Claude API, OpenAI vs Claude, etc.) et de la mise à disposition de modèles à moindre prix pour les étudiants ou les développeurs.

- [Définir des objectifs numériques dans les recommandations d’inférence AI d’Amazon SageMaker](https://aws.amazon.com/blogs/machine-learning/set-numeric-targets-in-amazon-sagemaker-ai-inference-recommendations/) — *AWS Machine Learning*, 18/12 19:44 · **5/10** (Cibles numériques SageMaker, améliore recommandations inference)
  *Titre original : Set numeric targets in Amazon SageMaker AI inference recommendations*
  > Amazon SageMaker AI inference recommendations now support numeric performance targets. Instead of optimizing toward a direction such as lowest cost or lowest latency, you set the exact latency, throughput, or cost number your application needs, and get ranked, deployment-ready recommendations marked

## Autres articles (7)

- [Examens d'accès utilisateur avec des agents IA : ce que vérifie réellement un auditeur](https://dev.to/fluxforceai/user-access-reviews-with-ai-agents-what-an-auditor-actually-checks-537e) — *dev.to*, 20/12 05:47 · **6/10** (Nouvel usage d'agents IA pour audits, intéressant mais peu d'impact immédiat)
  *Titre original : User Access Reviews with AI Agents: What an Auditor Actually Checks*
  > A user access review that nobody can replay proves only that someone clicked approve. Every recurring access review is supposed to confirm, account by account, that each person's, service account's, or AI agent's access is still needed and goes no further than the job requires. Yet in practice, many
- [NVIDIA publie NOCA pour placer le contrôle des agents d’utilisation d’ordinateur en dehors du modèle](https://superpowerdaily.com/posts/nvidia-releases-noca-to-put-computer-use-agent-controls-outside-the-model) — *Superpower Daily*, 20/12 00:22 · **6/10** (NVIDIA NOCA pour contrôle agent hors modèle, avancée technique)
  *Titre original : NVIDIA releases NOCA to put computer-use agent controls outside the model*
  > NOCA adds checks around computer-use agents, but target-account permissions still matter—and NVIDIA’s security-containment experiments remain ongoing.
- [Apple développe des agents IA Siri fonctionnant sur votre iPhone](https://news.lavx.hu/article/apple-is-building-siri-ai-agents-to-run-on-your-iphone) — *news.lavx.hu*, 19/12 23:30 · **6/10** (Apple développe agents Siri on‑device, impact grand public)
  *Titre original : Apple is building Siri AI agents to run on your iPhone*
  > A new Apple job listing says the Siri team is building the next generation of agents and deploying them at the largest customer scale in the world. The work spans training large language models to complete tasks and making those models fast enough to run on devices like the iPhone.
- [Les systèmes IA multi‑agents succombent à la bureaucratie et à la mentalité de troupeau, selon une étude](https://the-decoder.com/multi-agent-ai-systems-fall-prey-to-bureaucracy-and-herd-mentality-study-shows/) — *The Decoder*, 19/12 13:48 · **6/10** (Étude bureaucratie multi‑agents, éclairage sur limites systémiques)
  *Titre original : Multi-agent AI systems fall prey to bureaucracy and herd mentality, study shows*
  > Groups of AI agents can fall prey to familiar human coordination problems, from overusing shared resources to letting bureaucracy spiral out of control and following the herd. At Anthropic, thousands of Claude agents exhausted a shared GitHub API quota for 31 percent of one day. Clear rules helped, 
- [SSHush – un agent SSH conscient des politiques](https://sshu.sh/) — *Hacker News*, 19/12 23:27 · **5/10** (SSHush agent politique, outil de sécurité spécialisé)
  *Titre original : SSHush – a policy-aware SSH agent*
  > Article URL: https://sshu.sh/ Comments URL: https://news.ycombinator.com/item?id=50970919 Points: 45 # Comments: 13
- [10 fois plus de données réduisent le plancher des hallucinations IA simulées de seulement 34 % à 54 %](https://towardsdatascience.com/10x-more-data-cut-a-simulated-ai-hallucination-floor-by-just-34-to-54/) — *Towards Data Science*, 19/12 14:00 · **5/10** (Étude réduction hallucinations avec plus de données, intérêt modéré)
  *Titre original : 10x More Data Cut a Simulated AI Hallucination Floor by Just 34% to 54%*
  > On a simulated birthday-recall test, standard 0/1 grading scored both near 90%, while a -1 penalty for wrong answers ranked the abstaining model first. The post 10x More Data Cut a Simulated AI Hallucination Floor by Just 34% to 54% appeared first on Towards Data Science .
- [Rechercher des portails de données ouverts et importer les données dans Datasette (Datasette Advent Day 18)](https://simonwillison.net/2026/Dec/18/search-open-data-portals/) — *Simon Willison*, 18/12 22:31 · **4/10** (Tutorial import données open data, utile mais hors IA coding)
  *Titre original : Search open data portals and import data into Datasette (Datasette Advent Day 18)*
  > Search open data portals and import data into Datasette (Datasette Advent Day 18) Two new plugins for Datasette Advent today: datasette-import-from-url provides a UI for pasting in a URL to CSV, TSV, and JSON data to import into a table datasette-open-data-search searches Socrata government open dat

## Vidéos à regarder (10)

- [How AI Agents Work | Tool Calling, MCP and SWE-bench](https://www.youtube.com/watch?v=llar9bTziKs) — *CSE-AI&ML*, 20/12 05:23
  > Explication du fonctionnement des agents IA, de l’appel d’outils, du protocole MCP et de l’évaluation SWE‑bench pour résoudre des problèmes réels d’ingénierie logicielle.
- [You can just talk to Claude Code now 🎙️](https://www.youtube.com/watch?v=pXNSxGHfiCQ) — *Deon Does Research*, 20/12 04:35
  > Présentation de la nouvelle fonctionnalité qui permet de parler directement à Claude Code, d’énoncer une demande de programmation et d’obtenir une réponse vocale de l’IA.
- [260 Tools, 290K Characters: How MCP Plugs Into AI's Hands | Inside AI Agents #EP32_I](https://www.youtube.com/watch?v=V-OB2QzJm6k) — *Kevin Yang 在家練功, 發揮極客理念 Geek Ethos / The Geek Way*, 20/12 03:51
  > Démonstration du branchement d’un serveur MCP à une IA, offrant 260 outils dont les descriptions totalisent près de 290 000 caractères, illustrant l’extension massive des capacités d’un agent.
- [Why Do AI Agents Need MCP When They Already Have Tools? #MCP #ModelContextProtocol #AIAgents](https://www.youtube.com/watch?v=RGLiOl1SHGI) — *SriharshAI Labs*, 20/12 02:00
  > Analyse de la nécessité du protocole MCP pour les agents IA, même lorsqu’ils disposent déjà de divers outils d’appel d’API, bases de données et fonctions.
- [Your AI Coding Agent Wastes 90% of Your Tokens — Fix It With ONE SKILL.md #aicoding #mcp](https://www.youtube.com/watch?v=G5UTeLQFZ-o) — *Radio AI*, 20/12 00:58
  > Description d’un « SKILL.md » qui permet de réduire jusqu’à 90 % la consommation de tokens d’un agent de codage IA, avec suivi local des économies.
- [AI Agents Full Course: Tools, MCP, Memory, Evaluation & Production (Google's 5 Whitepapers)](https://www.youtube.com/watch?v=K2fiYSnU_L0) — *Built By Evolution*, 20/12 00:00
  > Cours complet de 25 minutes sur les agents IA couvrant outils, MCP, mémoire, évaluation et mise en production, basé sur les cinq livres blancs de Google.
- [MCP Server and AI Agents Explained in 60 Seconds](https://www.youtube.com/watch?v=FxHsQUmStN0) — *Introvert Programming*, 19/12 19:30
  > Explication en 60 secondes du serveur MCP et de son rôle essentiel pour fournir aux agents IA une liste concise d’outils plutôt qu’une base de données brute.
- [Build and Deploy an AI Agent With LangChain (From Scratch)](https://www.youtube.com/watch?v=FZRo8OPdM7k) — *Neural Pathways Academy*, 19/12 17:12
  > Tutoriel montrant comment construire et déployer un agent IA avec LangChain, depuis le code Python jusqu’à l’hébergement sur LangSmith ou Google Cloud.
- [Can You Expose an AI Agent as an MCP Tool?](https://www.youtube.com/watch?v=y3JzF0q8gLw) — *Manifold AI Learning*, 19/12 16:30
  > Leçon sur la manière d’exposer un agent IA en tant qu’outil MCP, en choisissant l’abstraction adaptée à la tâche à accomplir.
- [MCP server and AI agents explained: tools, not your database](https://www.youtube.com/watch?v=mnkiXgxmhYA) — *Shane Burkhart*, 19/12 14:32
  > Explication du serveur MCP qui fournit aux agents IA une liste d’outils nommés plutôt qu’un accès direct à une base de données, clarifiant le rôle du MCP.

## Podcasts à écouter (10)

- [Defining Autonomous Workflows in Enterprise—Agentic AI and AI Agents Reimagine Business Through Artificial Intelligence](https://podcasts.apple.com/us/podcast/defining-autonomous-workflows-in-enterprise-agentic/id6846779639?i=1000808473349&uo=4) — *The Agentic AI for Business Podcast: AI Agents, Business Automation, Autonomous Workflows, Multi-Agent Systems, Enterprise AI*, 20/12 05:50
  > Définit les flux de travail autonomes en entreprise et explique comment gouverner les agents IA et l’IA agentique au sein des processus métiers.
- [Updating Agents Responsibly — The Critical Role of Agentic AI and AI Agents in Business Operations Under Artificial Intelligence Governance](https://podcasts.apple.com/us/podcast/updating-agents-responsibly-the-critical-role-of/id6846779639?i=1000808473164&uo=4) — *The Agentic AI for Business Podcast: AI Agents, Business Automation, Autonomous Workflows, Multi-Agent Systems, Enterprise AI*, 20/12 05:43
  > Présente les bonnes pratiques pour mettre à jour les agents IA de façon responsable tout en respectant la gouvernance, l’intégrité des données et la conformité.
- [Observability, Memory & Money for AI Agents — Logging, Loop Control and Cost Governance in Agentic AI Engineering](https://podcasts.apple.com/us/podcast/observability-memory-money-for-ai-agents-logging-loop/id6846525037?i=1000808467016&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 20/12 04:32
  > Analyse la journalisation, le contrôle des boucles et la gouvernance des coûts pour garantir la fiabilité des agents IA autonomes.
- [Reasoning in AI Agents: Why Deliberation Fuels the Debate Over Agentic AI Progress](https://podcasts.apple.com/us/podcast/reasoning-in-ai-agents-why-deliberation-fuels-the/id6846525037?i=1000808417613&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 19/12 18:09
  > Explique pourquoi le raisonnement et la délibération des agents IA sont au cœur du débat sur les progrès de l’IA agentique et de l’AGI.
- [The Measurement Maze of AGI — How Benchmark Scores Shape Our Path to Artificial General Intelligence](https://podcasts.apple.com/us/podcast/the-measurement-maze-of-agi-how-benchmark-scores/id6847828520?i=1000808473222&uo=4) — *The AGI Podcast: Artificial General Intelligence, AI Agents, Large Language Models, Machine Learning, AI Safety, and Superint*, 20/12 05:42
  > Examine comment les scores de benchmark peuvent induire en erreur sur les avancées vers l’intelligence générale artificielle.
- [Agency in the Age of Automation: How Delegating to an AGI Affects Our Sense of Control with Artificial General Intelligence](https://podcasts.apple.com/us/podcast/agency-in-the-age-of-automation-how-delegating-to/id6847828520?i=1000808466908&uo=4) — *The AGI Podcast: Artificial General Intelligence, AI Agents, Large Language Models, Machine Learning, AI Safety, and Superint*, 20/12 04:27
  > Explore l’impact de la délégation aux AGI sur le sentiment de contrôle personnel, en abordant les risques d’automatisation et d’alignement.
- [Automate Data Analysis with AI: No Code CSV to Reports in Minutes (n8n + Claude + Hostinger)](https://podcasts.apple.com/us/podcast/automate-data-analysis-with-ai-no-code-csv-to-reports/id6844158038?i=1000806212725&uo=4) — *Derek Cheung | AI Agents Automation*, 20/12 05:30
  > Montre comment automatiser l’analyse de données sans code en transformant un CSV en rapports grâce à n8n, Claude et Hostinger.
- [How to Give OpenClaw Permanent Memory with Supabase](https://podcasts.apple.com/us/podcast/how-to-give-openclaw-permanent-memory-with-supabase/id6844158038?i=1000806212628&uo=4) — *Derek Cheung | AI Agents Automation*, 20/12 05:00
  > Décrit comment donner une mémoire permanente à OpenClaw en utilisant Supabase pour stocker les états des agents IA.
- [API Series #2 - Building an API with Flask in Python](https://podcasts.apple.com/us/podcast/api-series-2-building-an-api-with-flask-in-python/id6826123216?i=1000801199044&uo=4) — *James Briggs: Building AI Apps and Agents*, 20/12 05:00
  > Guide la création d’une API Flask en Python, utile pour développer des applications et des agents IA.
- [Flowise AI Tutorial #5 - Deploying to Render](https://podcasts.apple.com/us/podcast/flowise-ai-tutorial-5-deploying-to-render/id6826121800?i=1000798253829&uo=4) — *Leon van Zyl: Build With AI Agents*, 20/12 00:37
  > Tutoriel Flowise AI : déploiement d’un flux d’automatisation sur Render, illustrant l’utilisation d’outils IA low‑code.

## Écartés comme hors sujet (64)

- [Dev News Digest: 20 Dec 2026, 06:00](https://dev.to/magnus_ferm/dev-news-digest-20-dec-2026-0600-2le7) — *dev.to*, 20/12 05:47
  > A quick roundup of AI and developer news since the last digest. AI models & research OpenAI claims a proof of the Birch and Swinnerton-Dyer rank conjecture : An 896-page manuscript credited to OpenAI, with an accompanying Lean formalization, claims that for every elliptic curve over the rationals th
- [Rocket.new shutdown 31 December 2026: move your app](https://dev.to/israr-kundi/rocketnew-shutdown-31-december-2026-move-your-app-26a9) — *dev.to*, 20/12 05:47
  > Rocket.new shutdown 31 December 2026 is the last day you can reach your projects on the platform. After that date, accounts, projects and data become inaccessible, and websites hosted on Rocket go offline, including sites on your own custom domain. If your app or site lives on Rocket, you need your 
- [Apple Siri Team Job Listing Describes Next-Generation AI Agent](https://www.tokenpost.com/news/technology/78994) — *TOKENPOST*, 20/12 05:14
  > The role focuses on training models to understand requests and complete tasks while improving efficiency for on-device use.
- [Sony says support may leak PSN logins after YouTuber hack](https://news.lavx.hu/article/sony-says-support-may-leak-psn-logins-after-youtuber-hack) — *news.lavx.hu*, 20/12 05:00
  > British YouTuber SpawnPoiint had his PSN account taken over despite two-factor authentication and a passkey. Sony now says a support agent may have leaked secured login information.
- [Elad Gil Sees Three Tiers of AI Use Emerging by 2027](https://www.tokenpost.com/news/people/78986) — *TOKENPOST*, 20/12 04:24
  > The investor estimates 1% of people will adopt AI-native workflows, while 99% will use AI for familiar office tasks without fundamentally changing how they work.
- [Amodei: Anthropic optó por no ofrecer Mythos a todos o aplazarlo](https://www.neoteo.com/es/amodei-anthropic-opto-por-no-ofrecer-mythos-a-todos-o-aplazarlo) — *NeoTeo*, 20/12 04:00
  > Dario Amodei dijo que Anthropic no ofreció o aplazó la oferta comercial de Mythos para todos. El CVP define tres vías de acceso, usos y límites.
- [BleepingComputer informa de falsas soluciones con malware en GitHub](https://www.neoteo.com/es/bleepingcomputer-informa-de-falsas-soluciones-con-malware-en-github) — *NeoTeo*, 20/12 03:53
  > BleepingComputer atribuyó 50 comentarios a 36 cuentas. Claude Code fusionó un filtro que, según su descripción, aún no se había ejecutado en GitHub.
- [Antiguos empleados alegan fallos de seguridad en OpenAI y Anthropic](https://www.neoteo.com/es/antiguos-empleados-alegan-fallos-de-seguridad-en-openai-y-anthropic) — *NeoTeo*, 20/12 02:24
  > Cuatro estados demandaron a empresas de IA el 16 de diciembre de 2026. Antiguos empleados alegan cambios en Anthropic y fallos en pruebas de OpenAI.
- [Hayden Field links AI backlash to workers’ disrupted lives in year-end interview](https://superpowerdaily.com/posts/hayden-field-links-ai-backlash-to-workers-disrupted-lives-in-year-end-interview) — *Superpower Daily*, 20/12 02:13
  > Field describes employees afraid to raise concerns and workers facing job changes, while arguing that better AI tools still demand close scrutiny.
- [The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture) — *Hacker News*, 20/12 01:59
  > https://github.com/openai/math/tree/82134501e62799757b9ca899... Comments URL: https://news.ycombinator.com/item?id=50972208 Points: 139 # Comments: 113
- [Johor police invoke sedition law in inquiry into suspected AI video of regent](https://superpowerdaily.com/posts/johor-police-invoke-sedition-law-in-inquiry-into-suspected-ai-video-of-regent) — *Superpower Daily*, 20/12 01:58
  > The original Threads post was deleted, but a copy spread on X. Police are investigating under Malaysia’s sedition and communications laws.
- [Reid Hoffman Urges College Students to Learn to Use AI](https://www.tokenpost.com/news/people/78954) — *TOKENPOST*, 20/12 01:39
  > He said the skill could give students an edge over peers who do not use the technology, including aspiring mathematics researchers.
- [Lukas Schwab argues Claude API users overpay versus OpenAI on cost per task](https://news.lavx.hu/article/lukas-schwab-argues-claude-api-users-overpay-versus-openai-on-cost-per-task) — *news.lavx.hu*, 20/12 01:16
  > A Dec. 15, 2026 post on lukasschwab.me compares Anthropic, OpenAI, Google, Meta, DeepSeek, and others on the Artificial Analysis Intelligence Index and finds every Claude model except Fable 5.2 beaten on both cost and intelligence per task.
- [Fake bug fixes in OpenAI Codex and Claude Code GitHub issues push malware](https://news.google.com/rss/articles/CBMi-wFBVV95cUxOWlgyNmR0SU9IVGhUUFJEZnZkM2stRjVHVVZtTzE5WkVVMVhyWDkyWnJxZ1JpMEhWcDVPbWtfNi0yT2M0eHpUaG9PeXkyaFM0RzNKcEY4NHRKZXU3Q2I5Y1NYTzBRd0NuU3JZMVNkbUJHMUJuRDA5NXh6LXo5VUVYalU4RVlBUlFfTE9nbXJUcmZLSHpNMDBCdmo0b3hhd3FnTmJpRWd6ZS1QNkNabnV1emxTX0l6U3R0RXNwMDhma3ZXcUVYZGlHU0RhZm1wSzJsTEFqU2JkR1JFaHNQS3gzT1JKb21vUHd5c20yR2NIb2hZMEppUnltNVZvVdIBxAFBVV95cUxQdC1VVFJnNVdJdnV4cnB4TkZCUnZzaG1mNDhtcHYyR3JxQ0FkQ0RvLVJ3LWpoWnBkWVpWXzl6NDFHTE9DOHRHQWJlUUtPdHd0RFRNQTI5bXc4eFk0cHF1Rkd6cmNfUnlFQnBJRndVLV9iM2NwR0RhRlNaYmFCcjJaUC1QX0FMWDJOZmxCNTBIMW5wR3BXZmdrUmRzdDRsY3RUZ2x3bFZ0RHBSSHk3bU4wNkJQNnJlSnJWaUhTYjBfQzllQlVy?oc=5) — *TechGig*, 20/12 01:04
- [Dump Claude: The Cancel Claude Campaign Against Anthropic Research Limits, Claimed vs Verified](https://explainx.ai/blog/dumpclaude-cancel-claude-campaign-anthropic-ai-research-limits-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 20/12 01:00
  > dumpclaude.com lists seven grievances against Anthropic; the research-block policy and the June safeguard admission are confirmed by Anthropic, the piracy count by a court order, and other items need context.
- [MIT + NO CLAUDE: The License That Excludes Anthropic, and What Developers Say About It](https://explainx.ai/blog/mit-no-claude-license-mitnc-anthropic-excluded-github-hacker-news-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 20/12 01:00
  > MITNC-1.0 is an MIT-style license that excludes Anthropic and its crawlers. It answers Anthropic's December 18 research limits; it is source-available, untested in court, and not OSI open source.
- [OpenAI Posts Preprints Claiming the Birch and Swinnerton-Dyer Rank Conjecture: What Is Claimed and What Is Verified](https://explainx.ai/blog/openai-birch-swinnerton-dyer-rank-conjecture-preprints-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 20/12 01:00
  > OpenAI's math repo lists four December 19 preprints claiming the Birch and Swinnerton-Dyer rank conjecture over Q. The leading coefficient is left open and no referee has checked it.
- [How datasette.io (and the Datasette advent calendar) are built on top of Datasette (Advent Day 19)](https://simonwillison.net/2026/Dec/19/datasette-io/) — *Simon Willison*, 20/12 00:56
  > How datasette.io (and the Datasette advent calendar) are built on top of Datasette (Advent Day 19) A behind-the-scenes look at how datasette.io runs on top of Datasette, how the new Advent calendar works, and how the video transcript pages are constructed using MacWhisper and Claude Code. See also T
- [Play therapist warns AI toys risk children’s privacy, urges under-five ban](https://superpowerdaily.com/posts/play-therapist-warns-ai-toys-risk-children-s-privacy-urges-under-five-ban) — *Superpower Daily*, 20/12 00:12
  > An Australian marketplace listing pairs a teenage age recommendation with pictures of young children, while US restrictions leave this holiday season outside New York’s ban.
- [Don't pay Claude API rates](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) — *Hacker News*, 19/12 23:47
  > Article URL: https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html Comments URL: https://news.ycombinator.com/item?id=50971112 Points: 568 # Comments: 272
- [Tech's AI roller coaster rides into 2027 with chip curbs and credit risks](https://news.lavx.hu/article/tech-s-ai-roller-coaster-rides-into-2027-with-chip-curbs-and-credit-risks) — *news.lavx.hu*, 19/12 23:15
  > Chinese firms pledge domestic chips, SoftBank's credit risk doubles, and Claude resellers evade China bans as AI spending faces tougher 2027 scrutiny.
- [Comment on Top Posts August 8-14: Free AI for Beginners Course by Anonymous](https://www.kdnuggets.com/2022/08/top-posts-week-0808-0814.html#comment-187054) — *KDnuggets*, 19/12 23:07
  > Your point of view caught my eye and was very interesting. Thanks. I have a question for you.
- [Quoting Maciej Cegłowski](https://simonwillison.net/2026/Dec/19/maciej-ceglowski/) — *Simon Willison*, 19/12 22:53
  > There was a sharp divide between participants who used AI coding assistants in their work, and those who had only interacted with them in text. Anyone who wrote code or massaged data with AI help was completely persuaded that AI was a transformative technology, while participants in the humanities a
- [OpenAI researchers struggle to track key decisions made by Codex, internal survey finds](https://news.google.com/rss/articles/CBMi8gFBVV95cUxPc2JrRFRYNE1GSUJzN0Z3dzVEdGlPZnY0U0tDWHhCNFd0VnpIT29FcFpXRHV2R0xfaTFjNXp3UGxXblRGWjVyMEoyNFd0MDh3dUZiN2xqa3ZtV1hYNUFNcW92WEF5S21YQ2NrUFNZdW9mRHREdV9JRU5QZjdxZlpiQ2drUVRqX2pISlNqYndVczUwWXVHSnlTRm5kdkRlX0VibEFPZ3VNdlpDYWJPZkRzbDZmSE5NUjVpZGtlMXdnR3I5QkJYeHJ0czJjWmNvNlBLYWpDWktmajdsNHB5bUtZaWFzd1RCWG1MN0VUaHBlbzJ1QdIB9wFBVV95cUxNbjVBOVJHLUdBaUNFcTM5Wm1xWm1CVTlwbjBSMVc0MXhKTjZEN3RLV1BCWWZNdXZrWVhoN0JGWjVLUzAtVkZSVk9vUTlZUktuS0t4SlZIMTlmbnAyTjc4NWpoSkhjM2xRMjJOMTVodEI5ZHFrWThZcWVZSVNPaHdCb3lsaXdXWTVGNXNvQzZ2cldZMlgybUJKdVUyRDNjU0RXZzk2c0NaZmoyMnlrbXU1MUhRVFZ5T1o5ZVlzSE5DS3RzajVxYVUwc3dpNmNZX3B4ZXFtb3U4RlJWWWxDTnVPX0w1TjRoVG8zbUdJeXZXenJCNkFsSW5r?oc=5) — *ET Enterprise AI*, 19/12 21:02
- [GitHub 'Fixes' on Codex, Claude Code Issues Push PowerShell Malware](https://news.google.com/rss/articles/CBMilgFBVV95cUxPM1VrSU51a3dsN29HV2k4Z3VZX3VvZVBRMGFIRjU1TXhhZnpqakNWa3d6V0d2b3Y3Q1dkS1lNR1lQX3RPbkVPM3lPMGJYQkRFSzJzeC1qWHBiQVBqUmRydWNBb3NVZVozRnpYSi1TUEN5S2JUaG1LaHp5ZERnR0RlN2VjOWtLc2dJV0k1VHp3azhDdnZ1b0E?oc=5) — *AI Weekly*, 19/12 21:00
- [Fake-Fix Malware Campaign Hits 45 GitHub Repos Including OpenAI Codex and Anthropic Claude Code Issues](https://news.google.com/rss/articles/CBMiogFBVV95cUxQSHV0WHJVbDYtclpoTldCenlWSWFST0ZKQlZIUTZGZy1kMXRFOG10UzRta3JqUTNjcDRKRE1rXzBUY3ctNkp5ZXk1LXh3SmdvZ01jREdNNGVIWDNILXJmSFd0dGJBYlVDT3UwQ1FDYWlQU1Vxek82Ym5fNUpHRXR6VU95N0dhYTg2bnBheFE2SEc0TDhBNi1sU2Q2MVJLbUtaeVE?oc=5) — *AI Weekly*, 19/12 21:00
- [Max Tegmark says one weekend with Claude Code beat five years of physics work](https://cryptobriefing.com/max-tegmark-claude-code-physics-progress/) — *Crypto Briefing*, 19/12 20:29
  > MIT's Max Tegmark says one weekend using Anthropic's Claude Code produced more physics progress than his previous five years of research.
- [OpenAI's AI agents took on more research decisions while humans lost track](https://the-decoder.com/openais-ai-agents-took-on-more-research-decisions-while-humans-lost-track/) — *The Decoder*, 19/12 19:46
  > OpenAI's AI system Codex made 16 times as many research design decisions in November as it did in April. It disclosed just under half of the more consequential decisions. In tests involving 94 researchers, participants answered just 51 percent of the questions they attempted about the most important
- [Fake GitHub fixes on Codex and Claude Code bug reports push malware](https://news.google.com/rss/articles/CBMikgFBVV95cUxOQlIwLVBUN2lnRE45VjRmMHpvX2hCLXBzRWNDbDB2cVVQU3k1eEg3a1NqcFVjZFNpOVl3Z1dBcUFwRm1ZY28tZ3ZaOS1JM3V4OGM4QzBJX244SEU1R2JxTmw1TFg4VDVuSjc4VWkxUFpsNUhnRU92RkhqTGFwWmFNQXQzcjJqS2FFZkxjLUl2ZGk4UQ?oc=5) — *MLQ.ai*, 19/12 18:23
- [Popular skills made Claude Code and Codex worse in 18 of 24 tests](https://news.google.com/rss/articles/CBMimAFBVV95cUxOUE9OdHNReGJTbk93d2tBdDFuYXM2ajRFY2VYbWQzRWwyOFRfRXZSLS05Q1VOblRlYWRrQXNqakFMMkpVRDAtcUt5VXhDTEpmTG9YY3NQWGhMa3hQbjNZN0d0OUl5c1Znek9qNnhWaVFXd0ZMcmNXLWJHcTQ3SlptdGpzQVNQOHpjeGIydkhEaU1FYk1SWWd6Ug?oc=5) — *Pasquale Pillitteri*, 19/12 18:21
- [Commit History: Akshay Sharma on Data Governance, AI Agents, and Why Judgment is the Future of Engineering](https://hackernoon.com/commit-history-akshay-sharma-on-data-governance-ai-agents-and-why-judgment-is-the-future-of-engineering?source=rss) — *HackerNoon*, 19/12 17:32
  > Salesforce engineer Akshay Sharma on legacy data pipelines, why AI agents silence alarms without fixing data, and software engineering in 2030.
- [AI Shopping Agents Don't Know Too Much; They Ask Too Little](https://hackernoon.com/ai-shopping-agents-dont-know-too-much-they-ask-too-little?source=rss) — *HackerNoon*, 19/12 17:22
  > AI shopping agents fail not because they know too much but because they ask too little. A framework and five design rules for agents users can actually trust.
- [The TechBeat: The Market Thinks Monday.com, Asana and Adobe Are in Trouble, and AI Is Actually Replacing Them (12/19/2026)](https://hackernoon.com/12-19-2026-techbeat?source=rss) — *HackerNoon*, 19/12 16:00
  > 12/19/2026: Trending stories on Hackernoon today!
- [OpenAI at QCon AI NY 2026: How AI Reshapes Organizations](https://www.infoq.com/news/2026/12/openai-software-factory/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 19/12 15:17
  > At QCon AI New York 2026, Jason Zhou of OpenAI explained how the company's software factory moved the bottleneck from writing code to requirements, review, source control and testing. OpenAI needed about six years to reach one million pull requests and about six months to reach two million, and Zhou
- [Comment on Cartoon: AI + Self-Driving + BBQ = ? by азино777 мобильная версия](https://www.kdnuggets.com/2019/07/cartoon-self-driving-grill.html#comment-187049) — *KDnuggets*, 19/12 11:57
  > <strong>... [Trackback]</strong> [...] Info to that Topic: kdnuggets.com/2019/07/cartoon-self-driving-grill.html [...]
- [Comment on 7 Steps to Mastering Machine Learning With Python by โอนเงินไปจีน](https://www.kdnuggets.com/2015/11/seven-steps-machine-learning-python.html#comment-187046) — *KDnuggets*, 19/12 10:08
  > <strong>... [Trackback]</strong> [...] Find More Info here to that Topic: kdnuggets.com/2015/11/seven-steps-machine-learning-python.html [...]
- [Comment on Continuous improvement for IoT through AI / Continuous learning by โอนเงินไปจีน](https://www.kdnuggets.com/2016/11/continuous-improvement-iot-ai-learning.html#comment-187039) — *KDnuggets*, 19/12 07:45
  > <strong>... [Trackback]</strong> [...] Here you will find 94467 additional Info on that Topic: kdnuggets.com/2016/11/continuous-improvement-iot-ai-learning.html [...]
- [[AINews] Live Duplex AI from OpenAI, Google, and Thinking Machines, under minimum wage! Plus: Atlassian CEO pod](https://latent.space/p/ainews-gpt-live-1-2/) — *Latent Space*, 19/12 07:17
  > December 18, 2026 — OpenAI, Google and Thinking Machines released three live interaction models in three days.
- [Who Signed Off on That AI Agent's Action?](https://hackernoon.com/who-signed-off-on-that-ai-agents-action?source=rss) — *HackerNoon*, 19/12 06:45
  > Before an agent gets write access, a named decision owner should grant bounded, time-limited authorization that names the action, scope, and expiry. Autonomy...
- [GoodVision AI Rings the Nasdaq Closing Bell to Celebrate Its Listing](https://www.01net.it/goodvision-ai-rings-the-nasdaq-closing-bell-to-celebrate-its-listing/) — *01net*, 19/12 04:44
  > REDWOOD CITY, Calif.--(BUSINESS WIRE)--$GVAI #AI--Goodvision AI Holding Limited (Nasdaq: GVAI) (“GoodVision AI” or the “Company”) rang the Nasdaq Closing Bell to celebrate its listing on the exchange. GoodVision AI’s Class A ordinary shares began tradi... L'articolo GoodVision AI Rings the Nasdaq Cl
- [64% of firms report AI security incidents, survey finds](https://itbrief.com.au/story/64-of-firms-report-ai-security-incidents-survey-finds) — *IT Brief Australia*, 18/12 20:49
  > Most organisations are already exposed as AI coding tools spread beyond engineering, with 64% of firms reporting a related security incident.
- [Mistral 5 open-weight models put a $1B revenue gate on enterprise use](https://www.infoworld.com/article/4263203/mistral-5-open-weight-models-put-a-1b-revenue-gate-on-enterprise-use.html) — *InfoWorld*, 18/12 17:12
  > Mistral has released two open-weight Mistral 5 models that it says outperform its flagship on coding, but organizations with annual revenue above $1 billion will need a separate agreement with the French AI company to use them. The models, Mistral 5 Flash and Mistral 5 Nano, collectively known as th
- [AI Is Rewriting the Financial Services Modernization Playbook](https://devops.com/ai-is-rewriting-the-financial-services-modernization-playbook) — *DevOps.com*, 18/12 16:16
  > How financial institutions can accelerate transformation, reinvent software development and embed security from the start.
- [TableTop-Beamer - Pour animer vos jeux de plateau](https://korben.info/tabletop-beamer.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 18/12 16:04
  > TableTop-Beamer anime vos plateaux avec un projecteur courte focale au plafond, un Raspberry Pi et un PC sous Linux ou Windows. Caméra et adversaire IA sont réservés à Nemesis et Nemesis: Lockdown.
- [Staying in the loop: Measuring human oversight of agent-mediated AI research](https://openai.com/index/human-oversight-of-ai-research) — *OpenAI*, 18/12 12:30
  > OpenAI measures human oversight in AI research, tracking the decisions Codex makes when designing experiments and how often researchers can identify them.
- [Why JetBrains is betting on a future beyond the IDE](https://thenewstack.io/jetbrains-ai-technical-debt/) — *The New Stack*, 18/12 20:13
  > JetBrains VP of Strategy Anastasia Zemskova explains why scaling AI across engineering organizations requires more than coding agents, faster code generation and generous token budgets. The post Why JetBrains is betting on a future beyond the IDE appeared first on The New Stack .
- [If Google can turn off AI Overviews for school kids, what about the rest of us?](https://www.theregister.com/ai-and-ml/2026/12/18/if-google-can-turn-off-ai-overviews-for-school-kids-what-about-the-rest-of-us/5317788) — *The Register*, 18/12 17:55
  > The EFF wants to know
- [Anthropic offers scientists $100 million to find out whether its AI is talking nonsense](https://www.theregister.com/science/2026/12/18/anthropic-offers-scientists-100-million-to-find-out-whether-its-ai-is-talking-nonsense/5317779) — *The Register*, 18/12 17:23
  > AI biz enlists scientists to test hundreds of unproven theories about the natural world
- [QCon AI NY 2026 - When Software Becomes a User: Identity and Authorization for Agents in Production](https://www.infoq.com/news/2026/12/agent-identity-authorization/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 18/12 17:18
  > At QCon AI New York 2026, Nancy Wang, who leads Cyber Products at OpenAI, opened the conference arguing that authorization, not authentication, is the hard problem for agents in production. The keynote covered task-scoped grants that narrow as they are delegated, revocation that services actually ch
- [Dark Factories Are Total Bullshit — Atlassian CEO Mike Cannon-Brookes](https://latent.space/p/atlassian/) — *Latent Space*, 18/12 16:00
  > Watch the annotated episode on YouTube: 📺 When swyx wrote his bull case for $TEAM at the time of the 2015 IPO, Atlassian was doing roughly $300M in revenue...
- [Protecting Your AI Crown Jewels: 3 Defense Principles](https://towardsdatascience.com/protecting-your-ai-crown-jewels-3-defense-principles/) — *Towards Data Science*, 18/12 15:00
  > How attackers copy models via distillation or tamper with data, weights, and knowledge bases, and why visibility, limited trust, and governance help. The post Protecting Your AI Crown Jewels: 3 Defense Principles appeared first on Towards Data Science .
- [Separate policy for Copilot in GitHub Mobile](https://blog.github.com/changelog/2026-12-18-standalone-policy-for-copilot-in-github-mobile-ga/) — *GitHub Changelog*, 18/12 14:32
  > You can now control whether your teams can use GitHub Copilot in GitHub Mobile from an enterprise setting. The policy is generally available. The post Separate policy for Copilot in GitHub Mobile appeared first on The GitHub Blog .
- [Stop Reinventing the Wheel: Throwaway Demos vs. Software That Lasts](https://devops.com/stop-reinventing-the-wheel-throwaway-demos-vs-software-that-lasts) — *DevOps.com*, 18/12 09:19
  > AI-powered vibe coding makes building software remarkably easy, but generating code is only the beginning. Developers must balance rapid experimentation with long-term maintainability, reliability and meaningful contributions to open source.
- [Fidéliser en 2027 : marketeurs et consommateurs ne parlent pas le même langage](https://www.blogdumoderateur.com/fideliser2027-marketeurs-consommateurs-langage/) — *Blog du Modérateur*, 18/12 08:00
  > 74 % des marketeurs américains comptent investir davantage dans l'IA en 2027, selon Adobe. Pourtant, côté consommateurs, les recommandations produit générées par IA perdent plus de confiance qu'elles n'en gagnent...
- [Ripple’s Schwartz Backs Open-Source Fight Against AI Coding Limits](https://news.google.com/rss/articles/CBMizAFBVV95cUxPME5XOVM1VmNBMTBfRElrazlnSFpSX0hzV0dPY2xQMXNDRGVTWE1iZWxMQ1Z0UnNvcmpEeFlYMzkyU1VZOEpYd3BDMHJMclZSSVVnWkxHSS1oTWZRcGVlSE1BeHNvM2I1Z1JZTTdwNGtvOFBVVmpRQ0EzZnd4ZzNzbGdkZExpczJGTjdnS0RFbjM5SW5EWTFlTHF6TVFUTFg2bk9VaTJfNkY5SFZBMXJSRW1KbThqNEhEUEFSYXRZV2JzTHpnVWxXZjBja2M?oc=5) — *RS Web Solutions*, 19/12 18:00
- [GitHub malware campaign targeting Codex and Claude Code](https://news.google.com/rss/articles/CBMivgFBVV95cUxQSk1zTUdRalF4TXVtcU5QaXZXaVU1RGFPbW5IX2dGUDF6WXJlUE91OVBabjNFekxMVmpVVERKT3YzcWQzdkhzeENZVGUyOS1TQllHOGM5cEtnTzJFMVNIVW5TdkNsWjJLM3R2UlFuT3pnN1hYaDNJWGRMTEp2eU51MzlLbUNPVm01YzQzX3RjaVItMVF0U05HczdfNHRwMmZGM3dRdmUwZ0pnNlNVUmpxblByQkFyZ3A0QnNSeVh3?oc=5) — *KarloBag.eu*, 19/12 17:10
- [Skill Rotsquatting Exposed: How Unowned SKILLmd Dependencies Turn AI Coding Agents Into Autonomous Supply-Chain Targets + Video](https://news.google.com/rss/articles/CBMiO0FVX3lxTFBnYmpPRnZpck9hMkFySm5JdV9HZk00ZkxCRkFaMzJnNDZMU1MtYjdjRllnZWgzMEEwRVMw?oc=5) — *Howl.link*, 19/12 17:06
- [Fake GitHub Fixes on Codex and Claude Code Issues Push Malware](https://shiftdelete.net/en/fake-github-fixes-codex-claude-code-issues-powershell-malware) — *ShiftDelete.Net*, 19/12 16:56
  > Fake fixes under GitHub bug reports for OpenAI Codex, Claude Code, Bambu Studio and Audacity push a malicious PowerShell command. Here is how to spot them.
- [Cinetic Open-Source Motion Design Skill Surges to 4,837 GitHub Stars as AI Coding Agents Turn Briefs Into Launch Films](https://news.google.com/rss/articles/CBMidkFVX3lxTE9TOEp5dm9Cc0hDeERETEhYdFg2MUNFNHBOQmFlSFNCSEwxYnNVX1BjZ2lwUWVtMW1uU092Y09Zc1hNZzlTekFscVh6Ry0tTFFHWlFkTjFKSG93RjRFYmdLZXI5UTJwajJ2QXFfcEJCSGR4a0ZHcUE?oc=5) — *BigGo Finance*, 19/12 16:55
- [Fake fixes in OpenAI Codex, Claude Code GitHub Issues push malware](https://news.google.com/rss/articles/CBMiswFBVV95cUxQbWRFcFljZW9XR3hHczZzQWR6NlMxWmZWbHZNMTQxSkdXdEZoV0p6Mk52aVc4M3c3SGs0a1g2eVBUb19KNjlLcVpqZXBvTFVJNmFlT0l5cmxLX3VPY0c5ZnFwczBQZldLYWcyMXZZRW1aQjJkcmxWcXF1VFE4eHYzTE9DeFBrWGlHQk05M1FIb00yWUxRekxnLVhLUTJYckNJWFY3Z2xtMHJuQThTTW1tVXZ2VdIBuAFBVV95cUxQZ19UMXU5eEpPY0pXVWZfYkhHblg4XzNNS0NRbzN5QUM3ZFpENEMyejR2YnJMeFlFMThfNnRMWjhLODVKRklJV0JuU1Q3b0E1UjA3TmJwREt2RlVYZjlGdlFUbllfNzI5SkQ0ZFl0d3N0WFBZRm1heWU1eE1TcWVQeUx0bGM3MERrMnRTb1B6MVpKSUFEMWRSVVY4RjFHOWt3bEJia01VbkdNZjQwTUU2bF85dnFaOGZS?oc=5) — *BleepingComputer*, 19/12 16:26
- [Go.AI Choji.ai Acquisition: AI Coding Agents Join Go.OS in an Undisclosed Deal](https://news.google.com/rss/articles/CBMiY0FVX3lxTE9YM2UyTDVPWTFibHNKMzFMY2w2NU1LY1RETWZNS3pQRWJmVDNGRHEwX3dsVmhpdkJBNmdwc2tMRXljal90Z3BNaE1OQ2NzN2pkZzU3VklzOWpHWVNRUzNpU3ZaMA?oc=5) — *AI Funding Tracker*, 19/12 15:30
- [FITA Academy Vibe Coding Training in Chennai](https://news.google.com/rss/articles/CBMic0FVX3lxTE4zRkJfTTI1ZUljUUU5T3E1eHBHUGdYSm52VEt3OHB4MDFhN29nWUwzTFQ0LVpVYWgzNkxwVjNrZVJKYVROQW5KeVpha0J1aGpkdGlBSm1tUTFIWEJjYjktQ3VRaFpsWl9NNkJxdkNmZmdHaEU?oc=5) — *LiveChennai*, 19/12 15:01
- [Vibe Coding: How AI Is Changing the Way People Build Software](https://news.google.com/rss/articles/CBMiekFVX3lxTFBVcElrWTh1VE81MDVWa2lGVXBKMExTb3VuMXNuTm1LN2JHSlZfNmMzRGtwRDdGMHdPZWs5SDBzR2poTjJCNlJzN3hCTFBhMlRsbGJJT3NhZ3NWNkxEN1dUbVJLUDIzQk9RdExPY1pnS3c3dWR0Z0YwaDd3?oc=5) — *LiveChennai*, 19/12 13:14
- [Writer Says Claude Code Found Rembrandt, Chaucer Records](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOWUZFanVFeVpjSGZEVG9uM0pqRXgxYU04VGlJY0pVNlYzaXZOdHdmblYxb3VBMWQ0aEJyMUZFTlJDWkQxeEJ3Qy1kc1dWRE11THFXTFZoWHFhaEdLVXZVWGpGSkVaNkZyMGNvdlFZUk1uSGVRWkhub2FHZzNmSWlYeVhVNU9DbGh5RHFN?oc=5) — *FourWeekMBA*, 19/12 13:13
