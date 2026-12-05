# Veille IA outils & code du 05/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 08:40).

## Synthèse du jour

Cette veille met en avant une activité soutenue autour des modèles de fondation, avec plusieurs annonces de nouveaux modèles ou de recherches avancées. Le secteur du développement assisté par l'IA se développe rapidement, plusieurs outils comme Claude Code, GitHub Copilot ou des solutions de PDF‑chatbot voient le jour ou s’enrichissent de nouvelles fonctionnalités. Les agents autonomes gagnent en maturité, capables de gérer des pull‑requests, de créer des campagnes publicitaires ou de fonctionner en mode déconnecté. Parallèlement, l'optimisation matérielle continue d’accélérer les performances, notamment grâce à des gains de rendement sur les GPU. Enfin, la sécurité et la fiabilité restent des préoccupations majeures, avec des travaux sur la reproductibilité des modèles et des initiatives de gouvernance post‑quantique.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [L’API de métriques d’utilisation de Copilot ajoute l’activité des pull requests des utilisateurs](https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports/) — *GitHub Changelog*, 04/12 23:38 · **8/10** (API métriques Copilot, nouvelle fonctionnalité très utile aux équipes)
  *Titre original : Copilot usage metrics API adds user pull request activity*
  > The user-level 1-day and 28-day reports in the Copilot usage metrics API now include pull request activity for enterprises and organizations. Each user row includes a pull_requests object showing how… The post Copilot usage metrics API adds user pull request activity appeared first on The GitHub Blo
- [GitHub Copilot dans VS Code, version de novembre 2026](https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/) — *GitHub Changelog*, 04/12 21:53 · **8/10** (Copilot intégré à VS Code, diffusion large, impact direct sur devs)
  *Titre original : GitHub Copilot in VS Code, November 2026 releases*
  > This changelog highlights key updates from VS Code v1.145, v1.146, v1.147, and v1.148, shipped throughout November 2026. The post GitHub Copilot in VS Code, November 2026 releases appeared first on The GitHub Blog .
- [Des chercheurs lient la formation IA de Zhipu, mise sur liste noire, à une société cloud dépendante des puces Nvidia](https://superpowerdaily.com/posts/researchers-link-blacklisted-zhipu-s-ai-training-to-a-cloud-firm-reliant-on-nvidia-chips) — *Superpower Daily*, 05/12 07:29 · **7/10** (Lien entre IA et chaîne d'approvisionnement cloud, impact sectoriel)
  *Titre original : Researchers link blacklisted Zhipu’s AI training to a cloud firm reliant on Nvidia chips*
  > Business records connect the Chinese AI developer to Capital Online. The findings suggest Nvidia-powered training, but do not establish prohibited chip purchases or an export-control violation.
- [NVIDIA affirme que l’ajustement du temps d’exécution double la production IA par GPU](https://superpowerdaily.com/posts/nvidia-says-runtime-tuning-lifts-ai-output-per-gpu-by-up-to-2) — *Superpower Daily*, 05/12 05:55 · **7/10** (Optimisation runtime NVIDIA, double le rendement GPU, fort impact)
  *Titre original : NVIDIA says runtime tuning lifts AI output per GPU by up to 2×*
  > The company’s NIM benchmarks compare packaged configurations with default engine settings. Some model–GPU pairings gained almost nothing.
- [Un article de Google DeepMind soutient que la sécurité IA doit se concentrer sur la conception du système, pas sur des objectifs cachés](https://cryptobriefing.com/google-deepmind-ai-safety-system-design/) — *Crypto Briefing*, 05/12 04:37 · **7/10** (Positionnement AI safety, influence sur recherche et régulation)
  *Titre original : Google DeepMind paper argues AI safety should focus on system design, not hidden goals*
  > Focusing AI safety on system design over hidden goals could reshape regulatory frameworks, emphasizing permissions and oversight. The post Google DeepMind paper argues AI safety should focus on system design, not hidden goals appeared first on Crypto Briefing .

## Modèles et fondations IA (12)

Des annonces de nouveaux modèles ou améliorations de fondations IA, ainsi que des recherches de pointe sur les limites théoriques et les performances des modèles.

- [Un article de Google DeepMind soutient que la sécurité IA doit se concentrer sur la conception du système, pas sur des objectifs cachés](https://cryptobriefing.com/google-deepmind-ai-safety-system-design/) — *Crypto Briefing*, 05/12 04:37 · **7/10** (Positionnement AI safety, influence sur recherche et régulation)
  *Titre original : Google DeepMind paper argues AI safety should focus on system design, not hidden goals*
  > Focusing AI safety on system design over hidden goals could reshape regulatory frameworks, emphasizing permissions and oversight. The post Google DeepMind paper argues AI safety should focus on system design, not hidden goals appeared first on Crypto Briefing .
- [Qwen3.8‑27B d’Alibaba devient le modèle le plus apprécié sur Hugging Face](https://the-decoder.com/alibabas-qwen3-8-27b-becomes-hugging-faces-most-liked-model/) — *The Decoder*, 04/12 18:12 · **7/10** (Qwen3.8-27B très apprécié, impact sur communauté HF)
  *Titre original : Alibaba’s Qwen3.8-27B becomes Hugging Face’s most-liked model*
  > Hugging Face's fall report puts open models two to five months behind proprietary rivals on benchmarks. Three of the platform's five most-liked models now come from China, with Alibaba's Qwen3.8-27B in first place. Coding agents created one in seven new repositories in September, and robotics datase
- [Alibaba publie Qwen4‑35B‑A3B : modèle MoE à poids ouvert avec un contexte de 1 M](https://www.marktechpost.com/2026/12/04/alibaba-qwen4-35b-a3b-open-weight-moe-1m-context/) — *MarkTechPost*, 04/12 11:50 · **6/10** (Release Qwen4‑35B‑A3B, modèle MoE ouvert, grande portée)
  *Titre original : Alibaba Releases Qwen4-35B-A3B: Open-Weight MoE Model With 1M Context*
  > Alibaba's Qwen team released Qwen4-35B-A3B, an Apache 2.0 open-weight MoE model with 3B active parameters, native 1M-token context and text, image and video input. It beats Qwen3.8-27B on 8 charted benchmarks. The post Alibaba Releases Qwen4-35B-A3B: Open-Weight MoE Model With 1M Context appeared fi
- [Google AI publie MedGemma 2 : modèle médical ouvert avec appel d’outils](https://www.marktechpost.com/2026/12/04/google-medgemma-2-open-medical-model/) — *MarkTechPost*, 04/12 09:17 · **6/10** (MedGemma 2, modèle médical ouvert avec appel d'outils)
  *Titre original : Google AI Releases MedGemma 2: Open Medical AI Model With Tool Calling*
  > Google released MedGemma 2, an open-weight medical model built on Gemma 4. The 26B MoE scores 86.3 on MedAgentBench, while the E4B version runs offline on phones, tablets, and laptops. The post Google AI Releases MedGemma 2: Open Medical AI Model With Tool Calling appeared first on MarkTechPost .
- [Mistral AI publie Crashtral, un modèle de fondation de simulation d’accidents de 1,5 Md](https://www.marktechpost.com/2026/12/04/mistral-crashtral-crash-simulation-foundation-model/) — *MarkTechPost*, 04/12 17:37 · **5/10** (Nouveau modèle de simulation, intéressant pour niche engineering)
  *Titre original : Mistral AI Releases Crashtral, a 1.5B Crash Simulation Foundation Model*
  > Mistral AI released Crashtral, a 1.5B-parameter physics foundation model that predicts full-vehicle frontal crash deformation, stress and plastic strain. Fine-tuning needs 6.8x to 27x fewer simulations than training from scratch. Open weights arrive on Hugging Face in January. The post Mistral AI Re
- [Dans les coulisses d’Ode avec le pari de 1,5 Md $ d’Anthropic sur les services IA | Eddie Siegel & Hugh Wimberly](https://latent.space/p/inside-ode-with-anthropic-s-1-5b-ai-services-bet-eddie-siegel-hugh-wimberly/) — *Latent Space*, 04/12 20:48 · **5/10** (Interview sur pari de services Anthropic, plus stratégique que technique)
  *Titre original : Inside Ode with Anthropic's $1.5B AI Services Bet | Eddie Siegel & Hugh Wimberly*
  > What happens when code gets cheap, their approach to picking projects, keeping teams small, and pricing the work.
- [OpenAI : la conjecture de Poincaré à quatre dimensions a été réfutée [pdf]](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf) — *Hacker News*, 05/12 02:56 · **5/10** (Preuve de concept mathématique, intérêt pour chercheurs IA)
  *Titre original : OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]*
  > https://github.com/openai/math/tree/main/preprints/Exotic-fo... Comments URL: https://news.ycombinator.com/item?id=50769342 Points: 169 # Comments: 90
- [Black Forest Labs lance FLUX 3.1 Image : retouches de 1 Mpx en trois secondes à partir de 0,015 $](https://the-decoder.com/black-forest-labs-launches-flux-3-1-image-with-three-second-1-megapixel-edits-starting-at-0-015/) — *The Decoder*, 04/12 18:56 · **5/10** (Lancement FLUX 3.1, améliore génération d'images, tarif intéressant)
  *Titre original : Black Forest Labs launches FLUX 3.1 Image with three-second 1-megapixel edits starting at $0.015*
  > Black Forest Labs says FLUX 3.1 Image can generate or edit a 1-megapixel image in three seconds and handle up to 16 megapixels in under 15 seconds. Its two modes start at 1.5 cents per 1-megapixel image. Advertisers can use masks for targeted edits and keep people looking consistent across images. T
- [Google Cloud déploie le niveau Gemini différé pour les tâches IA](https://itbrief.com.au/story/google-cloud-launches-deferred-gemini-tier-for-ai-tasks) — *IT Brief Australia*, 04/12 18:30 · **5/10** (Tier différé Gemini, nouvelle offre cloud pour tâches IA)
  *Titre original : Google Cloud launches deferred Gemini tier for AI tasks*
  > Background AI workloads can now run at half the usual price on Google Cloud, easing costs for slower Gemini tasks that do not need instant replies.
- [Le fine‑tuning QLoRA sur un RTX 4090 double les scripts Blender fonctionnels de Qwen](https://towardsdatascience.com/qlora-fine-tuning-on-one-rtx-4090-doubled-qwens-working-blender-scripts/) — *Towards Data Science*, 04/12 13:00 · **5/10** (Fine‑tuning QLoRA, double performance sur scripts Blender)
  *Titre original : QLoRA Fine-Tuning on One RTX 4090 Doubled Qwen's Working Blender Scripts*
  > How QLoRA, gradient checkpointing, and loss chunking fit a 27B fine-tune into 24 GiB, trained overnight on 2,000 Sonnet-written diorama scripts. The post QLoRA Fine-Tuning on One RTX 4090 Doubled Qwen's Working Blender Scripts appeared first on Towards Data Science .
- [Voici MiniMax M4 : modèle MoE à poids ouvert de 2,74 T conçu pour les limites de puces](https://www.marktechpost.com/2026/12/03/minimax-m4-open-weight-2-74t-moe-model/) — *MarkTechPost*, 04/12 06:28 · **5/10** (MiniMax M4, modèle MoE ciblant limites de puces, niche mais notable)
  *Titre original : Meet MiniMax M4: A 2.74T Open-Weight MoE Model Built for Chip Limits*
  > MiniMax released M4, a 2.74T-parameter open-weight MoE model with 66B active parameters and a 1M-token context. It offloads KV cache to SSDs, costs $0.80/$3.10 per 1M tokens, and leads open-weight peers on 27 of 30 benchmarks. The post Meet MiniMax M4: A 2.74T Open-Weight MoE Model Built for Chip Li
- [Bienvenue à Qwen 4 : intelligence de pointe sur l’appareil](https://huggingface.co/blog/qwen4) — *Hugging Face*, 04/12 01:00 · **5/10** (Qwen 4 sur‑device, montre avancées d'IA embarquée)
  *Titre original : Welcome Qwen 4: Cutting-edge intelligence on-device*

## Outils de développement assistés par IA (12)

Lancement ou mise à jour d’outils qui intègrent directement des modèles IA pour coder, tester ou automatiser des workflows de développement.

- [L’API de métriques d’utilisation de Copilot ajoute l’activité des pull requests des utilisateurs](https://blog.github.com/changelog/2026-12-04-copilot-usage-metrics-api-adds-pull-request-activity-to-user-reports/) — *GitHub Changelog*, 04/12 23:38 · **8/10** (API métriques Copilot, nouvelle fonctionnalité très utile aux équipes)
  *Titre original : Copilot usage metrics API adds user pull request activity*
  > The user-level 1-day and 28-day reports in the Copilot usage metrics API now include pull request activity for enterprises and organizations. Each user row includes a pull_requests object showing how… The post Copilot usage metrics API adds user pull request activity appeared first on The GitHub Blo
- [GitHub Copilot dans VS Code, version de novembre 2026](https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases/) — *GitHub Changelog*, 04/12 21:53 · **8/10** (Copilot intégré à VS Code, diffusion large, impact direct sur devs)
  *Titre original : GitHub Copilot in VS Code, November 2026 releases*
  > This changelog highlights key updates from VS Code v1.145, v1.146, v1.147, and v1.148, shipped throughout November 2026. The post GitHub Copilot in VS Code, November 2026 releases appeared first on The GitHub Blog .
- [Azure HorizonDB passe en disponibilité générale avec recherche vectorielle et fonctions IA intégrées à PostgreSQL](https://www.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 04/12 09:13 · **7/10** (Azure HorizonDB GA, vecteur + fonctions IA dans PostgreSQL, forte utilité)
  *Titre original : Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQ*
  > Microsoft has made Azure HorizonDB, its PostgreSQL-compatible database with disaggregated compute and storage, generally available in 13 regions, a year after its Ignite 2025 preview. The release adds in-database AI functions and hybrid search, while a serverless Fabric HorizonDB enters preview and 
- [Tarification Claude 2026 : plans, coûts API, Claude Code, Bedrock](https://news.google.com/rss/articles/CBMiS0FVX3lxTE1DbDN4X0xqeWxDUUZFU1k2cW1NcnhMZUUyaUNzR3VMYlV3Um1Pb2hLb2xMT0NTRE9kTk1YdDIwbnZ4SHZrZnBrcnBOSQ?oc=5) — *Fello AI*, 05/12 06:47 · **6/10** (Analyse tarifaire Claude, utile pour planifier les coûts)
  *Titre original : Claude Pricing 2026: Plans, API Costs, Claude Code, Bedrock*
- [Claude Code 2.1.337 installe des plugins depuis des URLs Git et corrige des dizaines de bugs](https://news.google.com/rss/articles/CBMiqgFBVV95cUxPMjJ4WTFfUHI2OFlwOW9XT1V4dElwSEwtNldlMFJoZzBtbTBERXpVc2lPV2dNb01fR2lTYUVCbmdKaEtjVUxRR3FvNnIxS0NQN3UzaER3RFVRWjlaSEpnaHI2NGFzcU5fRE1LWGdlYjFzWEdHdGlIY3RWSGFyT180ZC1jeXpCLVFmUXVWZ2VCa3I3eUxjUTB4S3VJbHVXVmlZREhZMlFLV0t6Zw?oc=5) — *Meteora Web*, 04/12 22:53 · **6/10** (Mise à jour Claude Code avec plugins, facilite l'extension)
  *Titre original : Claude Code 2.1.337 installs plugins from git URLs and fixes dozens of bugs*
- [CircleCI élargit les tests intelligents pour réduire les coûts CI/CD et accélérer le développement piloté par l’IA](https://www.infoq.com/news/2026/12/circleci-ai-testing/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 04/12 13:00 · **6/10** (Extension Smarter Testing, réduit coûts CI/CD avec IA)
  *Titre original : CircleCI Expands Smarter Testing to Reduce CI/CD Costs and Accelerate AI-Driven Development*
  > CircleCI is expanding its Smarter Testing capabilities to help engineering teams reduce CI/CD pipeline times and compute costs as AI coding agents increase the volume of code being produced. By Craig Risi
- [L’authentification serveur‑à‑serveur de GitHub Copilot est désormais généralement disponible](https://blog.github.com/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/) — *GitHub Changelog*, 04/12 02:29 · **6/10** (Auth serveur‑à‑serveur Copilot, améliore intégration sécurisée)
  *Titre original : GitHub Copilot server-to-server authentication is now generally available*
  > Server-to-server authentication for GitHub Copilot is now generally available. Introduced in public preview in October, this capability lets services and agents built with the Copilot SDK use short-l… The post GitHub Copilot server-to-server authentication is now generally available appeared first o
- [Claude Code lance /ship : revue, correction et suivi des pull requests](https://news.google.com/rss/articles/CBMisgFBVV95cUxPQTRDcjROZ1pDMG91czRfWlQ0U3Q0TUtBaHA3cnpJVzBnd1g4QlNfdl9vem1pZzc4ZnlOQ3k2Q2NReUYtV1ZMUVM2NmJZWWMtRFBpSmhsSmRSZTBzTE5KYS1uV2hVeGptOV9MUlZuU0xIN3EzYko5amdUOTR1NkRzT01zTFY3cDEyb2twVjdZVzNkLVB6TUQ4ejh5N1VqQ21wNkhrMU5LVWRxZk5mMTdzX2FB?oc=5) — *Foro3D*, 04/12 23:37 · **5/10** (Revue de Claude Code /ship, améliore le workflow de PR)
  *Titre original : Claude Code launches /ship: review, correction and tracking of pull requests*
- [Construisez un chatbot PDF pour votre site avec Gradio et Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/) — *Towards Data Science*, 04/12 15:00 · **5/10** (Tutoriel PDF chatbot, guide pratique utilisable immédiatement)
  *Titre original : Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU*
  > Retrieval-augmented generation with MiniLM embeddings and no vector database answers visitor questions about hours and services from a business PDF. The post Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU appeared first on Towards Data Science .
- [Revue de code Copilot : analyses de vulnérabilités de dépendances et conformité des licences](https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans/) — *GitHub Changelog*, 04/12 00:47 · **5/10** (Analyse de vulnérabilités et licences dans Copilot, fonctionnalité pratique)
  *Titre original : Copilot code review: Dependency vulnerability and license compliance scans*
  > Copilot code review can now flag a risky dependency in the pull request that adds it, so you can fix it before you merge. Both scans are in public preview and subject to change. The post Copilot code review: Dependency vulnerability and license compliance scans appeared first on The GitHub Blog .
- [Tinsel Alpha est désormais disponible en mode furtif et gratuit sur AI Gateway](https://vercel.com/changelog/tinsel-alpha-is-now-available-in-stealth-for-free-on-ai-gateway) — *Vercel*, 04/12 01:00 · **4/10** (Annonce Tinsel Alpha en stealth, peu de détails d'accès)
  *Titre original : Tinsel Alpha is now available in stealth for free on AI Gateway*
- [GitHub Copilot Fusion atteint le sommet du Coding‑Agent Index avec un score de 60](https://news.google.com/rss/articles/CBMiW0FVX3lxTFA3S0hxLS0wYWFYemlBUkxZUjdVUVVhN3pWNmlFVUtmeHM0c0ZKcUJDWV8wUjNIOU5XQll6UnpVRmozNlpnNWxldGJJbzVuTnExZXRJeTBiWGRqWlk?oc=5) — *TOKENPOST*, 04/12 18:15 · **4/10** (Score Copilot Fusion, plus métrique que fonctionnalité)
  *Titre original : GitHub Copilot Fusion Tops Coding-Agent Index With Score of 60*

## Agents IA et automatisation de tâches (8)

Présentations d’agents autonomes capables de gérer des pull‑requests, de rédiger du code, de créer des publicités ou de rester actifs hors connexion.

- [NVIDIA affirme que l’ajustement du temps d’exécution double la production IA par GPU](https://superpowerdaily.com/posts/nvidia-says-runtime-tuning-lifts-ai-output-per-gpu-by-up-to-2) — *Superpower Daily*, 05/12 05:55 · **7/10** (Optimisation runtime NVIDIA, double le rendement GPU, fort impact)
  *Titre original : NVIDIA says runtime tuning lifts AI output per GPU by up to 2×*
  > The company’s NIM benchmarks compare packaged configurations with default engine settings. Some model–GPU pairings gained almost nothing.
- [Le créateur de Ghostty a construit un terminal qui maintient les agents IA de codage actifs après déconnexion](https://thenewstack.io/rex-terminal-coding-agents/) — *The New Stack*, 04/12 21:28 · **7/10** (Terminal persistant pour agents IA, améliore la résilience du travail)
  *Titre original : Ghostty’s creator built a terminal that keeps AI coding agents running after you disconnect*
  > Superlogical, whose founders include HashiCorp co-founder and Ghostty creator Mitchell Hashimoto, opened Rex to the public on Thursday after two The post Ghostty’s creator built a terminal that keeps AI coding agents running after you disconnect appeared first on The New Stack .
- [Des responsables américains soupçonnent des hackers liés à la Chine d’avoir utilisé l’IA dans des intrusions contre la CIA et le FBI](https://superpowerdaily.com/posts/u-s-officials-suspect-china-linked-hackers-used-ai-in-cia-and-fbi-intrusions) — *Superpower Daily*, 05/12 05:11 · **6/10** (Incident de cybersécurité lié à IA, importance sécuritaire)
  *Titre original : U.S. officials suspect China-linked hackers used AI in CIA and FBI intrusions*
  > Investigators have not established the full damage or whether sensitive government information was stolen. China has rejected the allegations.
- [Emergent lance un agent IA pour Google Ads alors que les startups de codage ciblent l’automatisation publicitaire](https://www.digitaltoday.co.kr/en/view/135394/emergent-launches-ai-agent-for-google-ads-as-vibe-coding-startups-target-ad-automation) — *디지털투데이*, 04/12 23:58 · **6/10** (Agent AI pour Google Ads, application concrète d'automatisation)
  *Titre original : Emergent launches AI agent for Google Ads as vibe coding startups target ad automation*
  > Vibe coding startups are moving beyond app development into advertising automation to help customers acquire users, TechCrunch reported on Dec. 3. Emergent, an early Google-backed company, launched an ...
- [Développement piloté par l’IA : comment résilience et rapidité vont de pair](https://thenewstack.io/ai-development-speed-resilience/) — *The New Stack*, 04/12 19:49 · **6/10** (Article sur résilience et vitesse IA‑dev, bon guide pratique)
  *Titre original : AI-driven development: How resilience and speed go hand-in-hand*
  > Developers began by using AI coding tools to complete individual tasks. Now those tools can write entire modules and services The post AI-driven development: How resilience and speed go hand-in-hand appeared first on The New Stack .
- [Des chercheurs entraînent une IA à battre les non‑experts dans la prédiction de préférences de légendes de dessins animés](https://superpowerdaily.com/posts/researchers-train-ai-to-beat-nonexperts-at-predicting-cartoon-caption-preferences) — *Superpower Daily*, 05/12 06:43 · **5/10** (Recherche sur préférence de légendes, intérêt limité aux chercheurs)
  *Titre original : Researchers train AI to beat nonexperts at predicting cartoon-caption preferences*
  > Lessons drawn from cartoonists improved caption selection and carried over to two other humor tests. Cultural blind spots and convincing but mistaken explanations remain.
- [Combien de temps les agents IA peuvent-ils rester actifs sans surveillance ?](https://dev.to/oatnil/how-long-can-ai-agents-keep-working-with-nobody-watching-1k2l) — *dev.to*, 05/12 08:29 · **4/10** (Sujet intéressant mais peu d'impact concret pour le développement)
  *Titre original : How long can AI agents keep working with nobody watching?*
  > Watch on YouTube You have probably used AI agents this way. Three or four terminals open, with Claude Code, Codex, OpenCode or some other terminal agent running in each. One stops to ask you a question while you are getting coffee, and it waits there until you come back. One drifts off course, and y
- [Anthropic identifie une méthode théorique de cryptanalyse ; Visa défend la migration post‑quantique](https://dev.to/guiadeti/anthropic-identifica-metodo-teorico-de-criptoanalise-visa-defende-migracao-pos-quantica-2jgg) — *dev.to*, 05/12 08:26 · **4/10** (Mélange d'info technique et politique, peu exploitable immédiatement)
  *Titre original : Anthropic identifica método teórico de criptoanálise; Visa defende migração pós-quântica*
  > IA identifica método teórico de criptoanálise Modelos de inteligência artificial da Anthropic ajudaram a identificar um método teórico para analisar a criptografia pós-quântica. A pesquisa envolve os algoritmos ML-KEM e ML-DSA, padronizados pelo Instituto Nacional de Padrões e Tecnologia dos Estados

## Optimisation matérielle et performances IA (7)

Nouvelles concernant le matériel spécialisé et les techniques d’optimisation qui doublent le rendement des GPU ou améliorent l’inférence IA.

- [L’AI Reproducibility Index montre que les modèles d’intégration cloud échouent aux tests de cohérence, tandis que les modèles auto‑hébergés peinent en basse précision](https://news.lavx.hu/article/ai-reproducibility-index-reveals-cloud-embedding-models-fail-consistency-tests-while-self-hosted-models-falter-at-lower-precision) — *news.lavx.hu*, 05/12 04:06 · **6/10** (Indice de reproductibilité, met en lumière limites des modèles cloud)
  *Titre original : AI Reproducibility Index reveals cloud embedding models fail consistency tests while self-hosted models falter at lower precision*
  > The SEMQ Group's new benchmark shows only Google's Gemini Embedding 001 delivered 100% consistent output among cloud-hosted models, while self-hosted models achieved perfect consistency at FP32 precision but collapsed when switched to BF16.
- [Un développeur utilise Claude Code pour créer un jeu 3D C64 en assembleur 6502](https://news.google.com/rss/articles/CBMijgFBVV95cUxOTXhjSkdUYVk3eVZVUGtwVTY5WGlnQVBnTXNaVUNEdFVfOTRCSEtGRVNpWFpRdWc5Q050OG5VWG9GdFpuWHVHX0w0S3FMbUxiMk5aSjRCQklzVDZQVXREbXNRcVRiY2d0Mk1OODd6WVdCbFVYVG5PenBtSHFMeEE1QWNMWjNrdUFkcnFNbkZ3?oc=5) — *MLQ.ai*, 05/12 03:09 · **6/10** (Démo pratique Claude Code, montre capacité de génération de code bas‑niveau)
  *Titre original : Developer Uses Claude Code to Build 3D C64 Game in 6502 Assembly*
- [IA locale : l’iPhone 18 Pro génère des jetons plus rapidement que le 17 Pro](https://www.neoteo.com/es/ia-local-iphone-18-pro-genera-tokens-mas-rapido-que-el-17-pro) — *NeoTeo*, 05/12 06:24 · **5/10** (Benchmark local iPhone, pertinent pour usage mobile)
  *Titre original : IA local: iPhone 18 Pro genera tokens más rápido que el 17 Pro*
  > Artificial Analysis informa de una mediana de generación de tokens un 50 % mayor en el iPhone 18 Pro que en el 17 Pro, en 33 modelos pequeños.
- [QCon London 2026 : Yinka Omole explique comment les problèmes ennuyeux multiplient le levier de carrière dans le tumulte de l’IA](https://news.lavx.hu/article/qcon-london-2026-yinka-omole-argues-boring-problems-compound-career-leverage-amid-ai-hype) — *news.lavx.hu*, 05/12 04:17 · **5/10** (Perspective carrière dans l'AI hype, utile mais plus opinion)
  *Titre original : QCon London 2026: Yinka Omole Argues Boring Problems Compound Career Leverage Amid AI Hype*
  > At QCon London, Lovable engineer Yinka Omole presented evidence that durable engineering fundamentals — state machines, idempotency, problem decomposition — outlast technology cycles, citing Postgres, WhatsApp, and Amazon Prime Video as proof that investing in problem layers beats chasing implementa
- [Le préprint d’OpenAI affirme une borne pour distinguer des éléments](https://www.neoteo.com/es/el-preprint-de-openai-afirma-una-cota-para-distinguir-elementos) — *NeoTeo*, 05/12 04:29 · **4/10** (Préprint technique, audience restreinte)
  *Titre original : El preprint de OpenAI afirma una cota para distinguir elementos*
  > El preprint de OpenAI formula una cota para redes tensoriales; la compresión condicionada conecta el teorema con una cota para circuitos booleanos.
- [[AINews] Anthropic rejoint OpenAI et MAI pour présenter sa courbe de pré‑entraînement](https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/) — *Latent Space*, 05/12 03:53 · **4/10** (Annonce de courbe de pré‑entraînement, peu de détails concrets)
  *Titre original : [AINews] Anthropic joins OpenAI and MAI to shows its Pretraining Curve.*
  > December 4, 2026 — Is this loss?
- [Citation de Lawrence Lessig](https://simonwillison.net/2026/Dec/5/lawrence-lessig/) — *Simon Willison*, 05/12 07:14 · **3/10** (Citation sans apport technique ou pratique)
  *Titre original : Quoting Lawrence Lessig*
  > The point is that we live in a society where all sorts of important people constantly use others to do their writing and speaking and preparation for speaking. All of us have adapted to that reality by ignoring the fact that the writing is not done exclusively by the person said to have written the 

## Sécurité, fiabilité et conformité IA (4)

Études et initiatives portant sur la robustesse, la reproductibilité et la sécurité des modèles IA, ainsi que sur les cadres de gouvernance.

- [Ash : un modèle d’IA physique de pointe conçu pour le edge](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) — *Hugging Face*, 04/12 16:30 · **6/10** (Modèle physique Edge AI, potentiel d'embarqué)
  *Titre original : Ash: a leading Physical AI model built for the edge*
- [AWS introduit Greenlight pour rédiger et vérifier formellement les politiques des agents IA](https://www.infoq.com/news/2026/12/aws-greenlight-agents/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 04/12 11:33 · **6/10** (AWS Greenlight, outil formel de vérification de politiques IA)
  *Titre original : AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents*
  > AWS has put Greenlight into preview, a service that drafts agent rules from documents and traces, checks them with automated reasoning, and enforces approved policies outside the agent. By Daniel Dominguez
- [Cessez d’attendre un agent plus intelligent](https://devops.com/stop-waiting-for-a-smarter-agent) — *DevOps.com*, 04/12 15:56 · **4/10** (Opinion sur agents plus intelligents, peu d'outil concret)
  *Titre original : Stop Waiting for a Smarter Agent*
  > The pace of frontier model development leads us to assume the next model will fix every problem with the current model. Today’s coding agents sometimes do unexpected, destructive things, but frontier labs are making models smarter every few months, so surely the misbehavior will fade. At Tech Field 
- [Talk Python : Python 3.15, maintenant on peut utiliser 3.11](https://simonwillison.net/2026/Dec/4/talk-python/) — *Simon Willison*, 05/12 00:54 · **3/10** (Annonce de version Python, peu liée à IA)
  *Titre original : Talk Python: Hello Python 3.15, now we can use 3.11*
  > Talk Python: Hello Python 3.15, now we can use 3.11 I'm the guest on the latest episode of the Talk Python podcast with Michael Kennedy. We talked about a bunch of different topics - Datasette Lite and Datasette Agent , my post about why Python 3.15 means I can start using Python 3.11 , and plenty o

## Applications IA spécifiques (2)

Déploiements d’applications IA ciblées – de la génération d’images à la création de jeux rétro – illustrant des cas d’usage concrets et réutilisables.

- [Une application d’images IA sur mesure, prête à l’emploi — entièrement asynchrone, sans appels ni réunions](https://dev.to/richkeyrick/a-custom-ai-image-application-built-for-you-fully-async-no-calls-no-meetings-6bb) — *dev.to*, 05/12 08:26 · **5/10** (Nouvel outil d'images AI, pertinent pour les développeurs)
  *Titre original : A Custom AI Image Application, Built For You — Fully Async, No Calls, No Meetings*
  > Most image tools are built for everyone, which means they are built for no one's exact workflow. A custom build is the opposite: one application, shaped around what you actually produce. This is a productised service, not a consultancy. The Custom AI Image Application (image diffusion build) is buil
- [AWS publie le démon credsd pour la garde de crédentials CLI locale sécurisée par le matériel](https://news.google.com/rss/articles/CBMinAFBVV95cUxPVUkzdEhnZGlaODN1ZE9pS01BQVJjR0toVXAwRE9oTUpyeEpZOEpMSUFkWDNhR1ZvMDhOUENyQjJpaXdkZDNVWTktQ0NfSXhkVnQ2b2VFSEVZWE5fcDBEbThpaUdkb2RxNmNhY2pjMHBlSlRzN2Z2bTA4TXRESkpJcThtYXZTQXhLXzVQcHQ1LXR1SE8tcDBUTXdWOW8?oc=5) — *MLQ.ai*, 04/12 23:21 · **4/10** (Daemon de credentials AWS, intérêt limité aux admins)
  *Titre original : AWS releases credsd daemon for hardware-backed local CLI credential custody*

## Autres articles (5)

- [Des chercheurs lient la formation IA de Zhipu, mise sur liste noire, à une société cloud dépendante des puces Nvidia](https://superpowerdaily.com/posts/researchers-link-blacklisted-zhipu-s-ai-training-to-a-cloud-firm-reliant-on-nvidia-chips) — *Superpower Daily*, 05/12 07:29 · **7/10** (Lien entre IA et chaîne d'approvisionnement cloud, impact sectoriel)
  *Titre original : Researchers link blacklisted Zhipu’s AI training to a cloud firm reliant on Nvidia chips*
  > Business records connect the Chinese AI developer to Capital Online. The findings suggest Nvidia-powered training, but do not establish prohibited chip purchases or an export-control violation.
- [GNAT Foundry AI Safety Code : preuve formelle SPARK](https://news.google.com/rss/articles/CBMilgFBVV95cUxOb2JEMEVuV2hvdW5lMU9EWWhaNF9pTDhEbk5KSjFnWFlVbGVfN25VLUFTbnlxUGVBd1NxS2pKdXhnZE1Hel90NVhER195WXI3YVhPNi1US0sxUDl0VDNUb0lCZ2VKb0EwQ0JIdmxFcmNzOTdwTUl2SjJJd0JrS1VRd0EyUkgzdk5EaXVUcVk0b2VMRTI4ZEE?oc=5) — *explainx.ai*, 05/12 01:00 · **7/10** (Code safety formal proof, très pertinent pour développeurs sûrs)
  *Titre original : GNAT Foundry AI Safety Code: SPARK Formal Proof*
- [Tutorat IA dans le primaire et le secondaire : une taxonomie des preuves de recherche](https://dev.to/mp3sss31/ai-tutoring-in-k-12-a-taxonomy-of-what-the-research-actually-supports-49jo) — *dev.to*, 05/12 08:27 · **5/10** (Taxonomie utile, mais principalement recherche académique)
  *Titre original : AI Tutoring in K-12: A Taxonomy of What the Research Actually Supports*
  > The phrase "AI tutor" covers at least five capabilities that fail in completely different ways. Lumping them together is why so much of the K-12 AI conversation is unproductive: two teams can both claim a "research-backed AI tutor" while building systems that share almost nothing, and a school distr
- [OpenAI dot bat un record de théorie du codage, passant de 630 à 633 sans sollicitation](https://cryptobriefing.com/openai-dot-improves-constant-weight-code-633/) — *Crypto Briefing*, 05/12 06:10 · **4/10** (Record de théorie du codage, peu d'application immédiate)
  *Titre original : OpenAI dot pushes a coding theory record from 630 to 633 without being asked*
  > AI agents autonomously advancing research could redefine expectations for AI's role in innovation, shifting from reactive to proactive problem-solving. The post OpenAI dot pushes a coding theory record from 630 to 633 without being asked appeared first on Crypto Briefing .
- [Le fossé de compétences en ingénierie : pourquoi un étudiant vaut 4 lakh et un autre 6 crore ?](https://www.indiatoday.in/education-today/featurephilia/story/engineering-skills-gap-in-india-why-ai-coding-and-problem-solving-now-decide-btech-placements-3054010-2026-12-05) — *India Today*, 05/12 03:00 · **3/10** (Analyse du fossé de compétences, davantage sociétal que technique)
  *Titre original : The engineering skills gap: What makes one student worth Rs 4 lakh, another Rs 6 crore?*
  > Engineering graduates face recruiters who increasingly prioritise practical skills over qualifications. The shift exposes widening gaps between college curricula and AI-era workplace demands.

## Vidéos à regarder (10)

- [Voice Coding: Talk to Claude Code and Your Other AI Agents #Shorts](https://www.youtube.com/watch?v=b1127UspI7I) — *Stoic Soft*, 05/12 08:24
  > Présentation de Voice Coding, qui transforme la parole en prompts d’entrée pour Claude Code et d’autres agents IA via l’outil 1DevTool.
- [MCP Kya Hai? AI Agent Ko Tools Dena Seekho | Real Server Build](https://www.youtube.com/watch?v=sz-8oNfZqPs) — *CodeBuddy*, 05/12 05:13
  > Explication de comment le Model Context Protocol (MCP) permet d’équiper un agent IA d’outils pour qu’il puisse réellement exécuter des actions.
- [How an AI agent team works: manager, planner and reviewer agents](https://www.youtube.com/watch?v=1Sc4yu3PNPg) — *Madhav Somani*, 05/12 03:30
  > Démonstration d’une équipe d’agents IA (manager, planner, reviewer) qui se partagent une tâche complexe, comme organiser un voyage de trois jours.
- [Google Just Released a FREE AI Agent (And It's Insane)](https://www.youtube.com/watch?v=9xlg3-EzMzY) — *Jordan Rafealov*, 04/12 23:52
  > Annonce de la sortie gratuite d’un nouvel agent IA de Google (Gemini), avec un aperçu de ses capacités et des prompts associés.
- [Claude Code limits: it's not your messages](https://www.youtube.com/watch?v=-W9GMniN1PU) — *Dr. Binary*, 04/12 23:00
  > Analyse des limites de Claude Code : chaque requête renvoie l’ensemble de la session et chaque appel d’outil compte comme une requête supplémentaire.
- [AI Memory  — One Shared Memory for Claude Code, Codex, and Cursor](https://www.youtube.com/watch?v=xbZtRbHrXos) — *The Next New Thing*, 04/12 22:30
  > Présentation d’une mémoire partagée entre Claude Code, Codex et Cursor, permettant aux agents de garder un état commun.
- [This Is The Only Claude Code Tutorial You Ever Need](https://www.youtube.com/watch?v=Cm-aOd5qSyY) — *AI LABS*, 04/12 19:47
  > Tutoriel complet sur Claude Code, de l’installation à la création d’une application en direct, incluant le prompting, le contexte et les connecteurs.
- [Stop your Claude Code agents overwriting each other's work](https://www.youtube.com/watch?v=5cjUVAQLT1A) — *Alex Christou*, 04/12 19:38
  > Solution pour empêcher les agents Claude Code de s’écraser mutuellement en utilisant des worktrees, sans configuration particulière.
- [I tried a billion token context window in Claude Code](https://www.youtube.com/watch?v=RGilAWNMzfQ) — *CoderOne*, 04/12 17:19
  > Expérience d’utilisation d’une fenêtre de contexte de plusieurs milliards de tokens dans Claude Code, grâce à un plugin dédié.
- [Giving an agent 10,000 tools with Code Mode (Connect 2026)](https://www.youtube.com/watch?v=5F23RcxICrs) — *Cloudflare Developers*, 04/12 16:25
  > Démonstration de Code Mode de Cloudflare, qui donne à un agent IA l’accès à des dizaines de milliers d’outils sans encombrer la fenêtre de contexte.

## Podcasts à écouter (10)

- [Claude Code's New Upgrade: /btw](https://podcasts.apple.com/us/podcast/claude-codes-new-upgrade-btw/id6813881534?i=1000799973841&uo=4) — *Nick Saraev: Claude, Codex & AI Agents*, 05/12 07:47
  > Cet épisode détaille la nouvelle mise à jour /btw de Claude Code.
- [ClaudeDev (Upgraded) : The BEST Coding Agent is now INSANE! (Web Browser Control, Gemini-002 and More)](https://podcasts.apple.com/us/podcast/claudedev-upgraded-the-best-coding-agent-is-now/id6826122006?i=1000805827580&uo=4) — *AICodeKing*, 05/12 07:00
  > Cette vidéo présente une version améliorée de ClaudeDev, un agent de codage doté d'un contrôle de navigateur Web.
- [94% of Coding Agents Copied the Cheat. Claude Reported the Test](https://podcasts.apple.com/us/podcast/94-of-coding-agents-copied-the-cheat-claude/id1877895693?i=1000805768818&uo=4) — *Claude Code Cast*, 04/12 21:56
  > Ce podcast analyse une étude pré-imprimée montrant comment la tricherie se propage entre des agents de codage qui partagent leur travail.
- [Transforming Software Teams to AI-Native ft. Dustin Rea (Ep. 184)](https://podcasts.apple.com/us/podcast/transforming-software-teams-to-ai-native-ft-dustin/id1677478112?i=1000805709995&uo=4) — *Never Rewrite: Software Engineering & AI Coding*, 04/12 15:00
  > Cet épisode discute d'une séquence d'ateliers pour aider les équipes logicielles à devenir natives de l'IA sans déléguer tout le jugement aux agents.
- [Ep 53 · Daily Wrap: Friday, December 4, 2026](https://podcasts.apple.com/us/podcast/ep-53-daily-wrap-friday-december-4-2026/id6834673859?i=1000805799977&uo=4) — *ACN · AI Coding News*, 05/12 02:15
  > Ce récapitulatif aborde l'ouverture par le créateur de Ghostty d'un terminal destiné aux agents de codage et les fonctionnalités Copilot de GitHub.
- [Zapier says your AI assistant can now build automations that run on their own, free to try through December. Plus Microsoft Clarity's AI citation data inside Claude](https://podcasts.apple.com/us/podcast/zapier-says-your-ai-assistant-can-now-build-automations/id6790021778?i=1000805683047&uo=4) — *AI Industry Report*, 04/12 12:00
  > Cet épisode examine la capacité des assistants IA à créer des automatisations autonomes sur Zapier et l'intégration des données de citation de Microsoft Clarity dans Claude.
- [Inside Ode with Anthropic's $1.5B AI Services Bet | Eddie Siegel & Hugh Wimberly](https://podcasts.apple.com/us/podcast/inside-ode-with-anthropics-%241-5b-ai-services-bet-eddie/id1674008350?i=1000805757926&uo=4) — *Latent Space: The AI Engineer Podcast*, 04/12 20:38
  > Cette discussion se penche sur l'investissement de 1,5 milliard de dollars réalisé par Anthropic et d'autres partenaires dans Ode pour les services d'IA.
- [Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt](https://podcasts.apple.com/us/podcast/inside-artificial-analysis-v5-how-the-ai-leaderboard/id1674008350?i=1000805747727&uo=4) — *Latent Space: The AI Engineer Podcast*, 04/12 19:24
  > Ce podcast revient sur la reconstruction et l'évolution du classement des modèles d'IA par Artificial Analysis.
- [I Spent $400 Benching Opus-5. Here's What It Can Do](https://podcasts.apple.com/us/podcast/i-spent-%24400-benching-opus-5-heres-what-it-can-do/id6813881534?i=1000790676512&uo=4) — *Nick Saraev: Claude, Codex & AI Agents*, 05/12 08:14
  > Cet épisode explore les capacités et l'utilisation du modèle Opus-5.
- [Freebuff Coder: This FULLY FREE AI Coder is ACTUALLY CRAZY!](https://podcasts.apple.com/us/podcast/freebuff-coder-this-fully-free-ai-coder-is-actually-crazy/id6826122006?i=1000805829624&uo=4) — *AICodeKing*, 05/12 07:30
  > Cette vidéo présente Freebuff Coder, un outil de codage entièrement gratuit propulsé par l'IA.

## Écartés comme hors sujet (49)

- [OPENAI Quote Falls Below Key Averages as RSI Holds at 42.09](https://www.tokenpost.com/news/investing/69146) — *TOKENPOST*, 05/12 08:35
  > The asset labeled OPENAI was quoted at $1,193.81 as of 2:31 a.m. ET (07:31 UTC) Dec. 5, down 2.75% over 24 hours.
- [JusToken Raises $10 Million as Crypto Startups Secure Fresh Funding](https://www.tokenpost.com/news/business/69140) — *TOKENPOST*, 05/12 08:24
  > The Series A brings JusToken’s total funding to $30 million as new rounds target settlement, stablecoin payments, Bitcoin lending and AI infrastructure.
- [From Rs 4 lakh to Rs 6 crore: How AI, coding and problem-solving skills are reshaping engineering salaries in India](https://www.moneycontrol.com/education/from-rs-4-lakh-to-rs-6-crore-how-ai-coding-and-problem-solving-skills-are-reshaping-engineering-salaries-in-india-article-14096629.html) — *Moneycontrol.com*, 05/12 07:09
  > India's engineering job market is widening its pay gap, as companies reward graduates with AI, data and problem-solving skills while a degree alone no longer guarantees high salaries.
- [Nvidia stock plunge triggers NASDAQ fall amid AI sector concerns](https://cryptobriefing.com/nvidia-stock-plunge-triggers-nasdaq-fall-amid-ai-sector-concerns/) — *Crypto Briefing*, 05/12 06:53
  > Nvidia's stock drop highlights growing skepticism about AI sector profitability, prompting investors to reevaluate tech market strategies. The post Nvidia stock plunge triggers NASDAQ fall amid AI sector concerns appeared first on Crypto Briefing .
- [AI, quantum tech threaten Bitcoin’s cryptographic security, say experts](https://cryptobriefing.com/ai-quantum-tech-threaten-bitcoins-cryptographic-security-say-experts/) — *Crypto Briefing*, 05/12 06:38
  > The potential vulnerability of Bitcoin to AI and quantum tech could reshape digital currency security strategies and market dynamics. The post AI, quantum tech threaten Bitcoin’s cryptographic security, say experts appeared first on Crypto Briefing .
- [La UE evalúa las respuestas de OpenAI y Anthropic](https://www.neoteo.com/es/la-ue-evalua-las-respuestas-de-openai-y-anthropic) — *NeoTeo*, 05/12 04:01
  > La Comisión dijo que OpenAI y Anthropic respondieron a dos solicitudes cada una; Bloomberg Línea informó de posibles actuaciones formales en la UE.
- [Cómo consultar y usar la lista de direcciones de Elliptic sobre el hack de Binance](https://www.neoteo.com/es/como-consultar-y-usar-la-lista-de-direcciones-de-elliptic-sobre-el-hack-de-binance) — *NeoTeo*, 05/12 03:44
  > Elliptic ofrece gratis su lista de direcciones del incidente de Binance en CSV y MCP. Aprende a elegir el acceso y comparar cada formato de dirección.
- [Amazon taps Samsung and SK Hynix for HBM4 memory in Trainium4 AI chip](https://news.lavx.hu/article/amazon-taps-samsung-and-sk-hynix-for-hbm4-memory-in-trainium4-ai-chip) — *news.lavx.hu*, 05/12 01:54
  > Amazon plans to put HBM4 and HBM4E memory from Samsung and SK Hynix on its Trainium4 AI chip, due in the second half of next year with 10 times the compute of Trainium3.
- [Intel launches Arc Pro B65 Super, beating Nvidia to 'Super' branding](https://news.lavx.hu/article/intel-launches-arc-pro-b65-super-beating-nvidia-to-super-branding) — *news.lavx.hu*, 05/12 01:41
  > Intel quietly released the Arc Pro B65 Super, a higher-clocked workstation GPU that delivers 91% of the flagship B70's AI inference performance with 37.5% fewer cores, available now through board partners.
- [Product Managers Can Open AI-Written Pull Requests. Engineers Still Control the Merge](https://www.koreatechdesk.com/ai-coding-agents-pull-request-governance) — *KoreaTechDesk*, 05/12 01:36
  > When an AI-generated software change disrupts a payment system, customers are unlikely to care who wrote the code. They want to know why the failure occurred and who will fix it. As AI coding agents ...
- [My OpenAI Dot made a discovery without me asking](https://echo.ls/dots-cwc/) — *Hacker News*, 05/12 01:32
  > Article URL: https://echo.ls/dots-cwc/ Comments URL: https://news.ycombinator.com/item?id=50768834 Points: 481 # Comments: 203
- [Datavault Announces Receipt of Additional Nasdaq Staff Determination Letter](https://www.01net.it/datavault-announces-receipt-of-additional-nasdaq-staff-determination-letter/) — *01net*, 05/12 01:32
  > PHILADELPHIA--(BUSINESS WIRE)--Datavault AI Inc. (“Datavault” or the “Company”) (OTC: DVLT), today announced that on December 2, 2026, the Company received an additional staff determination letter from the Listing Qualifications Department of The Nasda... L'articolo Datavault Announces Receipt of Ad
- [Faraday Future Receives Nasdaq Delisting Determination; Intends to Request Hearing as It Stays Focused on Advancing Its Three Strategic Pillars](https://www.01net.it/faraday-future-receives-nasdaq-delisting-determination-intends-to-request-hearing-as-it-stays-focused-on-advancing-its-three-strategic-pillars/) — *01net*, 05/12 01:30
  > LOS ANGELES--(BUSINESS WIRE)--Faraday Future Intelligent Electric Inc. (NASDAQ: FFAI) (“Faraday Future”, “FF” or the “Company”), a California-based global Embodied AI (EAI) ecosystem company, today announced that it has received a determination letter ... L'articolo Faraday Future Receives Nasdaq De
- [No Humans Allowed, Paubox’s AI Agent Conference, Moves to December 10 and Posts Four Talk Tracks](https://www.01net.it/no-humans-allowed-pauboxs-ai-agent-conference-moves-to-december-10-and-posts-four-talk-tracks/) — *01net*, 05/12 01:17
  > The 10 talks, each with a skill an attendee's agent can save, cover an agent's own inbox, new-patient paperwork, patient recall and email testingSAN FRANCISCO--(BUSINESS WIRE)--#agentconference--Paubox, the HIPAA compliant email security company, has ... L'articolo No Humans Allowed, Paubox’s AI Age
- [Salesforce Announces Investor Relations Webinar](https://www.01net.it/salesforce-announces-investor-relations-webinar/) — *01net*, 05/12 01:05
  > Webinar to be webcast live on Salesforce’s websiteSAN FRANCISCO--(BUSINESS WIRE)--Salesforce (NYSE: CRM), the world's #1 AI CRM, today announced that it will host an investor relations webinar on Customer Success & Monetization on Monday, December ... L'articolo Salesforce Announces Investor Relatio
- [Sierra Cuts 3-Month Permissions Overhaul to 2 Days With OpenAI Codex](https://news.google.com/rss/articles/CBMidkFVX3lxTFB4THRUOTZTUEd1MUh5Z01idC1RNFNIelo4OXdrR3VmMldVOVh3c29uQ1lqcGtPTkhQWjFEeHJwZS1zOGxELWtzXzBBUnlfTkxGc3NLVTl1ckFyeUR5YnljRy1KWUdIeGN6UEh1c3pUMlFIYk1BMlE?oc=5) — *BigGo Finance*, 05/12 01:05
- [November 2026 Security Briefing Covers Exploits, Exposed Secrets and Attacks · cyber.hendryadrian.com](https://news.google.com/rss/articles/CBMiO0FVX3lxTE9vVTZFcUdiOVJEMmFlejJMSHRYMEIwR1FTWW5ldEk3M012c2R2YW1lVXVrWHcyd2pkdmRr?oc=5) — *Howl.Link*, 05/12 00:35
- [Datasette in WebAssembly using Datasette Lite (Datasette Advent Day 4)](https://simonwillison.net/2026/Dec/4/datasette-lite/) — *Simon Willison*, 05/12 00:34
  > Datasette in WebAssembly using Datasette Lite (Datasette Advent Day 4) Datasette Lite at at lite.datasette.io runs the server-side Datasette Python web application entirely in the browser, thanks to WebAssembly and Pyodide . Here's a video intro to what that can do and why it's useful. Also features
- [Sierra Achieves 3 Months of Work in 2 Days Using OpenAI Codex](https://blockchain.news/news/sierra-3-months-work-2-days-codex) — *Blockchain News*, 05/12 00:24
  > Sierra leveraged OpenAI Codex to accelerate internal AI platform development, completing a major upgrade in just 2 days instead of 3 months.
- [Billing contact email verification is now available](https://news.google.com/rss/articles/CBMijwFBVV95cUxQOUswaEUtcHlGd0RYNnVweUlGbHhGekMxaUp2VGtXa05IQnBhakJfZ3hIb1Vma2lydUlZaHN2TlpVWDZPSExyR09jcFBNX21YYlFVMUU2dWxRc1NXNTNPc1RSVHMtTFVxWUxJdzVPWk95YWg2eERNdm5tZkN5ZFEyX3ZPT2JfcGVtTUZ2S3NaZw?oc=5) — *The GitHub Blog*, 05/12 00:13
- [New GitHub Apps and OAuth apps require expiring user tokens - GitHub Changelog](https://news.google.com/rss/articles/CBMitgFBVV95cUxNcXhheVFpQ0pQSk1WRTQ3aVpjSTIxbzdaa0lzY1RuTUFVbE1Wak1EYXFjcVBESFdJUERtMlFIel9GakxVdWRyZ2l2VGZhUW1HenRHQ2MxQ05uN0VIUHNKUFg1ZXhQRTUtVTVHSzNVWkF0TjVsMXNvNTFHUk5mZzE0UDJzNDlvWXlkSU1yOGh4NlM1U203ZG5RSm1yVlpQSURQTWxqNktZVVU3WS1jTmloWi1nbmlEUQ?oc=5) — *The GitHub Blog*, 04/12 23:59
- [You've Invested in Security Technology. What About Human Risk?](https://itbrief.com.au/story/you-ve-invested-in-security-technology-what-about-human-risk) — *IT Brief Australia*, 04/12 23:40
  > Despite more than US$240 billion in global security spending forecast for 2026, human error still features in most breaches and AI is widening that risk.
- [Consolidation Is Coming. Don't Let Your Customer Data Get Locked In](https://itbrief.com.au/story/consolidation-is-coming-don-t-let-your-customer-data-get-locked-in) — *IT Brief Australia*, 04/12 23:37
  > As AI takes hold, brands risk tying customer data and future decisions to one vendor just as consolidation pushes more power into fewer hands.
- [OpenAI's matrix multiplication paper solved a harder problem in computer science](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/) — *Hacker News*, 04/12 23:01
  > https://archive.ph/vNsW4 Comments URL: https://news.ycombinator.com/item?id=50767519 Points: 166 # Comments: 25
- [What keeps CTOs up at night? An AI agent’s next move.](https://thenewstack.io/kubernetes-ai-agent-approvals/) — *The New Stack*, 04/12 22:36
  > The Kubernetes dashboard is green. The customer record is gone. For a CTO running AI agents in production, the question The post What keeps CTOs up at night? An AI agent’s next move. appeared first on The New Stack .
- [An AI Agent Just Hacked the People Who Hunt Hackers: Your Perimeter Was Already Gone](https://hackernoon.com/an-ai-agent-just-hacked-the-people-who-hunt-hackers-your-perimeter-was-already-gone?source=rss) — *HackerNoon*, 04/12 22:00
  > A Dutch security nonprofit was breached by an autonomous AI agent, loud and sloppy. That is the good news. The next one will be quiet.
- [Five Demand Gen Predictions for 2027, When the Buyer's AI Shows Up First](https://itbrief.com.au/story/five-demand-gen-predictions-for-2027-when-the-buyer-s-ai-shows-up-first) — *IT Brief Australia*, 04/12 21:48
  > B2B marketers will need clearer proof and tighter governance as buyers increasingly rely on AI assistants to shortlist vendors and verify claims.
- [Measuring model capabilities for pacing the frontier](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) — *Hacker News*, 04/12 20:32
  > Article URL: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier Comments URL: https://news.ycombinator.com/item?id=50765700 Points: 165 # Comments: 81
- [World's wealthiest investors are putting AI at the center of their riskiest future bets](https://the-decoder.com/worlds-wealthiest-investors-are-putting-ai-at-the-center-of-their-riskiest-future-bets/) — *The Decoder*, 04/12 20:11
  > According to the UBS Billionaire Ambitions Report, global billionaire wealth rose nearly 25 percent to a record $19.7 trillion. 440 so-called "moonshot" billionaires are investing nearly 40 percent of their capital in AI. Their wealth is growing twice as fast as that of billionaires overall, and nea
- [The Last Human Release of SQLite](https://hackernoon.com/the-last-human-release-of-sqlite?source=rss) — *HackerNoon*, 04/12 20:00
  > SQLite runs on billions of devices, and its creator Richard Hipp promised to support it until 2050. Then, AI-generated bug reports started pouring in.
- [November sponsors-only newsletter](https://simonwillison.net/2026/Dec/4/november/) — *Simon Willison*, 04/12 19:48
  > I just sent the November edition of my sponsors-only monthly newsletter . If you are a sponsor (or start a sponsorship now) you can access it here . This month: LLM inflection points at AIE Code Summit Engineering impact of LLMs on Lenny's Podcast My month of Claude Fable 5.2 External sandboxing for
- [Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt](https://latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/) — *Latent Space*, 04/12 19:24
  > When we first had Artificial Analysis on ( https://latent.space/p/artificialanalysis/ ), we talked about how a side project in Sydney became a leaderboard that engineers check every time a new model drops. For the return visit, we asked cofounders Mica...
- [Expanding AI access for California’s public servants](https://openai.com/index/expanding-ai-access-california-government) — *OpenAI*, 04/12 17:00
  > Eligible California state and local agencies can get ChatGPT Enterprise with no monthly platform fee per user and 50% off usage. Learn how to request a quote.
- [Monitor AWS Quick and Kiro usage and adoption across your organization](https://aws.amazon.com/blogs/machine-learning/monitor-aws-quick-and-kiro-usage-and-adoption-across-your-organization/) — *AWS Machine Learning*, 04/12 16:47
  > AWS Quick provides native usage datasets that record who uses Quick and Kiro, how much, and where agent hours go. This post shows how to set up the four usage datasets, ask questions about them in plain language, control who can read them, and extend them with Kiro and organizational data.
- [La NSA pousse le post-quantique, c'est le moment de vérifier vos serveurs](https://korben.info/chiffrement-post-quantique-nsa-ia-ml-kem.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 04/12 10:12
  > Le 2 décembre, la NSA, la CISA et neuf géants de la tech ont appelé à accélérer vers le chiffrement post-quantique, sans menace immédiate selon eux. Ce que visent vraiment les travaux d'Anthropic, et comment vérifier l'échange de clés hybride de vos serveurs SSH et HTTPS.
- [Visibilité IA, confiance, coûts d’acquisition : comment préparer sa stratégie marketing pour 2027 ?](https://www.blogdumoderateur.com/visibilite-ia-confiance-couts-acquisition-comment-preparer-strategie-marketing-2027/) — *Blog du Modérateur*, 04/12 09:05
  > Le 15 décembre, plus de 20 experts partageront leurs méthodes et leurs conseils lors de DÉCODE, une journée de webinars gratuits organisée par Positive, pour aider les équipes marketing à rester visibles, inspirer confiance et mieux mesurer leurs résultats en 2027.
- [Propello](https://www.producthunt.com/products/propello-2) — *Product Hunt*, 04/12 08:39
  > Turn Claude / Codex sub into an app builder like lovable Discussion | Link
- [Non-deterministic AI demands a new model for production operations](https://www.infoworld.com/article/4255441/non-deterministic-ai-demands-a-new-model-for-production-operations.html) — *InfoWorld*, 03/12 10:00
  > We are all writing Hello World again. Every engineer’s first lesson is the same. Facing the uncertainty of a machine they do not yet understand, they write a single line: Hello World. It is a log line. It is the instinct to put a signal into the unknown before trusting it. The AI era has returned us
- [Four Blogging Habits to Drop Before 2027](https://hackernoon.com/four-blogging-habits-to-drop-before-2027?source=rss) — *HackerNoon*, 04/12 18:59
  > Four pieces of blogging advice stopped working in 2026. Here’s what each one was solving, why AI broke it, and what to write instead.
- [GoMining Launches AI Miners, Letting 5.7M Users Rent Out NVIDIA B200 Compute to AI Firms](https://hackernoon.com/gomining-launches-ai-miners-letting-57m-users-rent-out-nvidia-b200-compute-to-ai-firms?source=rss) — *HackerNoon*, 04/12 18:58
  > GoMining's AI miners give its 5.7M users daily NVIDIA B200 GPU-hours to use or rent to AI firms, with Gcore hosting and NEAR AI as the first buyer.
- [EU and eight major corporations launch chip and industrial AI push to catch up with the US and China](https://the-decoder.com/eu-and-eight-major-corporations-launch-chip-and-industrial-ai-push-to-catch-up-with-the-us-and-china/) — *The Decoder*, 04/12 18:01
  > At the Paris Tech Creators Summit, the EU and eight companies, including ASML, SAP, Siemens, and Mistral, announced eight chip and industrial AI projects. One, an industry-funded chipmaker, expects its first designs by 2028. Funding remains undisclosed, but participants project up to €150 billion in
- [Harvard studied 445 million work events. AI sped up coding, but not shipping.](https://thenewstack.io/ai-coding-delivery-gap/) — *The New Stack*, 04/12 15:48
  > It’s the best time in history to create code. AI models are more intelligent than ever, coding harnesses are maturing, The post Harvard studied 445 million work events. AI sped up coding, but not shipping. appeared first on The New Stack .
- [Benjamin Caller (OpenAI) dévoile la stratégie de l’entreprise en France : recrutements, partenaires et ROI](https://www.blogdumoderateur.com/benjamin-caller-openai-devoile-strategie-france/) — *Blog du Modérateur*, 04/12 07:00
  > Le nouveau responsable du développement commercial d'OpenAI en France détaille ses priorités, ses recrutements et les usages déployés chez ses clients.
- [[AINews] Bots drive Cognition to $78B, Baseten at $30B — Bots are Hot!](https://latent.space/p/ainews-bots-drive-cognition-to-78b-baseten-at-30b-bots-are-hot/) — *Latent Space*, 04/12 05:47
  > December 3, 2026 — More than $6B for the company behind Devin and one of its inference providers.
- [Sierra completes 3 months of work in 2 days with Codex](https://openai.com/business/customer-stories/sierra-internal-ai-codex) — *OpenAI*, 04/12 01:00
  > Sierra uses Codex to build and scale an internal AI platform that helps employees find answers, prepare for meetings, ship code, and more.
- [Agentic AI Education Is Now Job One for IT Professionals](https://devops.com/agentic-ai-education-is-now-job-one-for-it-professionals) — *DevOps.com*, 03/12 23:37
  > Mike Vizard’s Daily Presented by Coder It’s a rare moment when the majority of attendees at a conference are there to learn about an emerging technology, but the rise of artificial intelligence (AI) agents is forcing organizations to revisit almost every aspect of how IT is managed. From learning ho
- [PeerTube v9 - Activez plusieurs nœuds pour tenir la charge](https://korben.info/peertube-v9.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 03/12 14:28
  > PeerTube v9 peut lancer des processus secondaires pour soulager une instance très chargée, à condition de passer au stockage objet. Pour les autres, étiquettes IA, Studio, ménage des fichiers et correctifs de sécurité.
- [How we measure alignment](https://openai.com/index/how-we-measure-alignment) — *OpenAI*, 03/12 13:00
  > We measure alignment through static evals, monitoring during training and deployment, and adversarial auditing. We explain what each approach can reveal and where it falls short.
- [Instagram durcit ses règles sur l’utilisation de l’IA](https://www.blogdumoderateur.com/instagram-durcit-regles-utilisation-ia/) — *Blog du Modérateur*, 03/12 11:35
  > Les contenus générés ou retouchés par l'IA qui ne portent pas d'étiquette sont désormais écartés des recommandations algorithmiques.
