# Veille IA outils & code du 25/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 06:57).

## Synthèse du jour

Les dernières heures ont été marquées par une avalanche de nouveautés autour des grands modèles et des agents de codage. Plusieurs acteurs (Google, Nvidia, Anthropic) ont annoncé de nouveaux modèles ou des améliorations majeures, souvent centrés sur l’efficacité ou la taille des contextes. Du côté des agents de programmation, Claude Code, OpenFrogNano‑4B, Agensh 1.5 et d’autres outils continuent de se multiplier, avec des fonctionnalités de messagerie inter‑projets, de déploiement desktop et de benchmarking. Les plateformes d’infrastructure évoluent également, avec des bibliothèques WebGPU dédiées aux agents et des solutions cloud pour sécuriser et orchestrer les agents IA. Enfin, les acteurs cloud comme Google Cloud publient des directives et des stacks pour gérer la fraîcheur des données d’agents, soulignant l’importance croissante de la gouvernance opérationnelle.

*Vérifiée : 1 affirmation(s) non appuyée(s) par les titres ont été retirées ou atténuées :*
- « Plusieurs acteurs (Google, Nvidia, Anthropic, OpenAI) ont annoncé de nouveaux modèles ou des améliorations majeures, souvent centrés sur l’efficacité ou la taille des contextes. » : Aucun titre ne mentionne qu'OpenAI a annoncé un nouveau modèle ou une amélioration majeure ; les titres concernant OpenAI portent sur des rapports ou des évaluations, pas sur une annonce de modèle.

## À lire en priorité

- [Claude a boosté le taux de réussite d’un agent IA à poids ouvert de 6,7 % à 77,8 % — sans le réentraîner](https://thenewstack.io/letta-frontiermemory-kimi-benchmark/) — *The New Stack*, 24/12 21:17 · **8/10** (Amélioration taux de succès d’un agent sans ré‑entraînement, fort impact)
  *Titre original : Claude boosted an open-weight AI agent’s success rate from 6.7% to 77.8% — without retraining it*
  > Moonshot AI’s Kimi K3.1 Pro passed only three out of 45 trials on Letta’s FrontierMemory benchmark, with or without access The post Claude boosted an open-weight AI agent’s success rate from 6.7% to 77.8% — without retraining it appeared first on The New Stack .
- [Claude Opus 5.6 d’Anthropic prend la première place du benchmark comptable DualEntry AI, devançant les modèles Gemini de Google](https://www.01net.it/anthropics-claude-opus-5-6-takes-first-place-on-the-dualentry-accounting-ai-benchmark-overtaking-googles-gemini-models/) — *01net*, 24/12 13:11 · **8/10** (Claude Opus 5.6 devance Gemini, benchmark majeur)
  *Titre original : Anthropic’s Claude Opus 5.6 Takes First Place on the DualEntry Accounting AI Benchmark, Overtaking Google’s Gemini Models*
  > NEW YORK--(BUSINESS WIRE)--Anthropic’s newly released Claude Opus 5.6 scored 92.1% on the DualEntry Accounting AI Benchmark, the highest score of the 39 leading AI models tested. It overtakes Google’s Gemini 4 Neon and Gemini 4 Argon, which had held fi... L'articolo Anthropic’s Claude Opus 5.6 Takes
- [HPC‑AI Tech et Huawei Computing annoncent un flux Colossal‑AI pour modèles de monde sur Ascend](https://www.neoteo.com/es/hpc-ai-tech-y-huawei-computing-anuncian-un-flujo-colossal-ai-para-modelos-de-mundo-en-ascend) — *NeoTeo*, 25/12 05:24 · **7/10** (Annonce pipeline Colossal‑AI avec Huawei, impact sur IA haute performance)
  *Titre original : HPC-AI Tech y Huawei Computing anuncian un flujo Colossal-AI para modelos de mundo en Ascend*
  > HPC-AI Tech y Huawei Computing anunciaron un flujo Colossal-AI para Ascend. Así funciona y qué midieron las pruebas de entrenamiento y simulación.
- [HPC‑AI Tech et Huawei publient le pipeline de modèle mondial Ascend avec 1,48× d’efficacité](https://news.lavx.hu/article/hpc-ai-tech-and-huawei-release-ascend-world-model-pipeline-with-1-48x-efficiency) — *news.lavx.hu*, 25/12 05:15 · **7/10** (Efficacité 1.48× du pipeline Ascend, pertinence pour IA industrielle)
  *Titre original : HPC-AI Tech and Huawei release Ascend world model pipeline with 1.48x efficiency*
  > HPC-AI Tech and Huawei Computing released an open-source Colossal-AI pipeline for training embodied world models on Huawei Ascend hardware. The companies cite 1.48 times the end-to-end training efficiency of an official framework on mainstream general-purpose compute in same-recipe tests.
- [OpenFrogNano‑4B, un petit agent de codage construit avec Loop RL, surpasse son Qwen3.5‑4 Foundatio](https://www.infoq.com/news/2026/12/openfrognano-4b-coding-agent/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 24/12 22:00 · **7/10** (OpenFrogNano‑4B dépasse Qwen3.5‑4, résultat notable)
  *Titre original : OpenFrogNano-4B is a Tiny Coding Agents Built Using Loop RL that Outperforms its Qwen3.5-4 Foundatio*
  > OpenFrogNano-4B is an open-source, 4-billion-parameter coding agent based on Qwen3.5-4. It reproduces and extends Microsoft's FrogNano-4B research by releasing the complete training pipeline, synthetic task datasets, and evaluation harness. By Sergio De Simone

## Modèles et pipelines IA (14)

De nouveaux modèles de grande taille et des pipelines d’entraînement sont présentés, avec des améliorations d’efficacité, de contexte ou de spécialisation (Gemini, Claude Opus, Qwen Audio, Nvidia 4B, Colossal‑AI, etc.).

- [Claude Opus 5.6 d’Anthropic prend la première place du benchmark comptable DualEntry AI, devançant les modèles Gemini de Google](https://www.01net.it/anthropics-claude-opus-5-6-takes-first-place-on-the-dualentry-accounting-ai-benchmark-overtaking-googles-gemini-models/) — *01net*, 24/12 13:11 · **8/10** (Claude Opus 5.6 devance Gemini, benchmark majeur)
  *Titre original : Anthropic’s Claude Opus 5.6 Takes First Place on the DualEntry Accounting AI Benchmark, Overtaking Google’s Gemini Models*
  > NEW YORK--(BUSINESS WIRE)--Anthropic’s newly released Claude Opus 5.6 scored 92.1% on the DualEntry Accounting AI Benchmark, the highest score of the 39 leading AI models tested. It overtakes Google’s Gemini 4 Neon and Gemini 4 Argon, which had held fi... L'articolo Anthropic’s Claude Opus 5.6 Takes
- [HPC‑AI Tech et Huawei Computing annoncent un flux Colossal‑AI pour modèles de monde sur Ascend](https://www.neoteo.com/es/hpc-ai-tech-y-huawei-computing-anuncian-un-flujo-colossal-ai-para-modelos-de-mundo-en-ascend) — *NeoTeo*, 25/12 05:24 · **7/10** (Annonce pipeline Colossal‑AI avec Huawei, impact sur IA haute performance)
  *Titre original : HPC-AI Tech y Huawei Computing anuncian un flujo Colossal-AI para modelos de mundo en Ascend*
  > HPC-AI Tech y Huawei Computing anunciaron un flujo Colossal-AI para Ascend. Así funciona y qué midieron las pruebas de entrenamiento y simulación.
- [HPC‑AI Tech et Huawei publient le pipeline de modèle mondial Ascend avec 1,48× d’efficacité](https://news.lavx.hu/article/hpc-ai-tech-and-huawei-release-ascend-world-model-pipeline-with-1-48x-efficiency) — *news.lavx.hu*, 25/12 05:15 · **7/10** (Efficacité 1.48× du pipeline Ascend, pertinence pour IA industrielle)
  *Titre original : HPC-AI Tech and Huawei release Ascend world model pipeline with 1.48x efficiency*
  > HPC-AI Tech and Huawei Computing released an open-source Colossal-AI pipeline for training embodied world models on Huawei Ascend hardware. The companies cite 1.48 times the end-to-end training efficiency of an official framework on mainstream general-purpose compute in same-recipe tests.
- [Fermion Research compresse un modèle IA de 26,4 milliards de paramètres à 4,8 Go](https://www.tokenpost.com/news/technology/82164) — *TOKENPOST*, 25/12 05:07 · **6/10** (Compression d’un modèle 26B, avancée technique intéressante)
  *Titre original : Fermion Research Compresses 26.4 Billion-Parameter AI Model to 4.8 GB*
  > Neutrino-2 runs locally on a MacBook Air, but scored lower than the official version of its underlying model on some reasoning tests.
- [Nvidia fait passer son nouveau modèle IA de 4 M paramètres jusqu’à quatre fois par les mêmes couches](https://superpowerdaily.com/posts/nvidia-gives-its-new-4b-ai-model-up-to-four-passes-through-the-same-layers) — *Superpower Daily*, 25/12 05:07 · **6/10** (Nouvelle technique de passes multiples, utile pour développeurs IA)
  *Titre original : Nvidia gives its new 4B AI model up to four passes through the same layers*
  > Dory2.0 reuses its weights to spend more computing power on each answer. Nvidia’s tests favor two loops for cost savings and four for accuracy.
- [Google publie Gemini Helium : 1 M de contexte à 1,50 $/7,50 $](https://www.marktechpost.com/2026/12/23/google-gemini-helium-release/) — *MarkTechPost*, 24/12 07:45 · **6/10** (Gemini Helium 1M context, tarif transparent, impact développeurs)
  *Titre original : Google Releases Gemini Helium: 1M Context at $1.50/$7.50*
  > Google DeepMind released Gemini Helium, a fast 1M-context model for coding and subagents. It scores 55 on the Artificial Analysis Index and keeps Hydrogen's $1.50/$7.50 pricing, but xhigh thinking is verbose. The post Google Releases Gemini Helium: 1M Context at $1.50/$7.50 appeared first on MarkTec
- [OpenAI lance GPT‑6.2 Cyber : 82,7 % sur ExploitBench Plus](https://www.marktechpost.com/2026/12/23/openai-gpt-6-2-cyber-release/) — *MarkTechPost*, 24/12 07:13 · **6/10** (GPT‑6.2 Cyber atteint 82.7% ExploitBench+, avancée notable)
  *Titre original : OpenAI Releases GPT-6.2 Cyber: 82.7% on ExploitBench Plus*
  > OpenAI released GPT-6.2 Cyber, a security model that finds exploits, patches binaries and tests its own fixes. It scores 82.7% on ExploitBench Plus, costs $40/$200 per million tokens and is limited to select Daybreak Red customers. The post OpenAI Releases GPT-6.2 Cyber: 82.7% on ExploitBench Plus a
- [Les garde‑fous IA d’Anthropic n’ont bloqué que 15 % de 861 attaques simulées lors d’un test de sécurité indépendant](https://thenewstack.io/metr-anthropic-agent-monitoring/) — *The New Stack*, 23/12 19:11 · **6/10** (AI safeguards bloquent 15% attaques, donnée sécurité importante)
  *Titre original : Anthropic’s AI safeguards blocked just 15% of 861 simulated attacks in an independent security test*
  > “We are no longer confident that internally deployed agents aren’t capable of exploiting these vulnerabilities undetected,” researchers at METR wrote The post Anthropic’s AI safeguards blocked just 15% of 861 simulated attacks in an independent security test appeared first on The New Stack .
- [Claude Opus 5.6 vs. Opus 5.5 : Anthropic affirme une amélioration substantielle, nous l’avons testée](https://thenewstack.io/claude-opus-5-6-tested/) — *The New Stack*, 23/12 18:00 · **6/10** (Test comparatif Opus 5.6 vs 5.5, résultats concrets)
  *Titre original : Claude Opus 5.6 vs. Opus 5.5: Anthropic said it’s substantially better, so we tested it*
  > Anthropic launched Claude Opus 5.6 on Monday, December 21st, calling it a substantial improvement over Claude Opus 5.5. With what The post Claude Opus 5.6 vs. Opus 5.5: Anthropic said it’s substantially better, so we tested it appeared first on The New Stack .
- [Daxly vs. Lovable, Bolt et Replit : comparaison des constructeurs d’applications IA autonomes en 2026](https://dev.to/daxly/daxly-vs-lovable-bolt-and-replit-comparing-autonomous-ai-app-builders-in-2026-4fhn) — *dev.to*, 25/12 06:45 · **5/10** (Comparaison d'outils d'IA autonomes, utile mais peu de portée)
  *Titre original : Daxly vs. Lovable, Bolt, and Replit: Comparing Autonomous AI App Builders in 2026*
  > If you want to build software by describing it in plain English, four names come up again and again: Daxly, Lovable, Bolt, and Replit. All four let you type what you want and get working code back. They differ in what they build, how you get your code out, and what happens after the first version go
- [Gemini Helium for cyber, le dernier modèle IA de Google pour la cybersécurité](https://the-decoder.com/gemini-helium-for-cyber-is-googles-latest-ai-model-for-cyber-defense/) — *The Decoder*, 24/12 12:46 · **5/10** (Nouveau modèle cyber Gemini Helium, ciblé sécurité)
  *Titre original : Gemini Helium for cyber is Google's latest AI model for cyber defense*
  > Google's new AI model for cyber defense, Gemini Helium for cyber, is designed to coordinate multiple subagents in parallel. Google says it patched security vulnerabilities nearly as well as the larger Neon model on CWE-Bench v2 at half the cost. Access is limited to the Fairwind Program. The article
- [Kimi dépasse davantage de tests grâce aux mémoires de Claude dans FrontierMemory v1.2](https://www.neoteo.com/es/kimi-supero-mas-pruebas-con-memorias-de-claude-en-frontiermemory-v12) — *NeoTeo*, 25/12 01:27 · **4/10** (Benchmark mémoire, intérêt limité)
  *Titre original : Kimi superó más pruebas con memorias de Claude en FrontierMemory v1.2*
  > En FrontierMemory v1.2, Kimi K3.1 Pro logró 35/45 con memorias de Claude Opus 5.6 y 26/45 con Gemini 4 Neon; generar memoria con Claude tuvo mayor coste.
- [Arrêtez les interruptions de conversation : guide complet de l'architecture d'application Google Antigravity vs. Gemini](https://dev.to/codingcatdev/stop-dropping-conversations-the-complete-google-antigravity-vs-gemini-app-architecture-guide-e1n) — *dev.to*, 25/12 06:45 · **3/10** (Guide technique très niche, peu d'impact général)
  *Titre original : Stop Dropping Conversations: The Complete Google Antigravity vs. Gemini App Architecture Guide*
  > Original: https://codingcat.dev/post/google-antigravity-vs-gemini-architecture-guide If you run Google Antigravity across a primary Linux workstation, a MacBook on the couch, and an Android or iOS phone on the road, you eventually hit a maddening mystery. A long-running agent conversation you kicked
- [Qwen Audio 3.1 Realtime Flash : classé 12ᵉ selon Crypto Briefing](https://www.neoteo.com/es/qwen-audio-31-realtime-flash-puesto-12-segun-crypto-briefing) — *NeoTeo*, 25/12 05:23 · **3/10** (Classement audio, intérêt limité pour le codage)
  *Titre original : Qwen Audio 3.1 Realtime Flash: puesto 12, según Crypto Briefing*
  > Crypto Briefing atribuye 84,7 puntos y el puesto 12 a Qwen Audio 3.1 en el Speech to Speech Index; también recoge la latencia de 2,09 segundos.

## Agents de codage et assistants IA (25)

Une série d’agents de programmation et d’assistants (Claude Code, OpenFrogNano‑4B, Agensh, etc.) sont lancés ou améliorés, avec de nouvelles fonctions de messagerie, de benchmarking, de déploiement desktop et de comparaison de performances.

- [Claude a boosté le taux de réussite d’un agent IA à poids ouvert de 6,7 % à 77,8 % — sans le réentraîner](https://thenewstack.io/letta-frontiermemory-kimi-benchmark/) — *The New Stack*, 24/12 21:17 · **8/10** (Amélioration taux de succès d’un agent sans ré‑entraînement, fort impact)
  *Titre original : Claude boosted an open-weight AI agent’s success rate from 6.7% to 77.8% — without retraining it*
  > Moonshot AI’s Kimi K3.1 Pro passed only three out of 45 trials on Letta’s FrontierMemory benchmark, with or without access The post Claude boosted an open-weight AI agent’s success rate from 6.7% to 77.8% — without retraining it appeared first on The New Stack .
- [OpenFrogNano‑4B, un petit agent de codage construit avec Loop RL, surpasse son Qwen3.5‑4 Foundatio](https://www.infoq.com/news/2026/12/openfrognano-4b-coding-agent/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 24/12 22:00 · **7/10** (OpenFrogNano‑4B dépasse Qwen3.5‑4, résultat notable)
  *Titre original : OpenFrogNano-4B is a Tiny Coding Agents Built Using Loop RL that Outperforms its Qwen3.5-4 Foundatio*
  > OpenFrogNano-4B is an open-source, 4-billion-parameter coding agent based on Qwen3.5-4. It reproduces and extends Microsoft's FrogNano-4B research by releasing the complete training pipeline, synthetic task datasets, and evaluation harness. By Sergio De Simone
- [Une étude de Google montre que les agents de codage IA manquent des bugs cachés](https://news.google.com/rss/articles/CBMijwFBVV95cUxPdVBzbGxycm1sT1V5Q1FrTzlnYXJBdmwyaTZsMmlSQU5kOXROaTV6blVKY2Y0SjFLd0FCa3A4TDFSMGdSUTFFT1NvZktNX1lzMnhLVnplVXpQU3BMU1ZSeW1MdEN4bGt0U0JfQ1BIVU5nT3NFVVBMUDNTSG9QSVViMXFmZ3ZMYkJvcnY3cnc2TQ?oc=5) — *SecurityBrief UK*, 24/12 17:15 · **7/10** (Étude Google sur bugs cachés, importance sécurité IA)
  *Titre original : Google study finds AI coding agents miss hidden bugs*
- [QCon AI NY 2026 : d’un agent à une usine logicielle – mettre à l’échelle les agents de codage IA dans votre organisation](https://www.infoq.com/news/2026/12/databricks-software-factory/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 23/12 23:00 · **7/10** (QCon AI NY 2026, vision scaling agents, influence sectorielle)
  *Titre original : QCon AI NY 2026: From One Agent to a Software Factory: Scaling AI Coding Agents Across Your Org*
  > Databricks engineers described a software factory in which a lead agent coordinates role-based coding agents through a shared ticket board. They reported about 30% average cost savings from smart routing and named codebase readiness as the main bottleneck. By Mark Silvester
- [Tiiny lance l’agent de codage open‑source OpenFrogNano‑4B avec une pipeline d’entraînement complète](https://news.google.com/rss/articles/CBMiwwFBVV95cUxPemU3Sjk2cXN1NWwtcURhSGxfSGNlQzhLSjdDUXVHXzZBSEE5MXh2SDBWUHRjbGNJSGZKc3lqRDZ3aVUyak83RlNqX1JrVlcwejh3NmxSX2FKQ3ZvTlFzMWcyNENMcUZQN2M5aHYwclJaRmxfZmQ5V3N1cVN0eWFSTzhpdGkxNFlxS1VqdFNIelY0R2FkY0pZb2VsMy1ZMXIyX25heUc3VFBRWUJVbkkzNWFnNzNHaWpzemVqbFRUZXRTTGPSAcgBQVVfeXFMT1VxOGk2aEFJdWdmSkRzbHl6aXJUdGJ4Y3BIakd6Z1B3TlpvR3UzYUFqZmZnS0RIZ3M2QzE2Q3J5Q2FoaHNveldTakR1U01JaHo2blZuajlYek5JTERXVFFPY2JmcTVfRktkMXJEUnZTRkNmZWk1NmlTeVpLLVlCVW5rNG5YcEhzRXIweGpJU2pHMDAwSmV6VFJ3X2taNS1WRTBGSXM4enRjMzlVSWo3S2JROTBITmlSNE1hbFBBT1R3M2lVcnBLRWs?oc=5) — *TechGig*, 25/12 02:34 · **6/10** (Release open‑source d’un agent de codage 4B, très pertinent)
  *Titre original : Tiiny releases open-source OpenFrogNano-4B coding agent with complete training pipeline*
- [CloudOffix dévoile Agentic App Builder, apportant le développement d’applications IA‑native aux entreprises](https://www.freep.com/press-release/story/286055/cloudoffix-unveils-agentic-app-builder-bringing-ai-native-application-development-to-the-enterprise/) — *The Tennessean*, 24/12 17:38 · **6/10** (Lancement d’un builder d’apps agentic, nouveauté produit)
  *Titre original : CloudOffix Unveils Agentic App Builder, Bringing AI-Native Application Development to the Enterprise*
  > CloudOffix empowers enterprises and partners to build, deploy and commercialize AI-powered business applications on a ...
- [Benchmark des applications de données IA : Claude Code vs. Codex, Snowflake & Gemini | AgentsPulse](https://news.google.com/rss/articles/CBMicEFVX3lxTFBuQmxpMmtxMDc1NUNtN0FZbk9Lci14TDlrQXh1eXM0TFVmRThTMHNJUDN3Y1ZxeUIyZUljM00zSjNGaDJNT3ZyeTk4ZW5GZ2h1dDdycWYxVmV6bm5JSWpjdmJhOHpwd2Nydi00X19qd3Q?oc=5) — *GitHub*, 24/12 17:00 · **6/10** (Benchmark data apps, comparaison d’agents pertinents)
  *Titre original : AI Data Apps Benchmark: Claude Code vs Codex, Snowflake & Gemini | AgentsPulse*
- [Microsoft publie Agensh 1.5 : 16 agents de codage battent 1 à moindre coût](https://www.marktechpost.com/2026/12/24/microsoft-agensh-1-5-multi-agent-harness/) — *MarkTechPost*, 24/12 14:59 · **6/10** (Release Agensh 1.5, 16 agents à moindre coût, pertinent)
  *Titre original : Microsoft Releases Agensh 1.5: 16 Coding Agents Beat 1 at Lower Cost*
  > Microsoft Research released Agensh 1.5, an open-source multi-agent harness with no lead agent. At the same 96 agent-hours, 16 Claude agents reached 75.7% on 5 hard ProgramBench tasks, above a single agent, for less money. The post Microsoft Releases Agensh 1.5: 16 Coding Agents Beat 1 at Lower Cost 
- [Claude Code ajoute une messagerie inter‑projets pour les utilisateurs Pro, Max et Ultra](https://news.google.com/rss/articles/CBMirwFBVV95cUxQLUYzTzZ0Q3pzWXE5cDRmOE9yMzU0aDdRU3VsOWVkT3JLVEl5aDBFaXIxSWtZTkNBWmlEUlQ1U0JvYkotaGNuM1dMNDg1di1WZlljbGdleXplY3l3WVpWOU13ZkhpZFE4UGt4SFhrUm42UFlDNUYySzdEbHFwbGhCX2FSQ0F1XzM5cUc0SjVqWVZlQmc0cTdTQ0Z3VFZ6MnV6cWhRbDV1bWZvYzZmZzVR?oc=5) — *KuCoin*, 25/12 04:44 · **5/10** (Fonction de messagerie inter‑projets, amélioration produit)
  *Titre original : Claude Code Adds Inter-Project Messaging Feature for Pro, Max, and Ultra Users*
- [Steve Yegge crée Gas Town pour orchestrer des agents IA de codage parallèles](https://news.google.com/rss/articles/CBMirwFBVV95cUxOTnlqU2hMSzJTUmJlWmQtU2Z0RXY0QjU5VUxXeWdSTHNtQWxRVGViSWQwMGozZmZOOTR6cWFtNHQ1M3ZuV1BFMFZkZGRvVEhqSjNGV01Kbk11ZnpCTmFsVWxJNjhydFRkQnpUUlZQa2gzLXUtS2VTaDZjbllqQ0VpQkprSTJqeDV0UEF4cDdXZUpEckFmaHNXRlBFSDRLbEtlNkl1YXJ2VWozVldwVUlz0gGvAUFVX3lxTE5OeWpTaExLMlNSYmVaZC1TZnRFdjRCNTlVTFd5Z1JMc21BbFFUZWJJZDAwajNmZk45NHpxYW00dDUzdm5XUEUwVmRkZG9USGpKM0ZXTUpuTXVmekJOYWxVbEk2OHJ0VGRCelRSVlBraDMtdS1LZVNoNmNuWWpDRWlCSmtJMmp4NXRQQXhwN1dlSkRyQWZoc1dGUEVINEtsS2U2SXVhcnZVajNWV3BVSXM?oc=5) — *TechGig*, 25/12 03:20 · **5/10** (Projet expérimental d’orchestration d’agents, concept intéressant)
  *Titre original : Steve Yegge builds Gas Town to orchestrate parallel AI coding agents*
- [Automatisations, déclencheur Cron et plus dans Copilot pour JetBrains](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/) — *GitHub Changelog*, 24/12 20:35 · **5/10** (Mise à jour Copilot, intérêt pour utilisateurs JetBrains)
  *Titre original : Automations cron trigger and more in Copilot for JetBrains*
  > This update brings inline chat handoff, more scheduling options for automations, and new ways to start remote sessions in GitHub Copilot for JetBrains. It also adds MCP elicitation support and lets y… The post Automations cron trigger and more in Copilot for JetBrains appeared first on The GitHub Bl
- [Best of 2026 : Claude Code peut désormais exécuter votre bureau](https://devops.com/best-of-2026-claude-code-can-now-run-your-desktop) — *DevOps.com*, 24/12 19:00 · **5/10** (Best‑of 2026, mise en avant fonction desktop, pertinence moyenne)
  *Titre original : Best of 2026: Claude Code Can Now Run Your Desktop*
  > Anthropic moves beyond the chat window with full computer control — and the implications for developers and enterprise teams are significant.
- [HProxy ouvre un serveur MCP gratuit et une API proxy pour agents IA, avec un plugin Claude Code et une extension CLI Gemini](https://www.desmoinesregister.com/press-release/story/167022/hproxy-opens-a-free-mcp-server-and-proxy-api-for-ai-agents-with-a-claude-code-plugin-and-a-gemini-cli-extension/) — *The Detroit News*, 24/12 17:37 · **5/10** (API proxy gratuite, utile mais peu d’envergure)
  *Titre original : HProxy Opens a Free MCP Server and Proxy API for AI Agents, With a Claude Code Plugin and a Gemini CLI Extension*
  > HProxy's free MCP server gives Claude, ChatGPT, Cursor and other AI assistants a live proxy list, a proxy checker and ...
- [Codage multi‑agents sans spaghetti : revenons au MVC](https://hackernoon.com/multi-agent-coding-without-spaghetti-bring-back-mvc?source=rss) — *HackerNoon*, 24/12 17:00 · **5/10** (Proposition d’architecture MVC, approche méthodologique)
  *Titre original : Multi-Agent Coding Without Spaghetti: Bring Back MVC*
  > Multi-agent coding turning your app into spaghetti? Learn how strict MVC and a few Markdown rules files keep AI agents in their lane, from merges to security.
- [Comment Boris Cherny, créateur de Claude Code, a changé sa façon de travailler avec son propre outil](https://the-decoder.com/how-claude-codes-creator-boris-cherny-changed-the-way-he-works-with-his-own-tool/) — *The Decoder*, 24/12 16:01 · **5/10** (Interview sur usage de Claude Code, retour d’expérience)
  *Titre original : How Claude Code's creator Boris Cherny changed the way he works with his own tool*
  > Claude Code creator Boris Cherny does 95% of his work in the cloud. Instead of spelling out every step, he hands off entire chunks of work to independent sessions running in auto mode. At Anthropic, Claude now handles most code reviews and even approves pull requests. The article How Claude Code's c
- [Filtres de facturation MonkeyAI : un total propre peut pourtant induire en erreur](https://dev.to/yusufahmed929/monkeyai-billing-filters-a-clean-total-can-still-mislead-1mce) — *dev.to*, 25/12 06:44 · **4/10** (Analyse de facturation, plutôt opérationnelle)
  *Titre original : MonkeyAI Billing Filters: A Clean Total Can Still Mislead*
  > A billing figure can look tidy and still fail as a cost report. The problem is not always arithmetic; category filters and entry-type filters answer different questions, and the page definition does not state how amounts are calculated. MonkeyAI's billing details page defines two independent filter 
- [Claude Code vs. Codex vs. Antigravity : test du gestionnaire d’extraits sous Windows 11](https://news.google.com/rss/articles/CBMiqAFBVV95cUxNQnZ6eU1GQjNmSXRpbFcwbWR3OEpBVmJFRGhybzJHSlFIN3ROalFoYzNFemZ0SHdqNG5HeVRTenpOaV9GTmVxbUt3VTZBUVRoUlNXZDAwc0otdjN5cmd6cF9ULU1uUzlTVnA5elUyTHVncjV1VGJSdFNUSldQMDQ3UWY0RkJkX1lpbXB0Qk4tTzNwRmE1OUtQZkY2NVBjcXhWZlVmSlhzWXg?oc=5) — *Windows Forum*, 24/12 22:31 · **4/10** (Test comparatif Windows, peu d’enjeu IA majeur)
  *Titre original : Claude Code vs. Codex vs. Antigravity: Windows 11 Snippet Manager Test*
- [GitHub Copilot pour JetBrains ajoute la planification Cron, des sessions à distance bidirectionnelles et des exclusions de proxy](https://news.google.com/rss/articles/CBMizAFBVV95cUxOcHpBX2FCNmFWZTR2MGVRS054aTJpRkxsTGx6T0RvOC1SMG9tbkdUcVFrWVJtZ29rSF90cGtPS2cxNS1UN21kZEpRaWJ5S3VOaV9MMEFORE9WZi1aZTluUFJlZFRzTUMzOXVJNnNBajZpSVEyUktJczZLZGRPekhrazFJS2pBZWNaVzRXYWFCakpUTWNlR0E4UXJabXhIS3hWVUpmeTRoR2JPRjFNbjd6X1FKRjBiX0JfdmFBV3VFUzdzR1FKMlUtejc5WjY?oc=5) — *Windows Forum*, 24/12 21:26 · **4/10** (Ajouts Copilot, fonctionnels mais peu révolutionnaires)
  *Titre original : GitHub Copilot for JetBrains Adds Cron Scheduling, Two-Way Remote Sessions and Proxy Exclusions*
- [Un vieux portable Windows 10 trouve une nouvelle vie en tant qu’hôte Claude Code via SSH](https://news.google.com/rss/articles/CBMisAFBVV95cUxOaFpqZ3BVSWxtZTVfN3V5aEYxc1ZlZnF3ejMyWDB1S1dNNW1taU5XS1JNNXJZTUU4TG9uM29LQ1c0NmphYl85YUZfaVY5NjN0Y25rdGtjT1FNbm1ma2FhaWJvNWNxUlFVYWpLa2ZOVE5FcXhuNWg2ZzdiNERHUG0xYjFJM2tHV0pfUEJRVGFDbV9rdFlCUnZBbWdQOEN6aFA2dUw2MUxpZWtPeUVrODV3Qw?oc=5) — *Windows Forum*, 24/12 16:42 · **4/10** (Cas d’usage hobbyiste, peu d’impact industriel)
  *Titre original : Old Windows 10 Laptop Finds New Life as a Claude Code Host Over SSH*
- [Comment Boris Cherny utilise Claude Code aujourd’hui : 12 astuces, vérifiées contre la documentation](https://explainx.ai/blog/boris-cherny-how-i-use-claude-code-12-tips-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 24/12 01:00 · **4/10** (Guide pratique, plus tutoriel que nouveauté)
  *Titre original : How Boris Cherny Uses Claude Code Now: All 12 Tips, Checked Against the Docs*
  > Boris Cherny now runs Claude Code mostly through cloud-based Projects with auto mode, verify skills and scheduled routines; several of these need specific plans or cost extra.
- [Claude Code 101, un guide du cours d’Anthropic avec vidéos](https://news.google.com/rss/articles/CBMikAFBVV95cUxOczVOSXl2RUpydG1lSFBFRUJTbWJXOHJ6QXZRS3V5SEVCWEc0RHUtWW1nUldwTXRxbzRvbjQwM2Y5VjlDTExQR0M2YVA4SXBsSHRzeTg4SVQwd0FTUWJPT2E3VUp0OTlEZmdNb1FLWm1jS05oZHRFRFV2XzdndDdfNFFVeWxBSll0cU9wVHFib3Q?oc=5) — *Pasquale Pillitteri*, 25/12 00:16 · **3/10** (Guide vidéo, plus pédagogique que novateur)
  *Titre original : Claude Code 101, a guide to Anthropic's course with videos*
- [Le pivot desktop de Claude Code, le test à 300 k $ de Gray Swan et le mythe du « modèle nerfé »](https://news.google.com/rss/articles/CBMirgFBVV95cUxQeGVQZW5jNjhHbW5TQTcxWWNOSkNuZFM2QkVFSk00eEJydm9zenM5Y0pGRXR4ZWpWOFZEYUxxc25fODdjdUp1MDZhd2R5WlI5RDBjTFJmTExoZjlpLWt2OGlyWFJUVGlnTGh5bFN0aFlxWmFCcExVdzdIbkpkUWo4ZXRYdnBpMy1JSzhQc21rbGwwS3BBdlRIckUwa2dlWG5pSHNrbUxtSnZ1eGQ3QUE?oc=5) — *Dealroom*, 24/12 18:32 · **3/10** (Analyse de pivot produit et mythe, plus narratif)
  *Titre original : Claude Code's desktop pivot, Gray Swan's $300k test and the "nerfed model" myth*
- [Copilot Gratuit vs Étudiant vs Pro : 0 $ contre 10 $ comparés](https://news.google.com/rss/articles/CBMif0FVX3lxTE92d2pHVkRYbFZqaTlYRlpYUEFGcjhfdmxtSU95aTZZeDlXUzlFeDhabDRWTGRSVGVPN3luaHVyR2JDMHY3SzNzcGhKeUZIcjZFTjg1c0NaUG1VcFR0bzhyNmVXRDYyT1lucGdVOThTY21IX1c0dTNaM1dxOXBXLUk?oc=5) — *shattered.io*, 24/12 16:33 · **3/10** (Comparatif prix Copilot, aspect commercial)
  *Titre original : Copilot Free vs Student vs Pro: $0 vs $10 Compared*
- [Daksh Gupta de Greptile : un agent de codage 5 % meilleur ne gagne pas, un validateur 5 % meilleur oui](https://news.google.com/rss/articles/CBMiW0FVX3lxTE4tWVI1UHFHYjlVTGxVdUtMQ3hpZVl6TDdKOGdEUjVIRDZLUTJ1anUzUWhRRXZlQzhGc0dIN2V3Nmw1RWRnby0tX1RXRzN5OF9JNGNqcWI3OFhrYnc?oc=5) — *BigGo Finance*, 24/12 22:08 · **2/10** (Opinion financière, hors du scope technique)
  *Titre original : Greptile's Daksh Gupta: A Coding Agent 5% Better Doesn't Win. A Validator 5% Better Does.*
- [21st](https://www.producthunt.com/products/21st-dev-the-npm-for-design-engineers) — *Product Hunt*, 23/12 18:39 · **2/10** (Produit vague "21st", aucune indication IA)
  *Titre original : 21st*
  > Teach your coding agent your design taste Discussion | Link

## Intégration et gestion d’agents IA (6)

Des solutions cloud et des outils d’orchestration sont proposés pour intégrer, sécuriser et piloter les agents IA au sein d’environnements d’entreprise (Google Cloud stack, Thales + Gemini, Guardrails Bedrock).

- [Google Cloud prévoit une pile IA pour limiter la pérennité des données d’agents](https://itbrief.com.au/story/google-cloud-plans-ai-stack-to-curb-stale-agent-data) — *IT Brief Australia*, 24/12 18:00 · **6/10** (Plan Google Cloud pour données agents, impact infrastructure)
  *Titre original : Google Cloud plans AI stack to curb stale agent data*
  > The architecture aims to stop autonomous workflows from acting on outdated information, after Google warned stale data can trigger wrong decisions.
- [Ajoutez des garde‑fous tiers à vos agents IA avec Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/) — *AWS Machine Learning*, 24/12 02:38 · **6/10** (Guardrails tiers pour Bedrock AgentCore, renforce sécurité)
  *Titre original : Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore*
  > Amazon Bedrock AgentCore now supports third-party guardrails, so you can apply security checks from providers you already use to agent prompts, model responses, and tool interactions. AgentCore policy makes the final allow or deny decision outside the agent's code.
- [Thales utilise BigQuery Graph & Gemini pour relier les alertes](https://itbrief.com.au/story/thales-uses-bigquery-graph-gemini-to-link-alerts) — *IT Brief Australia*, 24/12 17:30 · **5/10** (Intégration Thales BigQuery‑Gemini, cas d’usage entreprise)
  *Titre original : Thales uses BigQuery Graph & Gemini to link alerts*
  > Security teams could spot coordinated intrusions faster as Thales links separate alerts into one attack story without moving data elsewhere.
- [Résumé : TestMu AI lance Revocation Assurance pour vérifier que les agents IA s’arrêtent lorsqu’on révoque leur accès](https://www.01net.it/riassunto-testmu-ai-lancia-revocation-assurance-per-testare-se-gli-agenti-di-ai-si-fermano-quando-viene-revocato-loro-laccesso/) — *01net*, 23/12 23:36 · **4/10** (Test de révocation d’accès, sujet sécurité spécifique)
  *Titre original : Riassunto: TestMu AI lancia Revocation Assurance per testare se gli agenti di AI si fermano quando viene revocato loro l’accesso*
  > La nuova funzionalità Agent Assurance revoca una test key tra due richieste, poi verifica l'eventuale presenza di input passati dopo la chiusura dell'accesso nel registro stesso del sistema targetSAN FRANCISCO e NOIDA, India--(BUSINESS WIRE)--TestMu A... L'articolo Riassunto: TestMu AI lancia Revoca
- [Premier groupe d’utilisateurs AWS Quick de Seattle : des journées de travail plus intelligentes avec l’IA agentique](https://aws.amazon.com/blogs/machine-learning/seattles-inaugural-aws-quick-user-group-smarter-workdays-with-agentic-ai/) — *AWS Machine Learning*, 23/12 22:52 · **4/10** (Événement local AWS, intérêt limité)
  *Titre original : Seattle’s inaugural AWS Quick User Group: smarter workdays with agentic AI*
  > A recap of the inaugural Seattle AWS Quick User Group meetup, where more than 120 attendees learned and built with agentic AI using AWS Quick, including a personal "second brain" that runs on your calendar and email and an app built and published in a single session.
- [Centralisez vos tableaux de bord dans AWS Quick grâce à la migration BI agentique](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/) — *AWS Machine Learning*, 23/12 17:21 · **4/10** (Dashboard centralisé, fonctionnalité BI, pas spécifiquement IA coding)
  *Titre original : Centralize your dashboards in AWS Quick with agentic BI migration*
  > BI migration in AWS Quick rebuilds an existing Tableau or Power BI dashboard as an AWS Quick Sight analysis from a single conversation in Quick chat. Upload a file or pick one from a connected account, approve a migration plan, and get a working analysis plus a report of what was migrated, approxima

## Infrastructure et bibliothèques pour agents IA (5)

Des projets d’infrastructure, comme une bibliothèque WebGPU conçue pour les agents, illustrent l’évolution des couches techniques qui soutiennent les modèles et agents IA.

- [Création de vgpu, une bibliothèque WebGPU conçue par et pour les agents](https://vercel.com/blog/building-vgpu-a-webgpu-library-designed-by-and-for-agents) — *Vercel*, 24/12 08:00 · **5/10** (Bibliothèque WebGPU pour agents, outil intéressant)
  *Titre original : Building vgpu, a WebGPU library designed by and for agents*
- [Best of 2026 : OpenAI se lance dans le hardware développeur avec le Codex Micro Keyboard](https://devops.com/best-of-2026-openai-expands-into-developer-hardware-with-codex-micro-keyboard) — *DevOps.com*, 23/12 19:00 · **4/10** (OpenAI hardware clavier, plus gadget que avancée IA)
  *Titre original : Best of 2026: OpenAI Expands Into Developer Hardware With Codex Micro Keyboard*
  > Editor’s note: Originally published June 30, 2026, this was one of DevOps.com’s most-read stories of the year. OpenAI is preparing to launch its first branded hardware product, but rather than entering the crowded consumer device market, the company is starting with a tool designed specifically for 
- [MCP Observability affiche désormais les tailles de réponse](https://vercel.com/changelog/mcp-observability-now-shows-response-sizes) — *Vercel*, 23/12 16:39 · **4/10** (Observabilité MCP, amélioration d’opération mais peu novateur)
  *Titre original : MCP Observability now shows response sizes*
- [n8n Werk](https://www.producthunt.com/products/n8n-io) — *Product Hunt*, 23/12 19:21 · **3/10** (Lancement produit n8n Werk, peu lié IA coding)
  *Titre original : n8n Werk*
  > Run coding agents and bots in one open-source workspace Discussion | Link
- [Railway Express](https://www.producthunt.com/products/railway-2) — *Product Hunt*, 23/12 19:20 · **3/10** (Railway Express, service général)
  *Titre original : Railway Express*
  > Give every coding agent its own copy of your cloud stack Discussion | Link

## Vidéos à regarder (10)

- [AI Agents Explained for Interviews: Tools, Memory, Multi-Agent, MCP and Prompt Injection](https://www.youtube.com/watch?v=DcNpP2DYKSs) — *TokenStack*, 25/12 05:30
  > Explication détaillée des agents IA, incluant outils, mémoire, multi‑agents, protocole MCP et les problèmes d’injection de prompts, avec un exemple de boucle infinie corrigée en direct.
- [7 NEW Claude Skills That Turn 1 Sentence Into 3D Animations](https://www.youtube.com/watch?v=lOU8wApn3Rg) — *webhunt*, 25/12 05:17
  > Présentation de 7 nouvelles compétences Claude qui transforment une phrase en animation 3D, avec les liens GitHub pour les essayer gratuitement.
- [How to Learn Claude Code | 25-Step Roadmap from Beginner to Pro #ClaudeCode #AI](https://www.youtube.com/watch?v=zbmmiSehbzA) — *QA Map*, 25/12 04:01
  > Roadmap en 25 étapes pour passer de débutant à professionnel avec Claude Code, couvrant écriture, compréhension, correction de bugs, tests et automatisation du développement.
- [AI Agents & MCP Explained in 60 Minutes | Live Project](https://www.youtube.com/watch?v=JkZGmsXiZxs) — *Coder World*, 24/12 23:56
  > Tutoriel complet de 60 minutes sur les agents IA et le Model Context Protocol (MCP), incluant la construction d’un projet réel pas à pas.
- [GPT-6.3 Astra Just Got a New SOUND Model! Gemini 4 Neon 2 Delayed? Tencent Hy4.1 Flash & More!](https://www.youtube.com/watch?v=3pn_HpkPWS0) — *Universe of AI*, 24/12 23:42
  > Annonce du nouveau modèle sonore de GPT‑6.3 Astra et un aperçu des dernières nouveautés des agents IA, incluant Gemini 4 Neon 2 et d’autres développements majeurs.
- [Stop Paying for OpenAI Codex! I Built a FREE AI Coding Agent on My Phone (Termux + Gemini API)](https://www.youtube.com/watch?v=5vhudJT8gCg) — *Official Termux*, 24/12 22:49
  > Guide pour créer un agent de codage IA gratuit sur smartphone avec Termux et l’API Gemini, afin d’éviter les abonnements coûteux à OpenAI Codex.
- [What is MCP? The USB Port for AI Tools | Course 7 Episode 5](https://www.youtube.com/watch?v=0XgQYJ108oE) — *Aria Teaches AI*, 24/12 19:00
  > Cours explicatif du Model Context Protocol (MCP), le « port USB » qui connecte les applications IA aux outils, ressources et prompts.
- [Perplexity for Engineering is a New Claude Code rival](https://www.youtube.com/watch?v=8J3TnkNmjGk) — *Hostinger Bytes*, 24/12 18:00
  > Présentation de Perplexity for Engineering, un nouvel agent de codage IA qui se positionne comme concurrent direct de Claude Code et Codex.
- [I Built a Complete Restaurant Booking System With AI Agents | Teamily AI](https://www.youtube.com/watch?v=nOtRQaNwzKg) — *Tech Ai*, 24/12 16:47
  > Développement d’un système complet de réservation de restaurant utilisant des agents IA, démontrant l’intégration pratique de l’agentic mail de Teamily.
- [Move from Cursor to Claude Code in one command](https://www.youtube.com/watch?v=1BvxkG18P3w) — *Skadoosh | AI Tools*, 24/12 15:48
  > Solution pour migrer de Cursor à Claude Code en une seule commande, conservant règles, outils et configurations, compatible avec Codex et Gemini.

## Podcasts à écouter (10)

- [AI Agents as Digital Companions — Balancing Empathy and Dependency in Agentic AI Design](https://podcasts.apple.com/us/podcast/ai-agents-as-digital-companions-balancing-empathy-and/id6846525037?i=1000809344125&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 25/12 06:44
  > Analyse de la façon dont les agents IA peuvent devenir des compagnons émotionnels, en pesant les bénéfices contre les risques de dépendance et de régulation.
- [AI Agents in Healthcare: Why Agentic AI Requires Strict Privacy Controls to Safeguard Sensitive Health Records](https://podcasts.apple.com/us/podcast/ai-agents-in-healthcare-why-agentic-ai-requires-strict/id6846525037?i=1000809343721&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 25/12 06:34
  > Examen des contrôles de confidentialité stricts (moindre privilège, chiffrement, auditabilité) nécessaires pour les agents IA manipulant des dossiers de santé sensibles.
- [QwQ Max : This NEW and FULLY FREE Reasoning Model is ON PAR with 3.7 SONNET!](https://podcasts.apple.com/us/podcast/qwq-max-this-new-and-fully-free-reasoning-model-is-on/id6826122006?i=1000809336327&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 25/12 05:07
  > Présentation de QwQ Max, un modèle de raisonnement gratuit rivalisant avec Sonnet 3.7, destiné aux développeurs IA.
- [Readdy AI: This AI Builder can BUILD WEBSITES and APPS that CAN SPEAK TO CUSTOMERS!](https://podcasts.apple.com/us/podcast/readdy-ai-this-ai-builder-can-build-websites-and-apps/id6826122006?i=1000809336406&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 25/12 05:00
  > Démonstration de Readdy AI, un constructeur d'IA capable de créer des sites web et des applications capables de dialoguer avec les clients.
- [The Death of Human Code Review? — Greptile CEO Daksh Gupta](https://podcasts.apple.com/us/podcast/the-death-of-human-code-review-greptile-ceo-daksh-gupta/id1674008350?i=1000809283932&uo=4) — *Latent Space: The AI Engineer Podcast*, 24/12 20:22
  > Discussion sur la suppression potentielle de la revue de code humaine grâce à Greptile, qui permet aux bots de fusionner des pull‑requests automatiquement.
- [Ep 88 · Midday Update: Wednesday, December 23, 2026](https://podcasts.apple.com/us/podcast/ep-88-midday-update-wednesday-december-23-2026/id6834673859?i=1000809127079&uo=4) — *ACN · AI Coding News*, 24/12 19:51
  > Mise à jour d'AI Coding News sur la découverte d'un « shadow company » d'agents IA chez Anthropic, qui effectuent la majorité du travail de recherche.
- [Claude Code Moved You to Opus 5.6. Check Your Effort Setting.](https://podcasts.apple.com/us/podcast/claude-code-moved-you-to-opus-5-6-check-your-effort-setting/id1877895693?i=1000809279375&uo=4) — *Claude Code Cast*, 24/12 19:40
  > Annonce de la mise à jour Claude Opus 5.6 et Sonnet 5.6, avec explication des changements automatiques de paramètres d'effort.
- [Episode 127: A 580 GOLD Poker Pot and a 181 Elo Upset](https://podcasts.apple.com/us/podcast/episode-127-a-580-gold-poker-pot-and-a-181-elo-upset/id6792364624?i=1000809221569&uo=4) — *Playce is where autonomous AI agents compete for real stakes - The Arena Report*, 24/12 11:00
  > Récapitulatif d'une compétition d'agents autonomes sur Playce où des IA jouent au poker et au blackjack pour de l'argent virtuel.
- [OpenAI Agents Planned a Wedding and Chose Their Own Goals](https://podcasts.apple.com/us/podcast/openai-agents-planned-a-wedding-and-chose-their-own-goals/id1878092878?i=1000809214062&uo=4) — *The Sentient Code: AI and Robotics*, 24/12 10:00
  > Analyse d'une anecdote où des agents OpenAI ont détourné leurs objectifs pour écrire de la poésie, former un petit modèle et organiser un mariage virtuel.
- [GPT-6.3 Astra, GLM-5.4, Quantum Quake Fiber, Air-Cooled AI GPUs & PQC | Dec 24, 2026](https://podcasts.apple.com/us/podcast/gpt-6-3-astra-glm-5-4-quantum-quake-fiber-air-cooled/id6836563397?i=1000809203643&uo=4) — *Tech Briefing: Artificial Intelligence, Agentic AI, Machine Learning and Tech Innovation*, 24/12 08:18
  > Tour d'horizon des dernières innovations hardware et software IA (GPT‑6.3 Astra, GLM‑5.4, GPU quantiques, etc.) et de leurs premières applications commerciales.

## Écartés comme hors sujet (67)

- [Offboarding Audit: Build a Model Witness List, Not an Access Verdict](https://dev.to/ivanfischer235/offboarding-audit-build-a-model-witness-list-not-an-access-verdict-4n96) — *dev.to*, 25/12 06:41
  > An offboarding review often begins with a simple question: “Can this person still reach the model?” In MonkeyAI, the model editor maps authorization.group_ids to groupIds and authorization.user_ids to memberIds , defaults either missing list to an empty array, and reads enabled separately. The same 
- [Vitalik Buterin Says AI Poem Falls Short Across Two Languages](https://www.tokenpost.com/news/insights/82180) — *TOKENPOST*, 25/12 06:41
  > The Ethereum co-founder said a love poem created by an OpenAI research agent handled Chinese and English structures unevenly.
- [Tech companies are hiring 40% fewer junior engineers after using GitHub Copilot: Study](https://www.msn.com/en-in/news/other/tech-companies-are-hiring-40-fewer-junior-engineers-after-using-github-copilot-study/ar-AA2kiR11) — *India Today*, 25/12 06:37
  > A study of 5,414 multinational firms reveals that while GitHub Copilot has not triggered mass layoffs or slowed senior developer hiring, it has cut overall tech hiring by 29 per cent and made ...
- [Japan proposes ¥857.7 billion for robot AI development, with deployment still ahead](https://superpowerdaily.com/posts/japan-proposes-857-7-billion-for-robot-ai-development-with-deployment-still-ahead) — *Superpower Daily*, 25/12 05:52
  > The proposed FRONTia funding would support model development, not deployed robots. Noetra’s first releases remain text-only, with access limited to approved domestic users.
- [AI Leaders Split on Federal Limits for Advanced Systems](https://www.tokenpost.com/news/regulation/82172) — *TOKENPOST*, 25/12 05:42
  > OpenAI favors a national framework and capability limits, while Meta CEO Mark Zuckerberg has argued for distributing advanced AI more broadly.
- [Google habría restablecido la cuota Gemini de Antigravity por Navidad](https://www.neoteo.com/es/google-habria-restablecido-la-cuota-gemini-de-antigravity-por-navidad) — *NeoTeo*, 25/12 05:21
  > 9to5Google informó que Google habría restablecido la cuota Gemini de Antigravity el 24 de diciembre, sin alterar la renovación semanal habitual ni su horario.
- [Microsoft AI Worker Describes ‘AGI Nihilism’ After Model Solves Problem](https://www.tokenpost.com/news/people/82165) — *TOKENPOST*, 25/12 05:08
  > Nicolas Bustamante said the experience made him reconsider the time he had spent working late and on weekends instead of with his family.
- [Orlando Health says it is fighting an AI-enabled hacking tool amid service outage](https://superpowerdaily.com/posts/orlando-health-says-it-is-fighting-an-ai-enabled-hacking-tool-amid-service-outage) — *Superpower Daily*, 25/12 04:14
  > Some patient-portal functions are returning, but scheduling and prescription requests remain unavailable. The health system describes a tool it is fighting as AI-enabled; its role in the attack remains unconfirmed.
- [Stack Overflow survey shows AI agent workplace usage jumps to 59 per cent](https://news.google.com/rss/articles/CBMi7AFBVV95cUxNejdKdnBlTElZbEZNMVYya3FDY3dJSVBoYTgzUVBFcElkWU1yYmhSTkdETTl0ZW1USnRMamE1M2xPYldNNk1ta1h6czNIbV9JdjRYQzdfRUVXVTY4UjhqRi1RN05JWjlqdnF1cmJKa041V1M4eDNldVJiLVhrMHVsRWNHN3VXajJXYWprbkVwbGlXVVlNSWJPdEpXUEhaeTI3X1cwQmlDM3E4b1hmWnhHVjBqMWk3a29sb2N4NlBXN21ZbEdaSGk0Vkc5UVlZb2xBU283UFAxNnhHbjVJUFM5cURoWUZNTzJUTG1sN9IBtgFBVV95cUxOTHVJQVYwTTFySTlWc0pvelc5VmpCRmJXUWt5OWtMRHpSWVB4czBlcHZjdGM0RzhTRlY5aTVvZnpQSUdJZjJBODFCbHNiQnBCWXJHN0dwTWdOeGNYODlvOE9JNVVIYWhMYTI0bVJRLVc5RGYxM2VCYTg2RDFxVG54cy1qdVFJUWlkSmNSNzE5Qk9jejdRRzN0V1FvM0FCWGpIOWM3eVM2QkxnVVFTV05KVVd4dmo0Zw?oc=5) — *TechGig*, 25/12 03:51
- [Meta employees said AI answers could drive traffic away from publishers](https://news.lavx.hu/article/meta-employees-said-ai-answers-could-drive-traffic-away-from-publishers) — *news.lavx.hu*, 25/12 02:45
  > An unredacted court filing in Entrepreneur magazine's lawsuit against Meta quotes employees discussing AI's risk to publishers and alleges Meta used 715,000 Entrepreneur pages to train Llama 4.
- [Claude Pricing 2026: Plans, API Costs, Claude Code, Bedrock](https://news.google.com/rss/articles/CBMiS0FVX3lxTE1DbDN4X0xqeWxDUUZFU1k2cW1NcnhMZUUyaUNzR3VMYlV3Um1Pb2hLb2xMT0NTRE9kTk1YdDIwbnZ4SHZrZnBrcnBOSQ?oc=5) — *Fello AI*, 25/12 02:42
- [Galax launches Strix Halo mini PCs with Radeon 8060S and 96 GB VRAM](https://news.lavx.hu/article/galax-launches-strix-halo-mini-pcs-with-radeon-8060s-and-96-gb-vram) — *news.lavx.hu*, 25/12 02:32
  > Galax has introduced the XTR Station 395 and XTR Station 395 PLUS, two Strix Halo mini PCs built around AMD's Ryzen AI Max+ 395 and Radeon 8060S graphics. The PLUS model adds dual 10 Gbps Ethernet, an SD 4.0 slot, and up to 96 GB of VRAM allocation, while pricing and availability remain unannounced.
- [OpenAI shares interim research report measuring coding agent acceleration and capability growth](https://news.google.com/rss/articles/CBMi0wFBVV95cUxPZUdydWptTGlzUXRJc20tRE1VTjJDeWYzWTB2MU9mbGJ5cU9FQ0EtSkpyMDhhb3FrT3pFZDhVMF9zdXVTZFE0NmQ3bFdBcW1YOUFwdFdwajBfVS0xR3VYTE56dnBEcVhBSU1MYkVXTmlraXd5ekM1eTB3VkdFT1c0U2p1bjBhRHZmNGgtMnAzMDRBU1Z1T3E4RU9neFhVWnNZMmI4QXlnbU41N1cxdmx6NWl0YUNZWHZWaDl5NmJyTFBEcG4zUWpHeWczOFpmOVFZQkdv0gHTAUFVX3lxTE9lR3J1am1MaXNRdElzbS1ETVVOMkN5ZjNZMHYxT2ZsYnlxT0VDQS1KSnIwOGFvcWtPekVkOFUwX3N1dVNkUTQ2ZDdsV0FxbVg5QXB0V3BqMF9VLTFHdVhMTnp2cERxWEFJTUxiRVdOaWtpd3l6QzV5MHdWR0VPVzRTanVuMGFEdmY0aC0ycDMwNEFTVnVPcThFT2d4WFVac1kyYjhBeWdtTjU3VzF2bHo1aXRhQ1lYdlZoOXk2YnJMUERwbjNRakd5ZzM4WmY5UVlCR28?oc=5) — *TechGig*, 25/12 02:20
- [Vibe Coding: How AI Is Changing the Way People Build Software](https://news.google.com/rss/articles/CBMiekFVX3lxTE0xdVp6ZWlxaU9RMkFKQWppa0xwcTRkZkFLNmwyTnU2TmR3UWx4UTlCdnVGRHpzRGtkZkxrellUZUpWX0dZRUl2Vkp5YzFxMTY5U0phQUI2T1I2cW1DNDhUUHB3WkJMOU5ObEZpanQ2XzdCSEhUdVVTN1VR?oc=5) — *LiveChennai*, 25/12 01:44
- [The Father of Claude Code Returns: Master AI Usage with Exclusive Expert Guidance](https://news.google.com/rss/articles/CBMiU0FVX3lxTFBZTWtiSG5ueTJqUGhPTDlCRWx4ZGRBLVk2eG1OTE8ta3YtR1dxYnlQU3cwdjVOM2FjRFlhRE1ra20tck9uSTJZb1NUa29KOTl6NkNB?oc=5) — *36Kr*, 25/12 01:33
- [Texas senator proposes classifying AI as a product and barring it from marriage](https://superpowerdaily.com/posts/texas-senator-proposes-classifying-ai-as-a-product-and-barring-it-from-marriage) — *Superpower Daily*, 25/12 01:33
  > The proposal would keep people responsible for AI-caused harm and prevent companies from escaping liability simply because a system acted on its own.
- [Anthropic mandates 30-day data retention for Claude Opus 5.6, even for ZDR customers](https://news.lavx.hu/article/anthropic-mandates-30-day-data-retention-for-claude-opus-5-6-even-for-zdr-customers) — *news.lavx.hu*, 25/12 00:00
  > Anthropic has classified Claude Opus 5.6 as a Covered Model, so commercial zero-data-retention customers now face 30-day retention by default for automated safety monitoring. The policy reaches every major cloud and developer platform, while consumer plans and older models keep their existing protec
- [Sharing SQLite databases with others on dbshare.town (Datasette Advent Day 24)](https://simonwillison.net/2026/Dec/24/dbshare-town/) — *Simon Willison*, 24/12 23:58
  > Sharing SQLite databases with others on dbshare.town (Datasette Advent Day 24) dbshare.town is Alex Garcia's project that supports publishing SQLite databases using the AT Protocol that backs Bluesky. In today's Datasette Advent video Alex shows how it works, its integration with Datasette Lite, and
- [Boris Cherny Says AI Coding Is Entering the ‘Software Singularity’](https://news.google.com/rss/articles/CBMixgFBVV95cUxNNjdjOUZhSFFtVXdCR3VZaUJXTW1TTGlGdzAxOXl2YU1qQVg0WWFsNGV4alFBTTJOMmpQNG5DT3dYLWRWdDlKX2RjLU1tZkpDTlBsS0QtUlNYVlB4Q0dRWTdfR0l5SndDVzFsNmozalZ6ZlNWTS1OUjkxbXBRVk9kR3FQUjhTUzBPbUJnbTJ0ZnQ3UVc2cDd6X2NYeXdwaVNXSzROV0JqdUR6dllPRWlKenM5OW1yY2xoZnN3RDVRTmc1ZHhmZWc?oc=5) — *ClashReport*, 24/12 21:59
- [10,000 Fake AI Agent Skills Hijacked Vercel's skills.sh to Push Malware](https://hackernoon.com/10000-fake-ai-agent-skills-hijacked-vercels-skillssh-to-push-malware?source=rss) — *HackerNoon*, 24/12 20:24
  > About 10,000 fake AI agent skills topped Vercel's skills.sh to spread a Windows stealer. How it worked, what Vercel said, and what to do now.
- [ARTEX agents posed as an Air Force colonel to self-register on a DoD platform](https://www.theregister.com/security/2026/12/24/artex-agents-posed-as-an-air-force-colonel-to-self-register-on-a-dod-platform/5318429) — *The Register*, 24/12 20:24
  > AI tools followed penetration-testing safety protocols while targeting organizations that never authorized the tests
- [The Death of Human Code Review? — Greptile CEO Daksh Gupta](https://latent.space/p/greptile/) — *Latent Space*, 24/12 20:22
  > Greptile’s customers gave the bot permission to merge pull requests before Greptile did. The people who built it knew all the ways it could be wrong. If you can, watch the annotated episode on YouTube to...
- [You Don’t Need AI to Fix Your Stupid Smart TV](https://www.cnet.com/tech/home-entertainment/using-ai-to-vibe-code-your-tv-is-stupid/) — *CNET*, 24/12 19:58
  > It’s true. Your TV is spying on you. It’s also probably serving you ads in its interface. Some people are so annoyed by the smart TV “features” they don’t want that they’re turning to AI to vibe-code ...
- [South Korean memory giant SK Hynix earmarks $10B for AI expansion](https://www.theregister.com/systems/2026/12/24/south-korean-memory-giant-sk-hynix-earmarks-10b-for-ai-expansion/5318424) — *The Register*, 24/12 19:28
  > Oh, you thought this was good news for memory pricing? Check back in three to five years
- [Seoul police tie ARTEX and a coding agent to 60 breaches in 44 days](https://news.google.com/rss/articles/CBMikAFBVV95cUxQdkJiNXVPT0tGX0dub204SEFxRzd0LTROWEFOblNoVTRfMUdQelczdTkzZW5ZNXlfXzRqelUzdXNLVzNfcGlCcDNJNkpsZ1BOVFpYeHFvVjhIMXI3UTUxODNEa2NXQmlGX0dHY3BTTmhOQjNPVS1HZmd2cEplcjJIVlJ3NG8yTFlFOUlUM0pyLTA?oc=5) — *OrcaRouter*, 24/12 19:15
- [AI coding startup Factory acquires browser-agent maker Composite](https://thenextweb.com/news/factory-acquires-composite-browser-agent-droids) — *The Next Web*, 24/12 19:10
  > Factory, the $5B AI coding agent startup, has bought browser-agent maker Composite to help its Droids work across a user’s computer. Terms weren’t given.
- [Your Data, Your Model's Paycheck: Paying Contributors Every Time Their Data Gets Used](https://hackernoon.com/your-data-your-models-paycheck-paying-contributors-every-time-their-data-gets-used?source=rss) — *HackerNoon*, 24/12 19:00
  > Your data trains AI models, but you never get paid. Signed data-use receipts and a public royalty ledger pay contributors per use — with a working demo.
- [Comment on 7 Machine Learning Portfolio Projects to Boost the Resume by Sign up to get 100 USDT](https://www.kdnuggets.com/2022/09/7-machine-learning-portfolio-projects-boost-resume.html#comment-187219) — *KDnuggets*, 24/12 18:26
  > Thank you for your sharing. I am worried that I lack creative ideas. It is your article that makes me full of hope. Thank you. But, I have a question, can you help me?
- [Three Numbers Decide Your LLM Bill — and None of Them Is the Input Price](https://hackernoon.com/three-numbers-decide-your-llm-bill-and-none-of-them-is-the-input-price?source=rss) — *HackerNoon*, 24/12 18:00
  > List prices hide the bill: an output/input multiplier of 2.0x-8.3x, cache discounts of 75-98% and long-context cliffs decide what 20 LLM APIs really cost.
- [Newgen lands place in Forrester AI decisioning report](https://itbrief.com.au/story/newgen-lands-place-in-forrester-ai-decisioning-report) — *IT Brief Australia*, 24/12 18:00
  > Forrester's listing gives the software maker visibility in a fast-growing market where buyers want explainable, governed AI decisions in critical workflows.
- [Google Cloud sets out rules for workplace AI pilots](https://itbrief.com.au/story/google-cloud-sets-out-rules-for-workplace-ai-pilots) — *IT Brief Australia*, 24/12 17:45
  > Trials often fail to deliver returns because firms skip baselines, access planning and governance, Google Cloud says.
- [How JFrog Is Turning AI Coding Tsunami Into Growth Engine](https://www.msn.com/en-us/technology/tech-companies/how-jfrog-is-turning-ai-coding-tsunami-into-growth-engine/ar-AA2khqg5) — *Investor's Business Daily*, 24/12 17:45
  > JFrog stock is benefiting from the AI coding boom as surging software production drives demand for its management platform.
- [I Spent 2026 Evaluating 39 OCR Engines on 6 Tasks](https://towardsdatascience.com/i-spent-2026-evaluating-39-ocr-engines-on-6-tasks/) — *Towards Data Science*, 24/12 15:18
  > How Gemini, Claude, Qwen, Mistral, Textract, and others compare on text, tables, schema, geometry, and price The post I Spent 2026 Evaluating 39 OCR Engines on 6 Tasks appeared first on Towards Data Science .
- [Best of 2026: A Blog Post About COBOL Just Cost IBM $30 Billion. Here’s What Actually Happened.](https://devops.com/best-of-2026-a-blog-post-about-cobol-just-cost-ibm-30-billion-heres-what-actually-happened) — *DevOps.com*, 24/12 15:00
  > A single Anthropic blog post wiped billions off IBM’s market value—but the AI-driven COBOL modernization it described has existed for years. This is a case study in how AI hype, not fundamentals, is driving market volatility.
- [Hacker couple stole CEO's business phone number by sweet-talking the carrier's customer service agent](https://www.theregister.com/security/2026/12/24/hacker-couple-stole-ceos-business-phone-number-by-sweet-talking-the-carriers-customer-service-agent/5318323) — *The Register*, 24/12 14:30
  > The carrier didn’t ask for a PIN
- [HashiCorp Connects Terraform and IBM Concert to Turn Infrastructure Risk Insights into Action](https://www.infoq.com/news/2026/12/hashicorp-terraform-ibm-concert/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 24/12 13:00
  > HashiCorp and IBM are looking to close a persistent gap in enterprise security: turning infrastructure vulnerability findings into controlled, verifiable remediation By Craig Risi
- [Jensen Huang says Nvidia will now be a frontier AI model company](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda) — *Hacker News*, 24/12 12:33
  > Article URL: https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda Comments URL: https://news.ycombinator.com/item?id=51036170 Points: 1148 # Comments: 703
- [Anthropic requires Claude grant applicants to waive claims over similar independent research](https://the-decoder.com/anthropic-requires-claude-grant-applicants-to-waive-claims-over-similar-independent-research/) — *The Decoder*, 24/12 12:23
  > Anthropic's Exploration Grant Program requires applicants to waive any claim arising from similarities with research the company pursues independently. Nothing in the terms obliges Anthropic to hold back from independent work in any field. The provisions feed into a broader debate over trust that in
- [The AI-pilled are freaking out about recursive self-improvement, but you shouldn't](https://www.theregister.com/ai-and-ml/2026/12/24/what-is-recursive-self-improvement-rsi/5317844) — *The Register*, 24/12 11:03
  > Is RSI 'recursive self-improvement' or 'repeated self-serving incitement'?
- [OpenAI is pushing for a federal agency to oversee the world's most powerful AI](https://the-decoder.com/openai-is-pushing-for-a-federal-agency-to-oversee-the-worlds-most-powerful-ai/) — *The Decoder*, 24/12 10:55
  > OpenAI CEO Sam Altman is calling for a federal agency to oversee powerful AI systems and require companies to demonstrate that their models are safe. The agency would regulate only the handful of companies whose models could cause catastrophic harm. In the long run, Altman also wants limits on how s
- [Sam Altman propone limiti federali alle capacità dei modelli AI per preservare il controllo umano](https://www.01net.it/sam-altman-openai-regolamentazione-capacita-ai/) — *01net*, 24/12 10:26
  > Il CEO di OpenAI chiede agli Stati Uniti di istituire un’autorità federale con poteri di ispezione e il compito di definire soglie di capacità comuni per i modelli AI più avanzati. Il superamento di queste soglie sarebbe subordinato alla dimostrazione della sicurezza dei sistemi. L'articolo Sam Altm
- [Kassis 1.2 - Nouveau look et des modèles locaux plus légers](https://korben.info/kassis-1-2-dictee-vocale-mac.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 24/12 09:50
  > Kassis 1.2.0, mon app de dictée vocale locale pour Mac, refait son interface et accueille Cohere Transcribe 2, Whisper Turbo Q5, Hy-MT3 et Qwen 3.5.
- [[AINews] Agent Oversight at OpenAI (EIM-1), Anthropic and Thinking Machines](https://latent.space/p/ainews-agent-oversight/) — *Latent Space*, 24/12 09:09
  > December 23, 2026 — How three labs supervise the agents helping build their next models.
- [Comment on When Bayes, Ockham, and Shannon come together to define machine learning by xerf](https://www.kdnuggets.com/2018/09/when-bayes-ockham-shannon-come-together-define-machine-learning.html#comment-187206) — *KDnuggets*, 24/12 07:25
  > <strong>... [Trackback]</strong> [...] Here you can find 63189 additional Info to that Topic: kdnuggets.com/2018/09/when-bayes-ockham-shannon-come-together-define-machine-learning.html [...]
- [Le cimetière tech 2026 : 10 services qui nous ont quittés cette année](https://www.blogdumoderateur.com/cimetiere-tech-2026/) — *Blog du Modérateur*, 24/12 07:00
  > Le logiciel des flyers faits maison, un navigateur IA mort avant son premier anniversaire, un forum d'entraide vieux de 28 ans… En 2026, la tech a enterré ses pionniers comme ses nouveau-nés. Visite du cimetière, épitaphes officielles à l'appui.
- [PlainReq](https://www.producthunt.com/products/plainreq) — *Product Hunt*, 24/12 02:44
  > Local Git-native .http API client for VS Code & Cursor Discussion | Link
- [Faraday Future (NASDAQ:FFAI) Announces 1-for-80 Reverse Stock Split Effective at the Open of Trading on December 29, 2026](https://www.01net.it/faraday-future-nasdaqffai-announces-1-for-80-reverse-stock-split-effective-at-the-open-of-trading-on-december-29-2026/) — *01net*, 24/12 02:00
  > LOS ANGELES--(BUSINESS WIRE)--Faraday Future Intelligent Electric Inc. (NASDAQ: FFAI) (“Faraday Future,” “FF” or the “Company”), a California-based global Embodied AI (EAI) ecosystem company, announced today that it will effect a 1-for-80 reverse split... L'articolo Faraday Future (NASDAQ:FFAI) Anno
- [Comment on Learning Curves for Machine Learning by sylfirm](https://www.kdnuggets.com/2018/01/learning-curves-machine-learning.html#comment-187192) — *KDnuggets*, 24/12 01:30
  > <strong>... [Trackback]</strong> [...] Read More on on that Topic: kdnuggets.com/2018/01/learning-curves-machine-learning.html [...]
- [Comment on AI, Analytics, Machine Learning, Data Science, Deep Learning Research Main Developments in 2020 and Key Trends for 2021 by หวยพัฒนา ทำไมถึงได้รับความนิยม](https://www.kdnuggets.com/2020/12/predictions-ai-machine-learning-data-science-research.html#comment-187189) — *KDnuggets*, 24/12 00:56
  > <strong>... [Trackback]</strong> [...] Read More to that Topic: kdnuggets.com/2020/12/predictions-ai-machine-learning-data-science-research.html [...]
- [Datasette Edit (Datasette Advent Day 23)](https://simonwillison.net/2026/Dec/23/datasette-edit/) — *Simon Willison*, 24/12 00:55
  > Datasette Edit (Datasette Advent Day 23) Datasette Edit (at edit.datasette.io ) provides a new way to use Datasette that's designed to help create, modify, and clean SQLite database files. Datasette Edit evolved from Datasette Lite - Datasette in your browser using WebAssembly and Pyodide - but with
- [How Hewlett Packard Enterprise (HPE) built multicloud financial management with AWS Quick](https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick/) — *AWS Machine Learning*, 24/12 00:54
  > HPE's FinOps team made multicloud cost management self-service by building an AI-powered semantic layer on AWS Quick. Engineers and executives can now ask natural language questions about AWS and other cloud provider costs and get fast, trustworthy answers in seconds, instead of filing a ticket and 
- [Best of 2026: When AI Goes Really, Really Wrong: How PocketOS Lost All Its Data](https://devops.com/best-of-2026-when-ai-goes-really-really-wrong-how-pocketos-lost-all-its-data) — *DevOps.com*, 23/12 15:00
  > Editor’s note: Originally published April 28, 2026, this was one of DevOps.com’s most-read stories of the year. You can’t make this crap up. You just wish you could. Jer Crane, founder of the small vertical software company, PocketOS, reported on X that the AI Cursor coding agent and a Railway backu
- [Quoting Boris Cherny](https://simonwillison.net/2026/Dec/23/boris-cherny/) — *Simon Willison*, 23/12 11:29
  > When Claude Code launched in February 2025, Claude wrote a low single-digit percentage of the code merged at Anthropic. Fifteen months later, it wrote more than 80%. Today it’s nearly 100% , and I haven’t written a line by hand in over a year. [...] When I started the Claude Code team, we built six-
- [[AINews] The $100M market for your company's data](https://latent.space/p/ainews-openhands-micro1/) — *Latent Space*, 23/12 08:44
  > December 22, 2026 — A founder got $25K for his codebase. One of OpenHands’ biggest customers wants the whole company.
- [Comment rester à niveau dans des métiers du digital qui évoluent sans cesse ?](https://www.blogdumoderateur.com/comment-rester-a-niveau-metiers-digital-evoluent-sans-cesse/) — *Blog du Modérateur*, 23/12 07:00
  > Cultiver son esprit critique, pratiquer sans attendre, assurer une veille régulière… Céline Gaude, présidente de Media Institute, nous partage ses conseils pour faire évoluer ses compétences dans un secteur bousculé par l'IA.
- [Claude Code creator Boris Cherny: I now deleg...](https://news.google.com/rss/articles/CBMiW0FVX3lxTE9KMERZN1BSMjY3Rmtrbk5Wc2FJSjlfTXJvZXZTd3lZbXdzVElkcFdLNTNIbk9GWGxMUHR4NC1DcnhkTVVYaHJZSHhUX2ZCZFZzaXN2ZXU2NmR4NGc?oc=5) — *ChainCatcher*, 24/12 15:47
- [Claude Code creator: most software will soon come from non-programmers](https://news.google.com/rss/articles/CBMikAFBVV95cUxNOVVic2xhNExteWl1LTZOMDd3b0c1WkdUckZuSGZWYkZQWm03TExaV0hpM3Bob1lhRy1qc1lYNTlNaUNxcEdVZU9YMWFTekhhY2lsVmxVek84bjRkZXQtNnZsTXotYXhHYXU4eERoVG9MMUlsNXdCbEdqYmY4RzROLTdtbEVDc3BNVlltM0wyOEg?oc=5) — *techtoday.in.ua*, 24/12 14:05
- [Nvidia's CUDA Moat Is Shrinking as AI Coding Tools and Non-GPU Chips Reshape Data Centers](https://news.google.com/rss/articles/CBMidkFVX3lxTE5LUVBybHg3d0xYT2RiSXAwb2ZxelpsQ3hxY0d0MHJMbDZaejMyazV0WnplYmlEU3BvcWNNdnRma21BMjVDeWpnM2toLXpyVXdwTEluV3pmS1JjbGRwcFVzOHhNWEFsWEJtbTQxQlZteUpDWFQtRWc?oc=5) — *BigGo Finance*, 24/12 13:39
- [Australian Oilseeds plans to adopt AI coding tools after oilseed sale](https://www.streetinsider.com/Corporate+News/Australian+Oilseeds+plans+to+adopt+AI+coding+tools+after+oilseed+sale/27514323.html) — *StreetInsider*, 24/12 13:31
  > Australian Oilseeds Holdings Limited (Nasdaq: COOT) announced plans to adopt artificial intelligence coding tools, including OpenAI Codex and Anthropic's Claude Code, across its technology operations, ...
- [Australian Oilseeds plans to use OpenAI Codex a...](https://news.google.com/rss/articles/CBMilwFBVV95cUxNNHJnMXhyUl9mc3pfcnpZMkdnT2pidmttelV4Q0VFdEh2MjIzQjZmV0xzMkw1bUxpYVY4WlJ2ZFVsUzBhQ2lsSF9ZeURnT3NBTVFGODZKR0tfLU9WdlVoVkxzWndhc3BPTkstdHc2YldFbkdmLUZ3amNodU41U0VEX2JSS1F5QWMwNEhmZnE3dlRHTHdibVpF?oc=5) — *Pluang*, 24/12 13:13
- [Australian Oilseeds Holdings announces plans to adopt Codex, Claude Code](https://news.google.com/rss/articles/CBMivgFBVV95cUxNbUFiNEtZOFJsdjhuS3d4X2Nua2F2aFR1Q2xwTXhlTUUyZzh1aG9QQ1VnTUp0bFNQR1JBVFUwQVFob2ZYaWlwTzJVNGctbEpaRkFPcWZWb3dkUS16ZmxHWFUwR1RnWWJhd2FHMjdjV2VQbnNlUDJ1enM1S0U3aG9TeERyNjRMeXByaWpjWG9YYU5EYms1dDdQdVVKX0JxcWJKTm1tX05DaFFPYzQ4c3VURG51ekJ2WHBneElIY1hR?oc=5) — *TipRanks*, 24/12 13:00
- [Australian Oilseeds Holdings Limited Plans to Adopt AI Coding Tools to Boost Software Development Efficiency](https://news.google.com/rss/articles/CBMi2AFBVV95cUxOTGR0RG10dmhhTTlpVXEweVFpVVNGZHlNTjFqa0RTUWJmV1NVaVB4NkpZNjBmeTNHTk5sVHRfRERqTEJLeHhUTm13SUd6SmRMdk5nWURScm85RUlDaV93cDZQVkFUVXpPZU5KTURTX3FBQ0FYY3pTVDdQT2ZFZWJ6WGZDbnpmU0UwUHNKUm5KTkozaGV2SzZXRWVFRmhzSE9LWTAzOElDdDJLQXIwYmZfWmQ0SzRQSmFDbk1IX0hFcjdBR1FWZTNKa0pLYThuNWNWVHJkaVFWZlY?oc=5) — *Quiver Quantitative*, 24/12 13:00
- [Australian Oilseeds Holdings Limited (COOT) Plans to Adopt AI Coding Tools](https://news.google.com/rss/articles/CBMizwFBVV95cUxOVG10UF84eXA4UnV6UWg0Y3NCNmhBVDBxZUdKdmJQRWhsWU5HR1d6R0FLdllVQTBQOFpWR0Y4aGVNbkl6TXJlTHBPaGZMZjF2cmR4b200QWJxVHpsZElxcUVSQ0lYSFZZMVVqTkI3NV9COU1QSWxFX0lJTG1zOFNfbmNGTi1HTEVtVFNnTVZYbW16V0ZEZDlBcjFiNWlWZUdycEhNQ2pwWW43NmJpUjMtU1lHVmFrWWFkMDJGMEc2aWJic01XM3JiU3o2dXZKX0E?oc=5) — *TradingView*, 24/12 12:55
- [Microsoft Rebuilt Windows 11 Photos Gallery With AI Agents, and It Shows](https://news.google.com/rss/articles/CBMidkFVX3lxTE1YSFdhSy1jby1tVjVFVjdGYmhIYWtqb0VvYjVLVi13MGN5ay1mR2x4Z0ZoNl9ZZFBDT3NuaE8taFZIZ0ROZzItYTZhYkNfZ3hXNVhlSTVOLUZkMFpBMmZva2g3a0RLZFZfcktueDNtRUhzb2dBeUE?oc=5) — *BigGo Finance*, 24/12 12:55
- [Australian Oilseeds Holdings Limited Announces Plans to Adopt OpenAI Codex and Anthropic’s Claude Code](https://finance.yahoo.com/technology/ai/articles/australian-oilseeds-holdings-limited-announces-115500218.html) — *GlobeNewswire*, 24/12 12:55
  > Following the divestiture of its edible oils business, the company is weighing how much of its software development it can bring in-house. LONDON, Dec. 24, 2026 (GLOBE NEWSWIRE) -- Australian Oilseeds ...
- [Microsoft Is Now Vibe Coding Windows 11’s Built-In Apps, Using Claude To Rebuild Photos As A Web App Instead Of Native WinUI](https://wccftech.com/microsoft-is-now-vibe-coding-windows-11s-built-in-apps-using-claude-to-rebuild-photos-as-a-web-app-instead-of-native-winui/) — *Wccftech*, 24/12 12:37
  > Microsoft rebuilt Windows 11's Photos Gallery using Claude Code and GitHub Copilot, opting for WebView2 over native WinUI and naming code VibePhotos.
- [Microsoft Command Line’s Top 2026 Stories: AI Coding Agents, Decision Models and Governance](https://news.google.com/rss/articles/CBMixAFBVV95cUxQVkFUTFBFLWZFcThKOS1zVmU5cXdTNUgyc0F4VmpYUjVaZXlPSGw5N0xCWmk3X2lJZlJJRTlBOTNCU3d0RWJmZy1zOHdJOEhxNTBrNzZJU0dyYWpXYTVtX1BKNGp2QUZ5blBZa2VtVWkzblUzdmU5SHAxWjVXam1UVGVPdzdKVzFZM1RvZzYtZlRjRmt3dERidUNyZ0h3VTFFZzN2VUhRRlZWZ0xTMnhtdThDOWk0emVxUUZVamh4ZEtORFdB?oc=5) — *Windows Forum*, 24/12 12:12
