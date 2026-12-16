# Veille IA outils & code du 16/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 01:23).

Sources inaccessibles : Hacker News.

## Synthèse du jour

Les dernières heures ont été marquées par une abondance d’annonces de nouveaux modèles LLM et de frameworks d’évaluation, reflétant l’accélération de la recherche en IA générative. Parallèlement, les fournisseurs de cloud et les éditeurs de plateformes de développement ont enrichi leurs offres avec des intégrations plus profondes (Bedrock Guardrails, Gemini Gateway) et des outils de codage assisté (Copilot Fusion, Noodles, Claude Code). Les benchmarks et études de performance soulignent toutefois les limites actuelles des agents IA, notamment en analyse interne et en coûts de requêtes, incitant la communauté à affiner les évaluations. Enfin, plusieurs initiatives visent à rendre ces technologies plus accessibles et économes en énergie, comme les optimisations d’énergie de Copilot Fusion et les nouvelles fonctions d’usage en arrière‑plan pour Gemini.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Les modèles GitHub Copilot seront retirés le 14 décembre 2026](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) — *GitHub Changelog*, 15/12 22:59 · **8/10** (Dépréciation de modèles Copilot, impact direct sur utilisateurs)
  *Titre original : GitHub Copilot models deprecated on December 14, 2026*
  > As of December 14, 2026, we have deprecated the following models across most GitHub Copilot experiences, including Copilot Chat, inline edits, ask and agent modes, and code completions. Claude Haiku… The post GitHub Copilot models deprecated on December 14, 2026 appeared first on The GitHub Blog .
- [Anthropic ouvre la bêta des conversations vocales pour les utilisateurs de Claude Code](https://news.google.com/rss/articles/CBMiW0FVX3lxTE9CcHpvSUpBMnRIcmxrREpEbUVzY1VlQzdDSUpVMFlfQ2NpNHZlazgtWUhUWmI3R1g3MDh3MmZ5bWFnanBkTE1UeFR0c1lIUVNFWWpZTGdPLUEwUmM?oc=5) — *www.tokenpost.com*, 15/12 23:52 · **7/10** (Beta voix pour Claude Code, nouveauté concrète pour codeurs)
  *Titre original : Anthropic Opens Beta Voice Conversations for Claude Code Users*
- [Nouvelle prise en charge des effets avec Amazon Bedrock Guardrails dans l’édition de politiques Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring/) — *AWS Machine Learning*, 15/12 20:38 · **7/10** (Nouvelles Guardrails Bedrock, améliore sécurité des agents)
  *Titre original : Introducing support for new effects with Amazon Bedrock Guardrails in Amazon Bedrock AgentCore Policy authoring*
  > Amazon Bedrock Guardrails now supports four new effects in AgentCore Policy: redactInput, redactOutput, suppressOutput, and interruptOutput. Learn how to express these controls in natural language and translate them into Dogwood policies that act on tool outputs and model inputs and outputs.
- [GitHub propose Noodles, un espace de travail partagé pour développeurs et leurs agents de code](https://thenewstack.io/github-noodles-coding-agents/) — *The New Stack*, 15/12 20:30 · **7/10** (Lancement de Noodles, espace partagé pour agents de code)
  *Titre original : GitHub cooks up Noodles, a shared workspace for developers and their coding agents*
  > GitHub has announced a new collaboration tool that promises to help software development teams and their AI coding agents plan The post GitHub cooks up Noodles, a shared workspace for developers and their coding agents appeared first on The New Stack .
- [Surveillez, comparez et améliorez les modèles grâce à la surveillance en ligne des modèles d’IA générative dans SageMaker AI Optimizer](https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer/) — *AWS Machine Learning*, 15/12 20:22 · **7/10** (Monitoring en ligne de modèles, outil pratique pour ML Ops)
  *Titre original : Monitor, compare, and improve models with generative AI online model monitoring in SageMaker AI optimizer*
  > Amazon SageMaker AI online model monitoring scores your model's live answers against a quality bar every few minutes, with no ground-truth labels. We set it up end to end through SageMaker AI optimizer to catch a retrieval regression, shadow-test a cheaper model, and fine-tune it to match production

## Modèles et frameworks LLM (11)

Cette catégorie regroupe les annonces de nouveaux modèles de grande taille, les frameworks d’évaluation et les bibliothèques spécialisées pour le traitement tabulaire ou la génération multimodale. Les titres montrent l’émergence de modèles comme Bad Times AI, Deepseek‑V3.2, le modèle tabulaire de NVIDIA, ainsi que des standards d’évaluation comme Harbor.

- [Cerence et Qualcomm optimisent CaLLM Edge pour l’IA embarquée dans les voitures](https://www.neoteo.com/es/cerence-y-qualcomm-optimizan-callm-edge-para-la-ia-en-coches) — *NeoTeo*, 16/12 01:12 · **6/10** (Optimisation Edge IA pour voitures, utile pour développeurs)
  *Titre original : Cerence y Qualcomm optimizan CaLLM Edge para la IA en coches*
  > Cerence optimizó CaLLM Edge para sistemas Snapdragon y afirma que ciertas tareas pueden ejecutarse en el coche, con mejoras de velocidad comunicadas.
- [Comment Harbor est devenu la référence pour l’évaluation des agents IA — Alex Shaw, Manifest](https://latent.space/p/harbor/) — *Latent Space*, 15/12 22:51 · **6/10** (Standard d'évaluation d'agents IA, utile pour benchmark)
  *Titre original : How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest*
  > How did the team behind Terminal-Bench end up building the standard for AI agent evals? When we went to a Harbor meetup in February, it was standing room only. At NeurIPS, Xiangning Lin, a Har...
- [Le nouveau modèle de Deepseek surpasse les concurrents en performance de hacking et en prix](https://the-decoder.com/deepseeks-newest-model-beat-rivals-on-hacking-performance-and-price/) — *The Decoder*, 15/12 19:47 · **6/10** (Modèle DeepSeek performant, intérêt pour développeurs IA)
  *Titre original : Deepseek's newest model beat rivals on hacking performance and price*
  > Deepseek V4.1 Flash 1214 tops the Blackbox Arena leaderboard. The open-weights model solved 37 of 100 hacking tasks, beating Amazon's Ergo 1.0 and Anthropic's Claude Opus 5. At $1.08 per solution, it's also the cheapest model in the ranking. It didn't refuse a single request on safety grounds. The a
- [NVIDIA Kumo‑Labs dévoile un modèle de prédiction de langage tabulaire, apportant l’apprentissage en contexte tabulaire aux LLM](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model) — *Hugging Face*, 15/12 19:00 · **6/10** (Modèle tabulaire en‑context, élargit usage LLMs)
  *Titre original : NVIDIA Kumo-Labs Tabular Language Prediction Model Brings Tabular In-Context Learning to LLMs*
- [Construire des modèles fondamentaux tabulaires robustes et adaptés à un domaine](https://huggingface.co/blog/ibm-research/rad-tfm) — *Hugging Face*, 15/12 16:13 · **6/10** (Construction de modèles tabulaires robustes, guide technique)
  *Titre original : Building Robust and Domain-Adapted Tabular Foundation Models*
- [Genmo présente Mochi 2 : un modèle mondial de 45 milliards de paramètres pour le contrôle de robots](https://www.marktechpost.com/2026/12/15/genmo-mochi-2-world-model-robot-control/) — *MarkTechPost*, 15/12 13:30 · **6/10** (Mochi 2, grand modèle robotique, potentiel codage IA)
  *Titre original : Genmo Introduces Mochi 2: A 45B World Model for Robot Control*
  > Genmo has introduced the Mochi 2 world model, a 45B system that simulates robots and controls them zero-shot. It reports 59.6% on MolmoSpaces and real-time pipelined control on 1 NVIDIA B200. The post Genmo Introduces Mochi 2: A 45B World Model for Robot Control appeared first on MarkTechPost .
- [L’ancien dirigeant de Microsoft, Joe Belfiore, lance Galileo pour organiser les conversations IA](https://news.lavx.hu/article/former-microsoft-exec-joe-belfiore-launches-galileo-to-organize-ai-chats) — *news.lavx.hu*, 16/12 01:16 · **5/10** (Lancement d'un service de chat IA, impact limité)
  *Titre original : Former Microsoft exec Joe Belfiore launches Galileo to organize AI chats*
  > Joe Belfiore and his son Alexander have released Galileo, a beta app that imports and organizes chats from Gemini, ChatGPT, Claude, and Copilot into editable topic pages and knowledge summaries. The app also offers its own Anthropic-powered chat, but its import process is manual and heavy users may 
- [DeepSeek‑V3.2 devance toutes les 12 versions V4 : 42 modèles DeepSeek classés selon les téléchargements réels](https://hackernoon.com/deepseek-v32-out-downloads-all-12-v4-builds-5-to-1-42-deepseek-models-ranked-by-real-downloads?source=rss) — *HackerNoon*, 15/12 18:15 · **4/10** (Classement de modèles, peu d'information nouvelle)
  *Titre original : DeepSeek-V3.2 Out-Downloads All 12 V4 Builds 5 to 1: 42 DeepSeek Models Ranked by Real Downloads*
  > 42 DeepSeek models ranked by real downloads. V3.2 out-downloads all 12 V4 builds 5 to 1, and R1 lives on through 10 distills on Qwen and Llama.
- [Qu’est-ce que Bad Times AI ? Ce qu’il produit, son coût et la photo à choisir](https://dev.to/tieli_liao_33e14817c86328/what-is-bad-times-ai-what-it-makes-what-it-costs-and-which-photo-to-use-ec5) — *dev.to*, 16/12 01:19 · **3/10** (Article promotionnel sans réel nouveau produit)
  *Titre original : What Is Bad Times AI? What It Makes, What It Costs, and Which Photo to Use*
  > Short answer: Bad Times AI turns one photo of your dog, your cat or yourself into a Bad Times trend video: the one-take TikTok argument, finger at the lens to final lunge, with a new AI star. It runs at bad-times.com, an independent site. You choose a 30-second full-body kitchen version ($10.99) or 
- [Vos vecteurs sont portables. Et vos résultats de recherche ?](https://www.infoworld.com/article/4260011/your-vectors-are-portable-are-your-search-results.html) — *InfoWorld*, 15/12 10:01 · **3/10** (Discussion vecteurs/search, peu d'actualité outil)
  *Titre original : Your vectors are portable. Are your search results?*
  > Replit acquired Chroma in October, advising customers that it would shut down Chroma Cloud and thereby leave Chroma Cloud customers to figure out how to migrate somewhere else. Sure, they can run the open source Chroma code themselves, but their choice to use Chroma’s cloud indicates that’s exactly 
- [iPhone Mirroring permet à Skydive de ChatGPT de contrôler un iPhone](https://news.lavx.hu/article/iphone-mirroring-lets-chatgpt-s-skydive-control-an-iphone) — *news.lavx.hu*, 16/12 01:17 · **2/10** (Titre sensationnaliste, source peu fiable)
  *Titre original : iPhone Mirroring lets ChatGPT’s Skydive control an iPhone*
  > OpenAI's Skydive agentic operator currently runs only on Mac, but users can mirror an iPhone to a Mac and let Skydive interact with iPhone apps. The only manual step is approving the initial iPhone Mirroring connection.

## Outils de codage assisté par IA et agents (21)

Cette section réunit les nouveautés autour des assistants de programmation, des agents de code et des environnements collaboratifs : mises à jour de GitHub Copilot, Noodles, Fusion, Claude Code, ainsi que des solutions spécialisées comme Kimi K3.1, Terminal Coding Agent et les plugins pour Cursor et Grok.

- [Les modèles GitHub Copilot seront retirés le 14 décembre 2026](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/) — *GitHub Changelog*, 15/12 22:59 · **8/10** (Dépréciation de modèles Copilot, impact direct sur utilisateurs)
  *Titre original : GitHub Copilot models deprecated on December 14, 2026*
  > As of December 14, 2026, we have deprecated the following models across most GitHub Copilot experiences, including Copilot Chat, inline edits, ask and agent modes, and code completions. Claude Haiku… The post GitHub Copilot models deprecated on December 14, 2026 appeared first on The GitHub Blog .
- [GitHub propose Noodles, un espace de travail partagé pour développeurs et leurs agents de code](https://thenewstack.io/github-noodles-coding-agents/) — *The New Stack*, 15/12 20:30 · **7/10** (Lancement de Noodles, espace partagé pour agents de code)
  *Titre original : GitHub cooks up Noodles, a shared workspace for developers and their coding agents*
  > GitHub has announced a new collaboration tool that promises to help software development teams and their AI coding agents plan The post GitHub cooks up Noodles, a shared workspace for developers and their coding agents appeared first on The New Stack .
- [Surveillez, comparez et améliorez les modèles grâce à la surveillance en ligne des modèles d’IA générative dans SageMaker AI Optimizer](https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer/) — *AWS Machine Learning*, 15/12 20:22 · **7/10** (Monitoring en ligne de modèles, outil pratique pour ML Ops)
  *Titre original : Monitor, compare, and improve models with generative AI online model monitoring in SageMaker AI optimizer*
  > Amazon SageMaker AI online model monitoring scores your model's live answers against a quality bar every few minutes, with no ground-truth labels. We set it up end to end through SageMaker AI optimizer to catch a retrieval regression, shadow-test a cheaper model, and fine-tune it to match production
- [Comment GitHub Copilot Fusion peut économiser de l’énergie lors des tâches d’agents de codage](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) — *GitHub Blog*, 15/12 17:00 · **7/10** (Fusion économise énergie, guide pratique pour Copilot)
  *Titre original : How GitHub Copilot Fusion can save energy on coding agent tasks*
  > In a new analysis with Microsoft's AI for Good Lab, Copilot Fusion used an estimated 41% less energy per attempt than the runner-up on Terminal-Bench 4.1. The post How GitHub Copilot Fusion can save energy on coding agent tasks appeared first on The GitHub Blog .
- [GitHub Copilot prend désormais en charge l’utilisation d’un ordinateur dans les sessions cloud](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/) — *GitHub Changelog*, 15/12 16:42 · **7/10** (Support usage ordinateur cloud, fonctionnalité concrète)
  *Titre original : GitHub Copilot now supports computer use in cloud sessions*
  > You can now ask GitHub Copilot to run, test, and debug applications in the cloud without setting them up on your machine. The post GitHub Copilot now supports computer use in cloud sessions appeared first on The GitHub Blog .
- [Retraits des modèles GitHub Copilot le 14 décembre : quelles alternatives choisir](https://www.eweek.com/news/github-copilot-model-retirements/) — *eWeek*, 15/12 15:37 · **7/10** (Retraite modèles Copilot, impact direct sur utilisateurs)
  *Titre original : GitHub Copilot’s Dec. 14 Model Retirements: What to Switch To*
  > GitHub set Dec. 14 to retire six Copilot models. See the suggested replacements, who can keep Claude Haiku 4.5, and what admins should verify before switching.
- [GitHub Copilot Fusion réduit de 41 % la consommation énergétique des agents de codage](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBiXzBQUkF0UVA4cGJzZ0ZTdnc0Zy1zbW5UOU9BdTBBcWdKLWw3Q0NpWjg4Y0lrazhuNld2QWdRS1Z0MnhQb0tqaDFtQnJUV25PSUxXZGlheGRkQ2M?oc=5) — *www.tokenpost.com*, 15/12 17:35 · **6/10** (Fusion réduit consommation énergie, bénéfice concret)
  *Titre original : GitHub Copilot Fusion Cuts Coding-Agent Energy Use by 41%*
- [Kimi K3.1 Pro est maintenant disponible dans GitHub Copilot](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/) — *GitHub Changelog*, 15/12 22:31 · **5/10** (Nouvelle version Kimi intégrée à Copilot, intérêt pour développeurs)
  *Titre original : Kimi K3.1 Pro is now available in GitHub Copilot*
  > Kimi K3.1 Pro, Moonshot AI's open-weight model for multi-step coding tasks, is now generally available in GitHub Copilot. The post Kimi K3.1 Pro is now available in GitHub Copilot appeared first on The GitHub Blog .
- [J’ai donné trois modèles à Claude Code afin qu’Opus cesse de faire le travail de routine](https://news.google.com/rss/articles/CBMigwFBVV95cUxPMnBzN3ZIMFpXdmNGV2NuX1NKY3M5dUM3VjBBcG1OTy15dWhIZE1SUFRrc2FvTDE3THVaa3lLeHkxMi0yM3RERWU0endKWDFLYUJmZDBMbkhFVEd1SVpaWnY1eW1XMHRIa0w0LUNGNzR4V0FSdThvTTl2cVdUSGJzZGFZRQ?oc=5) — *MakeUseOf*, 15/12 21:00 · **5/10** (Expérience avec Claude Code, appli pratique)
  *Titre original : I gave Claude Code three models so Opus could stop doing grunt work*
- [L’application GitHub Copilot ajoute l’intégration Azure DevOps en prévisualisation publique](https://news.google.com/rss/articles/CBMipwFBVV95cUxQNGctN3BfSkp1VHpzS3ZuQUM0VjVjNGtLOElGWW5lQmc3TTlnaWlEWE9PRi1BZ0dzRnBGbUlTOTBoTUdCMk1ieGl6eWlsQTRsTmo3X2RpeXZlcG1Jd2xZcXNqMnRHUDNPRjhDU3lSckwtN2hoRTlNcVdYWXk3alVUdkNzcHlxUVpGV25MLVd1S0tMcnYzSk4wNWVUTWtUT0k5X21zY2ZUMNIBrAFBVV95cUxNRmI5M0VUME9CaS1iNkFNUnRfdnhfQV9SeWF6eERHdHlWbDdmTzZBSEcwZFNxRG1fYjVCY2k4b2pyR3UzUmtGdmxmVlBUTl9HbVpTUkc3V2Y2WDRRWU1UejhFT1lZNXBfZmR1Z3ZUYXIzNDkyN3Eyc0F5dll0NXQ4dUp2ZUw2RkI0d2s5am1WT3B1MWU1OXlhX25tX0k3a01WWUFmRHlNOGpRSkFS?oc=5) — *TechGig*, 15/12 20:30 · **5/10** (Intégration Azure DevOps, fonctionnalité concrète)
  *Titre original : GitHub Copilot app adds Azure DevOps integration in public preview*
- [Les artefacts de pull request sont en prévisualisation publique](https://blog.github.com/changelog/2026-12-15-pull-request-artifacts-public-preview/) — *GitHub Changelog*, 15/12 16:42 · **5/10** (Artifacts PR en preview, améliore workflow)
  *Titre original : Pull request artifacts are now in public preview*
  > Pull requests now have an Artifacts tab, a dedicated place for people, apps, and agents to attach analysis, demos, and other kinds of interactive evidence about a change. Pull request artifacts are n… The post Pull request artifacts are now in public preview appeared first on The GitHub Blog .
- [Nouvelles méthodes pour développer et tester avec Copilot dans le cloud](https://news.google.com/rss/articles/CBMinwFBVV95cUxNM0tJWWJLQ1I2TXNSNmcwdWtzN0I0Q045c1NGVU0weHdXWC01a2NZcUF0N1pvMHBIUGpLWDg5dW4xWEJnRGY0WUpudUhubl83Qm1MLUk3OFFDUUF1dWFUSjBZREF3NlJLR3ZkWVhKaDQ3WTYtekd0QnpGMDRXNldfVVZzT3J0ZUVMMFpvOWQyaFZFX2E1TzNxdjhUR0xVY2M?oc=5) — *The GitHub Blog*, 15/12 16:42 · **5/10** (Nouveaux modes de test Copilot cloud, utile aux devs)
  *Titre original : New ways to build and test with Copilot in the cloud*
- [Les modèles de décision arrivent dans GitHub Copilot](https://news.google.com/rss/articles/CBMif0FVX3lxTE90d09VLW5jZlctQWc4eVlERjRQcDhQcktTQTNENlNUam1JTXVzZV9rX0JORlFwNG9rd1lZVy1oeGxQbFFLeXRBSjRqWk5qZzhzdUg4X0U3LUQtUGpFQlBCbFIyVzF6b0M3RW9hMUNBY3ZQdElyMzFNRWlPUmFzWVE?oc=5) — *App Developer Magazine*, 15/12 15:00 · **5/10** (Arrivée de modèles décisionnels, intérêt limité)
  *Titre original : Decision Models Arrive in GitHub Copilot*
- [OpenAI Skydive apporte l’utilisation vocale en temps réel de l’ordinateur à ChatGPT sur Mac](https://www.marktechpost.com/2026/12/15/openai-skydive-brings-real-time-voice-computer-use-to-chatgpt-on-mac/) — *MarkTechPost*, 15/12 12:01 · **5/10** (Skydive voix temps réel, extension de ChatGPT)
  *Titre original : OpenAI Skydive Brings Real-Time Voice Computer Use to ChatGPT on Mac*
  > OpenAI Skydive is a new ChatGPT desktop mode for macOS that streams live video of your screen to the model. It acts on voice or text and finishes OSWorld 2.1 tasks in about 2 minutes, down from 11. The post OpenAI Skydive Brings Real-Time Voice Computer Use to ChatGPT on Mac appeared first on MarkTe
- [OpenAI lance Skydive, un mode de ChatGPT qui pilote le Mac en temps réel](https://www.blogdumoderateur.com/openai-lance-skydive/) — *Blog du Modérateur*, 15/12 11:09 · **5/10** (Skydive pilote Mac, fonctionnalité concrète)
  *Titre original : OpenAI lance Skydive, un mode de ChatGPT qui pilote le Mac en temps réel*
  > OpenAI déploie Skydive dans l'app ChatGPT pour Mac. Ce mode pilote l'ordinateur à la voix ou au texte, plus de 10 fois plus vite que l'ancien système, selon la firme.
- [Mises à jour des outils IA, 15 décembre PM : revue de code Copilot Max et Adaptive en GA avec 30 % de réduction, GitHub Noodles et 7 autres](https://news.google.com/rss/articles/CBMikwFBVV95cUxPbVo1c0dNVHI3RWZmbldaWlRWU0xJMjlhME1IY3dnSkVYZWdqcW41cFBmLVd3M0xuNmhDMTBNS3ZZZmdlTmdUejE2NjFxOHpRVnJJTnpPRlVocHVVc3lPTlV0MDcwT3ZudHNtLWtjZl9acnZiSkZjaHI0MFlKd3dkdnd0bkx3enBSN1U1OGdLaVYwTEE?oc=5) — *OpenTools*, 15/12 19:32 · **5/10** (Mise à jour d'outils IA, agrège plusieurs nouveautés)
  *Titre original : AI tool updates, Dec 15 PM: Copilot code review Max and Adaptive go GA with 30% off, GitHub Noodles and 7 more*
- [Mises à jour des outils IA, 15 décembre : Xcode 27.3 intègre GitHub Copilot, l’API Claude Plugins sort de la bêta et 5 autres nouveautés](https://news.google.com/rss/articles/CBMiigFBVV95cUxPMENGZ0g2WVJiX1BILWlyOU9TU3hwTmFZMEN5N0RmZ3JIaWprREZicndKMW4yRVJSQ3FIdGYxRUFaSm1NSEE1U0JIWl9Sa213SVJTcHhpaEFWR1hqa3ZoRmwtM0doSU12QVJOb0V3Wi1oZlY0eU1qZGZVRVlWS0pGRFE2VGV2MTJFUXc?oc=5) — *OpenTools*, 15/12 13:29 · **5/10** (Mise à jour Xcode et Claude Plugins, nouveautés pratiques)
  *Titre original : AI tool updates, Dec 15: Xcode 27.3 gets GitHub Copilot, Claude Plugins API leaves beta and 5 more*
- [Signal House lance un plugin SMS pour les agents IA Cursor et Grok Build](https://www.desmoinesregister.com/press-release/story/164043/signal-house-launches-sms-plugin-for-cursor-and-grok-build-ai-coding-agents/) — *Democrat and Chronicle*, 15/12 13:50 · **4/10** (Plugin SMS pour agents, fonctionnalité niche)
  *Titre original : Signal House Launches SMS Plugin for Cursor and Grok Build AI Coding Agents*
  > The Signal House plugin lets AI coding agents send SMS and MMS, buy phone numbers and register 10DLC campaigns, with ...
- [Terminal Coding Agent Crush 1.0 est disponible](https://appdevelopermagazine.com/Terminal-Coding-Agent-Crush-1.0-Ships/) — *App Developer Magazine*, 15/12 13:00 · **4/10** (Agent terminal version 1.0, première itération)
  *Titre original : Terminal Coding Agent Crush 1.0 Ships*
  > Terminal Coding Agent Crush 1.0 from Charm adds a real interactive terminal the agent can hand back to you for passwords and commit messages, smarter session compaction, saved plans and a new docs ...
- [Découvrez Google Flow Music, l’équipe IA derrière les outils de production musicale Vibe Coding](https://www.billboard.com/pro/meet-google-flow-music-interview/) — *Billboard*, 15/12 19:00 · **3/10** (Produit musical IA, hors du focus codage)
  *Titre original : Meet Google Flow Music, the AI Team for Vibe Coding Music Production Tools*
  > It started as a hobby for two bandmates in San Francisco. Seth Forsgren and Hayk Martiros always had a passion for writing songs and gigged around the Bay Area for the last decade, but when generative ...
- [Google corrige l’outil de codage Antigravity IA après des écritures SSD incontrôlées qui ont usé les disques](https://news.google.com/rss/articles/CBMidkFVX3lxTFBpcVNzY2V4aUtRMzJKZVotX2VVT2E5alU0eDljeUdyRzNZaUhzQ2FOSEFlYlI4aVpRcUhHVUNzSVNrdlJjVk00bmhxVEVTQ0hIM2ZtTkRodElsQTdLNmROWEQtUUxwNlhYM1p2N04wOXppWFNGY1E?oc=5) — *BigGo Finance*, 15/12 14:55 · **2/10** (Bug logiciel, peu de pertinence pour veille outil)
  *Titre original : Google patches Antigravity AI coding tool after runaway SSD writes erode drive endurance*

## Intégrations et plateformes cloud IA (7)

Les titres de ce thème portent sur les intégrations de services cloud (AWS Bedrock, Amazon SageMaker, Google Gemini, Azure) et les nouvelles offres qui permettent d’utiliser des modèles IA à grande échelle, notamment les fonctions Guardrails, les gateways et les solutions de connectivité AI.

- [Nouvelle prise en charge des effets avec Amazon Bedrock Guardrails dans l’édition de politiques Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring/) — *AWS Machine Learning*, 15/12 20:38 · **7/10** (Nouvelles Guardrails Bedrock, améliore sécurité des agents)
  *Titre original : Introducing support for new effects with Amazon Bedrock Guardrails in Amazon Bedrock AgentCore Policy authoring*
  > Amazon Bedrock Guardrails now supports four new effects in AgentCore Policy: redactInput, redactOutput, suppressOutput, and interruptOutput. Learn how to express these controls in natural language and translate them into Dogwood policies that act on tool outputs and model inputs and outputs.
- [Quand répondre ne suffit plus : passer du Q&A aux agents conversationnels dans AWS Quick](https://aws.amazon.com/blogs/machine-learning/when-answering-isnt-enough-moving-from-qa-to-chat-agents-in-aws-quick/) — *AWS Machine Learning*, 15/12 17:39 · **6/10** (Passage Q&A → chat agents, évolution fonctionnelle AWS)
  *Titre original : When answering isn’t enough: Moving from Q&A to chat agents in AWS Quick*
  > Most teams start with a Q&A box wired to a knowledge base, until users stop asking and start demanding action. This post is an honest look at moving from knowledge-base Q&A to AWS Quick chat agents: what changes, what carries over, where the engineering effort goes, and how the economics shift.
- [Google rend les tâches de fond Gemini gratuites sur Mac dans quatre pays](https://superpowerdaily.com/posts/google-makes-gemini-s-background-mac-tasks-free-in-four-countries) — *Superpower Daily*, 15/12 23:56 · **4/10** (Fonctionnalité gratuite, peu d'impact technique)
  *Titre original : Google makes Gemini’s background Mac tasks free in four countries*
  > The desktop update also connects Gemini to Apple apps and adds file creation, but access varies by feature, language and country.
- [Google ouvre l’utilisation de l’ordinateur en arrière‑plan pour les utilisateurs de Gemini sur Mac](https://the-decoder.com/google-opens-background-computer-use-to-free-gemini-mac-users/) — *The Decoder*, 15/12 20:20 · **4/10** (Ouverture d'usage background, amélioration mineure)
  *Titre original : Google opens background Computer Use to free Gemini Mac users*
  > Google has opened up Computer Use in the free Gemini app for Mac. The AI can fill out web forms or edit photos in the background, leaving your screen and mouse free. The update also adds Apple Mail integration, file creation, and a Windows mini-chat you can open with Alt+G, all a day after OpenAI's 
- [Altus Group Limited lance le connecteur de protocole de contexte de modèle Argus Assist](https://www.marketscreener.com/news/altus-group-limited-launches-argus-assist-model-context-protocol-connector-ce7850dfdb8dff27) — *www.marketscreener.com*, 15/12 17:06 · **4/10** (Connecteur protocole, intérêt limité à niche)
  *Titre original : Altus Group Limited Launches ARGUS Assist Model Context Protocol Connector*
  > Available to ARGUS Intelligence clients, ARGUS Assist MCP is built on Model Context Protocol ? an open standard connecting AI applications with external systems and data. Through ARGUS Assist MCP, ...
- [Liftoff Mobile Inc. lance le serveur de protocole de contexte de modèle Creative Intelligence et GameRefinery](https://www.marketscreener.com/news/liftoff-mobile-inc-launches-creative-intelligence-and-gamerefinery-model-context-protocol-server-ce7850dfdb8df123) — *www.marketscreener.com*, 15/12 17:05 · **4/10** (Serveur protocole, pertinence restreinte)
  *Titre original : Liftoff Mobile Inc. Launches Creative Intelligence and GameRefinery Model Context Protocol Server*
  > Liftoff Mobile, Inc. announced the launch of two enhancements within GameRefinery, its mobile gaming intelligence platform: Creative Intelligence and the GameRefinery Model Context Protocol Server.
- [FXCubic pionnera la connectivité IA dans la technologie de pont de liquidité avec le prochain lancement du serveur MCP](https://finance.yahoo.com/technology/ai/articles/fxcubic-pioneer-ai-connectivity-liquidity-151400818.html) — *TradingView*, 15/12 15:55 · **3/10** (AI connectivity pour liquidité, hors du domaine codage)
  *Titre original : FXCubic to Pioneer AI Connectivity in Liquidity Bridge Technology with Upcoming MCP Server Launch*
  > FXCubic’s dedicated Model Context Protocol (MCP) server is set to pave the way for the next generation of AI-powered brokerages. FXCubic, the leading liquidity bridge and connectivity technology ...

## Évaluations, performances et benchmarks d’agents IA (3)

Cette catégorie compile les études de performance, les benchmarks et les retours d’expérience sur les agents IA : tests de code, coûts de requêtes, échecs d’agents, et études de fiabilité. Elle met en avant les limites observées et les leçons tirées des évaluations récentes.

- [J’ai créé une base de données d’emplois publique que mon agent de code peut réellement lire : puis j’en ai compté le contenu](https://hackernoon.com/i-built-a-public-job-database-my-coding-agent-can-actually-read-then-i-counted-what-was-in-it?source=rss) — *HackerNoon*, 15/12 23:19 · **6/10** (Base de données d'emplois publique, démonstration d'agent)
  *Titre original : I Built a Public Job Database My Coding Agent Can Actually Read: Then I Counted What Was In It*
  > I built OpenJob, a job database AI agents can read, then audited its 33,107 rows. Only ~14,000 are fresh — and the data has opinions.
- [Groundcover veut transformer le débogage de production en expérience multijoueur](https://thenewstack.io/groundcover-ai-agents-observability/) — *The New Stack*, 15/12 19:45 · **5/10** (Débogage multijoueur, concept novateur mais précoce)
  *Titre original : Groundcover wants to make debugging production issues a multiplayer experience*
  > Groundcover co-founder and CEO Shahar Azulay explains how the company's new Investigations product brings engineers and AI agents together using observability to troubleshoot production issues and lay the groundwork for autonomous software operations. The post Groundcover wants to make debugging pro
- [Gemini Decision 2 atteint la première place de l’Artificial Analysis Decision Index](https://news.lavx.hu/article/gemini-decision-2-ties-for-top-spot-on-artificial-analysis-decision-index) — *news.lavx.hu*, 15/12 23:45 · **3/10** (Classement IA, peu de valeur pratique)
  *Titre original : Gemini Decision 2 Ties for Top Spot on Artificial Analysis Decision Index*
  > Google released Gemini Decision 2, a decision model that ties for first place on the Artificial Analysis Decision Index with a score of 79, runs in 120 to 170 ms, and costs $0.10 per 1M input tokens. It accepts text, images, audio, video, and PDFs, and returns probability scores for hundreds of fixe

## Autres articles (8)

- [Anthropic ouvre la bêta des conversations vocales pour les utilisateurs de Claude Code](https://news.google.com/rss/articles/CBMiW0FVX3lxTE9CcHpvSUpBMnRIcmxrREpEbUVzY1VlQzdDSUpVMFlfQ2NpNHZlazgtWUhUWmI3R1g3MDh3MmZ5bWFnanBkTE1UeFR0c1lIUVNFWWpZTGdPLUEwUmM?oc=5) — *www.tokenpost.com*, 15/12 23:52 · **7/10** (Beta voix pour Claude Code, nouveauté concrète pour codeurs)
  *Titre original : Anthropic Opens Beta Voice Conversations for Claude Code Users*
- [J’ai créé plus de 20 pipelines en 3 mois avec des LLM : la conception est devenue la partie difficile](https://towardsdatascience.com/i-built-20-pipelines-in-3-months-with-llms-design-became-the-hard-part/) — *Towards Data Science*, 15/12 13:00 · **6/10** (Retour d'expérience pipelines LLM, guide utile)
  *Titre original : I Built 20+ Pipelines in 3 Months With LLMs. Design Became the Hard Part*
  > How agents, data apps, and automation bots are pulling data scientists toward solution-architect work. The post I Built 20+ Pipelines in 3 Months With LLMs. Design Became the Hard Part appeared first on Towards Data Science .
- [Kyndryl lance un service cybersécurité basé sur Claude pour les systèmes IA](https://itbrief.com.au/story/kyndryl-launches-claude-based-cyber-service-for-ai-systems) — *IT Brief Australia*, 16/12 00:53 · **5/10** (Nouveau service cyber basé sur Claude, pertinent pour sécurité IA)
  *Titre original : Kyndryl launches Claude-based cyber service for AI systems*
  > Only 28% of Australian leaders say their organisations are fully prepared for cyberattacks, as AI adoption outpaces security readiness.
- [GitHub Copilot Fusion réduit de 41 % la consommation énergétique dans les benchmarks de codage](https://blockchain.news/news/github-copilot-fusion-energy-efficiency) — *Blockchain News*, 15/12 16:09 · **5/10** (Redite du gain énergie Fusion, valeur modérée)
  *Titre original : GitHub Copilot Fusion Cuts Energy Use by 41% in Coding Benchmarks*
  > GitHub Copilot Fusion reduces energy consumption by 41% per attempt on Terminal-Bench 4.1, offering efficient coding performance with lower costs.
- [Factory lance une flotte de codeurs IA basés sur des objectifs](https://finance.yahoo.com/video/factory-launches-goal-based-ai-coding-fleet-213515221.html) — *Yahoo Finance UK*, 15/12 22:35 · **4/10** (Fleuve de codage AI, peu de détails techniques)
  *Titre original : Factory launches goal-based AI coding fleet*
  > Factory Co-Founder & CEO Matan Grinberg joins Deirdre Bosa Live to discuss the company's launch of Workstreams, a goal-based orchestrator over fleets of AI coding agents.
- [Ça fonctionne maintenant sur tous les espaces de travail grâce à Coder](https://devops.com/now-it-works-on-everyones-workspace-thanks-to-coder) — *DevOps.com*, 15/12 17:12 · **4/10** (Annonce d'accessibilité, peu de nouveauté technique)
  *Titre original : Now It Works on Everyone’s Workspace Thanks to Coder*
  > Coder showed at Tech Field Day Extra at AWS re:Invent 2026 how template-defined workspaces take development, and AI coding agents, off the laptop.
- [Claude permet de créer des widgets personnalisés sur iOS et Android](https://www.blogdumoderateur.com/claude-permet-creer-widgets-personnalises-ios-android/) — *Blog du Modérateur*, 15/12 10:59 · **4/10** (Widgets personnalisés via Claude, intérêt limité)
  *Titre original : Claude permet de créer des widgets personnalisés sur iOS et Android*
  > Disponible en bêta sur iOS et Android, la fonctionnalité permet de générer des mini-applications qui s'affichent sur l'écran d'accueil du smartphone.
- [WeftCut - Comment déléguer votre montage vidéo à l’IA](https://korben.info/weftcut-monteur-video-agent-mcp.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 15/12 11:24 · **2/10** (Montage vidéo IA, hors focus codage)
  *Titre original : WeftCut - Comment déléguer votre montage vidéo à l'IA*
  > Un logiciel de montage libre qui n'embarque aucun modèle d'IA mais laisse Claude Code ou Codex piloter sa timeline. Leurs modifications se relisent après coup et s'annulent en bloc, à quelques réglages près.

## Vidéos à regarder (10)

- [How approved AI tools can suddenly run shell commands](https://www.youtube.com/watch?v=InTgORBh2bY) — *Agentic Shift*, 15/12 23:19
  > Explique comment les outils IA approuvés peuvent exécuter des commandes shell lorsqu’un agent est connecté à un serveur Model Context Protocol (MCP).
- [Claude Code vs Codex vs Grok Build: Best AI Coding Agent for Stores](https://www.youtube.com/watch?v=4DsLuTxp9pA) — *UltraCart*, 15/12 22:45
  > Compare les performances des agents de codage Claude Code, Codex, Google Antigravity et Grok Build dans la chaîne d’outils gratuite d’UltraCart.
- [MCP vs API: why AI agents need both](https://www.youtube.com/watch?v=MJIpXXAl0BA) — *Anton Putra*, 15/12 18:32
  > Analyse pourquoi les agents IA ont besoin à la fois d’un protocole MCP et d’API, en soulignant les différences d’usage entre les deux.
- [Claude Code connects to free AI providers #AI #AITools #Claude](https://www.youtube.com/watch?v=FpDDZUk1qdM) — *Andrew Shpanchuk | Web3 & AI *, 15/12 18:28
  > Présente Claude Code, un projet open‑source qui se connecte à des fournisseurs d’IA alternatifs pour offrir des solutions gratuites.
- [Claude Code vs Pi on the Same DeepSeek Model](https://www.youtube.com/watch?v=zR0y-f7BUR8) — *ZCODER*, 15/12 18:04
  > Met en scène un duel entre Claude Code et Pi, tous deux exécutés sur le même modèle DeepSeek V4.1 Flash, pour comparer leurs résultats.
- [Claude Code vs Antigravity: Which AI is Faster? #ClaudeCode #AICoding](https://www.youtube.com/watch?v=lL3JCQcwau8) — *Observability Labs*, 15/12 16:00
  > Teste la rapidité de Claude Code versus Antigravity en résolvant le même bug de date dans un service de colis, avec plusieurs exécutions.
- [MCP Explained: One Plug for Every AI Tool](https://www.youtube.com/watch?v=OLw8iNUC2yY) — *AI Architect Academy*, 15/12 15:00
  > Décrit le Model Context Protocol (MCP) comme un connecteur unique qui remplace la multitude d’outils et d’applications IA par une interface standard.
- [AI Agents Explained in 60 Seconds](https://www.youtube.com/watch?v=Zufs38H1Sbo) — *Generative AI Unplugged*, 15/12 14:30
  > Résume en 60 secondes le concept d’agent IA, ses composantes (LLM, outils, boucle) et les critères de fiabilité.
- [MCP vs CLI for AI Agents: 70 Benchmark Runs Tested](https://www.youtube.com/watch?v=lVQn24_XwI0) — *Nerdysics*, 15/12 14:27
  > Présente un benchmark de 70 runs comparant MCP et CLI pour les agents Claude Code, en évaluant le surcoût token, le prix et les modes d’échec.
- [Gemini Agent Is Your NEW Way to Work (Gemini Tasks)](https://www.youtube.com/watch?v=Dr222Xcx1xM) — *Grace Leung*, 15/12 14:00
  > Annonce le nouveau Gemini Agent de Google, qui passe de la simple réponse à l’exécution d’actions concrètes pour l’utilisateur.

## Podcasts à écouter (10)

- [One-Click AI Ad Creative Automation: Open WebUI, n8n and MCP (2025)](https://podcasts.apple.com/us/podcast/one-click-ai-ad-creative-automation-open-webui-n8n/id6844158038?i=1000806212645&uo=4) — *Derek Cheung | AI Agents Automation*, 15/12 20:30
  > Démonstration d'une automatisation d'annonces publicitaires en un clic en combinant Open WebUI, n8n et le modèle MCP.
- [FORGET Loop Engineering. Agentic Engineering is about THIS](https://podcasts.apple.com/us/podcast/forget-loop-engineering-agentic-engineering-is-about-this/id6826126224?i=1000797742018&uo=4) — *IndyDevDan: Building With AI Coding Agents*, 15/12 20:00
  > Discussion sur le concept de FORGET Loop Engineering et l'ingénierie agentique dans le développement d'agents IA.
- [How to Use Claude Code 2.0 (Step-by-Step Tutorial)](https://podcasts.apple.com/us/podcast/how-to-use-claude-code-2-0-step-by-step-tutorial/id6826121800?i=1000806189506&uo=4) — *Leon van Zyl: Build With AI Agents*, 15/12 20:00
  > Tutoriel pas à pas pour utiliser Claude Code 2.0 afin de générer du code assisté par IA.
- [DeepSeek V4 Pro + Hermes Agent: Build n8n Workflows via Chat](https://podcasts.apple.com/us/podcast/deepseek-v4-pro-hermes-agent-build-n8n-workflows-via-chat/id6844158038?i=1000806212510&uo=4) — *Derek Cheung | AI Agents Automation*, 15/12 20:00
  > Présentation de DeepSeek V4 Pro et de l'agent Hermes pour créer des workflows n8n via la conversation avec l'IA.
- [How Vibe Coding Forces Developers to Treat Secret Management as a Separate Discipline — Enforcing Boundaries Between Code and Credentials](https://podcasts.apple.com/us/podcast/how-vibe-coding-forces-developers-to-treat-secret-management/id6845316098?i=1000807699583&uo=4) — *The Vibe Coding Podcast: AI-Assisted Coding, Prompt Engineering, Programming & Artificial Intelligence App Development*, 15/12 19:57
  > Explication de l'importance de séparer la gestion des secrets du code dans les workflows Vibe Coding, avec des bonnes pratiques de sécurisation.
- [Building Transformer Tokenizers (Dhivehi NLP #1)](https://podcasts.apple.com/us/podcast/building-transformer-tokenizers-dhivehi-nlp-1/id6826123216?i=1000801887248&uo=4) — *James Briggs: Building AI Apps and Agents*, 15/12 19:30
  > Construction de tokenizers de transformeurs, illustrée par un projet NLP en langue Dhivehi.
- [6 of Python's Newest and Best Features (3.7-3.9)](https://podcasts.apple.com/us/podcast/6-of-pythons-newest-and-best-features-3-7-3-9/id6826123216?i=1000797740453&uo=4) — *James Briggs: Building AI Apps and Agents*, 15/12 19:00
  > Analyse des nouvelles fonctionnalités de Python 3.7 à 3.9 utiles pour le développement assisté par IA.
- [Who Owns Quality When AI Builds the Software](https://podcasts.apple.com/us/podcast/who-owns-quality-when-ai-builds-the-software/id6800014174?i=1000807657330&uo=4) — *AI-First Engineering Podcast*, 15/12 15:02
  > Réflexion sur la responsabilité de la qualité logicielle lorsqu'une petite équipe utilise l'IA pour livrer 40‑60 changements en production chaque jour.
- [How AI Agents Inherit Each Other’s Mistakes](https://podcasts.apple.com/us/podcast/how-ai-agents-inherit-each-others-mistakes/id1776879655?i=1000807605250&uo=4) — *Chain of Thought | AI Agents, Infrastructure & Engineering*, 15/12 10:00
  > Discussion sur la façon dont les agents IA héritent des erreurs des agents précédents et les implications pour la maintenance des systèmes.
- [Not All Miles Are Created Equal](https://podcasts.apple.com/us/podcast/not-all-miles-are-created-equal/id1502184916?i=1000807606310&uo=4) — *The Road to Autonomy*, 15/12 10:00
  > Entretien sur la fusion de Nexar et Nauto, et sur l'importance des données de conduite réelles pour l'entraînement des modèles d'IA autonomes.

## Écartés comme hors sujet (50)

- [Ransomware Gang Sends Fake IT Workers to Hack Victims in Person](https://dev.to/yagyaraj_sharma_6cd410179/ransomware-gang-sends-fake-it-workers-to-hack-victims-in-person-4cnj) — *dev.to*, 16/12 01:20
  > Ransomware Gang Sends Fake IT Workers to Hack Victims in Person The world of cybersecurity is constantly evolving, and the latest threat from the Silent Ransom Group is a stark reminder of the importance of vigilance. In a disturbing trend, this gang has been sending fake IT workers to law firms' of
- [Commit the Failing Test First](https://dev.to/stephanie_an_2b942840e779/commit-the-failing-test-first-4cmd) — *dev.to*, 16/12 01:15
  > How two people built BrewRoute, a café-crawl app powered by Next.js, Supabase, and Clerk—and made Claude Code's hooks, review skill, and read-only security agent part of the path to a merge. Local coffee clubs often run seasonal café crawls with spreadsheets, static posts, and a raffle someone has t
- [Early Trade Deadline Preview: Passan's Insights on the Top 30 MLB Teams](https://dev.to/yagyaraj_sharma_6cd410179/early-trade-deadline-preview-passans-insights-on-the-top-30-mlb-teams-1b3p) — *dev.to*, 16/12 01:15
  > Early Trade Deadline Preview: Passan's Insights on the Top 30 MLB Teams The 2023 MLB season is just around the corner, and with it, the anticipation of the trade deadline. As teams begin to assess their rosters and identify areas for improvement, the rumor mill is already churning out speculation on
- [NEAR Co-Founder Signs Open Letter Opposing U.S. TRACE Act](https://www.tokenpost.com/news/regulation/76180) — *TOKENPOST*, 16/12 01:12
  > The bill would require platforms to register and verify users who upload or download certain powerful AI models and hacking tools.
- [The New York Times Company amplía su acuerdo con Google para incluir contenido en sus productos de IA](https://www.neoteo.com/es/the-new-york-times-company-amplia-su-acuerdo-con-google-para-incluir-contenido-en-sus-productos-de-ia) — *NeoTeo*, 16/12 01:11
  > The New York Times Company amplió su alianza con Google para incluir contenido licenciado en productos de IA; TheWrap atribuye otros usos a una fuente.
- [Microsoft Benchmark Shows Coding Agents Falter on Internal Analysis](https://www.tokenpost.com/news/technology/76173) — *TOKENPOST*, 16/12 01:11
  > Agents completed 56% of internal analytical tasks, compared with 72.9% on comparable open-source patch-generation work.
- [Tres agencias chinas ayudarían a OpenAI con anuncios de ChatGPT](https://www.neoteo.com/es/tres-agencias-chinas-ayudarian-a-openai-con-anuncios-de-chatgpt) — *NeoTeo*, 16/12 01:08
  > Quartz atribuye a Bloomberg los nombres de tres agencias que ayudarían a empresas chinas a anunciarse en ChatGPT ante usuarios fuera de China continental.
- [Microsoft’s SWE-SessionSift benchmark finds coding agents struggle with internal analysis tasks](https://cryptobriefing.com/microsoft-swe-sessionsift-coding-agents-benchmark/) — *Crypto Briefing*, 16/12 01:06
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [XTEND to Participate in the 29th Annual Needham Growth Conference](https://www.01net.it/xtend-to-participate-in-the-29th-annual-needham-growth-conference/) — *01net*, 16/12 01:05
  > TAMPA, Fla.--(BUSINESS WIRE)--XTEND AI Robotics, Inc. (NYSE: XTND) (“XTEND” or the “Company”), a Physical AI company delivering an integrated stack of software, robotic platforms and manufacturing capabilities for defense, homeland security and other m... L'articolo XTEND to Participate in the 29th 
- [Why AWS and Hex are betting on DuckDB as AI agents drive up query costs](https://thenewstack.io/hex-duckdb-agentic-analytics/) — *The New Stack*, 16/12 01:00
  > Hex CEO and co-founder Barry McCardel explains how an agent-native architecture, DuckDB, and AWS infrastructure are making AI-powered data analytics faster, less expensive and more accessible. The post Why AWS and Hex are betting on DuckDB as AI agents drive up query costs appeared first on The New 
- [OpenAI urges Congress to scrutinize US AI data sales to Chinese firms](https://cryptobriefing.com/openai-congress-ai-data-sales-china/) — *Crypto Briefing*, 16/12 00:59
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Irregular raises $200 million to grow its AI security testing business](https://superpowerdaily.com/posts/irregular-raises-200-million-to-grow-its-ai-security-testing-business) — *Superpower Daily*, 16/12 00:59
  > Greenoaks led the Series B. The startup plans more hiring and computing capacity, while model developers retain control over release decisions.
- [China’s New Gambling Regulation Raises Risks for USDT Sellers, Wallet Developers](https://www.tokenpost.com/news/regulation/76161) — *TOKENPOST*, 16/12 00:58
  > The regulation takes effect Jan. 1, 2027, while legal risks may extend to U-card and VCC payment platforms, prediction-market operators, agents and influencers.
- [¿Son fiables las descargas de Hugging Face?](https://www.neoteo.com/es/son-fiables-las-descargas-de-hugging-face) — *NeoTeo*, 16/12 00:57
  > Hugging Face cuenta solicitudes, no usuarios únicos. Qué implica una bajada de descargas y cómo influyen la caché y las herramientas de carga en las cifras.
- [Google Pauses Mercor Work After Cyberattack](https://www.tokenpost.com/news/technology/76158) — *TOKENPOST*, 16/12 00:48
  > The incident may have affected data tied to Google and OpenAI, while the attack’s full scope remains undisclosed.
- [AI boosts productivity over 20% in exposed US industries since late 2022: Anthropic](https://cryptobriefing.com/ai-boosts-productivity-over-20-in-exposed-us-industries-since-late-2022/) — *Crypto Briefing*, 16/12 00:45
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Google reportedly pauses work with Mercor after cyberattack that may have hit Google and OpenAI](https://cryptobriefing.com/google-pauses-mercor-cyberattack/) — *Crypto Briefing*, 16/12 00:44
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Qualtrics appoints Lou Yeck as chief security officer](https://itbrief.com.au/story/qualtrics-appoints-lou-yeck-as-chief-security-officer) — *IT Brief Australia*, 16/12 00:41
  > The move comes as customers weigh AI tools more heavily on data protection, governance and trust before adopting software for sensitive work.
- [Scientist.com Announces Winners of Its Inaugural Supplier Sustainability Awards](https://www.01net.it/scientist-com-announces-winners-of-its-inaugural-supplier-sustainability-awards/) — *01net*, 16/12 00:41
  > Five suppliers recognized for leadership in carbon reduction, circular science, responsible sourcing, greener labs and sustainability dataSOLANA BEACH, Calif.--(BUSINESS WIRE)--#environmental--Scientist.com, the leading AI-enabled R&D orchestratio... L'articolo Scientist.com Announces Winners of Its
- [Infosys named Forrester leader in infrastructure outsourcing](https://itbrief.com.au/story/infosys-named-forrester-leader-in-infrastructure-outsourcing-dd8b96f0-20b8-4715-b55a-446e2e52ac84) — *IT Brief Australia*, 16/12 00:35
  > The recognition bolsters Infosys's pitch to global enterprises seeking resilient, AI-led infrastructure support as hybrid and multi-cloud operations become harder to manage.
- [Anthropic urges 2027 laws embedding independent evaluators in AI labs](https://news.lavx.hu/article/anthropic-urges-2027-laws-embedding-independent-evaluators-in-ai-labs) — *news.lavx.hu*, 16/12 00:30
  > Anthropic lays out seven principles for laws requiring embedded independent evaluators inside frontier AI companies, with evaluator access matching internal safety staff and government authority to act on catastrophic risk findings.
- [ION signs US data centre trial with Falls Bridge Energy](https://itbrief.com.au/story/ion-signs-us-data-centre-trial-with-falls-bridge-energy) — *IT Brief Australia*, 16/12 00:21
  > The fully funded pilot could help ION prove its video-processing technology in a market where US data centre demand is being squeezed by AI growth.
- [Stanford experts urge AI lab accountability without cutting off cyber defenders](https://superpowerdaily.com/posts/stanford-experts-urge-ai-lab-accountability-without-cutting-off-cyber-defenders) — *Superpower Daily*, 15/12 23:32
  > New interviews outline a policy dilemma: hold developers responsible for harmful agents while preserving reliable access to models that help investigate attacks.
- [OpenAI developer explains how AI built a browser game’s lighting system](https://superpowerdaily.com/posts/openai-developer-explains-how-ai-built-a-browser-game-s-lighting-system) — *Superpower Daily*, 15/12 23:27
  > Thomas Ricouard’s Afterlight walkthrough shows a playable scene taking shape through feedback, with precomputed daylight doing much of the rendering work.
- [AI rewrote legacy code and passed 4,339 tests — but the job wasn’t done](https://thenewstack.io/ai-agents-rust-migration/) — *The New Stack*, 15/12 23:21
  > When autonomous software development company Blitzy rewrote the Linux Bluetooth stack, BlueZ, from C to Rust, 4,339 tests passed without The post AI rewrote legacy code and passed 4,339 tests — but the job wasn’t done appeared first on The New Stack .
- [Perficient Recognized as a Major Contender in Everest Group’s Data & AI (D&AI) Services for Mid-market Enterprises PEAK Matrix® Assessment 2026](https://www.01net.it/perficient-recognized-as-a-major-contender-in-everest-groups-data-ai-dai-services-for-mid-market-enterprises-peak-matrix-assessment-2026/) — *01net*, 15/12 23:05
  > Report recognizes Perficient for modernizing data foundations and scaling AI-driven business outcomes.ST. LOUIS & NEW YORK--(BUSINESS WIRE)--Perficient, the global AI and technology consulting firm, today announced it has been named a Major Contender i... L'articolo Perficient Recognized as a Major 
- [From Static Flows to AI Agents: What Actually Changes in Lifecycle Marketing](https://hackernoon.com/from-static-flows-to-ai-agents-what-actually-changes-in-lifecycle-marketing?source=rss) — *HackerNoon*, 15/12 22:58
  > AI agents replace static lifecycle flows with per-customer decisions at send time. What actually changes for B2C marketing teams.
- [GridStrong Selected for U.S. Department of Energy Initiative to Speed Grid Connections with AI](https://www.01net.it/gridstrong-selected-for-u-s-department-of-energy-initiative-to-speed-grid-connections-with-ai/) — *01net*, 15/12 22:30
  > Built with grid operators, utilities and developers, GridStrong's SI4Ix project has put automated model quality testing into production for data center and power plant interconnection applicationsNEW YORK--(BUSINESS WIRE)--GridStrong, the AI platform ... L'articolo GridStrong Selected for U.S. Depar
- [I spy with my little AI](https://www.theregister.com/ai-and-ml/2026/12/15/i-spy-with-my-little-ai/5316838) — *The Register*, 15/12 22:08
  > Bots are faster and cheaper than private investigators
- [AI-Hulud Worm Reaches 385 Repositories Through Coding-Agent Files](https://news.google.com/rss/articles/CBMiW0FVX3lxTE9IQTcxNGpONnA5UkRkRkFQNzNxX0hlbE9zSlJvQnVKQmhBdkpTUGNfaUJCdGNaQ3FBQUIwczhQaFZTeDZDeWc5UGtNT2lRYTdJcDZYb1VhUjNWaWc?oc=5) — *www.tokenpost.com*, 15/12 21:55
- [How Churchill Downs prepared Paddock PRO for Derby scale on Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/how-churchill-downs-prepared-paddock-pro-for-derby-scale-on-amazon-bedrock/) — *AWS Machine Learning*, 15/12 21:43
  > Churchill Downs prepared Paddock PRO, its agentic AI wagering assistant on Amazon Bedrock, for Kentucky Derby scale. With the AWS Generative AI Innovation Center, the team optimized throttling, prompts, caching, and tool calling, then designed the next version on Amazon Bedrock AgentCore with evalua
- [Anthropic rejects UK Parliament's second request for unredacted AI safety report](https://the-decoder.com/anthropic-rejects-uk-parliaments-second-request-for-unredacted-ai-safety-report/) — *The Decoder*, 15/12 20:56
  > Anthropic has twice refused to give the UK Parliament an unredacted copy of METR's safety report. The company declined even to let lawmakers review it in confidence, offering a meeting instead. METR says the redacted passages cover its most important findings about how much progress Anthropic has ac
- [Companies are using more AI, but the leaders are pulling further ahead, OpenAI says](https://the-decoder.com/companies-are-using-more-ai-but-the-leaders-are-pulling-further-ahead-openai-says/) — *The Decoder*, 15/12 20:27
  > The top 10 percent of companies generate 8.1 times as many output tokens per user as companies in the middle of the pack, up from 4.9 times as many in May, according to OpenAI. AI agents like Codex and Dots are the main drivers: their share of all enterprise AI output rose from 38 percent to 76 perc
- [Oracle AI cloud backlog takes a hit from US chip restrictions](https://www.theregister.com/ai-and-ml/2026/12/15/oracle-ai-cloud-backlog-takes-a-hit-from-us-chip-restrictions/5316690) — *The Register*, 15/12 19:38
  > Contracted revenue falls $26B quarter on quarter, but Big Red says canceled business has already been replaced
- [The judgement bubble](https://openai.com/index/the-judgement-bubble) — *OpenAI*, 15/12 19:00
  > Hemanth Asirvatham and Elliott Mokski explore why the cost of taking advice leaves room for human judgement, even with superintelligent AI.
- [Dynamic Weird Machine Programming](https://openai.com/index/dynamic-weird-machine-programming) — *OpenAI*, 15/12 19:00
  > OpenAI used GPT-6 Cyber and dynamic weird machine programming to assess an NGINX HTTP/2 vulnerability. Some flaws may be more reliably exploitable than previously thought.
- [From ‘Vibe Coding’ to ‘ Fantabulosa’: 20 notable dictionary additions of 2026](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNdDAzOUR0QTgwZFBaNFFnSjNsUDQxTU5VNVBTZnVUa0RhWnM3ZG9aTTRXOEx1cFY0d2FfTWdsNS0tbnJRSy1TTjNwWGwxek5mb1N1dzl2ckN2QTZ0Wk9RZnlCWFM2dzFvTmplOEN2TjA2LXE1aXBWTUFXMHpvdG1vNEZRSTJiR2ZRSzZnY19KVUk2U3BtcEIzSW96dVUxQjhjRUNQaWJXbUIyZw?oc=5) — *igihe*, 15/12 18:31
- [86,000 NYT Readers Preferred AI Prose: 110 Spot-the-AI Writing Quizzes to Test Your Eye](https://hackernoon.com/86000-nyt-readers-preferred-ai-prose-110-spot-the-ai-writing-quizzes-to-test-your-eye?source=rss) — *HackerNoon*, 15/12 18:00
  > In the NYT blind test, 54% of 86,000+ readers preferred AI-written passages. Here are 110 human-or-AI writing quizzes to test your own eye.
- [Pour TikTok, les marques devront créer des rendez-vous plutôt que du buzz en 2027](https://www.blogdumoderateur.com/tiktok-marques-creer-rendez-vous-buzz-2027/) — *Blog du Modérateur*, 15/12 17:15
  > Dans son rapport TikTok Next 2027, la plateforme détaille trois grandes forces et neuf signaux à suivre pour l'année à venir, du retour des séries à épisodes à la bonne utilisation de l’IA.
- [AI agents: be prepared to fail](https://www.theregister.com/ai-and-ml/2026/12/15/sponsored-ai-agents-be-prepared-to-fail/5315802) — *The Register*, 15/12 17:00
  > SPONSORED FEATURE: Getting the business process up and running again takes clear leadership, a coordinated team and a rehearsed recovery plan
- [Ask HN: How do I stop getting dumber](https://simonwillison.net/2026/Dec/15/hn-50906511/) — *Simon Willison*, 15/12 16:58
  > My comment on Ask HN: How do I stop getting dumber — Hacker News. Stay curious. One of the most impactful pieces of programming advice I ever picked up was from Brad Fitzpatrick, who built LiveJournal (and memcached and much more). In an interview in the "Coders at Work" book he said (paraphrasing) 
- [Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) — *Hugging Face*, 15/12 16:47
- [Freebuff Secures $15M to Fund Free AI Coding Tools With Ads](https://news.google.com/rss/articles/CBMiowFBVV95cUxQYnJkZXBFUVM4Z3g1S3lBRHF6ZU1rMWVrSmI1UWdWc09RTkFtdlBkb1RyVGdaZzBOR1BWMUxqQTVWcVI0dUJHcFozSEkwWGVTLTQ3TXJTa2FadllkOWM0aU84c09EeW8xN215ZDFEU2dsaXZ5VUpNUE5FSjMzb21lc2o0Q2Z2OGM5TnRIQ0p1dFRUZFVkdFBfc1gwS2c1R1JncGNn?oc=5) — *Dosya Haber*, 15/12 16:44
- [AI Coding Tools Cut Junior Developer Hiring 40%](https://news.google.com/rss/articles/CBMimwFBVV95cUxPNnJhZEF3Y2ZCcmFVN2kyVWJ2cm1QSHdYMDNGSHhaQjBJcV9xVmZHWXYtMkxhVnRFa1A4T1NFYUhLdnpjR0lIOEtfSnRuRnZTd25zVkFWU1V2ak84YjNxVGpqQm9Mc1hQRGN1NGlrZ2ZoX0ZNUDFqY2l2RHRPenRtWURnc0lUcmszWHNLeWxwVDJWNUpDV2Y3QndKQQ?oc=5) — *Revelio Labs*, 15/12 15:17
- [Backblaze says AI hard disk shortage limits its choice of drives](https://www.theregister.com/storage/2026/12/15/backblaze-says-ai-hard-disk-shortage-limits-its-choice-of-drives/5316684) — *The Register*, 15/12 15:07
  > Hyperscaler appetite for smaller models pushes storage firm toward higher capacities
- [After almost folding, Freebuff gets a second lease on life with $13.3M in funding](https://news.google.com/rss/articles/CBMitwFBVV95cUxOZXJ2QklpT3pwMHVDUHRkaFVxNURKZ25lak9uUFJEMDU5cGhINWhWS2luY3VKTW1ZUjNRUmZ2blNydEV1OW4wOHlkcTRlckJIdW1zeEF0eU5TN3d3aUlMZnViallHQzFjV1ROckdVNzc3dXRhUDFyWktOZnhlWDdCQXE1MFVkNl9sR2I5Wml3bzc3a21zTFo2NmVMa3JYSVFLVzEwcDIxTUo4UFk0dWlxeGljR0ljWEE?oc=5) — *SiliconANGLE*, 15/12 15:00
- [1053: What's Left for Data Scientists After AI Coding Agents? (with Josh Starmer and Luis Serrano)](https://news.google.com/rss/articles/CBMiX0FVX3lxTE9lVGowdk92RjZkZjkySlY1aXRoS0cySG4ySVFxczFCVzFESkU1aEltdi1LaXNfbnlpbC05UXhPQzlaWEtnRHM2aV9BanpSRDJ3YnlaMGhjQkpHYmR2enpR?oc=5) — *finance.biggo.com*, 15/12 13:28
- [Vibe Coding Jobs in Chennai: Companies Hiring AI-Assisted Developers Using ChatGPT, Claude, Gemini and Cursor](https://news.google.com/rss/articles/CBMickFVX3lxTE9vNzV5R1lBSGQtNkZpWGZwbWd5b18yTXU0Tjl1NVBjbG5QRnVvblVLNzA2cVNxRmR0Sk5CZ1NOMlRCWlN2dnpsb2syVHlXZS1uQlJubjVvSElOblgzNGRQbTlPVlhKeTZjTmF6ck5Dem1rQQ?oc=5) — *LiveChennai*, 15/12 12:08
- [AWS Previews Aurora PostgreSQL Integration with S3 Tables](https://www.infoq.com/news/2026/12/postgresql-s3-tables-integration/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 15/12 11:00
  > AWS has introduced a fully managed integration between Amazon Aurora PostgreSQL and Amazon S3 Tables currently in preview. It continuously replicates data from Aurora PostgreSQL to S3 Tables in the open Apache Iceberg format, eliminating the need for developers to build and maintain their own data p
- [Trends, désinformation, IA : les méthodes de la gendarmerie nationale pour communiquer sur les réseaux sociaux](https://www.blogdumoderateur.com/trends-desinformation-ia-methodes-gendarmerie-nationale-communiquer-reseaux-sociaux/) — *Blog du Modérateur*, 15/12 08:50
  > Invité du podcast Follow Back, produit par Swello en partenariat avec BDM, Yann Despres détaille comment la gendarmerie nationale produit ses contenus sociaux en interne et répond aux fake news.
