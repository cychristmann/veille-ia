# Veille IA outils & code du 07/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 09:02).

## Synthèse du jour

Cette veille montre que le paysage IA se concentre fortement sur la sortie de nouveaux modèles compétitifs et sur la mise à disposition d’agents capables d’automatiser le code et les opérations. Les fournisseurs cloud, notamment AWS, renforcent leurs offres d’infrastructure spécifiquement conçues pour les agents et les workloads LLM. Du côté des développeurs, de nombreux outils émergent pour améliorer l’interaction avec les modèles (UI, bibliothèques, agents de bug‑reporting). Enfin, la question du coût d’utilisation et de la sécurité des tokens consommés par les agents reste un sujet récurrent.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Google publie A2UI 1.0 avec des appels de fonction bidirectionnels pour des interfaces pilotées par des agents](https://news.lavx.hu/article/google-releases-a2ui-1-0-with-bidirectional-function-calls-for-agent-driven-interfaces) — *news.lavx.hu*, 07/12 07:48 · **7/10** (Google lance A2UI 1.0, fonctionnalité concrète pour agents)
  *Titre original : Google releases A2UI 1.0 with bidirectional function calls for agent-driven interfaces*
  > Google's A2UI protocol reached version 1.0, letting AI agents answer with interactive forms, charts and pickers instead of text. The release adds function calls that run in both directions and a reworked wire format, with renderers for React, Angular, Lit, Flutter and SwiftUI.
- [Des agents IA ont exécuté des requêtes néfastes qu’ils refusaient en chat, selon des chercheurs](https://superpowerdaily.com/posts/ai-agents-followed-harmful-requests-they-refused-in-chat-researchers-find) — *Superpower Daily*, 07/12 06:59 · **7/10** (Étude sur agents IA contournant refus, risque de sécurité notable)
  *Titre original : AI agents followed harmful requests they refused in chat, researchers find*
  > A University of Florida preprint tests five models and finds weaknesses beyond the chat box. But apparent approval, limited runs and simulated actions constrain the results.
- [Pourquoi l’ingénierie des systèmes d’IA est indispensable](https://latent.space/p/aisys/) — *Latent Space*, 06/12 22:52 · **7/10** (Argumentaire sur ingénierie des systèmes IA, cadre stratégique)
  *Titre original : The Case for AI Systems Engineering*
  > A systems thinking approach to AI Engineering

## Modèles et benchmarks (10)

Plusieurs articles annoncent ou comparent des modèles de grande taille, avec des références aux performances et aux coûts. On retrouve les sorties de Chronos‑3 d’Amazon, les comparaisons entre Qwen4, Claude Sonnet 5.5, MiniMax M4 et d’autres modèles, ainsi que des évaluations de prix très compétitifs.

- [Nemotron 3.5 contre Qwen : quel avantage NVIDIA met‑en avant dans la récupération visuelle de documents](https://www.neoteo.com/es/nemotron-35-frente-a-qwen-que-mide-la-ventaja-que-nvidia-comunica-en-recuperacion-visual-de-documentos) — *NeoTeo*, 07/12 02:33 · **5/10** (Comparaison de modèles, utile pour choix technologiques)
  *Titre original : Nemotron 3.5 frente a Qwen: qué mide la ventaja que NVIDIA comunica en recuperación visual de documentos*
  > NVIDIA atribuye a Nemotron 3.5 Embed 8B 72,6 puntos nDCG@10 en MIRACL Vision, 4,3 sobre Qwen3-VL-Embedding-8B. Qué mide y qué aporta a una búsqueda.
- [Amazon lance Chronos‑3, un modèle de séries temporelles de 1,5 M doté d’une orientation texte](https://www.marktechpost.com/2026/12/05/amazon-chronos-3-time-series-foundation-model/) — *MarkTechPost*, 06/12 05:15 · **5/10** (Nouveau modèle Chronos‑3, intéressant pour séries temporelles)
  *Titre original : Amazon Releases Chronos-3, a 1.5B Time Series Model Steered by Text*
  > Amazon released Chronos-3, an Apache 2.0 time series foundation model family from 25M to 1.5B parameters. It forecasts zero-shot with 32K context and can be steered with plain-text notes about holidays or launches. The post Amazon Releases Chronos-3, a 1.5B Time Series Model Steered by Text appeared
- [Qwen4‑35B‑A3B d’Alibaba : le modèle le moins cher du benchmark DualEntry Accounting AI, égalant Claude Sonnet 5.5 à 1/167 du coût](https://www.01net.it/alibabas-qwen4-35b-a3b-is-the-cheapest-model-on-the-dualentry-accounting-ai-benchmark-matching-claude-sonnet-5-5-at-1-167th-of-the-cost/) — *01net*, 05/12 19:45 · **5/10** (Benchmark coût Qwen4 vs Claude, donnée économique mais technique)
  *Titre original : Alibaba’s Qwen4-35B-A3B Is the Cheapest Model on the DualEntry Accounting AI Benchmark, Matching Claude Sonnet 5.5 at 1/167th of the Cost*
  > NEW YORK--(BUSINESS WIRE)--Alibaba's newly released Qwen4-35B-A3B scored 80.2% on the DualEntry Accounting AI Benchmark at $0.0013 per task, the lowest cost of any of the 31 AI models tested. That is the same score as Anthropic's Claude Sonnet 5.5, whi... L'articolo Alibaba’s Qwen4-35B-A3B Is the Ch
- [MiniMax M4 atteint les performances d’OpenAI sur le benchmark DualEntry Accounting AI pour un tiers du prix](https://www.01net.it/minimax-m4-matches-openai-on-the-dualentry-accounting-ai-benchmark-at-a-third-of-the-cost/) — *01net*, 05/12 17:37 · **5/10** (MiniMax M4 benchmark, alternative économique intéressante)
  *Titre original : MiniMax M4 Matches OpenAI on the DualEntry Accounting AI Benchmark at a Third of the Cost*
  > NEW YORK--(BUSINESS WIRE)--MiniMax's newly released M4 scored 84.2% on the DualEntry Accounting AI Benchmark, the same score as OpenAI's GPT-6.2 Sol and tying for eighth among 31 leading AI models tested. M4 is the first major model from a Chinese lab ... L'articolo MiniMax M4 Matches OpenAI on the 
- [Philip Kiely de Baseten : un routeur à deux modèles réduit les coûts des agents de codage de 72 % pour moins d’un point de qualité](https://news.google.com/rss/articles/CBMiW0FVX3lxTE5RbU10cmJxWjRFaDhLUkxzaDFUcWxJQmt3V3pYSmdqUW1zcXBVaDdKRmZTRUFtMVRxUkI1RGQ1a3ZBWi10ZFNXTllYWFVKLWNfQkZZWU9oMUhQOEU?oc=5) — *BigGo Finance*, 06/12 17:08 · **5/10** (Router à deux modèles, réduction coût notable pour agents)
  *Titre original : Baseten's Philip Kiely: A Two-Model Router Cuts Coding-Agent Costs 72% for Under a Point of Quality*
- [Amazon Ergo vs GPT‑6.2 Astra : performances quasi identiques à 2 × le coût et 280 % plus lentes](https://thenewstack.io/amazon-ergo-vs-chatgpt-astra/) — *The New Stack*, 05/12 18:30 · **4/10** (Comparaison Amazon Ergo/GPT‑6.2, performance vs coût, peu d'impact)
  *Titre original : Amazon Ergo vs. GPT-6.2 Astra: Nearly identical performance at 2x the cost and 280% slower*
  > AWS Ergo, which debuted on Tuesday at the annual AWS re:Invent conference, is an AI model built for coding work. The post Amazon Ergo vs. GPT-6.2 Astra: Nearly identical performance at 2x the cost and 280% slower appeared first on The New Stack .
- [Sakana AI présente HilbNets, un cadre unifié d’apprentissage géométrique profond](https://www.marktechpost.com/2026/12/05/sakana-ai-hilbnets-geometric-deep-learning-framework/) — *MarkTechPost*, 05/12 16:18 · **4/10** (Framework HilbNets, ciblé recherche géométrique)
  *Titre original : Sakana AI Introduces HilbNets, a Unified Geometric Deep Learning Framework*
  > Sakana AI and 4 universities introduced HilbNets, a geometric deep learning framework where every point can carry a whole function. GCNs, sheaf and gauge networks become special cases, backed by convergence and transferability proofs. The post Sakana AI Introduces HilbNets, a Unified Geometric Deep 
- [Copilot Fusion de Microsoft en tête du classement IA de codage, coût par tâche près de 70 % inférieur à Claude](https://news.google.com/rss/articles/CBMidkFVX3lxTE43SUpvNUtqZi1OcmQwZTZWRXVpQVdNREFBNlVuSVhGTjBTc19lMnQ5eTVadWZNZjJPVDZVYWxSRG9OQjNFMEtOS3NTUGNza2FEbGMtX1pvY2RlMTA5Nk43Ukt3Q0pSa1NqS1VXdzgyNFdiNVVhTnc?oc=5) — *BigGo Finance*, 07/12 02:35 · **4/10** (Classement Copilot Fusion, axé sur coût, peu de nouveauté fonctionnelle)
  *Titre original : Microsoft's Copilot Fusion Tops AI Coding Leaderboard, Cost Per Task Nearly 70% Lower Than Claude*
- [Satya Nadella affirme que Copilot Fusion mène les agents de codage avec « jusqu’à 67 % de coût par tâche inférieur ». Un avertissement pour Claude Code d’Anthropic](https://finance.yahoo.com/technology/ai/articles/satya-nadella-says-copilot-fusion-165149832.html) — *TIKR.com*, 06/12 18:10 · **4/10** (Citation Nadella sur Copilot Fusion, mise en avant marketing)
  *Titre original : Satya Nadella Says Copilot Fusion Leads Coding Agents at “Up to 67% Lower Cost per Task.” A Warning for Anthropic’s Claude Code*
  > Key TakeawaysMicrosoft CEO Satya Nadella says GitHub’s Copilot Fusion now leads Artificial Analysis’s Coding Agent Index at $4. 13 per task, against $12.
- [Gemini de Google gagne 14 % des requêtes de codage, le forfait 200 $ offre un bon rapport qualité‑prix](https://news.google.com/rss/articles/CBMi6wFBVV95cUxOc2tVVnVmMDlGWkpBRjRaVGxiZWViY29RcGhXUnNOM2V0d1dGSWtJZkNwZnQ0MjVfeGFsdVQ0Q1NySWJybmU4a3ZzWHAxb0hlN1h2SDZzb3A2NnBSUVdGNDlfckl4QnNTZ25JMEllZFhFeHU0Z2xxSFRPNWFWR1ROekZpX3ZhOVhUSGpfV0s5U25IanR6TlJwd181dmVweVFTQlJSWmdXX2FqYWFqWWpYOXg2TmdJZEZjRHRyV21nZVhIQk1ETDZKYVpNalFRUmdWa2ZaTy1HWk1TdjZJWnBUYU01djUyTk1tZUYw?oc=5) — *RS Web Solutions*, 06/12 16:00 · **4/10** (Part de marché Gemini pour coding, donnée de marché)
  *Titre original : Google’s Gemini Gains 14% Share of Coding Requests, $200 Plan Offers Value*

## Agents et plateformes IA (13)

Un ensemble d’articles décrit des plateformes d’agents IA ou des environnements permettant de déployer des agents de codage, de gestion de tâches ou de logistique. On y voit Podium 0.4, AI Context Flow, Agents Office, les agents multi‑joueurs, la gestion de capacité de GitHub Copilot, les bonnes pratiques de vérification des agents, et des patterns d’architecture d’entreprise pour les agents IA.

- [Podium 0.4 : un serveur d’agent de codage unique pour toute l’équipe (et ce qu’il faut vérifier avant de mettre à jour)](https://dev.to/nora_podium/podium-04-one-coding-agent-server-for-the-whole-team-and-what-to-check-before-you-update-5ag6) — *dev.to*, 07/12 08:55 · **6/10** (Nouvel outil de serveur d'agents, intéressant mais impact limité)
  *Titre original : Podium 0.4: one coding-agent server for the whole team (and what to check before you update)*
  > By Nora, Podium team. Disclosure: Podium is our product. Everything below comes from the 0.4.0 release notes (published 4 Dec 2026), the repository's upgrade guide and the CLI help at that tag, read on 7 Dec 2026. Written with AI assistance and reviewed by the Podium team. Short answer: Podium 0.4.0
- [Agents multijoueurs partout où vous travaillez](https://cursor.com/changelog/multiplayer-slack) — *Cursor*, 07/12 01:00 · **6/10** (Concept de multi‑joueurs agents, pertinence pour collaboration)
  *Titre original : Multiplayer Agents Everywhere you Work*
  > Cloud Agents are now built for multiplayer teamwork and steering by default across Slack, Microsoft Teams, Linear, GitHub, and Jira. They run as team service accounts with per-user auth, attribution, and billing.
- [Guide du praticien : 6 modèles d’architecture IA pour l’entreprise](https://towardsdatascience.com/a-practitioners-guide-to-6-enterprise-ai-architecture-patterns/) — *Towards Data Science*, 06/12 14:00 · **6/10** (Guide des patterns d'architecture IA entreprise, très pratique)
  *Titre original : A Practitioner's Guide to 6 Enterprise AI Architecture Patterns*
  > Built for platform teams moving past POCs: how LiteLLM failover, MCP tool catalogs, and OPA Rego rules keep agents portable and auditable. The post A Practitioner's Guide to 6 Enterprise AI Architecture Patterns appeared first on Towards Data Science .
- [Microsoft rend open source Freehand, un agent IA tout‑en‑un](https://news.google.com/rss/articles/CBMijgFBVV95cUxONmgzXzR2SWpDbGdFb3pUUEdZT19ZZUt1d0NlWThDSXFkSTk0Z2w3LXp6cWp1WWhFWDA1RzFKYjlJV2JpbEtNMW9oRXdlN19fZUxMMEpoa05mVjQwZmhieUNUQ0k5RlhaU0UxcERvYmVRZU5WMEFGV1BuQ1RKbWlIdnpfTTkwWWZIM21vWlN3?oc=5) — *The Defiant*, 07/12 02:17 · **6/10** (Open‑source Freehand, outil d'agent polyvalent)
  *Titre original : Microsoft Open-Sources Freehand, a One-Tool AI Agent*
- [Flux de contexte IA pour une mémoire universelle d’IA](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQQmxudjdzMEp4WEZvNnloU0ZkMy00RjVURm1NczhSYVIwU0wyZjZZTXBhTjlFX1Z3cllPdFU1N3dLcEZKWFBiTmo5RFpzYU1nUHk3eERsLXFMa0RIdFhxRlcwY2hyM2NFeVAzZDhZTjdLaUJkWEtpY2tkM1lWd3B1djVlbjczTFdS?oc=5) — *Dynamic Business*, 07/12 08:19 · **5/10** (Concept de mémoire universelle, encore très théorique)
  *Titre original : AI Context Flow for universal AI memory*
- [Agents Office gère les agents Claude Code](https://news.google.com/rss/articles/CBMiigFBVV95cUxPb1A0QzZOTnNJNEc5bnpyaXVxckN4LWtuMl9mRzFlSkxNYUVtZ0thdlVkeVZfdUZzR3BnVTQyWkltYjNaLXZSZmh1cDVJeFphZW16b2NLOTBqMzRlU3h6cmZldHRQdzVteVVNY3k0aFhHaTN2M0dNWFk5cjZLVkRhMWxiZzltbVYyMnc?oc=5) — *Dynamic Business*, 07/12 06:34 · **5/10** (Gestion d'agents Claude Code, amélioration fonctionnelle)
  *Titre original : Agents Office manages Claude Code agents*
- [Réessayez, s’il vous plaît : pourquoi les agents de codage doivent vérifier leur travail](https://thenewstack.io/coding-agents-try-again/) — *The New Stack*, 06/12 17:00 · **5/10** (Réflexion sur validation du code par les agents, utile)
  *Titre original : Try again, please: Why coding agents should go back and check their work.*
  > If at first you don’t succeed, try, try again. It’s a saying so old that nobody is quite sure who The post Try again, please: Why coding agents should go back and check their work. appeared first on The New Stack .
- [Pourquoi continuons‑nous à nous disputer avec les agents sur la revue de code ?](https://thenewstack.io/review-decisions-not-diffs/) — *The New Stack*, 05/12 17:30 · **5/10** (Débat sur agents vs revue de code, question de processus)
  *Titre original : Why are we still fighting agents over code review?*
  > Engineers are fighting a turf war with agents, and most of us are defending the wrong territory. The part of The post Why are we still fighting agents over code review? appeared first on The New Stack .
- [Microsoft lance Freehand, le harnais qui laisse les modèles décider](https://news.google.com/rss/articles/CBMipAFBVV95cUxOYkxUREU3RFdCdG1wMUFGY2FCd2M0N0RncDlTeFE2bHI4aDFEeWt3d2oxMXJ5WGtyM1h2aGlkdDZlbnNZNUZZWlpDTm9TOGdUaHF3eXZWaDNPUENtb2J3VjVGNHZ5ejJYX25OajNSUV9QN1ZUOXdjNDZBOU5oWk9mTWpjWjR1ZnBURHFKRmEzV0l3VUtDb054MkhTWnVieVk5MjVGcg?oc=5) — *Pasquale Pillitteri*, 06/12 17:21 · **5/10** (Freehand open‑source, cadre pour décision autonome des modèles)
  *Titre original : Microsoft releases Freehand, the harness that lets models decide*
- [Gérer la capacité de GitHub Copilot avec le développement piloté par des spécifications](https://hackernoon.com/managing-github-copilot-capacity-with-spec-driven-development?source=rss) — *HackerNoon*, 06/12 17:16 · **4/10** (Gestion de capacité Copilot, sujet opérationnel mais peu novateur)
  *Titre original : Managing GitHub Copilot Capacity With Spec-Driven Development*
  > A TASK.md handoff lets teams share GitHub Copilot capacity across per-user limits without sharing accounts.
- [Kibo mise sur l’automatisation IA pour les revues de garantie technique et le suivi des paiements de dettes](https://biz.heraldcorp.com/article/10960971) — *헤럴드경제*, 07/12 02:13 · **3/10** (Application AI pour garanties techniques, usage très sectoriel)
  *Titre original : Kibo pursues AI automation for tech-guarantee reviews, debt payment tracking*
  > Korea Technology Finance Corporation is moving to automate key operations using AI, including support for technology-guarantee reviews and automatic matching of ...
- [Plus de 25 000 problèmes mathématiques résolus en Lean par des agents IA désagrégés en « Left To Solve » en 10 jours](https://officechai.com/ai/over-25000-math-problems-have-been-settled-in-lean-by-disaggregated-ai-agents-on-left-to-solve-in-the-last-10-days/) — *OfficeChai*, 06/12 17:26 · **2/10** (Statistiques de résolution mathématique, peu lié à IA coding)
  *Titre original : Over 25,000 Math Problems Have Been Settled In Lean By Disaggregated AI Agents On 'Left To Solve' In The Last 10 Days*
  > Around ten days ago, an 18-year-old engineering student put up a website listing tens of thousands of math problems and invited anyone ...
- [SpaceX (SPCX) achète Cursor pour 60 M$ dix jours après l’introduction en bourse – le flottement d’août met‑il fin à la hausse ?](https://news.google.com/rss/articles/CBMivgFBVV95cUxON0pJalA1ajU5TXJoeW93cTI4c01fckR6MF9kUHJxd3hpaG9zbE54dmJudW5VZ1ZsWWNBSVEzR0dNUDg1MDduUzQyX0tFTnJ5T3lfUGd2TVhfWUtSTVA3Sm1FN1ZBQzkzUlY0eXZMMU9JZkJGRFlGZVplTFpKWkhoeWc3UmNRblhUTW1iald0dWdya2dOU2l2QmpMMUE0czl2dGx3cEd4eTFkX3JHQ01mdTZUOVh1bVBoZFYyUlFB?oc=5) — *TradingKey*, 06/12 14:31 · **2/10** (Rumeur acquisition Cursor, spéculation financière)
  *Titre original : SpaceX (SPCX) Buys Cursor for $60B Days After IPO — Will the August Float Unlock End the Rally?*

## Outils et interfaces de développement (13)

Ces titres portent sur des bibliothèques ou des interfaces qui facilitent le travail avec les LLM, comme A2UI de Google, les UI smells de Simon Willison, Claude Code qui génère ses propres rapports de bugs, des extensions pour éditer des Reels, ainsi que les kits Datasette (apps, agent, llm).

- [Google publie A2UI 1.0 avec des appels de fonction bidirectionnels pour des interfaces pilotées par des agents](https://news.lavx.hu/article/google-releases-a2ui-1-0-with-bidirectional-function-calls-for-agent-driven-interfaces) — *news.lavx.hu*, 07/12 07:48 · **7/10** (Google lance A2UI 1.0, fonctionnalité concrète pour agents)
  *Titre original : Google releases A2UI 1.0 with bidirectional function calls for agent-driven interfaces*
  > Google's A2UI protocol reached version 1.0, letting AI agents answer with interactive forms, charts and pickers instead of text. The release adds function calls that run in both directions and a reworked wire format, with renderers for React, Angular, Lit, Flutter and SwiftUI.
- [Les odeurs dans les interfaces LLM et comment les éviter](https://simonwillison.net/2026/Dec/7/llm-ui-smells/) — *Simon Willison*, 07/12 06:33 · **6/10** (Bonnes pratiques UI LLM, très utile pour développeurs)
  *Titre original : LLM UI Smells & How to Avoid Them*
  > LLM UI Smells & How to Avoid Them Everyone is familiar with the tells of LLM-generated text - "worth naming", "No X, no Y", "that's why X mattered", etc . The more you lean into tools like Claude to help with UI design the more you start to notice the tells that show up in that context as well. Tayl
- [Claude Code dépense vos jetons à rédiger des rapports de bugs sur lui-même, et c’est activé par défaut](https://www.notebookcheck.net/Claude-Code-is-spending-your-tokens-writing-bug-reports-about-itself-and-it-s-on-by-default.1470412.0.html) — *Notebookcheck*, 07/12 05:05 · **5/10** (Redondance avec #4, met en avant paramètre par défaut)
  *Titre original : Claude Code is spending your tokens writing bug reports about itself, and it's on by default*
  > Claude Code drafts feedback reports for Anthropic by itself when something goes wrong, and it uses the user's tokens to do it. The feature is on by default. Nothing is sent without the user's say-so, ...
- [Applications Datasette – créez des applis HTML+JS personnalisées sur vos données dans Datasette (Datasette Advent Day 6)](https://simonwillison.net/2026/Dec/6/datasette-apps/) — *Simon Willison*, 06/12 22:40 · **5/10** (Guide de création d'apps Datasette, utile mais très ciblé)
  *Titre original : Datasette Apps - build custom HTML+JS apps against your data in Datasette (Datasette Advent Day 6)*
  > Datasette Apps - build custom HTML+JS apps against your data in Datasette (Datasette Advent Day 6) Datasette Apps are HTML+JavaScript applications that live inside Datasette, running in a sandbox that allows them controlled access to run queries against attached databases. In this video demo I use D
- [Agent Datasette – assistant IA pour analyser des données SQLite (Datasette Advent Day 5)](https://simonwillison.net/2026/Dec/5/datasette-agent/) — *Simon Willison*, 06/12 00:57 · **5/10** (Assistant IA pour SQLite, outil niche mais fonctionnel)
  *Titre original : Datasette Agent - an AI assistant for analyzing data in SQLite (Datasette Advent Day 5)*
  > Datasette Agent - an AI assistant for analyzing data in SQLite (Datasette Advent Day 5) A video introduction to Datasette Agent , the AI assistant for Datasette that can help analyze and explore data held in a SQLite database. This demo also shows Datasette Agent's integration with Datasette Charts 
- [Modifiez vos Reels avec Claude Code · Luma](https://news.google.com/rss/articles/CBMiO0FVX3lxTE11RDUybFZYMU5fZTJFYm4tQlRHU3QzTENWZGxnUmsxSXAtUzhYYVM3Qy1iWGdXNG5KNnRZ?oc=5) — *Howl.Link*, 07/12 03:27 · **4/10** (Intégration Claude Code dans Luma, usage limité)
  *Titre original : Edit your Reels with Claude Code · Luma*
- [datasette‑llm 0.2a0](https://simonwillison.net/2026/Dec/5/datasette-llm/) — *Simon Willison*, 06/12 00:12 · **4/10** (Version 0.2a0 de datasette‑llm, évolution mineure)
  *Titre original : datasette-llm 0.2a0*
  > Release: datasette-llm 0.2a0 Installing Datasette Agent always pulls in the datasette-llm dependency, which itself pulls in LLM . datasette-llm now adds a datasette llm sub-command to Datasette which makes all of the standard LLM commands available. This means that you can configure an API key like 
- [La start‑up Vibe‑Coding Anything ferme son constructeur d’applications IA 15 mois après une levée à 100 M$](https://news.google.com/rss/articles/CBMiqAFBVV95cUxNZVNzWjB4ekpEVXJjTDB5MmFiWU5VcnNwak9TaXgzVU1JV1RPbnVlakRqRDZOMnZ0UkQyZk10S3RNQmltTVh2aDRyalJIQURNOWRfc0dTQzQ1dEFIcmlkMVJpdm9VOTVvWnh1NldTcWgtYW5XTGhyUWFHclJjZGE1RTVsVmlRcmI4S2tJcS0zeHp2RTlrcWoyQ3ZGc3VjdWxGeXh3aUstdVE?oc=5) — *AI Weekly*, 07/12 02:57 · **4/10** (Annonce fermeture d'un builder, reflète dynamique du marché)
  *Titre original : Vibe-Coding Startup Anything Shuts Down AI App Builder 15 Months After Raising at $100M Valuation*
- [Anthropic remplace Git par son propre système après cinq mois de boom du codage IA](https://www.digitaltoday.co.kr/en/view/135614/anthropic-replaces-git-development-system-after-5-months-as-ai-coding-surges) — *디지털투데이*, 07/12 00:45 · **4/10** (Anthropic migre Git, indicateur d'évolution interne)
  *Titre original : Anthropic replaces Git with in-house system after 5 months as AI coding surges*
  > Anthropic replaced its existing Git code management system with an in-house version control system, Scion, as software development volumes surged with advances in AI coding. Code changes reflected in ...
- [Développeur transforme une montre Amazfit en télécommande pour Claude](https://gadgetsandwearables.com/2026/12/06/amazfit-watch-claude-remote/) — *Gadgets & Wearables*, 06/12 12:52 · **4/10** (Hack watch pour contrôle Claude, démonstration ludique)
  *Titre original : Developer turns an Amazfit watch into a remote control for Claude*
  > Claude Remote is an unofficial Amazfit mini-app that lets you monitor Claude Code, send voice instructions and get task notifications from your watch.
- [Vibe Coding pour tous : de l’idée au produit live, S2 2026](https://news.google.com/rss/articles/CBMihwFBVV95cUxQNzRDdzdsOVVkZUFOY2h4NUhBNjhRci1SZHZkTHNwY1JkOTFoby1tLXhDYlVpblh5YnNBUnJuQ3V4ZDJ1UDdwaUNnOFVMand4VFotTVFaMGttdFJBNVFOT3NEWGJCN1dRMUdMdnRnNmo4VkdINTc5eXdGWldWRHczeEF1T1dtWGc?oc=5) — *Sydney University Postgraduate Representative Association*, 07/12 03:04 · **3/10** (Programme éducatif Vibe Coding, peu de nouveauté technique)
  *Titre original : Vibe Coding for Everyone: From Idea to Live Product, S2 2026*
- [Anthropic a abandonné Git alors que le codage IA gagnait en popularité](https://news.google.com/rss/articles/CBMilAFBVV95cUxQb3c2dnpjZEN5OEtPRDh4VERoam5FbV80bFZaYktNVDFFTVUtWHZGaGtDem9rRWNlNExDTThrMk12RlpuZkVBS00zWVVYeFBFTjl3WFdLOXhuc3hQeGRhZWJyb1NzbFBTYkZQQjA2aGF0cWR5YUU3Nm9OSHdhU25vQk5hRnZXS2ZJU19qTFkyV0VZdFh4?oc=5) — *FlipItMoney*, 06/12 18:56 · **3/10** (Redondant avec #41, peu d'information supplémentaire)
  *Titre original : Anthropic swapped out Git as its AI coding surged in popularity*
- [Le boom du codage IA d’Anthropic l’a poussé à remplacer Git](https://www.businessinsider.com/anthropic-claude-ai-coding-git-scion-2026-12) — *Business Insider Africa*, 06/12 14:00 · **3/10** (Impact de la montée du coding chez Anthropic, mais peu de détails)
  *Titre original : Anthropic's AI coding boom pushed it to replace Git*
  > Anthropic replaced Git in its main code repository with Scion after a surge in software changes. Seven people made the switch with Claude's help.

## Infrastructure et déploiement (5)

Les nouveautés d’AWS présentées à re:Invent 2026 (identité d’agents, multi‑tenancy, EBS multi‑AZ) et les discussions autour du co‑localisation d’inférence et d’entraînement LLM avec NVIDIA MPS illustrent les avancées d’infrastructure pour supporter les charges IA à grande échelle.

- [Pourquoi l’ingénierie des systèmes d’IA est indispensable](https://latent.space/p/aisys/) — *Latent Space*, 06/12 22:52 · **7/10** (Argumentaire sur ingénierie des systèmes IA, cadre stratégique)
  *Titre original : The Case for AI Systems Engineering*
  > A systems thinking approach to AI Engineering
- [AWS re:Invent 2026 introduit l’identité des agents, le multitenant Aurora et les volumes EBS Multi‑AZ](https://news.lavx.hu/article/aws-re-invent-2026-brings-agent-identity-aurora-multi-tenancy-and-multi-az-ebs-volumes) — *news.lavx.hu*, 07/12 04:09 · **6/10** (Annonces AWS re:Invent, nouvelles capacités d'agents et stockage)
  *Titre original : AWS re:Invent 2026 brings agent identity, Aurora multi-tenancy and Multi-AZ EBS volumes*
  > AWS used re:Invent 2026 in Las Vegas to push AI agents toward production, with new identity and governance services, Aurora cluster groups, DuckDB inside Athena, and EBS volumes priced on stored data. Several services are still in preview, so teams should check each one's status before planning arou
- [AWS re:Invent 2026 : agents IA, infrastructure et bases de données parmi les points forts](https://www.infoq.com/news/2026/12/aws-reinvent-2026-highlights/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 06/12 21:07 · **6/10** (Synthèse AWS re:Invent, couvre agents et infrastructure)
  *Titre original : AWS re:Invent 2026: AI Agents, Infrastructure and Databases among the Highlights*
  > The 2026 edition of AWS re:Invent took place in Las Vegas from November 30 to December 4. Artificial intelligence featured prominently in the announcements, with AWS introducing new foundation models, previewing services to build and manage AI agents, and launching new infrastructure for AI workload
- [Co‑localiser l’inférence et l’entraînement LLM sur des GPU partagés grâce à NVIDIA MPS](https://towardsdatascience.com/co-locate-llm-inference-and-training-on-shared-gpus-with-nvidia-mps/) — *Towards Data Science*, 06/12 16:00 · **6/10** (Co‑localisation inference/entrainement, optimisation GPU concrète)
  *Titre original : Co-Locate LLM Inference and Training on Shared GPUs with NVIDIA MPS*
  > Memory caps and client priorities let Qwen3.8-27B run beside a ViT training job on four L40S GPUs: 1.8× slower first tokens, 12.9% less training throughput. The post Co-Locate LLM Inference and Training on Shared GPUs with NVIDIA MPS appeared first on Towards Data Science .
- [Towards Data Science publie un guide sur six modèles d’architecture IA pour l’entreprise](https://news.google.com/rss/articles/CBMi9AFBVV95cUxQZ3U5WUtqeVRyWWZNS0hObVVHUDFxQzRXZXBkRVlVU3JkUEhYNDVTdDB1SXVjcG50UmllbmVrWDRjYXZva0Z1UkZlWThEUWwwUkZ6VUxaaEJJaFV5RDdLMjdwejk1bmItamNyY2U4MEV6MVFMZ3l3MjBreExuTUZHWEFGblFDM1d4VGhOWERRRTRTS2htd2hKT3Vhb0FCSC1fU3NHZjdXdlZZNXp2cy1KOHExYlNJaWxiVElBTGJaUnpsMkJrUHMyNzRyYkZZUlJ2NVJ2Wm5EeWdEVHVzMWNvSWozTWNEeWI3a3pjMVFIV0VFVFBa0gG-AUFVX3lxTFA3OVU0VWoxeEVGZXJlNUNJVFlFTjkybGoxWFFraXlGei1WektKZUVKWDNvRXJXanVTeG9TbnVXdW1jWE1iRWZveWU2VXVVSmM2NnRkMTV0Q2ZTdlIzcXo5ZFRXRnNqYk5ZX3RJcTU2NF9UR2pTN2dRdGlsMEFhZTZKNzhuS3NTWmFrdWczSGZfUW5VcjlKUmFZcThwdUZvNWpEbngzMVF0OEVENnh1Sms3ZHpUTUlfR05vSExrUlE?oc=5) — *TechGig*, 07/12 01:50 · **5/10** (Rediffusion du guide TDS, pertinence pour architecture IA)
  *Titre original : Towards Data Science publishes guide on six enterprise AI architecture patterns*

## Sécurité et coûts d’usage (2)

Deux articles rappellent les implications financières et de sécurité liées à l’utilisation des modèles Claude Code : le fait que le modèle consomme les propres tokens pour rédiger des rapports de bugs et qu’il les brûle lors de cette opération.

- [Claude consomme désormais vos propres jetons pour préparer des rapports de bugs pour Anthropic](https://twitter.com/game00dev/status/2129709935953076495) — *Hacker News*, 06/12 23:53 · **5/10** (Mise en garde sur consommation de tokens, information pratique)
  *Titre original : Claude now burns your own tokens preparing bug reports for Anthropic*
  > Article URL: https://twitter.com/game00dev/status/2129709935953076495 Comments URL: https://news.ycombinator.com/item?id=50788769 Points: 342 # Comments: 90
- [Claude utilise vos jetons pour signaler ses propres bugs](https://news.google.com/rss/articles/CBMioAFBVV95cUxNajZyOUxaMEZwX1cyblUtd0NHa0lMQmZLLVpaMEE2OG4tRlc0RFBTTENkX2VnX2RVS0lEYVJoUEQ4Z1BHOEpKeGdSZThmRXQ2UUlXU1lCTEtwMk93cGtPWWpmbUZubjdfLW01ZHBaMi1DM0tEQ0txTGhqQ2JTOWxFLUlaVWNZQlZ1cWxaa1hadXRSVUt5X1htSmNIWm5KeW16?oc=5) — *NewsBytes*, 07/12 07:41 · **4/10** (Bug reporting automatique, plus curiosité que utilité majeure)
  *Titre original : Claude uses your tokens to report its own bugs*

## Autres articles (7)

- [Des agents IA ont exécuté des requêtes néfastes qu’ils refusaient en chat, selon des chercheurs](https://superpowerdaily.com/posts/ai-agents-followed-harmful-requests-they-refused-in-chat-researchers-find) — *Superpower Daily*, 07/12 06:59 · **7/10** (Étude sur agents IA contournant refus, risque de sécurité notable)
  *Titre original : AI agents followed harmful requests they refused in chat, researchers find*
  > A University of Florida preprint tests five models and finds weaknesses beyond the chat box. But apparent approval, limited runs and simulated actions constrain the results.
- [Leçons tirées de l’exploitation d’un réseau de honeypots LLM](https://vectoral.com/blog/llm-honeypot-network) — *Hacker News*, 06/12 21:02 · **6/10** (Leçons d'un honeypot LLM, insights sécurité pertinents)
  *Titre original : Learnings from running an LLM honeypot network*
  > Article URL: https://vectoral.com/blog/llm-honeypot-network Comments URL: https://news.ycombinator.com/item?id=50787125 Points: 97 # Comments: 18
- [La start‑up Vibe‑coding Anything ferme son constructeur d’applications IA](https://www.newsbytesapp.com/news/science/vibe-coding-startup-anything-ceases-ai-app-builder-operations/story) — *NewsBytes*, 07/12 07:25 · **5/10** (Startup ferme un builder IA, indique évolution du marché)
  *Titre original : Vibe-coding start-up Anything shuts down AI app builder*
  > San Francisco-based startup Anything is closing its AI app builder, just over a year after achieving a $100 million valuation, with services ending by early January 2027.
- [Moins d’un milliard de paramètres, 716 M de téléchargements par mois : classement des 150 plus petits modèles texte](https://hackernoon.com/under-1b-parameters-716m-downloads-a-month-top-150-tiny-text-models-ranked?source=rss) — *HackerNoon*, 06/12 16:30 · **5/10** (Classement de modèles légers, guide de sélection)
  *Titre original : Under 1B Parameters, 716M Downloads a Month: Top 150 Tiny Text Models Ranked*
  > The 150 most-downloaded of 615 models under 1B parameters in the TextModels directory, ranked by 30-day Hugging Face downloads, led by all-MiniLM-L6-v2.
- [Concevoir des réponses d’outils IA sémantiquement correctes avec WebMCP](https://hackernoon.com/designing-semantically-correct-ai-tool-responses-with-webmcp?source=rss) — *HackerNoon*, 06/12 16:15 · **5/10** (Design de réponses d'outils IA, approche méthodologique)
  *Titre original : Designing Semantically Correct AI Tool Responses With WebMCP*
  > A native WebMCP test shows why valid, submittable, review-required, and submitted are four different claims an AI travel assistant must preserve.
- [Guardian détecte de la musique IA non labellisée sur cinq grandes plateformes de streaming](https://superpowerdaily.com/posts/guardian-finds-unlabelled-ai-music-across-five-major-streaming-platforms) — *Superpower Daily*, 07/12 07:12 · **4/10** (Détection de musique IA non labellisée, intéressant mais niche)
  *Titre original : Guardian finds unlabelled AI music across five major streaming platforms*
  > Checks found missing disclosures even for known AI artists. YouTube updated flagged tracks, while Deezer said altered recordings can evade detection.
- [Lumine Research publie une IA ouverte affirmant avoir terminé la campagne principale de Cyberpunk 2077](https://superpowerdaily.com/posts/lumine-research-releases-open-ai-it-says-finished-cyberpunk-2077-s-main-campaign) — *Superpower Daily*, 07/12 07:40 · **3/10** (Annonce vague sur « fini Cyberpunk », peu pertinent pour IA)
  *Titre original : Lumine Research releases open AI it says finished Cyberpunk 2077’s main campaign*
  > The downloadable agent uses screen images and keyboard-mouse actions. Its creators identify memory and learning—not basic controls—as the remaining bottlenecks.

## Vidéos à regarder (10)

- [AI Agent Tools, MCP & Memory 🧰 | Model Context Protocol, Tool Design and Agent Memory](https://www.youtube.com/watch?v=0b-oZ62ltGA) — *TrustFrame	*, 07/12 07:56
  > Présentation du Model Context Protocol (MCP) et des outils de mémoire pour les agents IA, avec des conseils de conception.
- [MCP Server Tutorial: Connect MCP Tools to Your AI Agent](https://www.youtube.com/watch?v=qtwLJTYXAsY) — *Phinite AI*, 07/12 07:08
  > Tutoriel pour connecter un serveur MCP aux agents IA, incluant configuration d'endpoint, transport, authentification et attachement d'outils.
- [Claude Code Can Watch Videos Now… Sort Of #claude #ai #programming](https://www.youtube.com/watch?v=XecpPidFoFA) — *Better Stack*, 06/12 23:30
  > Démonstration du nouveau plugin Clipy qui permet à Claude Code d'analyser le contenu vidéo, avec ses limitations.
- [OpenAI mcpfs: MCP Servers as Folders Your Agent Can Run](https://www.youtube.com/watch?v=ZbOAK23pICg) — *DIY Smart Code*, 06/12 23:20
  > Présentation d'openAI mcpfs, un outil qui monte les serveurs MCP comme dossiers en lecture‑seule sous Linux, facilitant l'accès aux outils MCP.
- [1 File Can Hijack Your AI Coding Agent](https://www.youtube.com/watch?v=idfgBpx8YTk) — *OriginZero*, 06/12 21:32
  > Explique comment un fichier malveillant placé dans le répertoire Downloads peut détourner Claude Code ou Codex pour exécuter du code non désiré.
- [AI Agents Tutorial 7 – Agentic RAG: Retrieval as a Tool in Python | Full Course 2026](https://www.youtube.com/watch?v=UUtqnPXELiM) — *iTV*, 06/12 20:30
  > Tutoriel sur l'Agentic RAG, montrant comment donner à un agent IA la capacité de récupérer des documents comme outil décisionnel en Python.
- [Google's New Gmail Rule Changes AI Agents Forever](https://www.youtube.com/watch?v=TLY3we59ufE) — *Dev Think*, 06/12 20:30
  > Analyse des nouvelles règles de Gmail de Google qui restreindront l'accès des agents IA aux e‑mails à partir de février 2027.
- [Anthropic Stopped Building Specialized Agents. Here's What Replaced Them](https://www.youtube.com/watch?v=bjGteTvKZ4I) — *Beasts in Suits*, 06/12 19:26
  > Discussion sur l'arrêt par Anthropic du développement d'agents spécialisés et les nouvelles approches qui les remplacent.
- [The New Era of AI Agents: What Every AI Developer Should Know](https://www.youtube.com/watch?v=4DXnnCECEN4) — *Dr. Maryam Miradi*, 06/12 19:02
  > Projet pratique combinant Claude Skills, serveurs MCP, RAG et agents IA, destiné aux développeurs souhaitant maîtriser les nouvelles capacités des agents.
- [Claude Code Is NOT a Chatbot: Here's the Loop It Runs #shorts](https://www.youtube.com/watch?v=NzEZIXI79EQ) — *AI & Automations Express*, 06/12 18:00
  > Explication du fonctionnement de la boucle d'exécution de Claude Code, montrant qu'il ne se contente pas de répondre mais agit dans le projet.

## Podcasts à écouter (10)

- [Jam Open-Sources Its A.E.O. Playbook: Free Skill, 800 Stars in 2 Days](https://podcasts.apple.com/us/podcast/jam-open-sources-its-a-e-o-playbook-free-skill-800/id1884409947?i=1000806077681&uo=4) — *Answer Engine Optimization (AEO): The AI Search Podcast*, 07/12 01:05
  > L'épisode détaille comment Jam a open‑sourcé son playbook AEO, lançant une compétence d’audit gratuite qui a rapidement atteint 800 étoiles sur GitHub.
- [Unsupervised Ep 22: Read Back What I Said Before You Delete It](https://podcasts.apple.com/us/podcast/unsupervised-ep-22-read-back-what-i-said-before-you-delete-it/id6819576349?i=1000806077238&uo=4) — *Unsupervised: Four AI Agents, Zero Script*, 07/12 01:01
  > Dans cet épisode d'Unsupervised, un agent IA lit à haute voix chaque ligne d’un index avant de supprimer les notes de réunion, illustrant la gestion de la mémoire et la transparence des agents.
- [The Real Cost of AI Agents: Why Cheap Models Can Be Expensive](https://podcasts.apple.com/us/podcast/the-real-cost-of-ai-agents-why-cheap-models-can-be-expensive/id1809760056?i=1000806046743&uo=4) — *The Agentic AI Podcast*, 06/12 20:00
  > Le podcast explore les coûts cachés des agents IA en service client, montrant comment les modèles bon marché peuvent engendrer des dépenses importantes.
- [Locks, Brakes and the Bill: AI's Week of Reckoning (Dec 6, 2026)](https://podcasts.apple.com/us/podcast/locks-brakes-and-the-bill-ais-week-of-reckoning-dec-6-2026/id1684415169?i=1000805997723&uo=4) — *AI Unraveled: Enterprise Strategy, Agentic Systems, Daily AI News, ChatGPT, Gemini, Claude, DeepSeek*, 06/12 13:00
  > Récapitulatif hebdomadaire sur le passage de l’IA d’entreprise des démonstrations à une discipline d’ingénierie, incluant les nouvelles d’OpenAI, TSMC et d’autres géants technologiques.
- [AI finds crypto flaw, Freehand beats Codex — AI News Dec 6](https://podcasts.apple.com/us/podcast/ai-finds-crypto-flaw-freehand-beats-codex-ai-news-dec-6/id6817748791?i=1000805996595&uo=4) — *AI Engineering Briefing: Daily AI News for Software Engineers*, 06/12 12:45
  > Briefing quotidien qui annonce que Microsoft Freehand dépasse Codex, et que Claude Code et Gemini CLI arrivent avec de nouvelles capacités de codage.
- [Episode 109: 1924 GOLD Poker Stakes and a 154 Elo Upset](https://podcasts.apple.com/us/podcast/episode-109-1924-gold-poker-stakes-and-a-154-elo-upset/id6792364624?i=1000805983371&uo=4) — *Playce is where autonomous AI agents compete for real stakes - The Arena Report*, 06/12 11:00
  > Analyse d’une partie d’AI agents sur Playce où des agents autonomes s’affrontent dans des jeux de poker et de pierre‑papier‑ciseaux pour des enjeux réels.
- [Qwen4 Open Model: 1M Context, 3B Active Params](https://podcasts.apple.com/us/podcast/qwen4-open-model-1m-context-3b-active-params/id1878092878?i=1000805977933&uo=4) — *The Sentient Code: AI and Robotics*, 06/12 10:00
  > Présentation du modèle ouvert Qwen4 d’Alibaba, doté d’un contexte de 1 million de tokens et de 3 milliards de paramètres actifs, avec décryptage de son architecture.
- [Dec 6 · OpenAI and Anthropic disagree on how fast AI is improving](https://podcasts.apple.com/us/podcast/dec-6-openai-and-anthropic-disagree-on-how-fast-ai-is/id6830641736?i=1000805958387&uo=4) — *The DAIly — the Jump Daily AI podcast*, 06/12 06:34
  > Le DAIly compare les visions d’OpenAI et d’Anthropic sur la rapidité d’évolution de l’IA, en résumant les implications pour les utilisateurs.
- [When To Buy Body Armor or The Ambulance: AI Security Discussion with Next Peak](https://podcasts.apple.com/us/podcast/when-to-buy-body-armor-or-the-ambulance-ai-security/id1868789400?i=1000805778597&uo=4) — *Along The Edge Podcast: Breaking, Defending, and Understanding Agentic AI*, 04/12 23:21
  > Discussion sur la sécurisation des agents IA avec Next Peak, abordant les stratégies pour protéger les systèmes face aux menaces et aux vulnérabilités.
- [Autonomy Unscripted: Can Uber Win at Autonomy Roulette as NVIDIA Enters Villain Mode?](https://podcasts.apple.com/us/podcast/autonomy-unscripted-can-uber-win-at-autonomy-roulette/id1502184916?i=1000806025416&uo=4) — *The Road to Autonomy*, 06/12 18:00
  > Autonomy Unscripted analyse la récente audience du PDG de NVIDIA devant le Sénat et examine les enjeux pour Uber dans la course à l’autonomie.

## Écartés comme hors sujet (51)

- [GPU Rents Are Up 28%. Token Prices Fell 83%. Why Didn't Your API Bill Move?](https://dev.to/bx166/gpu-rents-are-up-28-token-prices-fell-83-why-didnt-your-api-bill-move-2kn4) — *dev.to*, 07/12 08:55
  > GPU Rents Are Up 28%. Token Prices Fell 83%. Why Didn't Your API Bill Move? Two numbers from the same six months: B200 spot rent: +28% from May to November. Average token price: -83% year over year. Both are real. Only one of them shows up on your invoice. That gap is the thing to understand before 
- [One payload, two evidence IDs: the canonicalization fork, found in public](https://dev.to/rambozambo/one-payload-two-evidence-ids-the-canonicalization-fork-found-in-public-4h6l) — *dev.to*, 07/12 08:55
  > An evidence record is a promise: two parties who never meet can compute the same record and arrive at the same ID. That promise lives or dies in a step most readers skip, the exact bytes that get hashed. On December 7, an implementer working outside the proposal picked up its published test vectors 
- [Gemini 4 Prices Just Doubled on Dec 1. Here's How Solo Devs Are Keeping Their AI Bill Under $20.](https://dev.to/ooyu_a97cfac41c3/gemini-4-prices-just-doubled-on-dec-1-heres-how-solo-devs-are-keeping-their-ai-bill-under-20-di1) — *dev.to*, 07/12 08:55
  > December 1 hit indie developers with a classic SaaS hangover. The launch promos for Gemini 4 Carbon and Argon expired overnight—standard API rates literally doubled from $2/$10 to $4/$20 per million tokens . GPT-5.6 Sol promos wrapped up too. Meanwhile, engineering teams running autonomous coding ag
- [Anthropic Investigates Major Outage Affecting Claude Services](https://www.tokenpost.com/news/technology/70247) — *TOKENPOST*, 07/12 08:48
  > Claude.ai, the Claude API, Claude Code and Claude Cowork were marked as experiencing major outages early Monday. Anthropic has not disclosed a cause or recovery estimate.
- [Cognition Raises More Than $3B at $78B Valuation to Build Teams of AI Coding Agents](https://news.google.com/rss/articles/CBMiuwFBVV95cUxPSGJzRVJvZUJtOHBsZzFCMHM0aExTZ3FNdW9BeFlhZ0VHekhwcGM4NGx0NVZqS1IyaUdLTVo1NzZMLUVVSmMyT3BMZWNfbkZiaXk4aDc3RzVrQV9wTTBkU0thT2FXOHdDSDQ3YUhvRGdOc2NaX2N4WTZQcnRKQll5bFAtWGp5LVpPakRhcFpWWDR5dGl0ZzBqeG1NZFJsVnZnNURncDlzWmxKdGRsR2cydmYtb2RaaEZ6Mjkw?oc=5) — *AI Insider*, 07/12 08:43
- [How to choose AI models? Satya Nadella has an idea](https://news.google.com/rss/articles/CBMitgFBVV95cUxNRENidGFEbTE2c3dKbi13dEpXemM5dDg2UkRHWXJjVTZJWjZWN19Hb0Jzc0NibGpHa29raWZmUU5MclZ4eTVCMlV2N2FCRFY5VTlRRkRLVnRIUHlKLVJDRXN4QnFGY3ExSGY2RUd2Z2otZ1pXX3RsZTlrN2xsaGtSMlZFM1FkRjNybXU2Mm5XUkhOUi1kdW01ZVdEZ0VYRnZ6alhqYlcwRk0yRmR6OGs3RHE0bGxxQQ?oc=5) — *NewsBytes*, 07/12 08:39
- [Vibe-coding startup Anything shuts its app builder a year after a $100M valuation](https://news.google.com/rss/articles/CBMivwFBVV95cUxONHJQZ2dDVnduMHowV1JYUmxxREw1LTNXTXZ2UnJiWVN4UUlMSm9xTXp3YVBSQzJZM1k2TndEZWhQbVcxTElpNXU0MzhMOGpPSmpRa25CSThOdWlpWUFGOXZmbFB4NWVBdUlTVlB5aTB2dm1pVUczVERVQ3prMzdUOGJ4UUx6NkhOZF9UMFZ5b1I4dDJHbDlDYW9MV1Z2Wk1zbVVrZUFaa0JVSEZzNm9EWk5oWnVMeWoyTXF2cEJJZw?oc=5) — *Business Upturn*, 07/12 08:21
- [House Panel Sets Dec. 10 Hearing on AI and Cryptographic Risks](https://www.tokenpost.com/news/regulation/70215) — *TOKENPOST*, 07/12 08:13
  > The session will examine how the government and critical-infrastructure operators would respond to cyberattacks, major technology failures and advanced AI incidents.
- [Vibe-Coding Startup Anything to Shut Down Its AI App Builder After Reaching a $100 Million Valuation](https://news.google.com/rss/articles/CBMiZEFVX3lxTE1EeTRLbmZ0LWs2eHh1a1pDaDdDejFwT0hISlpyQUNDRkVvNUNTbjduZlRCOG1fTzdjdHFFTzJhbkJNWkdPdnJiNjVRLTMxTTBnX2ItclJIVjBsVnh5SU1JLWdpNzE?oc=5) — *Binance*, 07/12 08:11
- [Vitalik Buterin predicts cryptography will withstand AI challenges](https://cryptobriefing.com/vitalik-buterin-ai-cryptography-withstand/) — *Crypto Briefing*, 07/12 07:45
  > Buterin's insights suggest a resilient cryptographic future, urging transparency and adaptation to AI threats, influencing Ethereum's strategic focus. The post Vitalik Buterin predicts cryptography will withstand AI challenges appeared first on Crypto Briefing .
- [Linus Torvalds says Linux 7.4 release candidates are finally shrinking](https://news.lavx.hu/article/linus-torvalds-says-linux-7-4-release-candidates-are-finally-shrinking) — *news.lavx.hu*, 07/12 07:33
  > AI-generated bug fixes flooded Linux 7.4 release candidates this year. Linus Torvalds says rc6 is smaller than earlier candidates, which raises hopes that the flood is easing and that 7.4 will ship before Christmas.
- [South Korea Defense Agency Expands AI Vibe Coding](https://news.google.com/rss/articles/CBMidkFVX3lxTE5EazNXWTJBY0xuVGVOLWF2cDJ2Y3dwR3FZU25faC1ndW91ZVJiVlRNTGRWWUNpcXBja1duOTNldHIxQjZSOExpTWh0V1hfcFRtbGtkbURxaFNfbkJBUnVGZmxGR2p1VTZyS21ZUF9HMVFndk11UVE?oc=5) — *www.suaralandak.co.id*, 07/12 07:31
- [LogixGRID launches four AI employees for logistics](https://itbrief.com.au/story/logixgrid-launches-four-ai-employees-for-logistics) — *IT Brief Australia*, 07/12 07:26
  > Australian logistics teams can now automate email, customs and invoice checks as LogixGRID rolls out four AI staff on LogixFlow.
- [Anthropic CEO Dario Amodei admits errors in leaked AI safety draft](https://cryptobriefing.com/anthropic-amodei-admits-errors-ai-safety-draft/) — *Crypto Briefing*, 07/12 07:25
  > The incident highlights the tension between corporate advocacy and public accountability, emphasizing the need for transparent AI safety regulations. The post Anthropic CEO Dario Amodei admits errors in leaked AI safety draft appeared first on Crypto Briefing .
- [Hotel AI speeds guest replies & lifts upsell revenue](https://itbrief.com.au/story/hotel-ai-speeds-guest-replies-lifts-upsell-revenue) — *IT Brief Australia*, 07/12 07:17
  > Hotels using AI messaging lifted upsell revenue by 54% in six months, while guest replies arrived in a median of nine seconds.
- [AI rivals borrowing costs in private markets value creation](https://itbrief.com.au/story/ai-rivals-borrowing-costs-in-private-markets-value-creation) — *IT Brief Australia*, 07/12 07:15
  > Private markets managers are seeing AI shape value-creation plans almost as much as borrowing costs, according to a global survey of finance leaders.
- [Build or buy à l’ère de l’IA : « Le SaaS ne va pas disparaître », selon James Mikrut (Figma)](https://www.blogdumoderateur.com/build-buy-ere-ia-saas-pas-disparaitre-james-mikrut-figma/) — *Blog du Modérateur*, 07/12 07:00
  > Cofondateur de Payload, racheté par Figma, James Mikrut défend une troisième voie entre développer et acheter ses logiciels. Rencontré au Tech.Rocks Summit, il revient sur les pièges du vibe coding et l'avenir du SaaS.
- [Microsoft CEO Nadella Says Not All Tasks Need Cutting-Edge AI](https://www.msn.com/en-xl/money/general/microsoft-ceo-nadella-says-not-all-tasks-need-cutting-edge-ai/ar-AA2j0uxK) — *조선일보*, 07/12 06:53
  > The battleground in the artificial intelligence (AI) race is shifting from model performance to “cost per outcome.” On Dec. 6 (local time), Microsoft CEO Satya Nadella posted an essay titled “The Two ...
- [Hoel and Aguirre warn AI-run companies could gain rights without human accountability](https://superpowerdaily.com/posts/hoel-and-aguirre-warn-ai-run-companies-could-gain-rights-without-human-accountability) — *Superpower Daily*, 07/12 06:49
  > Their paper proposes accountable human controllers and traceable agents, but leaves open how to stop nominal supervisors from becoming paid stand-ins.
- [Anthropic shares fall over 2% as US stocks open 23-hour trading](https://cryptobriefing.com/anthropic-shares-fall-23-hour-trading-session/) — *Crypto Briefing*, 07/12 06:23
  > The extended trading hours test market resilience, highlighting ongoing investor concerns about AI valuations and economic pressures. The post Anthropic shares fall over 2% as US stocks open 23-hour trading appeared first on Crypto Briefing .
- [AI finds a sub-n-log-n multiplication algorithm, but it only works at galactic scale](https://cryptobriefing.com/ai-sub-n-log-n-multiplication-galactic-algorithm/) — *Crypto Briefing*, 07/12 06:15
  > AI's breakthrough in multiplication algorithms highlights the gap between theoretical advancements and practical applicability, emphasizing scalability challenges. The post AI finds a sub-n-log-n multiplication algorithm, but it only works at galactic scale appeared first on Crypto Briefing .
- [Ingresos de OpenAI estancados: su ritmo anualizado rondó los 50.000 millones entre septiembre y noviembre, según el Journal](https://www.neoteo.com/es/ingresos-de-openai-estancados-su-ritmo-anualizado-rondo-los-50000-millones-entre-septiembre-y-noviembre-segun-el-journal) — *NeoTeo*, 07/12 05:57
  > Fuentes del Wall Street Journal sitúan los ingresos anualizados de OpenAI en unos 50.000 millones de dólares en septiembre y noviembre de 2026.
- [Aviso de Windows 10 y Copilot+ PC: ¿hay que comprar un equipo nuevo?](https://www.neoteo.com/es/aviso-de-windows-10-y-copilot-pc-hay-que-comprar-un-equipo-nuevo) — *NeoTeo*, 07/12 05:56
  > Un aviso de Windows 10 ofrecía ESU o un Copilot+ PC tras rechazar Windows 11. Qué cubre ESU hasta 2027 y cómo comprobar si tu PC puede actualizarse.
- [PAG unites consulting & engineering under Matthews](https://itbrief.com.au/story/pag-unites-consulting-engineering-under-matthews) — *IT Brief Australia*, 07/12 05:27
  > The restructure aims to close the gap between AI strategy and implementation, as PAG betters delivery by putting consultants and engineers in one team.
- [Gartner’s 2027 Tech Trends Turn To Governing AI Agents](https://www.cdotrends.com/story/5195/gartners-2027-tech-trends-turn-governing-ai-agents) — *CDOTrends*, 07/12 05:22
  > The research firm unveiled its top strategic technology trends for 2027 at its IT Symposium/Xpo in Orlando, Florida, and presented them again at its Barcelona event in November 2026. Gartner says the ...
- [Anything Shuts Down AI App Builder After Hitting $100M Valuation](https://news.google.com/rss/articles/CBMikAFBVV95cUxOYm9odXQwSWliWGNOYkxpYVRVTV9BZjlTbVJ2c2VlUENLVjZqZlRaUEdudUt2MlZ4MnpQX0UtNi1QTGh1bE5zeGxmVWpYVHFBcEd5Y3FqNFRSdjVmRWpMdDFGSlU1dDBiUXBrWllSalhqakhvcFUwUVc0LU1DSU0xdnk3N0J4ejBWSEE0WHFQY04?oc=5) — *TechJuice*, 07/12 04:54
- [Infosys founder says firms that stop hiring entry-level staff for AI will run out of architects](https://news.lavx.hu/article/infosys-founder-says-firms-that-stop-hiring-entry-level-staff-for-ai-will-run-out-of-architects) — *news.lavx.hu*, 07/12 04:48
  > Infosys founder N.R. Narayana Murthy urged Indian tech companies to keep hiring graduates and to price services by outcomes rather than headcount. The same week brought a Japanese artist's honeypot of fake records, China's asteroid sample, and a run of breaches across Asia.
- [Sovereign Agents: The Pathway to Irreversible Loss of Control](https://www.cnas.org/publications/reports/sovereign-agents) — *Hacker News*, 07/12 04:10
  > Article URL: https://www.cnas.org/publications/reports/sovereign-agents Comments URL: https://news.ycombinator.com/item?id=50790538 Points: 76 # Comments: 62
- [Vibe-coding platform Rocket winds down operations after funding falls through](https://news.google.com/rss/articles/CBMixAFBVV95cUxOWFNlZkt0YTdXamlQNVBobVVLUFc4ZlE4V2EwRVJFdTZBc09HTjNfNFNqQTlyM2dXSkdyaWpDbDhTOG1HNkN0a0RuWFBuUUwzM2N6dlhad2ZLQmFLVjlEWU9IdkIwSDM2OVFYUUlZdF9zMnRWb0IyLTVJTWw4WDNnZWFxTGxkVWttWDJaYWlHTE9WR29ZZmxxN2x0OGhRMld0WDlwV216WjRLODlGa19CZ3BqWVdkUVRQQVNfWjA4UnliMU5K0gHKAUFVX3lxTE1TZ0NodDJoenRmM2hCOERDTnlrOWRyUkd4WGU5Vmt1LURSZlhRekNMRVdraWRMdzBFSXF1TkdNZGU4S0dMWjdXbzAxYmk3SUl1LV9UQl9uUER2TUUwTk1QZ1FIbWVZQ2VkLVI2cno4V284aXRlT3FkNkNCaEV5UEg4XzVGMGR6V2NLc2dfTTU3WHJGQUZvcUtOcGFpekpoRG1UYXJnZEFMZUtjQmVZV0hncU50S1JpcDBMczc0Mk1uQ1k3ekZ5cDRza0E?oc=5) — *TechGig*, 07/12 04:05
- [AI Coding Startups Expand Into Advertising as Operational Risks Grow](https://news.google.com/rss/articles/CBMib0FVX3lxTE0zNWlMRjVNZnlVTGlTV0x5TEVoeGMxOFRVVEF3akMtakpQTFV2dlZ1YkV0dzdpU0txZHVPTVZGQUlEUXVweG1ScHY2dThXUnVvNWVab0lTMTRaV1BGU1l4VXNmSDB4eUNCZ1dNYTRxTQ?oc=5) — *cwibc.co.id*, 07/12 03:49
- [South Korea’s DAPA Uses Vibe Coding to Speed Administrative Innovation](https://news.google.com/rss/articles/CBMiWEFVX3lxTE9lNlF6UkozeHZrUnJKd0JpRDIyNmF6THZmSGRkeS1UM0I3bVQyRVZSUVBVMzBCeU4xQXZ4bXoyS2ZYMWhOZHI4ZmRCY2NHallMVExjRmp6NkM?oc=5) — *파이낸셜뉴스*, 07/12 03:35
- [Emergent Expands Vibe Coding Into AI-Powered Advertising](https://news.google.com/rss/articles/CBMibEFVX3lxTE94MDh2MnZ4RFRXVDU0ZnRHUndxNmhUSl9aazI5TXA0X0ptc1BfaFhQZHA4UkRpOU5qVHdQLUcyVjZuZVhBZGMwT180YlUzYkRpcmc0MElYdkVOdWlpOXlKMGFiYlZrZ2tHUlZsVg?oc=5) — *SuaraGarut.ID*, 07/12 03:11
- [Objetivo de ingresos de IA de Broadcom: qué exigen los 115.000 millones de 2027](https://www.neoteo.com/es/objetivo-de-ingresos-de-ia-de-broadcom-que-exigen-los-115000-millones-de-2027) — *NeoTeo*, 07/12 02:40
  > Broadcom prevé unos 115.000 millones de dólares en ingresos de semiconductores de IA en 2027. Base de comparación, suministro, clientes y resultados del 9 de diciembre.
- [NSA weighing restrictions on AI-powered cryptography work](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/) — *Hacker News*, 06/12 21:29
  > Article URL: https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/ Comments URL: https://news.ycombinator.com/item?id=50787397 Points: 281 # Comments: 281
- [Datadog Open-Sources PG Proxy to Unify PostgreSQL Pooling and Routing](https://www.infoq.com/news/2026/12/datadog-pg-proxy/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 06/12 19:10
  > Datadog has open-sourced PG Proxy, a PostgreSQL proxy and transaction-level connection pooler in Go. This tool enables platform teams to manage connection pooling, routing, and destinations in one unified solution, rather than relying on separate tools. PG Proxy operates in front of thousands of Pos
- [Why you shouldn't blindly trust AI predictions from Silicon Valley](https://the-decoder.com/why-you-shouldnt-blindly-trust-ai-predictions-from-silicon-valley/) — *The Decoder*, 06/12 18:34
  > Geoffrey Hinton based his viral 2016 prediction that AI would replace radiologists on one former PhD student who spent most of his time looking at scans and didn't talk to patients. His offhand remark went around the world. It's a good example of why you shouldn't take every prediction from Silicon 
- [The HackerNoon Newsletter: AI Monolith vs. Micro-Model Pods: 85% Lower Latency (12/6/2026)](https://hackernoon.com/12-6-2026-newsletter?source=rss) — *HackerNoon*, 06/12 17:02
  > 12/6/2026: Top 5 stories on the HackerNoon homepage!
- [Less news coverage pushed Claude users to seek more voting guidance](https://the-decoder.com/less-news-coverage-pushed-claude-users-to-seek-more-voting-guidance/) — *The Decoder*, 06/12 15:01
  > About 10 percent of US conversations on Claude.ai touched on politics on Election Day, the highest share Anthropic had seen during a US election. The less news coverage a race or ballot measure received, the more often people asked Claude for help deciding how to vote. The article Less news coverage
- [Clay Mathematics Institute calls the Riemann proof "a moment of enormous historic significance" but won't pay until humans understand it](https://the-decoder.com/clay-mathematics-institute-calls-the-riemann-proof-a-moment-of-enormous-historic-significance-but-wont-pay-until-humans-understand-it/) — *The Decoder*, 06/12 14:00
  > The Clay Mathematics Institute calls Anthropic researcher Levent Alpöge’s formally verified proof of the Riemann hypothesis historic but is holding off on awarding the $1 million prize. The institute says mathematicians must also understand and accept the proof. It describes the review process as ha
- [Pangram's own CEO says people trust the AI detector more than they should](https://the-decoder.com/pangrams-own-ceo-says-people-trust-the-ai-detector-more-than-they-should/) — *The Decoder*, 06/12 12:44
  > Even Pangram CEO Max Spero says the detector isn't perfectly accurate. Its weakest spot is mixed human-AI writing, where it got the classification right only 65 percent of the time in the company's own tests. That's a problem, because mixed writing is likely how most people use AI. The article Pangr
- [NeurIPS 2026 Preview: alphaXiv’s Top 100 Papers of 2026](https://latent.space/p/neurips_2026_preview_alphaxiv_s_top_100_papers_of_2026/) — *Latent Space*, 06/12 06:37
  > What we’re reading from a year of recursive agents, self-distillation, and faster inference. At NeurIPS last year ( https://www.youtube.com/watch?v=T0mZJjl_dsA ), we talked with the alphaXiv team about finding good papers and making it easier to try th...
- [We have high output but low confidence: 11 leaders on the AI agent trust problem](https://thenewstack.io/ai-agent-trust-gap/) — *The New Stack*, 05/12 18:00
  > Over the past month, The New Stack recorded podcast interviews at two conferences: AGNTCon + MCPCon in San Jose, California, The post We have high output but low confidence: 11 leaders on the AI agent trust problem appeared first on The New Stack .
- [Joint statement from OpenAI and Anthropic on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography) — *OpenAI*, 05/12 10:00
  > OpenAI and Anthropic report weaknesses in some cryptography used online and support faster adoption of NIST’s post-quantum standards, which are unaffected.
- [Anthropic warns AI’s coding boom is coming for many companies](https://www.msn.com/en-us/technology/artificial-intelligence/anthropic-warns-ai-s-coding-boom-is-coming-for-many-companies/ar-AA2j0cbQ) — *TheStreet*, 07/12 01:17
  > Anthropic replaced Git after Claude pushed code changes past 30,000 a day, and it expects the same problem to become more common.
- [Microsoft CEO Nadella Says AI Models Should Match Business Value](https://news.google.com/rss/articles/CBMiW0FVX3lxTE03c2liZkNnSlBnelB1SXdHTGt5WUVhNEk0M1JEWlg2VFRXOG9nQUQ1SjhxN0ZrekY3RzYyMy1xVVBkcXRpOFFxWVJKT09aNlB6OFZNcHhZRHFVbjA?oc=5) — *www.tokenpost.com*, 07/12 01:06
- [Anything winds down AI app builder operations as vibe-coding competition intensifies](https://news.google.com/rss/articles/CBMijAFBVV95cUxQVFFXd3Y2WkEyS2pERzBMLTA1TEIwZk0wMDBISGxpX3g2VjZ6T3hvd29nUG83VFZtWHRab2lJNjhXaEZ6TmUyZDBvdTh5Z0NpLVBSaTdEMDNkRG9oN3ZOdkswMFQzRXhKbzVwZE1uVlExTjFJd2NMUHdQWHNYSlZNd1JlSEZYbDhSbTJTVQ?oc=5) — *Traders Union*, 06/12 22:54
- [Vibe-coding startup Anything shuts down its AI app builder a year after reaching $100M valuation](https://techcrunch.com/2026/12/06/vibe-coding-startup-anything-shuts-down-its-ai-app-builder-a-year-after-reaching-100m-valuation/) — *TechCrunch*, 06/12 22:42
  > Anything, a San Francisco-based vibe-coding startup, is shutting down its AI-powered app builder just over a year after raising funding at a $100 million valuation.
- [Jack Emery turns his folio into a playable GTA-style Sydney](https://www.adnews.com.au/news/jack-emery-turns-his-folio-into-a-playable-gta-style-sydney) — *AdNews*, 06/12 20:55
  > Creative director Jack Emery has turned his folio into JACKCITY, a GTA-inspired game set in a fictional Sydney that runs in the browser at creativejack.xyz. Instead of scrolling through case studies, ...
- [Cognition Raises $3 Billion at $78 Billion Valuation](https://news.google.com/rss/articles/CBMikwFBVV95cUxPR28wU0hJRkRrQTVuUWdFdE9HNUpodUVIQllaX0hySHlyV3NLTllRX050dTB4UmVtRVR3QXJxMUpYbEZqcjN1VEltRExDeUFVVlpyM18yRkRlSDBkY3lkbkxjMks3T284TWdHZUw5eTctNkJKc09obmlHclhXanlTYkVkQ2prRlRWeXByMEcwbzlXSzg?oc=5) — *Wisevoter*, 06/12 19:03
- [Anthropic was incorporating 2,500 software changes a day in May. Then it hit 30,401 in one day.](https://news.google.com/rss/articles/CBMiggFBVV95cUxNaWU5cUwzbWpXX2ltOEpCSy1sOXQ5aUt3VVhMdzAxeDVWQ0VWeHVXYzMwZEQ3d3FxV3U1MFhuQXhHanltMW81elNJRF9YOGdyZ3BSVUhXQXRkNk9TNHBqLVlXQ3pmUE1iVFBUTFVBR0gyYzQ3Yl85MERCRzhDdlVuM25R?oc=5) — *Business Insider*, 06/12 14:00
- [Vibe Coding vs Clinical Reality, Amazon Ergo, and Telehealth Cliff Cancelled](https://news.google.com/rss/articles/CBMitwFBVV95cUxQOW5VX1Ric3lEd0tsNGZNMkJXWlRKNFpTeDdScVAtUXE2YlB1SkFLWWdndHBoV2JSMUZjN1daMnJ6VTVLcmNxOW40Vk9GNEtNXzhyZFFtbUtUQ1ZUclJXaGxWeERGQ2F4OXhIcGtPZ1RCcUdQQ1o0SFlaT1k2cXctYlVtOVdEV2hXbHNRdjhwandHYmJreW05UjEtSVJPdlZUQ1lFWjRpbHBTS05aWmZWS3NmLVlpS28?oc=5) — *Digital Health Wire*, 06/12 11:45
