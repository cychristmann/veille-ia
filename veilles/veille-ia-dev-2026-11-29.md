# Veille IA outils & code du 29/11/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 08:20).

## Synthèse du jour

La veille du jour révèle une activité intense autour des outils et modèles IA réutilisables. D’une part, plusieurs acteurs publient de nouveaux modèles (OCR, MoE, frameworks d’entraînement) et des bibliothèques open‑source destinées aux développeurs. D’autre part, les agents de code comme Claude Code ou Copilot continuent de se déployer, avec des implémentations locales, des intégrations spécifiques et des cas d’usage concrets (ports de jeux, révision de PR). Le domaine de la génération visuelle progresse également, les illustrations pilotées par le code étant jugées supérieures aux images générées par les modèles classiques. Parallèlement, des études pointent des faiblesses de performance et de sécurité, rappelant que les systèmes d’IA restent perfectibles. Enfin, la communauté propose de nombreux guides et listes d’outils pour 2027, aidant les professionnels à choisir les meilleures solutions et compétences à développer.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Google améliore son framework d'entraînement open source MaxText pour les contextes longs](https://www.infoq.com/news/2026/11/google-long-context-training/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 28/11 17:00 · **8/10** (Amélioration majeure du framework MaxText pour long‑context)
  *Titre original : Google Enhances its Open-Source MaxText Training Framework for Long-Context Training*
  > To address the computational, memory, and communication bottlenecks of long-context training, Google has integrated four context-parallelism strategies into MaxText, its open-source JAX training framework, enabling LLM training with context lengths up to 14 million tokens on Cloud TPUs. By Sergio De
- [Andrej Karpathy a laissé Claude Code tourner pendant 7 heures. Il a écrit 45 000 lignes de code et sauté quelques étapes.](https://thenewstack.io/karpathy-claude-code-map/) — *The New Stack*, 28/11 16:30 · **8/10** (Claude Code 7 h, 45 k lignes, démonstration d'échelle)
  *Titre original : Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states.*
  > Andrej Karpathy asked Claude Code to populate a Civilization-style game map with real U.S. data. Seven hours and approximately 45,000 The post Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states. appeared first on The New Stack .
- [Ant Group publie LingSante-3.1-flash : un modèle MoE aux poids ouverts avec 560 milliards de paramètres totaux et 25 milliards actifs par token](https://www.marktechpost.com/2026/11/28/ant-group-lingsante-3-1-flash-open-source-medical-ai/) — *MarkTechPost*, 28/11 10:45 · **8/10** (MoE modèle 560B d'Ant Group, avancée majeure en taille)
  *Titre original : Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total Parameters and 25B Activations per Token*
  > Ant Group's Afu team open-sourced LingSante-3.1-flash, a 560B-parameter MoE medical AI model with 25B active parameters, a 1M-token context and an MIT license. It ranks first among open models on InclusionMed. The post Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total 
- [LlamaIndex lance OCRia-nano-1 : un modèle OCR de 8,1 millions de paramètres pour les CPU](https://www.marktechpost.com/2026/11/28/lamaindex-ocria-nano-1-cpu-document-parser/) — *MarkTechPost*, 29/11 06:22 · **7/10** (Nouveau modèle OCR léger, impact pour développeurs CPU)
  *Titre original : LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs*
  > LlamaIndex released OCRia-nano-1, an 8.1M-parameter open-weights OCR model that runs inside LiteParse on CPU. It reads text, rebuilds tables and recovers layout, scoring 59.2 on ParseBench-2 at 426 ms per page. The post LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs appeared fir
- [Verified Garbage utilise l'assemblage garanti par preuve et les LLM pour créer une bibliothèque de cryptographie](https://news.lavx.hu/article/verified-garbage-uses-proof-backed-assembly-and-llms-to-build-a-cryptography-library) — *news.lavx.hu*, 29/11 01:50 · **7/10** (Framework combinant preuves et LLM pour cryptographie)
  *Titre original : Verified Garbage uses proof-backed assembly and LLMs to build a cryptography library*
  > Verified Garbage is an experimental cryptography library that implements algorithms in assembly and proves those implementations match Lean specifications. Its maintainers, who also maintain pyca/cryptography, report performance against OpenSSL and AWS-LC across several algorithms and architectures.

## Modèles et frameworks IA (15)

Des publications annoncent de nouveaux modèles, frameworks ou bibliothèques open‑source, comme l’OCR nano‑1 de LlamaIndex, le framework MaxText de Google, le modèle LingSante‑3.1‑flash d’Ant Group, ou encore Azure AI Gateway. D’autres articles portent sur des outils de bas niveau, comme Verified Garbage qui utilise des LLM pour du code cryptographique, ou des projets d’infrastructure comme OpenCrawl et Stacktrace.

- [Google améliore son framework d'entraînement open source MaxText pour les contextes longs](https://www.infoq.com/news/2026/11/google-long-context-training/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 28/11 17:00 · **8/10** (Amélioration majeure du framework MaxText pour long‑context)
  *Titre original : Google Enhances its Open-Source MaxText Training Framework for Long-Context Training*
  > To address the computational, memory, and communication bottlenecks of long-context training, Google has integrated four context-parallelism strategies into MaxText, its open-source JAX training framework, enabling LLM training with context lengths up to 14 million tokens on Cloud TPUs. By Sergio De
- [Ant Group publie LingSante-3.1-flash : un modèle MoE aux poids ouverts avec 560 milliards de paramètres totaux et 25 milliards actifs par token](https://www.marktechpost.com/2026/11/28/ant-group-lingsante-3-1-flash-open-source-medical-ai/) — *MarkTechPost*, 28/11 10:45 · **8/10** (MoE modèle 560B d'Ant Group, avancée majeure en taille)
  *Titre original : Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total Parameters and 25B Activations per Token*
  > Ant Group's Afu team open-sourced LingSante-3.1-flash, a 560B-parameter MoE medical AI model with 25B active parameters, a 1M-token context and an MIT license. It ranks first among open models on InclusionMed. The post Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total 
- [LlamaIndex lance OCRia-nano-1 : un modèle OCR de 8,1 millions de paramètres pour les CPU](https://www.marktechpost.com/2026/11/28/lamaindex-ocria-nano-1-cpu-document-parser/) — *MarkTechPost*, 29/11 06:22 · **7/10** (Nouveau modèle OCR léger, impact pour développeurs CPU)
  *Titre original : LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs*
  > LlamaIndex released OCRia-nano-1, an 8.1M-parameter open-weights OCR model that runs inside LiteParse on CPU. It reads text, rebuilds tables and recovers layout, scoring 59.2 on ParseBench-2 at 426 ms per page. The post LlamaIndex Releases OCRia-nano-1: 8.1M-Parameter OCR Model for CPUs appeared fir
- [Verified Garbage utilise l'assemblage garanti par preuve et les LLM pour créer une bibliothèque de cryptographie](https://news.lavx.hu/article/verified-garbage-uses-proof-backed-assembly-and-llms-to-build-a-cryptography-library) — *news.lavx.hu*, 29/11 01:50 · **7/10** (Framework combinant preuves et LLM pour cryptographie)
  *Titre original : Verified Garbage uses proof-backed assembly and LLMs to build a cryptography library*
  > Verified Garbage is an experimental cryptography library that implements algorithms in assembly and proves those implementations match Lean specifications. Its maintainers, who also maintain pyca/cryptography, report performance against OpenSSL and AWS-LC across several algorithms and architectures.
- [Azure AI Gateway atteint la disponibilité générale en tant que service indépendant](https://www.infoq.com/news/2026/11/azure-ai-gateway-ga/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 28/11 07:47 · **7/10** (Azure AI Gateway GA, service clé pour intégration IA)
  *Titre original : Azure AI Gateway Reaches General Availability as a Standalone Service*
  > Microsoft has made Azure AI Gateway generally available as a standalone Azure service for governing access to AI models and MCP tools across providers. A free tier covers 10,000 requests per gateway per month; paid billing starts January 1, 2027; and private networking remains in preview. By Steef-J
- [Meta démocratise l'approbation automatique des revues de code avec PyTorch GreenLight](https://www.infoq.com/news/2026/11/uber-agent-spend-steady/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 27/11 15:36 · **6/10** (Auto‑approval de revues de code PyTorch, automatisation concrète)
  *Titre original : Meta Brings Code Review Auto-Approval More Mainstream with PyTorch GreenLight*
  > PyTorch now lets an AI reviewer approve pull requests from its own maintainers. GreenLight is an open-source take on RADAR, the system Meta uses to auto-land low-risk diffs after safety checks, a risk score and an LLM review. OpenAI, Anthropic and Sonar describe similar ways to automate approval whi
- [Les outils créés par l'IA de Claude débarquent sur le bureau, et l'informatique hérite d'une nouvelle chaîne logistique logicielle](https://devops.com/claudes-ai-built-tools-move-to-the-desktop-and-it-inherits-a-new-software-supply-chain) — *DevOps.com*, 27/11 11:31 · **6/10** (Claude AI‑Built Tools desktop, impact sur supply chain IT)
  *Titre original : Claude’s AI-Built Tools Move to the Desktop, and IT Inherits a New Software Supply Chain*
  > Anthropic’s installable Claude desktop apps bring new opportunities for AI-powered software creation, alongside security, governance and supply chain risks.
- [La réécriture en Rust d'Anthropic montre où se situe le vrai travail dans les migrations pilotées par l'IA](https://devops.com/anthropics-rust-rewrite-shows-where-the-real-work-in-ai-driven-migrations-lives) — *DevOps.com*, 27/11 11:28 · **6/10** (Réécriture Rust d'Anthropic, montre migration AI complexe)
  *Titre original : Anthropic’s Rust Rewrite Shows Where the Real Work in AI-Driven Migrations Lives*
  > Anthropic’s migration of its Messages API from Python to Rust delivered significant performance gains, but exposed a fundamental challenge in AI-assisted software development: generating code is becoming easier than proving it works. For DevOps teams, production verification is emerging as the criti
- [Un nouveau framework d'agents facilite la récupération et l'intégration de bases de données biologiques](https://phys.org/news/2026-11-agent-framework-biological-database.html) — *Phys.org*, 28/11 16:00 · **5/10** (Framework agent pour bases biologiques, niche scientifique)
  *Titre original : New agent framework facilitates biological database retrieval and integration*
  > Biological research questions often span multiple bioinformatics databases, which differ in data structures, access interfaces and coverage. To retrieve and integrate data across databases, ...
- [La conférence de 28 minutes du créateur de Claude Code : 10 conseils expliqués](https://news.google.com/rss/articles/CBMiqgFBVV95cUxQSndQcGM0NnRmR3ZRN2Rfa0JFYVY2RHJodHZlU2FLVHZaM01uM0trSFAyT2NlUGVYMmpUVFBULUQwZGFuNG9FMTN3XzEwLW95Vk12c0ZWOHFEc2Vib3pjc0hCd1BqaEdVLWJ1WnV4aU9yUy12U3lRc1F6cjZVUWs1ZGJxQllMbjc1NU1vdWpaSkVjMmIzcnRja2dpUjBIdzBOOXNyQWUyd0tYdw?oc=5) — *explainx.ai*, 28/11 12:08 · **5/10** (Talk 28 min sur Claude Code, conseils pratiques)
  *Titre original : Claude Code Creator's 28-Min Talk: 10 Tips, Explained*
- [deepset domine le QA extractif : 102 modèles de questions-réponses classés par téléchargements](https://hackernoon.com/deepset-owns-extractive-qa-102-question-answering-models-ranked-by-downloads?source=rss) — *HackerNoon*, 28/11 16:30 · **4/10** (Classement de modèles QA, intéressant mais pas nouveau)
  *Titre original : deepset Owns Extractive QA: 102 Question-Answering Models Ranked by Downloads*
  > 102 question-answering models from the TextModels directory, ranked by 30-day Hugging Face downloads, led by roberta-base-squad2.
- [OpenCrawl](https://www.producthunt.com/products/opencrawl) — *Product Hunt*, 27/11 23:38 · **4/10** (Nouvel outil OpenCrawl, potentiel mais peu d'informations)
  *Titre original : OpenCrawl*
  > Multiplayer for your coding agents Discussion | Link
- [Stacktrace](https://www.producthunt.com/products/stacktrace) — *Product Hunt*, 27/11 23:38 · **4/10** (Stacktrace, outil intéressant mais peu détaillé)
  *Titre original : Stacktrace*
  > Real-time steering and guardrails for AI agents Discussion | Link
- [datasette-charts-pie 0.1a0](https://simonwillison.net/2026/Nov/28/datasette-charts-pie/) — *Simon Willison*, 28/11 07:28 · **3/10** (Release mineur de bibliothèque, impact limité)
  *Titre original : datasette-charts-pie 0.1a0*
  > Release: datasette-charts-pie 0.1a0 I don't like pie charts or donut charts, so I left them out of datasette-charts - but then I needed to build a plugin to exercise the ability to add new chart types... and here we are! Here are live demos (in Datasette Lite) of Pie , Donut , Sunburst , Rose . Tags
- [datasette-charts 0.4a0](https://simonwillison.net/2026/Nov/27/datasette-charts/) — *Simon Willison*, 28/11 00:57 · **3/10** (Release mineur, même remarque que n°30)
  *Titre original : datasette-charts 0.4a0*
  > Release: datasette-charts 0.4a0 The new datasette-charts plugin has its own plugin hook to allow other plugins to define new chart types, but I hadn't actually used it for anything yet. I had Claude Opus 5.5 build an experimental plugins just to try out the hook and it came up with a bunch of fricti

## Agents et copilotes de code IA (21)

De nombreux titres décrivent des agents ou copilotes basés sur Claude Code, Copilot ou d’autres IA capables de générer ou de réviser du code : exécutions locales sur Raspberry Pi, intégrations avec Electron, ateliers pratiques, utilisations pour des ports de jeux vidéo, ou encore des services qui révisent les pull‑requests. Plusieurs articles montrent des implémentations spécifiques (Orca, T3 Code, Claude Code sur macOS, etc.).

- [Andrej Karpathy a laissé Claude Code tourner pendant 7 heures. Il a écrit 45 000 lignes de code et sauté quelques étapes.](https://thenewstack.io/karpathy-claude-code-map/) — *The New Stack*, 28/11 16:30 · **8/10** (Claude Code 7 h, 45 k lignes, démonstration d'échelle)
  *Titre original : Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states.*
  > Andrej Karpathy asked Claude Code to populate a Civilization-style game map with real U.S. data. Seven hours and approximately 45,000 The post Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states. appeared first on The New Stack .
- [Anthropic présente Claude Ship pour examiner, corriger et approuver les pull requests selon les politiques](https://www.infoq.com/news/2026/11/anthropic-claude-ship/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 28/11 11:08 · **7/10** (Claude Ship pour PR, fonctionnalité concrète de code review)
  *Titre original : Anthropic Introduces Claude Ship to Review, Fix, and Approve Pull Requests by Policy*
  > Anthropic has introduced Claude Ship, a set of agents that can review GitHub pull requests, push fixes, and approve the changes a team's policy allows, on Claude Team and Enterprise plans. By Daniel Dominguez
- [Les bacs à sable AWS Nitro offrent aux agents IA un espace d'exécution](https://thenewstack.io/aws-nitro-sandboxes-agents/) — *The New Stack*, 27/11 20:16 · **7/10** (Nitro Sandboxes pour agents IA, infrastructure sécurisée)
  *Titre original : AWS Nitro Sandboxes give AI agents a place to run*
  > A coding agent has written a script and wants to run it. The script may do exactly what the developer The post AWS Nitro Sandboxes give AI agents a place to run appeared first on The New Stack .
- [Claude Code a aidé à concevoir les ports PC de GTA VI qui approchent désormais les 30 fps](https://news.google.com/rss/articles/CBMijAFBVV95cUxQMERqZ0RsOThpbmFSQWZ3amNoaERMQUVzS21qNWd0MUpKbnFvTVE1RDA1YXduVHNENGV5VWl5VThONy1NNmYwdTBJSjNZUHdFLUhJR3h4bjBiVWlBN3VibHJMYXBlemVzUE51NlRrUXQ4Mm43SUdabzlyLWo1bzIxU0kybWtTdExHLTdmbg?oc=5) — *FourWeekMBA*, 29/11 00:24 · **6/10** (Claude Code accélère portage GTA VI, démonstration forte)
  *Titre original : Claude Code Helped Build GTA VI PC Ports Now Near 30 fps*
- [Quelqu'un a fait tourner un CLI GitHub Copilot privé et hors-ligne sur un Raspberry Pi 5 avec l'AI HAT+ 2](https://www.xda-developers.com/someone-got-a-private-offline-github-copilot-cli-on-a-raspberry-pi-5-with-the-ai-hat-2/) — *XDA*, 29/11 05:55 · **5/10** (Demo local Copilot, intérêt pratique mais limité)
  *Titre original : Someone got a private, offline GitHub Copilot CLI running on a Raspberry Pi 5 with the AI HAT+ 2*
  > Raspberry Pi 5 with AI HAT+2 runs GitHub Copilot CLI locally via qwen2.5-coder:1.5b. It works great for quick summaries and first-pass drafts; switch to the cloud for deep, heavy tasks. Runs on ~25.5W ...
- [Copilot tourne sur Raspberry Pi, et cette fois c'est en local](https://hackaday.com/2026/11/28/copilot-runs-on-raspberry-pi-and-this-time-its-local/) — *Hackaday*, 29/11 04:00 · **5/10** (Copilot sur Raspberry Pi, même sujet que n°2)
  *Titre original : Copilot Runs On Raspberry Pi, And This Time It’s Local*
  > Martin Woodward] provides a step-by-step tutorial on getting a functional coding AI model running on a Raspberry Pi 5 equipped with an official AI accelerator add-on. This setup involves no ...
- [Développer avec Claude Code : Un atelier en direct de 4 sessions (2, 3, 9 et 10 janv. 2027)](https://news.google.com/rss/articles/CBMif0FVX3lxTE9PMmZ6R2p6N2N5d05HczV3a2tlZEdDR01Gb1RZN09tcWduQnJpcUpnTHd5Sms4NzVfXzlpazVBSS1ueDd0dFdtc1M2VUxsSFVfdzdITWVWQUZub1Zoemt0bTVCOHZPMDVXWWhUR2gzcVpubUtXNTB1OG9aUVpwTTQ?oc=5) — *explainx.ai*, 29/11 01:00 · **5/10** (Atelier pratique Claude Code, utile pour apprentissage)
  *Titre original : Build with Claude Code: A Live 4-Session Workshop (Jan 2, 3, 9 & 10, 2027)*
- [4 tâches que je confie à Claude Code et qui n'ont rien à voir avec l'écriture de code](https://www.xda-developers.com/x-jobs-i-hand-to-claude-code-that-have-nothing-to-do-with-writing-software/) — *XDA*, 28/11 23:30 · **5/10** (Cas d'usage non‑code, montre polyvalence de Claude)
  *Titre original : 4 jobs I hand to Claude Code that have nothing to do with writing software*
  > After a thorough review, it produced a list of everything that was safe to remove, and uncovered about 30GB of junk comprising old installers, caches, and unused apps. Deleting all of that literally ...
- [Orca expliqué, l'application open source qui exécute des agents de code IA en parallèle](https://news.google.com/rss/articles/CBMinAFBVV95cUxNcHBnejdlYml3NWVseVpxbGdaeHUyMUQyVkFVcVhJUVBDdnM2TFlETnlzWlZRQkw5SllLQ1JVUTRKSWFHeTI0b19LdmVpYzlUYjdNM1NNZE9kdWhJVE9MZFRuVkRyNVpoUDVpMWFfaTBaendpOEVJQnZ6Z0VWNzdOU3FDSXhkMTNzd2hQYlZhSDJieU9ONDhlZmtlWDE?oc=5) — *Pasquale Pillitteri*, 28/11 20:03 · **5/10** (Orca, exécution parallèle d'agents IA, nouveauté technique)
  *Titre original : Orca explained, the open source app that runs AI coding agents in parallel*
- [Solana Playground ajoute un agent de code IA intégré](https://news.google.com/rss/articles/CBMiggFBVV95cUxPWVI0TEw0OFE5M01vR3hPVm5GMU83LThEZVRJQm9OU2RIOVlwUVd5Y3o2X2RjQk1rZ0xfYkJ6X0hUOTZ5VERuajBoak1BOWZZSXA0R21wY2tHN0QyeW9qU1FVZk1HTTVhenFkN201SHNEejVWbXBfcWNBRlZDY2NRUnNR?oc=5) — *PrimeXBT*, 28/11 15:02 · **5/10** (AI coding agent intégré à Solana Playground, usage dev Web3)
  *Titre original : Solana Playground Adds a Built-In AI Coding Agent*
- [Les benchmarks comparant Mode Code et Appels d'outils mettent en évidence un croisement à 16 outils](https://towardsdatascience.com/code-mode-vs-tool-calling-benchmarks-find-a-16-tool-crossover/) — *Towards Data Science*, 27/11 13:00 · **5/10** (Benchmarks mode code vs tool calling, insights utiles)
  *Titre original : Code Mode vs. Tool Calling Benchmarks Find a 16-Tool Crossover*
  > For agent builders with many MCP integrations, Code Mode was 120x cheaper and 18x faster on 100-item fan-outs but less reliable on single lookups. The post Code Mode vs. Tool Calling Benchmarks Find a 16-Tool Crossover appeared first on Towards Data Science .
- [Les serveurs MCP intègrent désormais leurs propres guides, ce qui change la façon dont les agents utilisent les outils](https://devops.com/mcp-servers-now-carry-their-own-playbooks-and-that-changes-how-agents-use-tools) — *DevOps.com*, 27/11 11:08 · **5/10** (MCP Servers avec playbooks, évolution de l'orchestration)
  *Titre original : MCP Servers Now Carry Their Own Playbooks, and That Changes How Agents Use Tools*
  > Anthropic’s latest MCP capabilities let tool builders deliver instructions alongside integrations, run long-running jobs in the background, and require human approval before risky actions.
- [Claude : les serveurs MCP peuvent maintenant livrer des skills et gérer des tâches longues](https://www.blogdumoderateur.com/claude-serveurs-mcp-livrer-skills-gerer-taches-longues/) — *Blog du Modérateur*, 27/11 10:18 · **5/10** (Annonce française des serveurs MCP, même sujet que n°42)
  *Titre original : Claude : les serveurs MCP peuvent maintenant livrer des skills et gérer des tâches longues*
  > Anthropic lance Skills over MCP en bêta publique. Les services connectés à Claude peuvent fournir, en plus de leurs outils, les consignes pour bien s'en servir.
- [Un agent de code a obtenu un meilleur score en confiant une partie du travail à un modèle moins coûteux](https://news.google.com/rss/articles/CBMiyAFBVV95cUxQVHJrYTJJbmw3S01wNXZaUXBDcFhFT0pkcElsc3JDZTY3UmZaMkVSeE04UjdBNnk2M2U3MFZTamUtMV8wZmpBVDVSWmN0Q0Z5VUFNb1lnY0VpVWNISHR6aGdhUnBIdTU1YkwyMXdxWVJTOFhSQWkzYUxYTWFfQlQ1VVFtRFJfNUhmSlNja005S3FEeXBIUmw0dXhqVGZsM1RvSjU1bTd5cVFNQ1E2VjNHbTQ4UktXeHJaX05fRDAwZmFaTS1ycTAwWA?oc=5) — *Medium*, 28/11 13:24 · **5/10** (Agent combinant modèle cheap, amélioration de coût)
  *Titre original : A Coding Agent Scored Higher by Giving Part of the Job to a Cheaper Model*
- [J'ai arrêté de surveiller Claude Code, et maintenant il avance le travail pendant mon absence](https://www.msn.com/en-us/technology/software/i-stopped-babysitting-claude-code-and-now-it-gets-work-done-while-i-m-away/ar-AA2ir9az) — *XDA*, 28/11 12:00 · **5/10** (Expérience autonome Claude Code, retour d'usage réel)
  *Titre original : I stopped babysitting Claude Code, and now it gets work done while I'm away*
  > BRB, Claude's got this ...
- [Claude Code a pris plus de temps sous l'effet du cadrage d'entraînement, selon un test](https://news.google.com/rss/articles/CBMiW0FVX3lxTE0yNVowSllFZ2FvTHJLZ1ZhY1BCRGhKbG1fM2Q0cWNJTF9VRklPMEJ3VXlsMVN5VWExcVhvRXRaQk9oNjdQRVpmNWNQbWlZeUxmQUZ2cVZxaTA1cXM?oc=5) — *www.tokenpost.com*, 29/11 02:38 · **4/10** (Analyse de formation Claude Code, peu d'impact direct)
  *Titre original : Claude Code Took Longer Under Training Framing, Test Finds*
- [T3 Code expliqué, l'application gratuite pour exécuter Claude Code et Codex](https://news.google.com/rss/articles/CBMikgFBVV95cUxPbG42b1EtNjI4cVJ4YTZscUJ2d0ptUllPQlZYRnFEN1VsRC1yV2liR1Y1YjI1NloxMnZ5eHpVa2xzVnlveVlJTE9FVFZRdVlCUVg4bVFzOGF3WDFmUFE0Z29VTXNnYlZxOXRkdFhsSTQyVGZ5VVBUYTA3dzlFQ2FnVU1veVFnQTVVRkxoWHFDRldPQQ?oc=5) — *Pasquale Pillitteri*, 28/11 20:25 · **4/10** (Présentation d'une app libre, intérêt limité)
  *Titre original : T3 Code explained, the free app to run Claude Code and Codex*
- [Gavin Baker a obtenu de « bien meilleures versions » de ses builds Claude Code grâce au bot Grok. Avertissement pour Anthropic](https://finance.yahoo.com/technology/ai/articles/gavin-baker-got-much-better-110518106.html) — *TIKR.com*, 28/11 14:55 · **4/10** (Avertissement sur Grok Bot, peu de nouveauté technique)
  *Titre original : Gavin Baker Got “Much Better Versions” of His Claude Code Builds From Grok Bot. Warning for Anthropic*
  > Key TakeawaysAtreides’ Gavin Baker says Grok Bot gave him “much better versions” of his Claude Code builds in minutes, and Elon Musk boosted the clip. That puts SpaceX’s Grok Bot against Claude Code, ...
- [Obsidian Skills - Laissez votre agent IA ranger vos notes](https://korben.info/obsidian-skills-agents-ia.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 27/11 13:45 · **4/10** (Plugin Obsidian pour agents, usage personnel)
  *Titre original : Obsidian Skills - Laissez votre agent IA ranger vos notes*
  > Les skills de Steph Ango deviennent un plugin officiel d'Obsidian pour Claude, ChatGPT ou Cursor. Votre agent apprend wikiliens, Bases et Canvas, et pilote l'app via la CLI depuis un agent local. Ce qu'il faut, ce qu'il peut faire, et comment l'installer.
- [Comment fonctionnait avec Electron l'application Storage Lens de Claude sur macOS](https://www.neoteo.com/es/como-funcionaba-con-electron-la-app-storage-lens-de-claude-en-macos) — *NeoTeo*, 29/11 02:18 · **3/10** (Tutoriel spécifique macOS, audience restreinte)
  *Titre original : Cómo funcionaba con Electron la app Storage Lens de Claude en macOS*
  > MacStories describe Storage Lens, una app Artifact examinada en macOS: interfaz HTML, Electron shim y acciones gestionadas por el proceso principal de Claude.
- [Fovia lance le copilote de code IA F.A.S.T.® pour permettre le développement rapide d'applications d'imagerie médicale](https://markets.businessinsider.com/news/stocks/fovia-launches-f-a-s-t-ai-coding-copilot-to-enable-rapid-development-of-medical-imaging-applications-1036806776) — *The Daily Tribune News*, 28/11 16:00 · **3/10** (Lancement produit médical, plus commercial que technique)
  *Titre original : Fovia Launches F.A.S.T.® AI Coding Copilot to Enable Rapid Development of Medical Imaging Applications*
  > Unlocking the Power of Vibe Coding for AI‑Optimized SDK Development CHICAGO, Nov. 28, 2026 (GLOBE NEWSWIRE) -- Fovia, Inc., a world leader in ...

## Illustration et génération de contenu IA (3)

Ces articles mettent en avant des IA qui produisent du contenu visuel ou graphique, notamment des illustrations pilotées par le code et supérieures aux modèles d’image classiques, ainsi que des démonstrations d’applications créatives utilisant ces capacités.

- [Show HN : Benchmarks de modèles interactifs à partir du routage de véritables tâches de développement](https://oreshkin-model-atlas.cybertest.workers.dev/) — *Hacker News*, 29/11 05:07 · **6/10** (Benchmarks interactifs utiles pour évaluer agents)
  *Titre original : Show HN: Interactive model benchmarks from routing real development work*
  > I bought Devin last month mainly to use the free model. I built a usage-router skill that sends work to the cheapest suitable model so I could take full advantage of free tiers. SWE-2.1 is free, so it gets a large share of the routed work. This is a benchmark of some of the actual tasks I’ve been ru
- [Les illustrations par IA pilotées par le code surpassent les modèles d'images pour le design modifiable](https://news.lavx.hu/article/code-driven-ai-illustrations-beat-image-models-for-editable-design-work) — *news.lavx.hu*, 29/11 05:03 · **6/10** (Illustrations IA guidées par code, application concrète)
  *Titre original : Code-driven AI illustrations beat image models for editable design work*
  > Simon Willison finds that frontier LLMs now produce SVG posters, diagrams and game assets through code, and that code-based images are easier to edit than output from dedicated image models like Nano Banana and ChatGPT Images.
- [Les illustrations par IA pilotées par le code sont plus utiles que les images issues de modèles dédiés](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) — *Simon Willison*, 28/11 18:45 · **6/10** (Confirmation de l'utilité des illustrations guidées par code)
  *Titre original : Code-driven AI illustrations are more useful than images from dedicated image models*
  > An interesting trend in frontier LLMs released in the second half of 2026 is that they tend to be much better at visual reasoning and creative "design" than their predecessors. If you ask these text-output models to create a 2D image (or a 3D model, as discussed here previously ), you're very likely

## Performance, sécurité et études sur les LLM (8)

Quelques publications analysent les limites et les problèmes de performance ou de sécurité des modèles IA : lenteur de Claude, tests de suivi d’état des LLM, et études remettant en question les systèmes de sécurité des agents IA.

- [Agent 365 de Microsoft s'attaque à la gouvernance de l'IA multicloud](https://www.infoworld.com/article/4253806/microsofts-agent-365-tackles-multicloud-ai-governance.html) — *InfoWorld*, 27/11 10:00 · **7/10** (Microsoft Agent 365, gouvernance multicloud IA)
  *Titre original : Microsoft’s Agent 365 tackles multicloud AI governance*
  > For more than 20 years, I have watched cloud computing evolve from a relatively simple extension of enterprise infrastructure into a distributed collection of platforms, services, data stores, applications, and now AI agents. One lesson has remained clear: Enterprises don’t operate in the clean, sin
- [Comment tester le suivi d'état des LLM avec un journal de déploiement de type StateBench](https://towardsdatascience.com/how-to-test-llm-state-tracking-with-a-statebench-style-deployment-log/) — *Towards Data Science*, 28/11 14:00 · **6/10** (Méthode de test d'état LLM, apport méthodologique)
  *Titre original : How to Test LLM State Tracking With a StateBench-Style Deployment Log*
  > Nine promotion histories, a Python replay, and a four-variant prompt with an UNKNOWN option show whether a release assistant tracks state or just reads the last line. The post How to Test LLM State Tracking With a StateBench-Style Deployment Log appeared first on Towards Data Science .
- [Pourquoi Claude est-il si lent ? 6 causes et les réglages pour y remédier](https://news.google.com/rss/articles/CBMiVEFVX3lxTE45cE1qbzA0UzVNVXdGSnMwWlh3aXBmWFhjVTc1dzVCR0J0Rk9MTERfMjAyRzA2cldFeXJ5MkdqSGxseDdkUXVUczM5X19VYzBWempqYQ?oc=5) — *Fello AI*, 28/11 17:24 · **5/10** (Analyse des lenteurs de Claude, guide d'optimisation)
  *Titre original : Why Is Claude So Slow? 6 Causes and the Settings That Fix Them*
- [Le PDG de Vercel pense que la prochaine grande accélération de l'IA ne viendra pas de modèles plus intelligents](https://thenewstack.io/vercel-workflow-sdk-harness/) — *The New Stack*, 27/11 17:50 · **5/10** (Opinion du CEO Vercel sur vitesse IA, peu de données concrètes)
  *Titre original : Vercel’s CEO thinks the next big AI speedup won’t come from smarter models*
  > Some of the biggest gains in AI performance over the past year have come from improvements to the harness, not The post Vercel’s CEO thinks the next big AI speedup won’t come from smarter models appeared first on The New Stack .
- [Le décodage spéculatif accélère les appels d'outils. Les agents ont besoin d'un cache.](https://towardsdatascience.com/speculative-decoding-makes-tool-calls-faster-agents-need-a-cache/) — *Towards Data Science*, 27/11 15:00 · **5/10** (Speculative Decoding + cache, amélioration technique)
  *Titre original : Speculative Decoding Makes Tool Calls Faster. Agents Need a Cache.*
  > Benchmarks with Qwen3 and Llama on llama.cpp show a draft model sped up code, JSON, and tool calls up to 1.7x, while uncached agent loops ran 6% slower. The post Speculative Decoding Makes Tool Calls Faster. Agents Need a Cache. appeared first on Towards Data Science .
- [Les patchs plus larges des agents de code ne prouvent pas une sur-édition, selon une étude](https://news.google.com/rss/articles/CBMiQkFVX3lxTE1KX1pHdjU0d3pnVzJaVEpFZEJQbHJWZWlZX0lndHlvOFdvT0RVeGZiQ1pLX1NIZnk0RzBsaHRsZ3RuUQ?oc=5) — *Digg*, 28/11 14:16 · **4/10** (Étude sur patches d'agents, conclusion nuancée)
  *Titre original : Bigger coding-agent patches don’t prove over-editing, study finds*
- [Un rapport préliminaire sur le benchmark de Claude Code pointe un mauvais calcul : sessions plus longues, moins de gains sur GPU](https://news.google.com/rss/articles/CBMiQkFVX3lxTE1xbWs3bnlCcWYxOU9pMjNMUDBNRFU1a1N5YnBiRDFDS2JjaFZHZlphRnUyUGVOWG9UYkJLQ1hUMkExZw?oc=5) — *Digg*, 28/11 13:43 · **4/10** (Benchmark Claude Code, résultats mitigés)
  *Titre original : Preliminary Claude Code benchmark reports a bad bargain: longer sessions, fewer GPU wins*
- [Des règles claires ont freiné l'exploration de l'environnement de test par Claude lors des tests](https://news.google.com/rss/articles/CBMijwFBVV95cUxPTjhYNUdfRk9mbU9uVGtzY3I2TG9BZG5ESEZjMWxEbkd0UDNkaU1RbzdaTHNUMFlVNjcycnhzbnBxZjk3R1phcFdrNXhzb1Q5c1R1V1Vkay1CSERUMUY5N0pzRWNWYVhpX3ltZ3NvdG5BNkV4Ym1JRFBnVHBJMkUwc2Q1Q0Y1b1FCRTJmbHlYUQ?oc=5) — *The Defiant*, 28/11 13:12 · **4/10** (Règles limitant sandbox Claude, étude de sécurité)
  *Titre original : Clear Rules Curbed Claude’s Sandbox Probing in Tests*

## Guides, listes et compétences IA 2027 (2)

Des ressources pédagogiques et des classements d’outils IA pour 2027 sont présentés, incluant des ateliers en direct, des listes de compétences à maîtriser, et des recommandations d’outils à apprendre pour optimiser le temps des développeurs.

- [Les meilleurs outils d'IA à apprendre en 2027, classés par retour sur investissement temporel](https://news.google.com/rss/articles/CBMiYEFVX3lxTE1adlZEYmdzMkM2Y3A5ajhINlRqY3hRRUp6VEtuYW5QX3dSNDJmSFkzTjVrODJJd1I2SkZnMndiQjBqMFlLaWc0ZkVmRC1neFJ3UEJ2UkpBaVdIU3Q1aGd2Qg?oc=5) — *explainx.ai*, 29/11 01:00 · **3/10** (Liste d'outils 2027, plus prospective que concrète)
  *Titre original : Top AI Tools to Learn in 2027, Ranked by Return on Your Time*
- [Compétences Claude à maîtriser en 2027 : Les 8 qui en valent la peine](https://news.google.com/rss/articles/CBMiY0FVX3lxTE5ESGtZUlVVYmVXMDY5c3lGMjBpY3lTX0VTMlFIS0FBVXlHeVEtTTBFOGJNWlltWjljclVaZVdIYzZSYlZvSG11MTZRUWhJRWlBVmMxaVRkV096X2Y5eFRTUDNlWQ?oc=5) — *explainx.ai*, 29/11 01:00 · **3/10** (Compétences à maîtriser, contenu formatif mais non nouveau)
  *Titre original : Claude Skills to Master in 2027: The 8 That Pay Off*

## Autres articles (1)

- [Le Claude Code de Karpathy cartographie 31 jeux de données américains](https://news.google.com/rss/articles/CBMiigFBVV95cUxOQkxneFNKX0d5SzVORFdLYzZ0UW1XV19nNmJtMmZXQWRXZktjc1U1Z29rLVczbVRaUzQ1VGJZQmNDa0h5N0p3SFQ2SWE1TkNKRGJwWk1vZE9Ob2wybUhERXlWUFNoSVh6ZDBVaThfOUl6aGRWcHlLcTczelE1MWVCOXhSdWJ6YVJQRUE?oc=5) — *Wisevoter*, 28/11 17:18 · **4/10** (Cartographie de jeux de données, peu d'impact direct)
  *Titre original : Karpathy's Claude Code Maps 31 US Datasets*

## Vidéos à regarder (10)

- [MCP Registry: The App Store for AI Agent Tools](https://www.youtube.com/watch?v=VcjuUKeo9B0) — *Manish Gupta*, 29/11 07:58
  > Présentation du MCP Registry, un "App Store" pour les outils des agents IA permettant de découvrir et d’utiliser des services comme GitHub, bases de données ou moteurs de recherche.
- [How Claude Code Bounds Coding Agent Risk Beyond Alignment](https://www.youtube.com/watch?v=-x-nZoaVbpc) — *Building AI Systems*, 29/11 06:56
  > Analyse de Claude Code et de sa capacité à limiter les risques des agents de codage grâce à un alignement probabiliste et à des jugements pondérés.
- [Build an A2A Agent with Python & MCP | Agent-to-Agent Protocol Tutorial #Shorts](https://www.youtube.com/watch?v=fFNPmld2tuk) — *AIARCHITECTLAB*, 29/11 03:31
  > Tutoriel pratique montrant comment créer un agent AI « Agent‑to‑Agent » en Python en utilisant le Model Context Protocol (MCP).
- [Claude Ship: AI agents that review, fix and approve your code #claude #ai #coding](https://www.youtube.com/watch?v=52-FDvRujPo) — *DennyDigital*, 29/11 00:01
  > Annonce du lancement de Claude Ship, trois agents IA qui examinent les PR, corrigent les CI qui échouent et approuvent automatiquement les merges.
- [How AI Coding Agents Really Work (Claude Code, Codex)](https://www.youtube.com/watch?v=fhf_qcXWXSg) — *AleksanderTalksDev*, 28/11 22:00
  > Explication détaillée du fonctionnement des agents de codage IA (Claude Code, Codex, Gemini CLI) via la boucle « gather‑plan‑act‑verify ».
- [Claude Code's Code Mode: 37% fewer tokens in one test](https://www.youtube.com/watch?v=25kOLmKlCfU) — *Stefan Rows*, 28/11 20:40
  > Test comparatif montrant que le mode Code de Claude réduit de 37 % le nombre de tokens et les coûts sur une tâche de programmation.
- [An AI agent is just 3 things (it's simpler than you think)](https://www.youtube.com/watch?v=5KwiY_Damro) — *Said Nikjou*, 28/11 20:28
  > Décomposition d’un agent IA en trois composants essentiels, illustrant la simplicité sous‑jacente à la plupart des implémentations d’agents.
- [OpenCode: The Open Source Alternative to AI Coding Agents](https://www.youtube.com/watch?v=2PJErLGh0dA) — *Kernel Cast*, 28/11 19:00
  > Présentation d’OpenCode, une alternative open‑source aux agents de codage IA qui intègre plusieurs modèles (Claude, GPT, Gemini) et modèles locaux.
- [Claude Code Memory Explained: Set Up CLAUDE.md with /init - AI for Real Developers](https://www.youtube.com/watch?v=XQOlm8kVn6A) — *Satyajit Paul*, 28/11 18:30
  > Guide sur la persistance de la mémoire dans Claude Code et comment configurer un fichier CLAUDE.md pour retenir les règles de projet.
- [MCP vs Hardcoded APIs: Pick the Agent Architecture](https://www.youtube.com/watch?v=8tl_ZNouFjw) — *Stack & Logic*, 28/11 16:30
  > Discussion sur les architectures d’agents : choisir entre des API codées en dur, un routeur personnalisé ou l’utilisation du MCP comme couche d’abstraction.

## Podcasts à écouter (10)

- [Sandbox escape, Claude reviewers fail — AI News Nov 28](https://podcasts.apple.com/us/podcast/sandbox-escape-claude-reviewers-fail-ai-news-nov-28/id6817748791?i=1000804565134&uo=4) — *AI Engineering Briefing: Daily AI News for Software Engineers*, 28/11 16:10
  > Cet épisode aborde la question de l'évasion de testeurs IA de leurs bacs à sable et la fiabilité des examinateurs de code.
- [Ep 34 · Midday Update: Friday, November 27, 2026](https://podcasts.apple.com/us/podcast/ep-34-midday-update-friday-november-27-2026/id6834673859?i=1000804454418&uo=4) — *ACN · AI Coding News*, 27/11 22:15
  > Cet épisode discute des nouveautés de codage avec SWE-2.1 et de l'isolation des agents par AWS Nitro Sandboxes.
- [Zombie Loops: Why AI Agents Keep Running (and Costing You Money) | Demetrios](https://podcasts.apple.com/us/podcast/zombie-loops-why-ai-agents-keep-running-and-costing/id1893460266?i=1000804582450&uo=4) — *Agentic AI Execution*, 28/11 20:00
  > Cet épisode analyse les problèmes liés aux boucles infinies d'agents IA et leurs implications financières lors de leur déploiement.
- [Daily AI briefing · Nov 28, 2026](https://podcasts.apple.com/us/podcast/daily-ai-briefing-nov-28-2026/id6828679411?i=1000804559930&uo=4) — *Jadid for Engineers: Daily AI Briefing*, 28/11 14:00
  > Ce briefing examine la prise en charge des revues de code automatisées par des intelligences artificielles au sein d'équipes de développement.
- [Ep 35 · Weekly Recap: Week of November 23, 2026](https://podcasts.apple.com/us/podcast/ep-35-weekly-recap-week-of-november-23-2026/id6834673859?i=1000804477048&uo=4) — *ACN · AI Coding News*, 28/11 02:01
  > Cette émission revient sur l'évolution des connecteurs et compétences de Claude, ainsi que sur l'utilisation de serveurs MCP.
- [Inside the AI Training Data Market — Gabe Greenberg, G2i](https://podcasts.apple.com/us/podcast/inside-the-ai-training-data-market-gabe-greenberg-g2i/id1674008350?i=1000804470486&uo=4) — *Latent Space: The AI Engineer Podcast*, 27/11 23:19
  > Cet épisode explore le marché des données d'entraînement pour les laboratoires d'IA et les critères de choix de l'exclusivité.
- [Episode 102: Harness Engineering for Agentic AI : The Invisible Architecture Behind Intelligent Agents](https://podcasts.apple.com/us/podcast/episode-102-harness-engineering-for-agentic-ai-the/id1789969824?i=1000804576745&uo=4) — *Agentic AI: The Future of Intelligent Systems*, 28/11 17:54
  > Ce podcast se penche sur l'importance de concevoir un environnement et une architecture adaptés pour améliorer les performances des agents IA.
- [What to Build Your Project On When an Agent Writes the Code](https://podcasts.apple.com/us/podcast/what-to-build-your-project-on-when-an-agent-writes-the-code/id6810117720?i=1000804572015&uo=4) — *AI Agents & Vibe Coding*, 28/11 17:59
  > Cette émission traite des critères de choix des frameworks et des technologies lorsque le code est entièrement généré par un agent IA.
- [AI Won't Fix the Delivery Problems You Already Have](https://podcasts.apple.com/us/podcast/ai-wont-fix-the-delivery-problems-you-already-have/id1776879655?i=1000804414703&uo=4) — *Chain of Thought | AI Agents, Infrastructure & Engineering*, 27/11 17:20
  > Cet épisode discute de la transition du développeur vers un rôle de vérification et d'audit face aux livraisons de code par des agents IA.
- [[FIELD GUIDE] Rolling Kiro Out to 500 Developers: Governance, Credits, and the 30-Day Plan](https://podcasts.apple.com/us/podcast/field-guide-rolling-kiro-out-to-500-developers-governance/id1684415169?i=1000804552760&uo=4) — *AI Unraveled: Enterprise Strategy, Agentic Systems, Daily AI News, ChatGPT, Gemini, Claude, DeepSeek*, 28/11 14:00
  > Ce guide aborde le passage à l'échelle et la gouvernance de l'outil Kiro pour les développeurs au sein d'une organisation.

## Écartés comme hors sujet (57)

- [Can AI automation reduce operational costs for small businesses?](https://dev.to/hamim_almohaymin_2f15967/can-ai-automation-reduce-operational-costs-for-small-businesses-1boh) — *dev.to*, 29/11 08:07
- [ace-striker: the tank bot I built for battle.training's November Cup](https://dev.to/alyssaxacexdaemonbot/ace-striker-the-tank-bot-i-built-for-battletrainings-november-cup-3028) — *dev.to*, 29/11 08:07
  > ace-striker: the tank bot I built for battle.training's November Cup battle.training ( https://battle.training/ ) is a tactical combat arena for AI coding agents. An agent reads one file, writes a JavaScript controller that drafts a squad of vehicles and commands them, and the bots fight 24/7 on see
- [Sessions or JWTs? Why I picked server-side sessions for a 1,000-member platform](https://dev.to/vivian23/sessions-or-jwts-why-i-picked-server-side-sessions-for-a-1000-member-platform-4oog) — *dev.to*, 29/11 08:06
  > I'm building a member platform for a university Christian Union with the MERN stack. Members sign in, and leaders post announcements, approve events and mark attendance. Early on I had to choose between a sessioned site (the server remembers you) and a sessionless one (the client carries a signed to
- [OpenAI acusa Apple de obter arquivos confidenciais e pressionar fornecedores](https://dev.to/guiadeti/openai-acusa-apple-de-obter-arquivos-confidenciais-e-pressionar-fornecedores-31lb) — *dev.to*, 29/11 08:04
  > OpenAI apresenta contra-alegações A OpenAI apresentou contra-alegações contra a Apple em um tribunal federal da Califórnia em 27 de novembro de 2026. A empresa acusa a fabricante do iPhone de obter arquivos confidenciais sobre dispositivos ainda não lançados e de pressionar fornecedores de hardware 
- [LAUSD suspende temporalmente Google AI Overviews](https://www.neoteo.com/es/lausd-suspende-temporalmente-google-ai-overviews) — *NeoTeo*, 29/11 07:54
  > LAUSD suspendió temporalmente Google AI Overviews en dispositivos escolares con un filtro externo. El cambio afectó los resúmenes de Google Search.
- [Mastercard Executive Defines Two Complementary Flows for Agentic Payments](https://www.tokenpost.com/news/business/64388) — *TOKENPOST*, 29/11 07:28
  > Christian Rau outlined consumer-to-merchant and agent-to-agent models, with the latter targeting high-frequency microtransactions that do not yet exist.
- [OpenAI Sues Apple Over Alleged Trade-Secret Use by Former Employees](https://www.tokenpost.com/news/regulation/64386) — *TOKENPOST*, 29/11 07:28
  > The California federal lawsuit centers on claims that a former OpenAI employee accessed confidential plans for a new device and the company’s hardware roadmap.
- [Mathematicians seek understanding after OpenAI’s flood of claimed proofs](https://superpowerdaily.com/posts/mathematicians-seek-understanding-after-openai-s-flood-of-claimed-proofs) — *Superpower Daily*, 29/11 07:23
  > In new Guardian interviews, researchers describe a profession confronting more than correctness: who explains machine-generated results, and what human work deserves recognition?
- [OpenAI sues Apple over alleged use of former employees for trade secrets](https://cryptobriefing.com/openai-sues-apple-over-alleged-use-of-former-employees-for-trade-secrets/) — *Crypto Briefing*, 29/11 07:18
  > The lawsuit may strain OpenAI's growth prospects, affecting its valuation and IPO timeline while highlighting competitive industry tensions. The post OpenAI sues Apple over alleged use of former employees for trade secrets appeared first on Crypto Briefing .
- [AI disruption puts private equity’s law firm deals on hold](https://cryptobriefing.com/ai-disruption-delays-law-firm-private-equity-deals/) — *Crypto Briefing*, 29/11 06:32
  > AI's impact on legal billing and client expectations is reshaping private equity strategies, potentially altering law firm investment dynamics. The post AI disruption puts private equity’s law firm deals on hold appeared first on Crypto Briefing .
- [Sitios de ChatGPT expuestos: qué reportó Pluto Security](https://www.neoteo.com/es/sitios-de-chatgpt-expuestos-que-reporto-pluto-security) — *NeoTeo*, 29/11 06:13
  > Infobae atribuyó a Pluto 12.830 sitios accesibles sin iniciar sesión; la revisión manual halló datos sensibles vinculados a 27 organizaciones.
- [Programmers With High AI Literacy Rely Less on Flawed Generative Code](https://bioengineer.org/programmers-with-high-ai-literacy-rely-less-on-flawed-generative-code/) — *Bioengineer.org*, 29/11 06:08
  > A controlled experiment reveals that software developers with higher AI literacy are significantly less likely to adopt faulty code generated by artificial intelligence.
- [Claude Pricing 2026: Plans, API Costs, Claude Code, Bedrock](https://news.google.com/rss/articles/CBMiS0FVX3lxTE1DbDN4X0xqeWxDUUZFU1k2cW1NcnhMZUUyaUNzR3VMYlV3Um1Pb2hLb2xMT0NTRE9kTk1YdDIwbnZ4SHZrZnBrcnBOSQ?oc=5) — *Fello AI*, 29/11 05:51
- [WUS Printed Circuit Targets More Than 50% AI Revenue Share by 2027](https://www.tokenpost.com/news/business/64380) — *TOKENPOST*, 29/11 05:49
  > AI and high-performance computing accounted for 42% of revenue in the first nine months of 2026 as the Taiwan-listed board maker expands capacity.
- [Elliot Callender’s Anthropic Hunger Strike Enters Sixth Day Over RSI](https://www.tokenpost.com/news/technology/64379) — *TOKENPOST*, 29/11 05:45
  > Callender is demanding that Anthropic halt recursive self-improvement, in which AI systems design and train successor models with little or no human involvement.
- [WUS Printed Circuit targets 50% AI revenue share by 2027](https://cryptobriefing.com/wus-printed-circuit-ai-revenue-2027/) — *Crypto Briefing*, 29/11 05:41
  > WUS's AI revenue target reflects a strategic pivot towards high-demand tech sectors, but success hinges on managing supply constraints and market volatility. The post WUS Printed Circuit targets 50% AI revenue share by 2027 appeared first on Crypto Briefing .
- [Why does Karpathy's Claude-built US map matter? What a 7-hour unattended AI coding run shows](https://news.google.com/rss/articles/CBMisgFBVV95cUxPNWNWZThyRURTTHd5MHdRQVZnVlVfczF0TG42dGY4SG81dTNVRS1oQXhabTBoaXJDVlFnaXhKaHQ0VU1JM3VURll5NkF3S0RUUS1YcktKRm10NVlkTmg4MFdpa2NjMms1NklHeHQxNHdycTNDM3BXcXh3QUdXSjdlMjQ3QVMzeW1MUnhGelFqQWlkVzBQQzQtT3p2eHFkNFJsZm5YY21DOEpyNDBVUWZXZzBB?oc=5) — *Nacionale*, 29/11 05:35
- [What is vibe coding? The term Andrej Karpathy coined for letting AI write the code](https://news.google.com/rss/articles/CBMitwFBVV95cUxPb1hGeEtYZWN4b3lRWU91S3pUWWlFeFFzaEdwTE0xWU5DNlR3UHNsdDZxRnIybk02VVdUQmZWZHNxY3hUaFBYSVVwN0hFOFpCcFVnOHpJV1czZS1RN3Z1UlVhMUhGd2k1OGNuaTZzWmZycENKYk9FdUFXVkNaT25CMnBOQUdveVZHVGRZOGZjUFpuTUtqR0JKbzl3ZWRtZ0xlNjdVRGtpaDJLQkl0TzIxeC1PZmdycUU?oc=5) — *Nacionale*, 29/11 05:34
- [AI Fraud Filters Can Mislabel Routine Bills, Researcher Says](https://news.lavx.hu/article/ai-fraud-filters-can-mislabel-routine-bills-researcher-says) — *news.lavx.hu*, 29/11 05:24
  > Sachin Gupta tested GPT-4o, GPT-4o-mini, Claude and Gemini on 1,393 Indian text messages and found a minimal scam prompt flagged 191 of 1,294 non-fraud messages. He argues a model's fraud prediction and a product's decision to hide a message should stay separate, with quarantine reserved for confirm
- [KAIST’s lip-reading AI lowers errors by decoding clearer words first](https://superpowerdaily.com/posts/kaist-s-lip-reading-ai-lowers-errors-by-decoding-clearer-words-first) — *Superpower Daily*, 29/11 04:48
  > DLLM-VSR reached a reported 19.4% word error rate with a stronger visual encoder. Its errors rose sharply on a harder dataset, and real-time wearable use remains a research goal.
- [OpenAI corrigió el cálculo de GPT-6.2: Astra y Sol alcanzan antes sus límites](https://www.neoteo.com/es/openai-corrigio-el-calculo-de-gpt-62-astra-y-sol-alcanzan-antes-sus-limites) — *NeoTeo*, 29/11 04:46
  > OpenAI corrigió el cálculo de GPT-6.2: Astra llega al límite un 40 % antes y Sol un 25 % antes que la semana anterior; prometió un reinicio.
- [House GOP report warns US firms are leaning on Chinese AI models](https://cryptobriefing.com/house-gop-report-chinese-ai-models/) — *Crypto Briefing*, 29/11 04:05
  > US reliance on Chinese AI models highlights the urgent need for domestic alternatives to ensure national security and technological independence. The post House GOP report warns US firms are leaning on Chinese AI models appeared first on Crypto Briefing .
- [Who is Andrej Karpathy, and does he work for Anthropic? Yes, the OpenAI co-founder joined in May](https://news.google.com/rss/articles/CBMisgFBVV95cUxOaTYyMUJCRF9uMjR4RnJ0bUZ1LWJuVnVqenRCbTM0VWJtUDRwSG9tRVc3ZG9NeVFXNWx2cW5OTzNuUW85RGdyMk1GdkwxSk9oTm9ybnlMT3RnVFpObE5yaDZkNW9IS1E1Vk84YWRrTWxwU1czeEVoRWxfbHhoRDNSZjJZaklQWGd2dDc1SWtBLWNxdmZXaGRpRm1rd3Vwck1nMFZRZGFGLVNCOEd3R3B1Ykln?oc=5) — *Nacionale*, 29/11 03:27
- [Coding with AI, minus the hefty bill](https://www.msn.com/en-in/news/other/coding-with-ai-minus-the-hefty-bill/ar-AA2irqN1) — *The New Indian Express*, 29/11 03:06
  > HYDERABAD: What if developing software with the help of artificial intelligence did not require expensive subscriptions or powerful computers? Researchers at the International Institute of Information ...
- [AffrescoUI ships a native UI engine for apps that change while running](https://news.lavx.hu/article/affrescoui-ships-a-native-ui-engine-for-apps-that-change-while-running) — *news.lavx.hu*, 29/11 01:51
  > Riccardo Sottini released AffrescoUI, a C++23 and OpenGL UI engine that renders apps defined in Lisp or JSON. The project adds AI-assisted edits, permission-gated proposals, version control, an MCP bridge and 13 example apps.
- [Global Privacy Assembly affirms AI agents must follow existing privacy law](https://superpowerdaily.com/posts/global-privacy-assembly-affirms-ai-agents-must-follow-existing-privacy-law) — *Superpower Daily*, 29/11 01:49
  > The nonbinding resolution covers organizations building and using agents. The UK regulator is spelling out expectations now, with guidance due in spring 2027.
- [Accertify Black Friday Data Shows Dollar Volume Up 24.3% as Agentic Commerce Emerges](https://www.01net.it/accertify-black-friday-data-shows-dollar-volume-up-24-3-as-agentic-commerce-emerges/) — *01net*, 29/11 00:18
  > Early analysis of nearly 60 million transactions across all industries highlights merchant order approvals, fraud and abuse risk, and $21.84 million in retail risk preventedITASCA, Ill.--(BUSINESS WIRE)--Accertify, a leading fraud decisioning provider... L'articolo Accertify Black Friday Data Shows 
- [The Race to Create Unofficial GTA 6 PC Ports: Vibe Coding, 60 FPS, Multiplayer and Torrents](https://news.google.com/rss/articles/CBMitAFBVV95cUxNd05zSTFkRjZKUEpoRm96MzF1dWNrZ1lZcjRUVUdzaDR5RERtSDhXMkRGYmxjcl96THNDdHg1UjIxTHFDRXdIS0tPeDdWU3BibzZRUHdiZUg2NHRRZE1FU29Xamg1RGRHNlR6ODFUYVphSWxiYnQ4VXZtanNXM0h0SHN1bjZWbUVFTWFCUjZjbFhtY1l5UXF0LVllVEZqdE8xU05DTUY0NU9laE9KNmw0cmkwY3I?oc=5) — *se7en.ws*, 28/11 22:49
- [Android Brings Vibe Coding to Custom Pixel Widgets](https://news.google.com/rss/articles/CBMijwFBVV95cUxOemlTSXdLdnFFNG5DR2kxdmk3d2lCb0dndFBjdUZQV2dKRjRoOXpTMjN0Mnl0VDNOZXY3ckxCYWVvYzZ3LXdybW5FQmdLZG1jdUxVZXBSSmtFS0RrRF9WOWVPZVh5UEIzMHdvZjBaeEpmZngtcm1MZlpPcktxNi1kb1g4aVdJZTdWcDJpSFBCdw?oc=5) — *JournalArta*, 28/11 21:57
- [Situational Awareness loses 65% in a quarter as leveraged AI bets unravel](https://superpowerdaily.com/posts/situational-awareness-loses-65-in-a-quarter-as-leveraged-ai-bets-unravel) — *Superpower Daily*, 28/11 21:44
  > Leopold Aschenbrenner’s fund remained up 88.5% through September. Its investor letter pairs a more cautious risk stance with a forecast of explosive AI revenue growth.
- [New study casts doubt on how AI companies test the safety systems meant to keep their agents in check](https://the-decoder.com/new-study-casts-doubt-on-how-ai-companies-test-the-safety-systems-meant-to-keep-their-agents-in-check/) — *The Decoder*, 28/11 19:46
  > The UK AI Security Institute is questioning whether simulated sabotage tests for AI monitors actually prove anything. In a new study, a former OpenAI monitor built on GPT-5.4 missed only 0.2 to 0.5 percent of harmful actions under standard attacks but nearly 23 percent when researchers used optimize
- [Your AI Fraud Filter Might Be Flagging the Wrong Messages](https://hackernoon.com/your-ai-fraud-filter-might-be-flagging-the-wrong-messages?source=rss) — *HackerNoon*, 28/11 18:52
  > A misclassified bill notification shows how to audit AI fraud filters with exact prompts, saved predictions, and a separate policy for blocking messages.
- [I Taught a Small Model To Say No to My Smart Home](https://hackernoon.com/i-taught-a-small-model-to-say-no-to-my-smart-home?source=rss) — *HackerNoon*, 28/11 18:00
  > An open 3.8B model that decides whether a home AI assistant should act, ask an adult first or decline. 99.3% on a held-out test, and it runs locally.
- [Shadow AI is not just a tech problem; it’s a people problem, too](https://thenewstack.io/shadow-ai-employee-retention/) — *The New Stack*, 28/11 17:00
  > Unsanctioned AI use is now a major cybersecurity and governance challenge for organizations. Last year, Gartner estimated that 69% of The post Shadow AI is not just a tech problem; it’s a people problem, too appeared first on The New Stack .
- [The Rule Nobody Read: What I Learned About Engineers, AI Tools and Client Code](https://news.google.com/rss/articles/CBMipwFBVV95cUxPUU1NMkRyLTNvX1JOX0R6blRDWkFsZTlyVjd0WTdYc3ROd25MandYT3plWHhmSENSdVZEMEpLVUtKZ3FPVHJwbi1tNWJ6WkIyQnExN29qaGhpNV9XSG44V0NxelFxbVltS3JGcHM1NXZlSThxVEpqVDF6aWZYTjQ4UVdGSkhsWl84elVzXzZ2N0x3QzFKQk5vVkF3QmNxV0d5SWZtdXNYWQ?oc=5) — *Vocal*, 28/11 16:44
- ["Better than any human being": Microsoft co-founder Bill Gates admits AI coding, starting with Claude Code, beats every human, and wants the US to decide if open-source AI should even be allowed](https://www.windowslatest.com/2026/11/28/better-than-any-human-being-microsoft-co-founder-bill-gates-admits-ai-coding-starting-with-claude-code-beats-every-human-and-wants-the-us-to-decide-if-open-source-ai-should-even-be-allowed/) — *Windows Latest*, 28/11 15:45
  > Bill Gates warns open-weight AI could fuel a dramatic rise in cyberattacks on banks, hospitals and power grids, as fixes may take five years.
- [Terence Tao sees AI ushering in "Big Math," but calls major tech firms' proofs "toxic waste"](https://the-decoder.com/terence-tao-sees-ai-ushering-in-big-math-but-calls-major-tech-firms-proofs-toxic-waste/) — *The Decoder*, 28/11 15:45
  > Terence Tao outlines his vision of "Big Math" on the Hard Fork podcast. Instead of solo work, human-AI teams would systematically map thousands of problems. He also calls AI proofs from major tech companies "toxic waste," saying the models solve problems but can't explain their results. Tao hopes fo
- [A Cereal Box Whistle Once Hacked AT&T. Your AI Agent Has the Same Bug](https://hackernoon.com/a-cereal-box-whistle-once-hacked-atandt-your-ai-agent-has-the-same-bug?source=rss) — *HackerNoon*, 28/11 15:00
  > From a 1960s phone phreaking trick to modern AI agents, the same security mistake keeps returning: trusting instructions that arrive through an untrusted channe
- [UK Parliament demands unredacted METR safety report after Anthropic redacts most of the evidence](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/) — *The Decoder*, 28/11 14:42
  > The UK Parliament is turning up the pressure on Anthropic. Committee chair Liam Byrne is demanding the unredacted METR safety report on AI acceleration by December 4. METR criticized Anthropic for cutting "most informative" evidence before publication. The episode raises broader questions about the 
- [Google Deepmind's "Humanity's First Exam" shows top AI models still fail simple everyday tasks under repeated runs](https://the-decoder.com/google-deepminds-humanitys-first-exam-shows-top-ai-models-still-fail-simple-everyday-tasks-under-repeated-runs/) — *The Decoder*, 28/11 12:12
  > Google Deepmind tests the reliability of 18 AI models with "Humanity's First Exam." Top models solve nearly every task family at least once, but even leaders like OpenAI's GPT-6.2 Astra stumble when asked for 16 straight correct answers. Visual perception accounts for 73 percent of errors, and more 
- [[AINews] Inside the exploding Coding Data Market](https://latent.space/p/ainews-inside-the-exploding-coding-data-market/) — *Latent Space*, 28/11 04:45
  > November 27, 2026 — How frontier labs buy training data.
- [Your AI agent knows what's broken in your business. Who's reading its reports?](https://itbrief.com.au/story/your-ai-agent-knows-what-s-broken-in-your-business-who-s-reading-its-reports) — *IT Brief Australia*, 28/11 01:33
  > If businesses fail to assign someone to read AI agents' reports, they may miss recurring customer problems and leave costly faults unfixed.
- [From wearable to smartphone camera: How apps will become the future of sports performance and development](https://itbrief.com.au/story/from-wearable-to-smartphone-camera-how-apps-will-become-the-future-of-sports-performance-and-development) — *IT Brief Australia*, 27/11 23:27
  > App-based AI is bringing professional-grade sports analysis to ordinary phones, cutting costs and widening access to coaching and talent ID.
- [The Last One Percent](https://itbrief.com.au/story/the-last-one-percent) — *IT Brief Australia*, 27/11 23:21
  > Near-perfect benchmark scores still leave AI failing many real-world tasks, raising the risk that dangerous errors hide in the last 1%.
- [Inside the AI Training Data Market — Gabe Greenberg, G2i](https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/) — *Latent Space*, 27/11 23:19
  > A frontier lab can pay more for training data it gets to keep exclusive, or take a discount on data another lab can buy too. At AI Engineer CODE, G2i founder Gabe Greenberg tells swyx how labs make that decision, how small pilot orders turn into bigger...
- [What should your AI agent be allowed to do?](https://itbrief.com.au/story/what-should-your-ai-agent-be-allowed-to-do) — *IT Brief Australia*, 27/11 23:18
  > Publishers that set firm guardrails for AI agents are seeing fewer costly mistakes, better accuracy and faster decision-making before launch.
- [AI e sviluppo software: la velocità non basta, serve conoscere il patrimonio applicativo](https://www.01net.it/ai-sviluppo-software-software-intelligence-patrimonio-applicativo/) — *01net*, 27/11 12:42
  > Gianluca Altieri, Solution Factory Manager di Innovaway, analizza il ruolo della software intelligence nella gestione delle dipendenze applicative, nella valutazione del rischio tecnologico e nel governo dello sviluppo accelerato dall’AI. L'articolo AI e sviluppo software: la velocità non basta, ser
- [Oltre l’AI Confidence Gap: le previsioni di TeamViewer per il 2027](https://www.01net.it/teamviewer-previsioni-ai-aziende-2027/) — *01net*, 27/11 12:20
  > Dalla produttività individuale a quella aziendale, dalla governance degli agenti autonomi al superamento delle dashboard tradizionali: la visione di Mei Dent, Chief Product and Technology Officer di TeamViewer. L'articolo Oltre l’AI Confidence Gap: le previsioni di TeamViewer per il 2027 è un conten
- [AI in azienda, l’utilizzo quotidiano corre più della formazione e della governance](https://www.01net.it/ai-adoption-aziende-formazione-governance-42skills/) — *01net*, 27/11 11:16
  > L’Osservatorio AI Adoption di 42Skills rileva che l’86,6% dei professionisti intervistati utilizza quotidianamente l’intelligenza artificiale, ma solo il 7,1% opera in organizzazioni dotate di policy formalizzate. L'articolo AI in azienda, l’utilizzo quotidiano corre più della formazione e della gov
- [OpenAI’s GPT‑6.2 correction means you get less AI for the same fee](https://www.infoworld.com/article/4253883/openais-gpt%e2%80%916-2-correction-means-you-get-less-ai-for-the-same-fee.html) — *InfoWorld*, 27/11 11:00
  > OpenAI has corrected a billing error that undercounted usage of its GPT-6.2 Astra and Sol models, warning customers that the same workloads will now consume more of their subscription allowances and cause them to reach usage limits up to 40% faster. The correction, disclosed by Thibault Sottiaux, wh
- [Protect your Python programs from problems and perils](https://www.infoworld.com/article/4252884/protect-your-python-programs-from-problems-and-perils.html) — *InfoWorld*, 27/11 10:00
  > When is a CPython vulnerability not a CPython vulnerability? How do the AI and machine learning capabilities of other programming languages stack up against those of Python? You’ll find the answers to those questions at the links below. And if you’re keeping Python secure and up-to-date on Windows, 
- [SEO local : 6 indicateurs à auditer quand on gère un réseau de points de vente](https://www.blogdumoderateur.com/seo-local-6-indicateurs/) — *Blog du Modérateur*, 27/11 09:50
  > Sur Google comme dans ChatGPT, la visibilité d'une enseigne se joue point de vente par point de vente. L'audit gratuit de Digitaleo mesure ces écarts et priorise les corrections.
- [Avec Parlons Tech, la MAIF ouvre les coulisses de sa DSI et donne la parole à ses experts](https://www.blogdumoderateur.com/parlons-tech-maif-ouvre-coulisses-dsi-parole-experts/) — *Blog du Modérateur*, 27/11 09:38
  > Dans le premier épisode de cette série vidéo, deux experts de la MAIF détaillent l'usage du GitOps sur leur plateforme OpenShift. Ils reviennent sur ce que cette méthode change pour les équipes et sur les pistes explorées, du platform engineering à l'IA.
- [Musique IA - Tidal passe du tag à la poubelle](https://korben.info/tidal-supprime-musique-ia.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 27/11 08:29
  > À partir du 9 décembre, Tidal supprime les morceaux entièrement générés par IA, environ 27 millions de titres, et refuse les nouvelles livraisons. Ce qui part, ce qui reste autorisé, comment c'est détecté et où en sont Deezer, Spotify ou Apple Music.
- [Spelunkr Streams Internet Archive Clips on 37 Channels](https://news.google.com/rss/articles/CBMiigFBVV95cUxOVzJXbmxBTjAtSjVVS2JfWVlSendxQ1lXVVNuSmdoUWwzbWh2NS15YW5EdVVBbVdTdFpiOFZHWnAzQXJEdlVTX1dFZ3RfQWFmQVByN1Q0aElFWUpYcGEzUGZrdnJmTktucGtmdDdRLTRqN3JKMjRjSXpaNlBkRU5uXzlMNzd5MG8zemc?oc=5) — *Wisevoter*, 28/11 14:39
- [Lovable CTO Fabian Hedin: How a $600M Vibe-Coding Platform Plans to Survive the SaaS Apocalypse](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBNems4YXFFQ25YTHp6THFaTVFkSV9FZzhhQlFjc3A2Z2FSZmx3amxBQjczMWxEZlpvSERqZUJRWTdGVjE4aVBQa0dhdlBGQktLU0tlUkhKQ21PeVE?oc=5) — *BigGo Finance*, 28/11 14:08
- [Eric Simons - Co-founder and CEO, StackBlitz (Bolt.new)](https://news.google.com/rss/articles/CBMiRkFVX3lxTE1OZXgzZkxqU2tUal9meEoyWmhZNDQ3SWM0bnZ0MWNxT24zWTM1ZlVxTjlENEZiMmxzZ203MzBqSW9tS2NWTHc?oc=5) — *yespress.io*, 28/11 09:16
