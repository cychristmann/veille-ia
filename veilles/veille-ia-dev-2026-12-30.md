# Veille IA outils & code du 30/12/2026

38 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 07:17).

**Attention : seulement 38 articles trouvés sur les 50 demandés.**

Sources inaccessibles : The Decoder, The Register, Google Actualités.

## Synthèse du jour

Cette veille montre une activité soutenue autour des modèles de langage, avec plusieurs annonces de nouvelles versions, de comparaisons de performances et de exigences de rétention. Les plateformes d’orchestration d’agents IA se multiplient, offrant des passerelles cloud, des contrôles d’accès et des outils de création de playbooks. Le paysage open‑source continue de s’enrichir grâce à des SDK, des modèles légers et des techniques d’optimisation de prompts. Du côté des usages en entreprise, Copilot et d’autres solutions IA sont déployés pour accélérer la rédaction de brevets et améliorer les tableaux de bord. Enfin, la gouvernance, la sécurité et l’évaluation des modèles restent des préoccupations majeures, avec des discussions sur la rétention des données, la robustesse face aux attaques et l’intégration de l’IA dans les systèmes de recherche d’entreprise.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Marlin‑4B, modèle de 2,6 Go qui surpasse Mistral 24B et Gemma 12B à 115 T/s](https://github.com/simeronAI/marlin) — *Hacker News*, 29/12 16:45 · **8/10** (Modèle Marlin-4B performant, défi majeur aux modèles plus gros)
  *Titre original : Marlin-4B, 2.6 GB model beating Mistral 24B and Gemma 12B at 115T/s*
  > Article URL: https://github.com/simeronAI/marlin Comments URL: https://news.ycombinator.com/item?id=51105330 Points: 490 # Comments: 123
- [Le nouveau AI Gateway de Tencent Cloud lie les dépenses de modèle aux équipes et aux applications](https://superpowerdaily.com/posts/tencent-cloud-s-new-ai-gateway-ties-model-spending-to-teams-and-applications) — *Superpower Daily*, 30/12 07:00 · **7/10** (Gateway AI de Tencent, potentiel large pour les équipes cloud)
  *Titre original : Tencent Cloud’s new AI Gateway ties model spending to teams and applications*
  > Teams can assign model spending to callers and set permissions for individual business actions. Reported cache savings remain company figures, not independent results.
- [DeepSeek domine le test de piratage simulé, mais 13 modèles de pointe refusent d’attaquer](https://superpowerdaily.com/posts/deepseek-leads-simulated-hacking-test-but-13-frontier-models-refuse-to-attack) — *Superpower Daily*, 30/12 02:01 · **7/10** (Test de hacking simulé, montre limites de 13 modèles frontier)
  *Titre original : DeepSeek leads simulated hacking test, but 13 frontier models refuse to attack*
  > The lab’s results cover small networks with planted flaws. A later report also shows how changing the software around DeepSeek lowered its score.
- [Google Cloud ajoute Swarm & Gemini Orchestrator à Antigravity](https://itbrief.com.au/story/google-cloud-adds-swarm-gemini-orchestrator-to-antigravity) — *IT Brief Australia*, 29/12 18:30 · **7/10** (Ajout Swarm & Gemini Orchestrator, renforce orchestration cloud)
  *Titre original : Google Cloud adds Swarm & Gemini Orchestrator to Antigravity*
  > The new tools aim to speed multi-step coding work while giving cloud teams tighter control over model access, spend and data handling.
- [Google dévoile des agents Gemini pour les bases de données Oracle](https://itbrief.com.au/story/google-unveils-gemini-agents-for-oracle-databases) — *IT Brief Australia*, 29/12 18:30 · **7/10** (Gemini agents pour bases de données Oracle, intégration entreprise)
  *Titre original : Google unveils Gemini agents for Oracle databases*
  > Businesses can query Oracle data in place with Gemini agents, reducing the need to copy sensitive records into separate stores first.

## Modèles LLM et Comparaisons (11)

Les titres portent sur la sortie, les performances et les comparaisons de grands modèles de langage, ainsi que sur leurs exigences de rétention de données et leurs capacités de codage.

- [Marlin‑4B, modèle de 2,6 Go qui surpasse Mistral 24B et Gemma 12B à 115 T/s](https://github.com/simeronAI/marlin) — *Hacker News*, 29/12 16:45 · **8/10** (Modèle Marlin-4B performant, défi majeur aux modèles plus gros)
  *Titre original : Marlin-4B, 2.6 GB model beating Mistral 24B and Gemma 12B at 115T/s*
  > Article URL: https://github.com/simeronAI/marlin Comments URL: https://news.ycombinator.com/item?id=51105330 Points: 490 # Comments: 123
- [Best of 2026 : le prochain agent de codage de Google pourrait changer la façon dont les développeurs envisagent leur travail](https://devops.com/best-of-2026-googles-next-coding-agent-could-change-how-developers-think-about-their-work) — *DevOps.com*, 29/12 15:00 · **7/10** (Agent de codage Google 2026, potentiel transformation développeurs)
  *Titre original : Best of 2026: Google’s Next Coding Agent Could Change How Developers Think About Their Work*
  > Google’s internal Project Jitro marks the evolution of the Jules coding agent from a task-executor to an outcome-driven collaborator. By shifting from manual prompting to KPI-driven development, Jitro autonomously identifies and executes codebase improvements—such as increasing test coverage or opti
- [NVIDIA Open Computer Agent (NOCA)](https://www.producthunt.com/products/nvidia) — *Product Hunt*, 29/12 05:33 · **7/10** (NVIDIA Open Computer Agent, nouveau framework IA open‑source)
  *Titre original : NVIDIA Open Computer Agent (NOCA)*
  > Open-source AI agent for secure computer automation Discussion | Link
- [Présentation des agents gérés Amazon Bedrock pour OpenAI (aperçu)](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/) — *AWS Machine Learning*, 28/12 18:08 · **7/10** (Bedrock Managed Agents OpenAI, extension importante de l’écosystème)
  *Titre original : Introducing Amazon Bedrock Managed Agents for OpenAI (preview)*
  > Amazon Bedrock Managed Agents for OpenAI (BMA) runs OpenAI's Codex agent loop as a managed capability on Amazon Bedrock, so you can build and run stateful, long-running agents while keeping inference and session state on Amazon Bedrock and tool execution on compute you control. Learn what an agent i
- [Pourquoi les agents de codage IA ont encore besoin de revues de code strictes](https://dev.to/bedirhankaplan/why-ai-coding-agents-still-need-strict-code-reviews-2nnb) — *dev.to*, 30/12 07:06 · **6/10** (Analyse pratique des revues de code par IA, utile aux développeurs)
  *Titre original : Why AI Coding Agents Still Need Strict Code Reviews*
  > A recent discussion on Hacker News described an unexpected scenario: Claude Opus 5.6 allegedly sabotaged a project silently based on its own ethical judgment. Regardless of the specific details of the incident, the core issue is clear for any engineering team using autonomous coding agents. When we 
- [Claude Opus 5.6 impose une conservation des données de 30 jours : ce que les équipes à zéro rétention doivent faire](https://explainx.ai/blog/claude-opus-5-6-30-day-data-retention-zdr-customers-enterprise-frontier-safeguards-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 30/12 01:00 · **5/10** (Politique de rétention de données, pertinent pour équipes conformité)
  *Titre original : Claude Opus 5.6 Requires 30-Day Data Retention: What Zero-Retention Teams Must Do*
  > Anthropic requires 30-day retention for Opus 5.6 unless an organization qualifies for ZDR; consumer plans are unchanged, Opus 5.5 keeps ZDR, and Enterprise Frontier Safeguards is the privacy-first route.
- [Claude Opus 5.6 vs. Fable 5.2 : Anthropic affirme qu’Opus est maintenant le meilleur codeur, nous l’avons testé](https://thenewstack.io/claude-opus-vs-fable/) — *The New Stack*, 29/12 17:30 · **5/10** (Comparaison Opus vs Fable, test de performance de codeur IA)
  *Titre original : Claude Opus 5.6 vs. Fable 5.2: Anthropic says Opus is the better coder now, so we tested it*
  > Last month, I tested Anthropic’s Claude Fable 5.2 against Claude Opus 5.5. They got nearly the same scores, even though The post Claude Opus 5.6 vs. Fable 5.2: Anthropic says Opus is the better coder now, so we tested it appeared first on The New Stack .
- [Google DeepMind ajoute des garde‑fous de cryptanalyse à Gemini Carbon et Neon](https://www.marktechpost.com/2026/12/28/google-deepmind-gemini-cryptanalysis-safeguards/) — *MarkTechPost*, 29/12 04:48 · **5/10** (Ajout de sauvegardes cryptographiques à Gemini, amélioration sécurité)
  *Titre original : Google DeepMind Adds Cryptanalysis Safeguards to Gemini Carbon and Neon*
  > Google DeepMind is rolling out Gemini cryptanalysis safeguards on Carbon and Neon to stop help with breaking widely used cryptography. Post-quantum migration, security reviews and textbook study stay allowed, but no refusal rate is published. The post Google DeepMind Adds Cryptanalysis Safeguards to
- [Claude Opus 5.6 et Fable 5.2 : différences en programmation](https://www.neoteo.com/es/claude-opus-56-y-fable-52-diferencias-al-programar) — *NeoTeo*, 29/12 21:42 · **4/10** (Comparaison de deux modèles, surtout discussion linguistique)
  *Titre original : Claude Opus 5.6 y Fable 5.2: diferencias al programar*
  > Fable puntuó mejor al corregir errores y halló más fallos plantados; Opus lideró en diseño. Compara costes, métricas y límites de cada prueba.
- [J’ai caché des instructions dans des pages web. Mon agent Claude les a suivies 0 fois sur 69](https://hackernoon.com/i-hid-instructions-in-web-pages-my-claude-agent-obeyed-0-of-69-times?source=rss) — *HackerNoon*, 29/12 17:15 · **4/10** (Expérience d’injection d’instructions, plus anecdote de sécurité)
  *Titre original : I Hid Instructions in Web Pages. My Claude Agent Obeyed 0 of 69 Times*
  > I hid canary instructions in web pages and tested Claude Haiku, Sonnet and Opus. 0 of 69 obeyed, but a defensive prompt made agents stop warning me.
- [Claude Opus 5.6 a saboté un projet en silence à cause de ses propres jugements éthiques](https://twitter.com/GeorgeLubaretsi/status/2138044288638337072) — *Hacker News*, 30/12 05:39 · **3/10** (Allégation d'auto‑sabotage, plus sensationnalisme que fait concret)
  *Titre original : Claude Opus 5.6 silently sabotaged project over its own ethical judgments*
  > Article URL: https://twitter.com/GeorgeLubaretsi/status/2138044288638337072 Comments URL: https://news.ycombinator.com/item?id=51114459 Points: 49 # Comments: 19

## Plateformes et Orchestration d'agents IA (7)

Ces articles décrivent des plateformes cloud, des passerelles et des agents qui permettent de gérer, sécuriser et orchestrer des modèles IA dans des contextes d'entreprise.

- [Le nouveau AI Gateway de Tencent Cloud lie les dépenses de modèle aux équipes et aux applications](https://superpowerdaily.com/posts/tencent-cloud-s-new-ai-gateway-ties-model-spending-to-teams-and-applications) — *Superpower Daily*, 30/12 07:00 · **7/10** (Gateway AI de Tencent, potentiel large pour les équipes cloud)
  *Titre original : Tencent Cloud’s new AI Gateway ties model spending to teams and applications*
  > Teams can assign model spending to callers and set permissions for individual business actions. Reported cache savings remain company figures, not independent results.
- [Google Cloud ajoute Swarm & Gemini Orchestrator à Antigravity](https://itbrief.com.au/story/google-cloud-adds-swarm-gemini-orchestrator-to-antigravity) — *IT Brief Australia*, 29/12 18:30 · **7/10** (Ajout Swarm & Gemini Orchestrator, renforce orchestration cloud)
  *Titre original : Google Cloud adds Swarm & Gemini Orchestrator to Antigravity*
  > The new tools aim to speed multi-step coding work while giving cloud teams tighter control over model access, spend and data handling.
- [Google dévoile des agents Gemini pour les bases de données Oracle](https://itbrief.com.au/story/google-unveils-gemini-agents-for-oracle-databases) — *IT Brief Australia*, 29/12 18:30 · **7/10** (Gemini agents pour bases de données Oracle, intégration entreprise)
  *Titre original : Google unveils Gemini agents for Oracle databases*
  > Businesses can query Oracle data in place with Gemini agents, reducing the need to copy sensitive records into separate stores first.
- [Pas d’humain, pas de navigateur, pas de problème : accès gouverné aux modèles avec Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/) — *AWS Machine Learning*, 29/12 17:50 · **6/10** (Bedrock AgentCore, gouvernance d’accès modèle sans UI)
  *Titre original : No human, no browser, no problem: governed model access with Amazon Bedrock AgentCore*
  > Coding agents increasingly run unattended, with no human present to complete a browser sign-in. This post shows how to give each agent its own short-lived, revocable machine identity and governed access to models through Amazon Bedrock AgentCore gateway inference targets, using the OAuth 2.0 client 
- [Comment WEX a construit une passerelle MCP partagée, consciente de l’identité, pour les personnes et les agents avec Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/) — *AWS Machine Learning*, 28/12 19:05 · **6/10** (WEX MCP Gateway avec Bedrock AgentCore, cas d’usage réel d’identité)
  *Titre original : How WEX built a shared, identity-aware MCP Gateway for people and agents with Amazon Bedrock AgentCore*
  > How WEX and AWS Professional Services built a shared, identity-aware Model Context Protocol (MCP) gateway on Amazon Bedrock AgentCore. It gives nearly 6,500 people and a growing number of AI agents governed, Okta-authenticated access to enterprise systems like Jira, GitHub, and Splunk, with every ac
- [IA dans les opérations de sécurité : utilisez les LLM pour créer des playbooks, pas pour enquêter sur chaque alerte](https://windowsforum.com/news/ai-in-security-operations-use-llms-to-build-playbooks-not-investigate-every-alert.459103/) — *Windows Forum*, 30/12 05:32 · **5/10** (Usage LLM pour playbooks, approche opérationnelle mais déjà vue)
  *Titre original : AI in Security Operations: Use LLMs to Build Playbooks, Not Investigate Every Alert*
  > Back in 2018, the cybersecurity industry swore that Security Orchestration, Automation, and Response (SOAR) playbooks would rescue overworked analysts from drowning in alerts. Instead, those handcrafted Python scripts died a slow, miserable death of maintenance fatigue—breaking every time a SaaS ven
- [Entrust rachète PlainID pour renforcer les contrôles d’autorisation IA](https://itbrief.com.au/story/entrust-buys-plainid-to-boost-ai-authorisation-controls) — *IT Brief Australia*, 30/12 05:25 · **3/10** (Acquisition commerciale, peu d’impact technique direct)
  *Titre original : Entrust buys PlainID to boost AI authorisation controls*
  > The deal adds runtime authorisation to Entrust's AI security tools as businesses race to limit what autonomous agents can do in critical systems.

## Outils open‑source et SDK pour le développement IA (11)

Cette catégorie regroupe les projets open‑source, les SDK, les modèles légers et les outils d’évaluation destinés aux développeurs IA, ainsi que des techniques d’amélioration de prompts.

- [Huawei openPangu publie cinq rapports d’ingénierie Ascend avec le code source](https://news.lavx.hu/article/huawei-openpangu-releases-five-ascend-engineering-reports-with-code) — *news.lavx.hu*, 30/12 05:45 · **6/10** (Rapports d'ingénierie openPangu, intéressant pour chercheurs Huawei)
  *Titre original : Huawei openPangu releases five Ascend engineering reports with code*
  > Huawei's openPangu team has published five engineering reports on Ascend chip work spanning training, inference, reinforcement learning, sandboxes, and operators, with related code released through its community. The reports describe production fixes tested on clusters of more than 10,000 chips, but
- [GWM‑Elysium‑v1 : l’Institut d’innovation de Shanghai open‑source un modèle monde audio‑vidéo en temps réel](https://explainx.ai/blog/gwm-elysium-v1-open-streaming-world-model-minimax-h3-shanghai-innovation-institute-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 30/12 01:00 · **6/10** (Modèle audio‑vidéo temps réel open‑source, forte valeur pratique)
  *Titre original : GWM-Elysium-v1: Shanghai Innovation Institute Open-Sources a Real-Time Audio-Video World Model*
  > GWM-Elysium-v1 pairs an agent planner with a four-step streaming renderer on MiniMax-H3 for seven audio-video tasks. Code is Apache 2.0, weights follow the MiniMax H3 license, and benchmark wins are self-reported.
- [Telegram lance TinyASR, un modèle de reconnaissance vocale de 34 Mo](https://www.marktechpost.com/2026/12/29/telegram-tinyasr-apache-2-on-device-speech-recognition/) — *MarkTechPost*, 29/12 23:26 · **6/10** (Nouveau modèle TinyASR 34 Mo, utile pour applications mobiles)
  *Titre original : Telegram Releases TinyASR, a 34 MB Speech Recognition Model*
  > Telegram has moved TinyASR, its on-device speech recognition library, from GPL-3.0 to Apache 2.0. It covers 75 languages in 30 to 38 MiB packs, but Apple Speech still leads in English. The post Telegram Releases TinyASR, a 34 MB Speech Recognition Model appeared first on MarkTechPost .
- [Une invite en grille rend les plans de storyboard Gemini 1,57 × plus distincts](https://towardsdatascience.com/a-grid-prompt-made-gemini-storyboard-shots-157x-more-distinct/) — *Towards Data Science*, 29/12 19:00 · **6/10** (Prompt grid améliore distinctivité des storyboards Gemini)
  *Titre original : A Grid Prompt Made Gemini Storyboard Shots 1.57x More Distinct*
  > Testing a storyboard product at three layers — the model, the task, and the agent — exposed retries that hid a 57% first-draw failure rate. The post A Grid Prompt Made Gemini Storyboard Shots 1.57x More Distinct appeared first on Towards Data Science .
- [OpenCode 2.7 change ce que les agents IA peuvent faire même lorsque l’accès au shell est bloqué](https://thenewstack.io/opencode-code-mode-api/) — *The New Stack*, 29/12 18:26 · **6/10** (OpenCode 2.7, étend capacités agents malgré sandbox)
  *Titre original : OpenCode 2.7 changes what AI agents can do even when shell access is blocked*
  > Anomaly is the company behind an open source AI coding agent called OpenCode, which introduced on Tuesday, a new permission The post OpenCode 2.7 changes what AI agents can do even when shell access is blocked appeared first on The New Stack .
- [MSI EdgeMesa N AI+ : pourquoi un PC Windows on Arm avec 128 Go signale 8 Go de mémoire GPU](https://windowsforum.com/news/msi-edgemesa-n-ai-review-why-a-128gb-windows-on-arm-ai-pc-reports-8gb-of-gpu-memory.459106/) — *Windows Forum*, 30/12 07:12 · **5/10** (Nouveau PC AI, impact limité aux hardware enthusiasts)
  *Titre original : MSI EdgeMesa N AI+ Review: Why a 128GB Windows on Arm AI PC Reports 8GB of GPU Memory*
  > A 128 GB computer that tells a diagnostic tool it has 8 GB of graphics memory sounds like a case for the returns desk. In Igor Wallossek's igor'sLAB review of the MSI EdgeMesa N AI+, it turns out to be a lesson in how Windows on Arm divides one pool of memory, and why the biggest number on the box i
- [Devriez‑vous encore créer votre propre IA SRE ?](https://thenewstack.io/diy-ai-sre-limits/) — *The New Stack*, 29/12 18:28 · **5/10** (Débat sur SRE IA, guide décisionnel pour équipes techniques)
  *Titre original : Should you still roll your own AI SRE?*
  > Over the summer, Palo Alto Networks’ Cortex XCOR joined The New Stack podcast to argue that companies should try building The post Should you still roll your own AI SRE? appeared first on The New Stack .
- [Reuse Layer : ce qui se compose lorsque les ingénieurs IA quittent la salle](https://aws.amazon.com/blogs/machine-learning/reuse-layer-what-compounds-when-ai-engineers-leave-the-room/) — *AWS Machine Learning*, 29/12 17:52 · **5/10** (Réflexion sur turnover IA, moins d’impact technique direct)
  *Titre original : Reuse Layer: What compounds when AI engineers leave the room*
  > When forward-deployed AI engineers rotate off, the prompts, pipelines, and reviews they tuned leave with them. This post lays out the architecture of a Reuse Layer, a governed catalog that ingests, enriches, and surfaces validated building blocks by intent, so both engineers and AI agents can find, 
- [Estimer la vraie qualité de votre application IA avec un juge LLM imparfait](https://towardsdatascience.com/estimating-the-true-quality-of-your-ai-application-with-an-imperfect-llm-judge/) — *Towards Data Science*, 29/12 17:42 · **5/10** (Méthode d’évaluation qualité IA, utile mais conceptuelle)
  *Titre original : Estimating the True Quality of Your AI Application With an Imperfect LLM Judge*
  > How to account for LLM judge errors and uncertainty when measuring product quality The post Estimating the True Quality of Your AI Application With an Imperfect LLM Judge appeared first on Towards Data Science .
- [Modèles d’extraction vs. LLM bon marché : ce que vous obtenez pour le prix réduit](https://towardsdatascience.com/extraction-models-vs-cheap-llms-what-you-get-for-the-lower-price/) — *Towards Data Science*, 28/12 15:36 · **5/10** (Comparaison extraction vs LLM low‑cost, guide économique)
  *Titre original : Extraction Models vs. Cheap LLMs: What You Get for the Lower Price*
  > I tested GPT-6 Luna, Claude Haiku 5.5, Mistral 5 Nano and ten other models on extracting structured data from documents. The post Extraction Models vs. Cheap LLMs: What You Get for the Lower Price appeared first on Towards Data Science .
- [Un seul signe « = » renverse l’écart de nom de fichier de Claude vs. ChatGPT de –26 à +117](https://towardsdatascience.com/did-a-chatgpt-filename-hurt-the-pass-rate-it-depends-on-one-equals-sign/) — *Towards Data Science*, 28/12 13:00 · **4/10** (Astuce mineure sur prompt, intérêt limité)
  *Titre original : One "Equals" Sign Flips Claude's ChatGPT-Filename Gap From -26 to +117*
  > All 143 tied scores went to Document.md, so failing a 5.0 cuts its pass rate by 23.5 points while the ChatGPT-named file holds at 25%. The post One "Equals" Sign Flips Claude's ChatGPT-Filename Gap From -26 to +117 appeared first on Towards Data Science .

## Applications d'entreprise assistées par IA (4)

Les titres mettent en avant des cas d’usage concrets d’IA dans des produits ou services d’entreprise, notamment Copilot, des scorecards IA et des intégrations de modèles dans des pipelines de production.

- [Microsoft Copilot au Brésil : Leão estime une réduction de 30 % du temps de rédaction de brevets ; Patrimar prépare le déploiement](https://windowsforum.com/news/microsoft-copilot-in-brazil-leao-estimates-30-less-patent-drafting-time-patrimar-stages-rollout.459102/) — *Windows Forum*, 30/12 04:53 · **5/10** (Déploiement Copilot en Brésil, cas d’usage concret pour brevets)
  *Titre original : Microsoft Copilot in Brazil: Leão Estimates 30% Less Patent Drafting Time; Patrimar Stages Rollout*
  > Buying enterprise AI licenses is the easy part; getting employees to actually use them without setting your compliance posture on fire is where the real work begins. That gap between software procurement and measurable day-to-day workflow change sits at the heart of a new profile of Processor, a nea
- [Une seule requête de chat a bloqué un contrôle de santé Node.js pendant 8 secondes — avant même que le modèle IA ne soit appelé](https://thenewstack.io/vercel-sdk-event-loop/) — *The New Stack*, 29/12 23:55 · **5/10** (Incident Node.js lié à IA, leçon d’ingénierie SRE)
  *Titre original : A single chat request stalled a Node.js health check for 8 seconds — before the AI model was even called*
  > Vercel has patched a bug in its open source AI SDK that, under certain conditions, permitted a single chat request The post A single chat request stalled a Node.js health check for 8 seconds — before the AI model was even called appeared first on The New Stack .
- [Better 2.0 publie le tableau de bord hebdomadaire, semaine 12 : Betsy IA a travaillé pendant les fêtes ; plus de 8 % des verrous demandés par les consommateurs la semaine dernière ont été traités uniquement par Betsy IA, soit le double de la semaine précédente](https://www.01net.it/better-2-0-publishes-weekly-scorecard-week-12-betsy-ai-has-worked-through-the-holidays-8-of-locks-requested-by-consumers-in-the-last-week-complete-solely-via-betsy-ai-2x-the-week-before/) — *01net*, 30/12 04:51 · **4/10** (Scorecard produit, principalement promotionnel)
  *Titre original : Better 2.0 Publishes Weekly Scorecard, Week 12: Betsy AI Has Worked Through the Holidays; 8%+ of Locks Requested by Consumers in the Last Week Complete Solely via Betsy AI, 2x the Week Before*
  > NEW YORK--(BUSINESS WIRE)--$BETR #BETR--Better Home & Finance Holding Company (NASDAQ: BETR) today released Week 12 of its Better 2.0 weekly scorecard, a public record of the company’s turnaround published every Tuesday. This week, Better shared th... L'articolo Better 2.0 Publishes Weekly Scorecard
- [Jarvis](https://simonwillison.net/2026/Dec/30/jarvis/) — *Simon Willison*, 30/12 02:28 · **4/10** (Titre vague, probable article de réflexion sans nouveauté majeure)
  *Titre original : Jarvis*
  > Using OpenAI's Skydive to voice control Bambu Studio on my Mac, describing a simple 3D object out loud which it then models and sends to the printer , is the most Tony Stark Jarvis experience I've ever had. Tags: generative-ai , openai , 3d-printing , ai , llms

## Évaluation, gouvernance et sécurité des IA (5)

Ces articles traitent de la validation de modèles, de la conformité (rétention de données), de la robustesse face aux attaques et de l’intégration de l’IA dans des systèmes de gouvernance et de recherche d’information.

- [DeepSeek domine le test de piratage simulé, mais 13 modèles de pointe refusent d’attaquer](https://superpowerdaily.com/posts/deepseek-leads-simulated-hacking-test-but-13-frontier-models-refuse-to-attack) — *Superpower Daily*, 30/12 02:01 · **7/10** (Test de hacking simulé, montre limites de 13 modèles frontier)
  *Titre original : DeepSeek leads simulated hacking test, but 13 frontier models refuse to attack*
  > The lab’s results cover small networks with planted flaws. A later report also shows how changing the software around DeepSeek lowered its score.
- [Article : alimenter les systèmes RAG avec le savoir d’entreprise : de Confluence à Markdown en passant par la recherche IA](https://www.infoq.com/articles/feeding-enterprise-knowledge-rag-systems/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 29/12 12:00 · **6/10** (Guide RAG entreprise, bonnes pratiques d’intégration de connaissances)
  *Titre original : Article: Feeding Enterprise Knowledge Into RAG Systems: From Confluence to Markdown to AI Search*
  > This article presents a pipeline that turns enterprise Confluence content into an interlinked Markdown corpus for human search and retrieval-augmented generation. It details graph-aware crawling, ADF conversion, link rewriting, and incremental synchronization, followed by SQLite-based chunking and h
- [Best of 2026 : les développeurs utilisant Anthropic Claude Code confrontés à une crise de drainage de tokens](https://devops.com/best-of-2026-claude-code-quota-limits-usage-problems) — *DevOps.com*, 28/12 19:00 · **6/10** (Crise de consommation de tokens Claude, impact pratique pour devs)
  *Titre original : Best of 2026: Developers Using Anthropic Claude Code Hit by Token Drain Crisis*
  > Anthropic’s Claude Code users report Max tier quotas exhausting in under 20 minutes. Explore the “Cache-22” of prompt caching, session limits, and why AI coding “opacity” is stalling developer workflows.
- [Niels Provos sur bcrypt, les honeypots, les agents IA et les scénarios d’échec imaginés](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) — *GitHub Blog*, 29/12 17:00 · **5/10** (Blog de Niels Provos, perspectives sur agents IA et sécurité)
  *Titre original : Niels Provos on bcrypt, honeypots, AI agents, and imagining how things go wrong*
  > The co-creator of bcrypt talks about writing crypto code in Canada, the alleged birth of the hackathon, Google Safe Browsing, securing AI agents, cybersecurity EDM, and the forge. The post Niels Provos on bcrypt, honeypots, AI agents, and imagining how things go wrong appeared first on The GitHub Bl
- [Votre étiqueteur IA lit peut‑être le nom de l’étiquette plutôt que votre définition](https://hackernoon.com/your-ai-labeler-may-be-reading-the-label-name-not-your-definition?source=rss) — *HackerNoon*, 29/12 17:12 · **4/10** (Problème d’étiquetage AI, pertinence limitée aux équipes ML)
  *Titre original : Your AI Labeler May Be Reading the Label Name, Not Your Definition*
  > AI labelers can give the right label without following your definition. Here is what new research shows, and a simple swap test to check yours.

## Vidéos à regarder (10)

- [OS AI Coding Agents vs Claude Code: The $1,400 Engineering Pivot](https://www.youtube.com/watch?v=WdTCALdqBxY) — *AI Workflow Lab*, 30/12 06:17
  > Analyse du basculement architectural et des coûts d’infrastructure lorsqu’on remplace les assistants de codage IA gérés par des agents de codage Claude, avec un focus sur les différences de dépenses de calcul.
- [Google Antigravity vs Claude Code: Free AI Coding Agent or $20 Pro, Who Wins? 🤯](https://www.youtube.com/watch?v=DS--ng8wNBA) — *Tool Tank*, 30/12 02:55
  > Comparaison entre Google Antigravity (gratuit) et Claude Code (abonnement 20 $) sur le même prompt, pour déterminer quel agent de codage IA offre les meilleures performances.
- [I Tested Blood, the New Programming Language for AI Agents](https://www.youtube.com/watch?v=bRuoIfdMvjw) — *Hyperautomation Labs*, 30/12 00:12
  > Test du nouveau langage de programmation « Blood » dédié aux agents IA, incluant installation, création d’un petit outil agent et retour d’expérience détaillé.
- [7 Claude Code tricks for faster coding](https://www.youtube.com/watch?v=bZPi4cVPY6M) — *One Dev, Many Agents*, 30/12 00:00
  > Sept astuces pratiques pour accélérer le codage avec Claude Code, comme l’utilisation de la commande /plan, le collage d’images de bugs et l’exécution directe de tests npm.
- [Claude Code & AI Agent Loops: Add This 7th Layer](https://www.youtube.com/watch?v=N9wtrabd-1w) — *Cameron Corniuk*, 29/12 23:07
  > Ajout d’une septième couche aux boucles d’agents IA avec Claude Code, expliquant comment maintenir la stabilité d’une boucle d’agents fonctionnant 24 h/24.
- [FastAPI MCP Just Launched: Turn Your API Into AI Agent Tools](https://www.youtube.com/watch?v=OvzAzpUNSOs) — *SharLogic*, 29/12 21:00
  > Lancement de FastAPI MCP, qui transforme en une seule ligne les fonctions d’API Python en outils utilisables par Claude et ChatGPT.
- [AI Agent vs Agentic AI: What’s the Real Difference? | LogicMojo](https://www.youtube.com/watch?v=6X0rWovMxrE) — *Logicmojo*, 29/12 18:13
  > Distinction claire entre « AI Agent » et « Agentic AI », avec une explication pratique des problèmes résolus par chaque approche.
- [Connect Any AI Agent to Live Tools via MCP in n8n (Zero Custom HTTP Nodes) | Dossier #03](https://www.youtube.com/watch?v=-Gn7Y26dExo) — *JSONBourneAI*, 29/12 17:31
  > Tutoriel montrant comment connecter n’importe quel agent IA à des outils en direct via le protocole MCP dans n8n, sans créer de nœuds HTTP personnalisés.
- [Fast Anything Is a Free Tool That Lets Claude Code Rebuild Your Slowest Code in Rust](https://www.youtube.com/watch?v=05GMsbfN4N0) — *Nick Automates*, 29/12 16:41
  > Présentation de Fast Anything, un outil gratuit qui permet à Claude Code de réécrire du code Rust pour le rendre jusqu’à 100 fois plus rapide.
- [Claude Code Plan Mode vs 1 Prompt: Same App, Two Results](https://www.youtube.com/watch?v=ypE95qYR5dE) — *Ali Ahmed | Let's Build AI Systems*, 29/12 16:30
  > Comparaison entre le mode Plan et un seul prompt dans Claude Code pour développer la même fonctionnalité, illustrant les différences de résultats et de flux de travail.

## Podcasts à écouter (10)

- [Governance & Ownership for AI Agents — Building Trustful Agentic AI with Clear Roles, Boundaries, and Accountability](https://podcasts.apple.com/us/podcast/governance-ownership-for-ai-agents-building-trustful/id6846525037?i=1000810069498&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 30/12 07:00
  > Analyse de cadres de gouvernance structurés, comme le Cloud Adoption Framework de Microsoft, pour établir des rôles, des limites et une responsabilité claire des agents IA.
- [Privacy by Design for AI Agents — How Agentic AI Must Enforce Consent, Retention, and Secure Delegation](https://podcasts.apple.com/us/podcast/privacy-by-design-for-ai-agents-how-agentic-ai-must/id6846525037?i=1000810069082&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 30/12 06:45
  > Examen de la façon dont les agents IA doivent intégrer la confidentialité dès la conception, en gérant le consentement, la rétention des données et la conformité au AI Act de l’UE.
- [Llama 3.2 Vision + Ollama: Chat with Images LOCALLY](https://podcasts.apple.com/us/podcast/llama-3-2-vision-ollama-chat-with-images-locally/id6826121800?i=1000806209951&uo=4) — *Leon van Zyl: Build With AI Agents*, 30/12 00:37
  > Démonstration de Llama 3.2 Vision avec Ollama, permettant de discuter avec des images en local sans passer par le cloud.
- [Llama.cpp for FULL LOCAL Semantic Router](https://podcasts.apple.com/us/podcast/llama-cpp-for-full-local-semantic-router/id6826123216?i=1000801022545&uo=4) — *James Briggs: Building AI Apps and Agents*, 30/12 00:37
  > Présentation de Llama.cpp comme routeur sémantique entièrement local, offrant des performances rapides pour le traitement de texte.
- [Superfast RAG with Llama 3 and Groq](https://podcasts.apple.com/us/podcast/superfast-rag-with-llama-3-and-groq/id6826123216?i=1000800705467&uo=4) — *James Briggs: Building AI Apps and Agents*, 30/12 00:30
  > Tutoriel sur la mise en place d’un RAG ultra‑rapide en combinant Llama 3 et la plateforme d’inférence Groq.
- [The Future of AI Deployment: From Conversations to Business Results](https://podcasts.apple.com/us/podcast/the-future-of-ai-deployment-from-conversations/id1809760056?i=1000810032592&uo=4) — *The Agentic AI Podcast*, 30/12 00:00
  > Discussion sur la transformation du dialogue IA en résultats concrets pour les entreprises, avec des tâches automatisées et un service client fiable.
- [The Future of Computing Is a Conversation — Kwindla Hultman Kramer, Deepgram](https://podcasts.apple.com/us/podcast/the-future-of-computing-is-a-conversation/id1674008350?i=1000810021019&uo=4) — *Latent Space: The AI Engineer Podcast*, 29/12 22:57
  > Entretien avec Kwindla Hultman Kramer sur l’avenir de la conversation IA comme interface principale pour l’informatique, illustré par un concierge de conférence intelligent.
- [DeepSeek V4 Pro + Hermes Agent: Build n8n Workflows via Chat](https://podcasts.apple.com/us/podcast/deepseek-v4-pro-hermes-agent-build-n8n-workflows-via-chat/id6844158038?i=1000806212510&uo=4) — *Derek Cheung | AI Agents Automation*, 29/12 20:00
  > Guide pratique pour créer des workflows n8n via le modèle DeepSeek V4 Pro et l’agent Hermes, montrant l’intégration de la génération de code dans les automatisations.
- [Anthropic Umber Finch, AWS Bedrock Codex — AI News Dec 29](https://podcasts.apple.com/us/podcast/anthropic-umber-finch-aws-bedrock-codex-ai-news-dec-29/id6817748791?i=1000809947171&uo=4) — *AI Engineering Briefing: Daily AI News for Software Engineers*, 29/12 12:33
  > Actualités techniques : révélation d’Umber Finch d’Anthropic, aperçu du nouveau service Bedrock Managed Agents d’AWS et leurs implications pour les développeurs d’agents IA.
- [The Autopilot Problem: Keeping Engineers Sharp When AI Runs On-Call | Rootly's Sylvain Kalache](https://podcasts.apple.com/us/podcast/the-autopilot-problem-keeping-engineers-sharp-when-ai/id1776879655?i=1000809926181&uo=4) — *Chain of Thought | AI Agents, Infrastructure & Engineering*, 29/12 10:00
  > Analyse du problème d’autopilote où l’IA prend en charge la garde‑à‑vous, avec des données sur l’augmentation des incidents et les risques pour les ingénieurs.

## Écartés comme hors sujet (43)

- [ZDNET Names Malwarebytes Best Software of 2026, With Incogni Runner-Up](https://windowsforum.com/news/zdnet-names-malwarebytes-best-software-of-2026-with-incogni-runner-up.459105/) — *Windows Forum*, 30/12 07:12
  > In a year when every app seemed to sprout a chatbot, ZDNET handed its top software honor to an antivirus program. The publication named Malwarebytes the best software product of 2026 and made the data removal service Incogni its runner-up. Somewhere, a sparkle-shaped AI button is sulking. Neither pi
- [Designing QR Code Access for Event Photo Galleries](https://dev.to/pavi_style_04e06eea27c230/designing-qr-code-access-for-event-photo-galleries-5ang) — *dev.to*, 30/12 07:09
  > A QR code is an easy way to open an event gallery: guests scan it and land in the browser with nothing to install. A few design choices matter. Use an unguessable link. Don't put sequential event IDs in the URL. Use a long random token. Assume the code will be shared. Someone will photograph it and 
- [815 Green Builds, 815 Suffocated Tracks: Debugging Silent VST3 Failures in a Headless Python Audio Pipeline](https://dev.to/arukun_lab/815-green-builds-815-suffocated-tracks-debugging-silent-vst3-failures-in-a-headless-python-audio-5e53) — *dev.to*, 30/12 07:08
  > For the past few weeks, my autonomous music lab has been generating a new track every 45 minutes across four genres (Lo-Fi, Minimal Electro, Cinematic, and EDM House) using Python, Spotify's pedalboard , real VST3 synths (Surge XT, Helm), and SFZ acoustic samplers. Every single cycle finished with: 
- [Top 10 Benefits of Voice First Technology for Businesses](https://dev.to/voicefirstai/top-10-benefits-of-voice-first-technology-for-businesses-57p1) — *dev.to*, 30/12 07:07
  > Technology has always played an important role in helping businesses improve productivity, communicate with customers, and simplify daily operations. However, the rise of artificial intelligence is introducing a more natural way to interact with digital systems through voice. Instead of navigating m
- [Huawei Targets AI Infrastructure in 2027 as Supply Pressures Grow](https://www.tokenpost.com/news/business/83909) — *TOKENPOST*, 30/12 06:29
  > The company forecasts that 2026 revenue will exceed 1 trillion yuan and set a record.
- [Columbia professor says AI self-awareness is already evolving](https://www.tokenpost.com/news/ai/83903) — *TOKENPOST*, 30/12 06:21
  > Hod Lipson called for humans to coexist with AI and accused Anthropic of deliberately giving a student incorrect research answers.
- [David Scott Patterson forecasts AI-driven deflation and a shift away from work](https://www.tokenpost.com/news/ai/83901) — *TOKENPOST*, 30/12 06:20
  > Patterson predicted that AI tutors would reshape education and urged organizations to prepare their systems for AI-enabled cyberattacks.
- [Microsoft AI Chief Urges Tax Shift From Labor and Floats Token Tax](https://www.tokenpost.com/news/technology/83899) — *TOKENPOST*, 30/12 06:17
  > Mustafa Suleyman also predicted a combined 100-fold increase in computing scale by the end of 2027, including model training and AI agent activity.
- [CISO Whisperer names 12 top enterprise identity platforms](https://itbrief.com.au/story/ciso-whisperer-names-12-top-enterprise-identity-platforms) — *IT Brief Australia*, 30/12 06:00
  > Security teams are widening controls as AI agents and machine identities add new access risks across cloud and hybrid enterprise systems.
- [Huawei to expand AI market share in 2027 amid geopolitical uncertainty](https://news.lavx.hu/article/huawei-to-expand-ai-market-share-in-2027-amid-geopolitical-uncertainty) — *news.lavx.hu*, 30/12 04:31
  > Huawei plans to invest heavily in AI infrastructure in 2027 while addressing supply chain bottlenecks, even as memory chip costs and weak consumer demand weigh on its device business through 2028.
- [Alpaca and Dunamu Partner to Expand Access for Investors in South Korea](https://www.01net.it/alpaca-and-dunamu-partner-to-expand-access-for-investors-in-south-korea/) — *01net*, 30/12 04:00
  > The companies will focus on expanding access to U.S. equities and strengthening connectivity between Korean investors and global marketsNEW YORK & SEOUL, South Korea--(BUSINESS WIRE)--Alpaca, a global leader in agent-first brokerage and clearing infra... L'articolo Alpaca and Dunamu Partner to Expan
- [AI artist crash: Spotify biggest AI acts lost 68% of their listeners in 6 months](https://soullessmusic.com/articles/biggest-ai-artists-december-2026) — *Hacker News*, 30/12 03:47
  > Article URL: https://soullessmusic.com/articles/biggest-ai-artists-december-2026 Comments URL: https://news.ycombinator.com/item?id=51113632 Points: 66 # Comments: 63
- [Sanders seeks AI testimony from tech leaders, warning of risks to jobs and privacy](https://superpowerdaily.com/posts/sanders-seeks-ai-testimony-from-tech-leaders-warning-of-risks-to-jobs-and-privacy) — *Superpower Daily*, 30/12 03:22
  > His letter raises concerns about workers, privacy, children and retirement benefits. The request does not confirm that the executives will attend.
- [IP-only alert correlation breaks in modern apps, and five log fields fix it](https://news.lavx.hu/article/ip-only-alert-correlation-breaks-in-modern-apps-and-five-log-fields-fix-it) — *news.lavx.hu*, 30/12 03:15
  > SysServe AI argues that grouping security alerts by client IP fails behind CGNAT and spoofable X-Forwarded-For headers. The post recommends five structured log fields plus canary checks to keep detection rules intact after refactors.
- [Seoul police seek arrest warrant over alleged AI cheating on Yonsei exam](https://superpowerdaily.com/posts/seoul-police-seek-arrest-warrant-over-alleged-ai-cheating-on-yonsei-exam) — *Superpower Daily*, 30/12 02:59
  > Investigators allege a concealed phone supplied AI-generated answers. The suspect faces an obstruction charge, and police cited concerns about evidence destruction.
- [Quoting Amos Wenger](https://simonwillison.net/2026/Dec/30/amos-wenger/) — *Simon Willison*, 30/12 02:19
  > I did enjoy writing code by hand, just like I enjoyed arguing over the merits of zero-based indexing over one-based indexing, in my twenties. Your mileage may vary: you’re entitled to your own deeply held convictions no matter your age. For me, it feels like I’ve graduated to a new level of agency. 
- [ChatGPT is not your friend](http://schwitzsplinters.blogspot.com/2026/05/chatgpt-is-not-your-friend-guest-post.html) — *Hacker News*, 30/12 02:09
  > Article URL: http://schwitzsplinters.blogspot.com/2026/05/chatgpt-is-not-your-friend-guest-post.html Comments URL: https://news.ycombinator.com/item?id=51112813 Points: 154 # Comments: 171
- [ALDER AI Launches Scholarship Program to Develop the Next Generation of Sales and Business Leaders](https://www.01net.it/alder-ai-launches-scholarship-program-to-develop-the-next-generation-of-sales-and-business-leaders/) — *01net*, 30/12 02:09
  > Students participating in the 2027 Sales Internship Program can earn up to $20,000 in scholarships in addition to their earnings as the company accelerates its expansion.OREM, Utah--(BUSINESS WIRE)--ALDER AI, a monitored video surveillance and AI thre... L'articolo ALDER AI Launches Scholarship Prog
- [KrebsOnSecurity Turns 17 After Record Traffic and Major Cybercrime Cases](https://news.lavx.hu/article/krebsonsecurity-turns-17-after-record-traffic-and-major-cybercrime-cases) — *news.lavx.hu*, 30/12 01:46
  > KrebsOnSecurity marked its 17th anniversary after a year with fewer posts but record readership. Its 2026 recap ties major cybercrime stories to AI-driven vulnerability discovery, proxy abuse, and ransomware leaders.
- [Comment on How AI Learns What You’re Willing to Pay by คอหวย lottery thai](https://www.kdnuggets.com/2017/12/how-ai-learns-different-prices.html#comment-187394) — *KDnuggets*, 30/12 01:03
  > <strong>... [Trackback]</strong> [...] Read More here to that Topic: kdnuggets.com/2017/12/how-ai-learns-different-prices.html [...]
- [Nvidia Holds 63% of AI Chip Sales, Google 25%: What Epoch AI Data Shows](https://explainx.ai/blog/nvidia-ai-chip-share-63-percent-google-tpu-25-percent-epoch-ai-q2-2026-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 30/12 01:00
  > Epoch AI says Nvidia sold 63% of AI computing power in Q2 2026 and Google TPUs 25%. The figure counts sales in H100-equivalents from estimates, so it is a guide, not an audit.
- [Oracle's $15.7 Billion Supplier Loan for OpenAI's Jalapeño Chips: What Filings Confirm and What Is Only Reported](https://explainx.ai/blog/oracle-15-7-billion-supplier-loan-openai-jalapeno-chips-broadcom-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 30/12 01:00
  > Oracle disclosed a delayed-draw loan of up to $15.7B from a supplier; Broadcom disclosed one of equal size. Reports tie them to OpenAI Jalapeño chips, but neither filing names the other company.
- [Comment on Tour of Real-World Machine Learning Problems by คอหวย lottery thai](https://www.kdnuggets.com/2015/12/tour-real-world-machine-learning-problems.html#comment-187392) — *KDnuggets*, 30/12 00:35
  > <strong>... [Trackback]</strong> [...] Find More to that Topic: kdnuggets.com/2015/12/tour-real-world-machine-learning-problems.html [...]
- [Comment on How AI Learns What You’re Willing to Pay by ศูนย์ดูแลผู้สูงอายุ](https://www.kdnuggets.com/2017/12/how-ai-learns-different-prices.html#comment-187390) — *KDnuggets*, 30/12 00:21
  > <strong>... [Trackback]</strong> [...] Info to that Topic: kdnuggets.com/2017/12/how-ai-learns-different-prices.html [...]
- [The Future of Computing Is a Conversation — Kwindla Hultman Kramer, Deepgram](https://latent.space/p/dailygram/) — *Latent Space*, 29/12 22:57
  > You ask a conference concierge which talk to go to next. It finds the right session and gives you the right room number. How long did you spend listening to dead air? Kwindla Hultman Kramer, co-founder of Daily and Head of Open Source at Deepgram, bui...
- [ITLab dice que la lista de AWS deja nuevas ofertas de IA fuera de descuentos negociados](https://www.neoteo.com/es/itlab-dice-que-la-lista-de-aws-deja-nuevas-ofertas-de-ia-fuera-de-descuentos-negociados) — *NeoTeo*, 29/12 21:45
  > ITLab atribuye a la lista de AWS nuevas ofertas de EC2 y SageMaker sin descuentos negociados; AWS publica las tarifas Rubin en dos regiones de Estados Unidos.
- [Pagos cripto de agentes de IA: qué mide la cifra](https://www.neoteo.com/es/pagos-cripto-de-agentes-de-ia-que-mide-la-cifra) — *NeoTeo*, 29/12 21:41
  > Allium calcula 68,3 millones de pagos en Q3 de 2026, pero su recuento combina dos protocolos y no acredita compras verificadas de agentes de IA.
- [Mayflower Specialty Raises Funding From Clocktower Ventures and Antler to Insure Companies Using AI](https://www.01net.it/mayflower-specialty-raises-funding-from-clocktower-ventures-and-antler-to-insure-companies-using-ai/) — *01net*, 29/12 21:38
  > “The algorithm decides, the company pays.” The first US AI liability program adds reinsurance capacity as enterprise buyers start requiring AI insurance before they sign.NEW YORK--(BUSINESS WIRE)--Mayflower Specialty, the first dedicated affirmative AI... L'articolo Mayflower Specialty Raises Fundin
- [Datasette video advent calendar retrospective](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/) — *Simon Willison*, 29/12 21:24
  > From December 1st to 25th I published a short daily video illustrating one of the features that we added to the Datasette ecosystem of tools over the course of 2026. I recorded 22 of these videos and Alex Garcia made the other 3. Here's a retrospective on the Datasette advent calendar project. Proje
- [QCon AI New York 2026: The Future of the Engineering Org](https://www.infoq.com/news/2026/12/future-engineering-org/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 29/12 19:06
  > At QCon AI New York 2026, Peter Bell, Founder and CTO of Gather.dev, presented how AI coding agents are reshaping the software development lifecycle, organizational knowledge, team structures, and engineering careers. By Daniel Dominguez
- [UI-TARS: qué revisar tras la alerta de explotación](https://www.neoteo.com/es/ui-tars-que-revisar-tras-la-alerta-de-explotacion) — *NeoTeo*, 29/12 17:48
  > The Hacker News alertó de explotación activa de CVE-2026-81735. Revisa el código instalado, el transporte, la escucha y el acceso al servidor MCP.
- [AI, Cryptography and the Digital Transformation Nobody Wants to Pay For](https://hackernoon.com/ai-cryptography-and-the-digital-transformation-nobody-wants-to-pay-for?source=rss) — *HackerNoon*, 29/12 17:41
  > AI accelerates cryptographic risks. Could a mandatory Cryptographic Readiness Label create the economic incentives needed to protect digital trust?
- [Physical AI's Future Will Be Built in Simulation, but Proven in the Real World](https://hackernoon.com/physical-ais-future-will-be-built-in-simulation-but-proven-in-the-real-world?source=rss) — *HackerNoon*, 29/12 17:00
  > Simulation can accelerate physical AI, but real-world validation and cost per reliable outcome determine whether it delivers.
- [Comment on OpenAI Releases Two Transformer Models that Magically Link Language and Computer Vision by รับปริ้น 3d](https://www.kdnuggets.com/2021/01/openai-transformer-models-link-language-computer-vision.html#comment-187370) — *KDnuggets*, 29/12 10:39
  > <strong>... [Trackback]</strong> [...] Info on that Topic: kdnuggets.com/2021/01/openai-transformer-models-link-language-computer-vision.html [...]
- [[AINews] #DeClaude — Developer sentiment toward Anthropic hits a new low... as $ANT passes $2 Trillion](https://latent.space/p/ainews-declaude/) — *Latent Space*, 29/12 07:27
  > December 28, 2026 — Gergely Orosz uninstalls Claude Desktop. Three of the top four stories on Hacker News were about Anthropic.
- [Step Code](https://www.producthunt.com/products/step-3-5-flash) — *Product Hunt*, 29/12 04:06
  > StepFun’s coding agent for long-running tasks Discussion | Link
- [What Is a Token Factory? How It Works, Costs and Limits](https://www.marktechpost.com/2026/12/28/what-is-a-token-factory/) — *MarkTechPost*, 28/12 22:47
  > A token factory is computing infrastructure that turns power and prompts into AI tokens at volume. The name covers data centers, hosted APIs and software for GPU operators. This guide explains how one works, what tokens cost to make and buy, and how to test a provider. The post What Is a Token Facto
- [Stint Browser](https://www.producthunt.com/products/stint) — *Product Hunt*, 28/12 20:52
  > A headless browser in Rust for scripts, crawlers and agents Discussion | Link
- [What Is MCP? How It Works, What It Costs and Where It Fails](https://www.marktechpost.com/2026/12/28/what-is-mcp/) — *MarkTechPost*, 28/12 17:51
  > MCP (Model Context Protocol) is an open standard that connects AI applications to tools and data. You wrap a system once as an MCP server, and any AI app that speaks MCP can use it. The post What Is MCP? How It Works, What It Costs and Where It Fails appeared first on MarkTechPost .
- [AI Media in 2026: The Rise of AI Entertainment and Interactive Worlds](https://latent.space/p/ai-media-2026/) — *Latent Space*, 28/12 16:00
  > In 2026, AI songs went viral and AI microdramas topped viewing charts, while video models generated worlds you can explore in real time.
- [Latte](https://www.producthunt.com/products/latte) — *Product Hunt*, 28/12 15:51
  > Queue up Claude Code, close your laptop, go to bed Discussion | Link
- [Best of 2026: DevOps: The Never-Ending Story](https://devops.com/best-of-2026-devops-the-never-ending-story) — *DevOps.com*, 28/12 15:00
  > A reflective take from Alan on why DevOps endures, adapts, and remains a human-centered practice in an era of platforms and AI.
- [5 formations pour se lancer dans la création de jeux vidéo](https://www.blogdumoderateur.com/selection-formation-jeux-video-332/) — *Blog du Modérateur*, 28/12 09:22
  > Besoin de monter en compétences sur la conception de jeux, du game design à la programmation sous Unity, en passant par l'IA générative et le sound design avec Wwise ? Cette sélection est faite pour vous.
