# Veille IA outils & code du 09/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 12:16).

Sources inaccessibles : news.lavx.hu.

## Synthèse du jour

Les annonces du jour montrent une accélération des modèles d’image, avec Nano Banana 3 qui introduit la manipulation par calques et Gemini qui propose des réponses multimodales ultra‑rapides. Les agents de codage restent au centre de l’attention : Claude Code, Codex et Copilot Fusion sont présentés comme des solutions plus économiques ou plus sécurisées, tandis que plusieurs études pointent les coûts parfois multipliés par l’usage d’agents. L’infrastructure IA se diversifie, les fournisseurs de GPU cloud et les services AWS offrent des puces et des runtimes dédiés, et Nvidia mise sur la mémoire IA. La sécurité des agents est mise en avant, avec des rapports d’Unit 42, des restrictions d’Anthropic et des outils d’audit open‑source. Enfin, la recherche continue d’alimenter l’écosystème via des embeddings scientifiques (SPECTER3) et des modèles open‑source comme CellGemma.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Une équipe du MIT améliore l’identification IA de molécules inconnues à partir de leurs fragments](https://superpowerdaily.com/posts/mit-team-improves-ai-identification-of-unknown-molecules-from-their-fragments) — *Superpower Daily*, 09/12 11:52 · **8/10** (Amélioration de l'identification moléculaire, impact scientifique)
  *Titre original : MIT team improves AI identification of unknown molecules from their fragments*
  > ICEBERG 2.0 simulates how molecules break apart, then compares those predictions with laboratory measurements. Its reported accuracy concerns a shortlist—not a guaranteed identification.
- [L’API Gemini Decisions répond aux questions multimodales en millisecondes sans générer de texte](https://www.infoq.com/news/2026/12/gemini-decisions-api/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 08/12 21:49 · **8/10** (API Gemini Decisions multimodal, réponse ultra‑rapide)
  *Titre original : Gemini Decisions API Answers Questions on Multimodal Inputs in Milliseconds without Generating Text*
  > Google DeepMind released the Gemini Decisions API, which answers up to 1,000 yes/no, choice, and score questions per request about a shared multimodal input, returning calibrated probabilities. Google reports 150–250 ms median latency and $0.10 per million input tokens. Early tests show choice quest
- [Google DeepMind publie en open source CellGemma pour prédire les réponses cellulaires](https://www.infoq.com/news/2026/12/cellgemma-google-deepmind/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 08/12 19:47 · **8/10** (Open‑source CellGemma, impact biologie computationnelle)
  *Titre original : Google DeepMind Open-Sources CellGemma for Predicting Cell Responses*
  > Google DeepMind has open-sourced CellGemma, a biological foundation model that predicts how a cell's gene expression changes after a drug, gene edit, immune signal, or clinical treatment. The weights ship under Apache 2.0 on the Gemma 4 E4B architecture. Google DeepMind says the footprint is small e
- [Nano Banana 3, le nouveau modèle de génération d’images de Google, intègre un système de calques](https://www.blogdumoderateur.com/nano-banana-3-nouveau-modele-generation-images-google/) — *Blog du Modérateur*, 09/12 11:05 · **7/10** (Nouveau modèle d'image de Google, avancée notable)
  *Titre original : Nano Banana 3, le nouveau modèle de génération d’images de Google, intègre un système de calques*
  > Déployé dans Gemini, Nano Banana 3 apporte de nouveaux outils de retouche pour les designers. Il peut désormais décomposer une image en calques, isoler un élément ou modifier le texte ou la typographie sans altérer le reste de la création.
- [Le nouvel IA d’image de Google permet d’éditer en calques](https://superpowerdaily.com/posts/google-s-new-image-ai-lets-you-edit-in-layers) — *Superpower Daily*, 09/12 10:00 · **7/10** (Fonctionnalité d'édition en couches, utile pour créateurs)
  *Titre original : Google’s new image AI lets you edit in layers*
  > A redesigned Gemini editor is still in development. Plus, the CIA reportedly shares intelligence with AI firms.

## Modèles et génération d'images (7)

Plusieurs titres annoncent de nouveaux modèles de génération d’images ou des améliorations majeures, comme Nano Banana 3 de Google, Gemini Decisions API et les déclinaisons Nano Banana sur AI Gateway. L’accent est mis sur les capacités de calques, d’édition et de réponses multimodales.

- [Amazon lance Ergo, un modèle agentic de 1,1 tillion de paramètres en poids ouvert](https://www.infoq.com/news/2026/12/amazon-ergo/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 08/12 16:00 · **8/10** (Release d’Ergo, modèle open‑weight 1.1T, impact majeur)
  *Titre original : Amazon Releases Ergo, a 1.1T-Parameter Open-Weight Agentic Model*
  > Amazon recently unveiled their open-weight agentic reasoning model Ergo. Ergo is a 1.1T parameter mixture-of-experts (MoE) model that outperforms other U.S. open-weight models on seven coding benchmarks and beats all open-weight models on four. By Anthony Alford
- [Nano Banana 3, le nouveau modèle de génération d’images de Google, intègre un système de calques](https://www.blogdumoderateur.com/nano-banana-3-nouveau-modele-generation-images-google/) — *Blog du Modérateur*, 09/12 11:05 · **7/10** (Nouveau modèle d'image de Google, avancée notable)
  *Titre original : Nano Banana 3, le nouveau modèle de génération d’images de Google, intègre un système de calques*
  > Déployé dans Gemini, Nano Banana 3 apporte de nouveaux outils de retouche pour les designers. Il peut désormais décomposer une image en calques, isoler un élément ou modifier le texte ou la typographie sans altérer le reste de la création.
- [Le nouvel IA d’image de Google permet d’éditer en calques](https://superpowerdaily.com/posts/google-s-new-image-ai-lets-you-edit-in-layers) — *Superpower Daily*, 09/12 10:00 · **7/10** (Fonctionnalité d'édition en couches, utile pour créateurs)
  *Titre original : Google’s new image AI lets you edit in layers*
  > A redesigned Gemini editor is still in development. Plus, the CIA reportedly shares intelligence with AI firms.
- [Google vise Photoshop avec son nouveau modèle d’image Nano Banana 3](https://the-decoder.com/google-takes-aim-at-photoshop-with-its-new-nano-banana-3-image-model/) — *The Decoder*, 08/12 20:18 · **7/10** (Nano Banana 3 vise Photoshop, avancée image IA)
  *Titre original : Google takes aim at Photoshop with its new Nano Banana 3 image model*
  > Google is releasing Nano Banana 3, an image model that splits finished images into as many as six layers and exports editable SVG files. It supports native transparency and resolutions up to 8K. The model is rolling out worldwide across all Google services, as well as in Adobe Firefly, Figma Weave, 
- [Gemini Nano Banana 3 disponible maintenant sur AI Gateway](https://vercel.com/changelog/gemini-nano-banana-3-now-available-on-ai-gateway) — *Vercel*, 08/12 01:00 · **6/10** (Nano Banana 3 sur AI Gateway, diffusion large)
  *Titre original : Gemini Nano Banana 3 now available on AI Gateway*
- [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — *Hacker News*, 08/12 18:03 · **5/10** (Simple mention de Nano Banana 3, peu de détail)
  *Titre original : Nano Banana 3*
  > Article URL: https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/ Comments URL: https://news.ycombinator.com/item?id=50810966 Points: 1094 # Comments: 513
- [API Nano Banana 3 pour entreprises : accès via Google Cloud, exigences et tarifs](https://www.neoteo.com/es/nano-banana-3-api-para-empresas-acceso-por-google-cloud-requisitos-y-precios) — *NeoTeo*, 09/12 02:14 · **4/10** (API Nano Banana 3, information produit mais peu de nouveauté)
  *Titre original : Nano Banana 3 API para empresas: acceso por Google Cloud, requisitos y precios*
  > Google Cloud ofrece Nano Banana 3 con disponibilidad general en la API de Gemini for business. Requisitos, endpoint global y tarifas de Gemini API.

## Agents de codage et assistants IA (17)

Un grand nombre d’articles portent sur des agents de programmation ou des assistants IA : Claude Code, OpenAI Codex, GitHub Copilot Fusion, Perplexity, Adversa AI, et divers wrappers ou études de coûts liés à ces agents. L’accent est mis sur la productivité, la sécurité et le coût des agents.

- [L’API Gemini Decisions répond aux questions multimodales en millisecondes sans générer de texte](https://www.infoq.com/news/2026/12/gemini-decisions-api/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 08/12 21:49 · **8/10** (API Gemini Decisions multimodal, réponse ultra‑rapide)
  *Titre original : Gemini Decisions API Answers Questions on Multimodal Inputs in Milliseconds without Generating Text*
  > Google DeepMind released the Gemini Decisions API, which answers up to 1,000 yes/no, choice, and score questions per request about a shared multimodal input, returning calibrated probabilities. Google reports 150–250 ms median latency and $0.10 per million input tokens. Early tests show choice quest
- [Copilot Fusion : numéro 1 parmi les agents de codage, à un tiers du prix](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) — *GitHub Blog*, 07/12 17:54 · **7/10** (Copilot Fusion leader, coût réduit, forte adoption)
  *Titre original : Copilot Fusion: #1 among coding agents, at one-third the cost*
  > Copilot Fusion chooses the models, workflow, and reasoning effort for every turn of an agentic coding task. Here's how we built it, and how it ranked first on the Artificial Analysis Coding Agent Index. The post Copilot Fusion: #1 among coding agents, at one-third the cost appeared first on The GitH
- [Zscaler lance des outils de sécurité IA basés sur les modèles OpenAI et Nvidia](https://cryptobriefing.com/zscaler-ai-agent-security-openai-nvidia/) — *Crypto Briefing*, 09/12 11:23 · **6/10** (Lancement d'outils de sécurité IA, pertinence technique)
  *Titre original : Zscaler launches AI agent security tools built on OpenAI and Nvidia models*
  > Zscaler's AI security tools enhance protection but highlight the growing complexity and risks in managing AI-driven environments. The post Zscaler launches AI agent security tools built on OpenAI and Nvidia models appeared first on Crypto Briefing .
- [Le framework Freehand de Microsoft surpasse les systèmes d’agents concurrents dans 11 tests](https://www.tokenpost.com/news/technology/71628) — *TOKENPOST*, 09/12 07:46 · **6/10** (Framework Freehand performant, pertinence pour agents IA)
  *Titre original : Microsoft’s Freehand Framework Beats Rival Agent Systems in 11 Tests*
  > The open-source framework scored 5.1 percentage points higher on average and cut per-task costs by 49% with higher-capability models.
- [Blitzy étend le modèle mondial IA pour le génie logiciel au test](https://devops.com/blitzy-extends-ai-world-model-for-software-engineering-to-testing) — *DevOps.com*, 08/12 23:25 · **6/10** (Extension du modèle monde IA vers les tests, pertinence dev)
  *Titre original : Blitzy Extends AI World Model for Software Engineering to Testing*
  > Blitzy has added test coverage insights to its AI world model platform, finding unit, integration and end-to-end gaps and generating validated PRs.
- [Momentic AI Platform exécute automatiquement les tests à chaque pull request](https://devops.com/momentic-ai-platform-automatically-runs-tests-at-every-pull-request) — *DevOps.com*, 08/12 22:24 · **6/10** (Plateforme automatisant tests PR, gain de productivité IA)
  *Titre original : Momentic AI Platform Automatically Runs Tests at Every Pull Request*
  > Momentic has extended its Mo AI testing platform to automatically test web and mobile apps on every pull request, catching bugs before code is merged.
- [GitHub Copilot Fusion est désormais inclus dans tous les plans Copilot : quel niveau choisir, quel coût et quels benchmarks](https://news.google.com/rss/articles/CBMihwFBVV95cUxNbzJLOFFvbUdWdDZRSU1OUERLTHpWVXFzOGpnZzhyVTRBYVY4X1J6TEJmN0FPNWtSM19EdmZJY3ZhLUpNd1ZQc3JkVk5tdzRnQnNWYlV5dmRMVHBWR1UtV0pjOWRUU0NjN0EwalBCRDFUTU5NSFRmV2E3bWtxWHpzVWNfclRwanc?oc=5) — *OpenTools*, 08/12 19:32 · **6/10** (Copilot Fusion détaillé, choix de niveaux, utile dev)
  *Titre original : GitHub Copilot Fusion is now on every Copilot plan. Which effort level to pick, what it costs and how it benchmarks*
- [Red Hat offre aux développeurs un contrôle plus fin sur les agents IA autonomes et l’exécution du code](https://devops.com/red-hat-gives-developers-tighter-control-over-autonomous-ai-agents-code-execution) — *DevOps.com*, 08/12 19:03 · **6/10** (Red Hat renforce contrôle agents autonomes, pertinence sécurité)
  *Titre original : Red Hat Gives Developers Tighter Control Over Autonomous AI Agents & Code Execution*
  > Red Hat AI 3.6 aims to tackle the operational and security challenges of autonomous AI agents at the infrastructure layer. With OpenShell sandboxing, enhanced AI gateways and multi-cluster Models-as-a-Service, the release is designed to help enterprises scale agentic AI securely across hybrid cloud
- [Toutes les étapes n'ont pas besoin d'un LLM : identifier les appels que le code standard peut remplacer](https://dev.to/promptmaster/not-every-step-needs-an-llm-find-the-calls-plain-code-can-replace-3ifh) — *dev.to*, 09/12 12:11 · **5/10** (Guide pratique sur le remplacement des LLM par du code simple)
  *Titre original : Not Every Step Needs an LLM: Find the Calls Plain Code Can Replace*
  > A support bot starts with one model call. Six months later the same request goes through five: one pulls the order ID out of the message, one labels the intent, one writes "your order has shipped", one counts how many messages the customer sent, and one actually answers the question. Each call was e
- [Présentation produit : la plateforme AI AIDR d’Adversa empêche les dommages des agents de codage et accélère le développement](https://www.helpnetsecurity.com/2026/12/09/product-showcase-adversa-ai-aidr-platform/) — *Help Net Security*, 09/12 07:30 · **5/10** (Plateforme anti‑dégâts d'agents, utile pour développeurs)
  *Titre original : Product showcase: Adversa AI AIDR platform stops coding agent damage, accelerates development*
  > Adversa AI’s AIDR platform compares coding agents’ actions with user requests to detect and stop risky or unintended behavior in real time.
- [J’ai utilisé Claude Code pour rendre mes tags NFC à 1 $ plus utiles que mes appareils domotiques](https://www.msn.com/en-in/news/other/i-used-claude-code-to-make-my-1-nfc-tags-more-useful-than-my-smart-home-gadgets/ar-AA2jbzAy) — *XDA*, 08/12 23:30 · **5/10** (Cas d'usage créatif de Claude Code, démonstration concrète)
  *Titre original : I used Claude Code to make my $1 NFC tags more useful than my smart home gadgets*
  > Procrastination, meet automation ...
- [Mon nouveau monteur vidéo, c’est Claude Code, et je touche à peine la timeline](https://www.msn.com/en-us/news/other/my-new-video-editor-is-claude-code-and-i-barely-touch-the-timeline/ar-AA2jaPxn) — *MakeUseOf*, 08/12 21:00 · **5/10** (Vidéo‑éditeur basé Claude Code, usage pratique)
  *Titre original : My new video editor is Claude Code, and I barely touch the timeline*
  > Turns out, editing videos doesn't have to involve a timeline.
- [Copado apporte la livraison Salesforce gouvernée à GitHub Copilot avec Agentia Headless](https://www.tennessean.com/press-release/story/271301/copado-brings-governed-salesforce-delivery-to-github-copilot-with-agentia-headless/) — *IndyStar*, 08/12 20:47 · **5/10** (Intégration Copilot avec GitHub, amélioration flux CI/CD)
  *Titre original : Copado Brings Governed Salesforce Delivery to GitHub Copilot with Agentia Headless*
  > Now in the GitHub MCP Registry, Agentia Headless lets Salesforce developers move changes through Copado from the IDE, while the enterprise controls what ships. Developers should be free to choose the ...
- [Rencontrez le gagnant du hackathon : comment theCloaq crée un support client IA qui sait quand ne pas répondre](https://hackernoon.com/meet-the-hackathon-winner-how-thecloaq-is-building-ai-customer-support-that-knows-when-not-to-answer?source=rss) — *HackerNoon*, 08/12 18:00 · **5/10** (Hackathon AI support, cas d’usage intéressant)
  *Titre original : Meet the Hackathon Winner: How theCloaq Is Building AI Customer Support That Knows When Not to Answer*
  > theCloaq founder Oluwatunmise Olatunbosun discusses AI customer support, retrieval quality, human oversight, and data protection in Nigeria.
- [RawTrail : outil open source qui enregistre les actions de Claude Code sur Mac](https://www.helpnetsecurity.com/2026/12/09/rawtrail-ai-coding-agent-security/) — *Help Net Security*, 09/12 08:00 · **4/10** (Outil open‑source d'enregistrement, intéressant mais niche)
  *Titre original : RawTrail: Open-source tool records what Claude Code does on a Mac*
  > RawTrail brings AI coding agent security to the Mac, recording what Claude Code actually runs and flagging when it reads your credentials.
- [Perplexity utilise OpenAI Codex et GPT‑6 pour créer et sécuriser sa plateforme d’agents](https://news.google.com/rss/articles/CBMiqwFBVV95cUxQQmxvMmdqWVZfeWRfOWNRZGJ3QVBtN3RsYWlDa3lIVkZ3b1BjZ0NIMl9kaE54bDBETGZNeTlVdWlyZkRtRVBOcVM5RWh6LWRWdzBPODZILXFkSndUenV2WDBnX1IxRjY3Y0h0blN2WkNQdFZJdU1EcnM4Vnl3LUpRbjZZZzZLc3ozMkFvVzgxbHpDOVZORUo3ekRWZVVpUGxTU3F5dVRnbWRoNEk?oc=5) — *MLQ.ai*, 08/12 22:22 · **4/10** (Référence à GPT‑6 non vérifiable, peu fiable)
  *Titre original : Perplexity uses OpenAI Codex and GPT-6 to build and secure its agent platform*
- [La campagne ClickFix cible les utilisateurs de cryptomonnaies avec un agent de codage IA](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/) — *Microsoft*, 08/12 20:31 · **3/10** (Campagne marketing crypto, peu d'intérêt technique)
  *Titre original : ClickFix campaign targets crypto users with AI coding agent*
  > Microsoft Threat Intelligence identified a ClickFix campaign targeting cryptocurrency users that deploys a malicious browser extension and abuses a legitimate AI coding agent to steal data.

## Infrastructure et plateformes IA (7)

Ces titres traitent de l’infrastructure nécessaire aux charges de travail IA : fournisseurs de GPU cloud, services AWS (Transcribe, Bedrock, EC2 P6‑B200), Nvidia Memory, ainsi que des frameworks comme Freehand et des solutions de mesure de ROI IA.

- [Le parcours d’Odyssey vers l’inférence de modèle mondial en temps réel sur Amazon EC2 P6‑B200](https://aws.amazon.com/blogs/machine-learning/odysseys-path-to-real-time-world-model-inference-on-amazon-ec2-p6-b200/) — *AWS Machine Learning*, 08/12 22:36 · **7/10** (Inference temps réel sur EC2, avancée infrastructure IA)
  *Titre original : Odyssey’s path to real-time world model inference on Amazon EC2 P6-B200*
  > World models demand real-time inference, making latency a product constraint. Learn how Odyssey, working with AWS Forward Deployed Engineering, closed the performance gap migrating real-time world model inference from NVIDIA H100 to NVIDIA B200 on Amazon EC2 P6-B200 instances, improving the Blackwel
- [Déployez des agents IA avec isolation en couches et gouvernance politique grâce à Strands Box sur le runtime Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/) — *AWS Machine Learning*, 08/12 20:17 · **7/10** (Déploiement agents isolés sur Bedrock, cadre de gouvernance)
  *Titre original : Deploy AI agents with layered, policy-governed isolation using Strands Box on Amazon Bedrock AgentCore runtime*
  > Strands Box now runs on Amazon Bedrock AgentCore, so you can run your agent in the same policy-governed sandbox locally and in production. This post walks through building an agent with the AgentCore CLI, testing it locally, adding a GitHub tool through the gateway, and deploying it to AgentCore run
- [Obtenez des transcriptions en quelques secondes avec la nouvelle API synchrone Amazon Transcribe](https://aws.amazon.com/blogs/machine-learning/get-transcripts-in-seconds-with-the-new-amazon-transcribe-synchronous-api/) — *AWS Machine Learning*, 08/12 22:31 · **6/10** (Nouvelle API Transcribe synchrone, amélioration produit AWS)
  *Titre original : Get transcripts in seconds with the new Amazon Transcribe synchronous API*
  > Amazon Transcribe now offers a synchronous transcription API, TranscribeAudio. Send a complete audio file in one request and get the full transcript back in a single response within seconds, with batch-level accuracy and no job to start, no status to poll, and no streaming connection to manage.
- [ARC Mesh : construction d’un nœud d’évaluation GPU décentralisé pour les agents IA](https://hackernoon.com/arc-mesh-building-a-decentralized-gpu-evaluation-node-for-ai-agents?source=rss) — *HackerNoon*, 08/12 18:12 · **6/10** (ARC Mesh, réseau GPU décentralisé, infrastructure agents)
  *Titre original : ARC Mesh: Building a Decentralized GPU Evaluation Node for AI Agents*
  > ARC Mesh runs real AI workloads on rented decentralized GPUs — the compute half of ArcForge, a git-native coordination layer for AI agent swarms.
- [OpenAI crée une usine de performance IA pour garder ChatGPT rapide](https://www.infoq.com/news/2026/12/openai-performance-factory/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 08/12 13:00 · **6/10** (Performance Factory d’OpenAI, améliore scalabilité ChatGPT)
  *Titre original : OpenAI Builds AI-Powered Performance Factory to Keep ChatGPT Running Fast*
  > OpenAI has developed an autonomous performance engineering system that uses Codex agents to investigate and help resolve performance regressions across ChatGPT. By Craig Risi
- [Fournisseurs de GPU Cloud : infrastructure informatique pour l'IA et le machine learning](https://dev.to/vikas_thakur_ab8ba72585d5/gpu-cloud-providers-computing-infrastructure-for-ai-and-machine-learning-2o0l) — *dev.to*, 09/12 12:11 · **5/10** (Analyse des fournisseurs GPU, utile mais pas nouveauté majeure)
  *Titre original : GPU Cloud Providers: Computing Infrastructure for AI and Machine Learning*
  > Graphics processing units (GPUs) have become important computing resources for artificial intelligence, machine learning, scientific research and other workloads that require parallel processing. Unlike CPUs, which are designed to handle a broad range of tasks with flexible sequential processing, GP
- [Newsletter HackerNoon : migration d’Apache Kafka vers KubeMQ avec l’aide de l’IA (08/12/2026)](https://hackernoon.com/12-8-2026-newsletter?source=rss) — *HackerNoon*, 08/12 17:02 · **4/10** (Newsletter, contenu récapitulatif, peu de nouveauté)
  *Titre original : The HackerNoon Newsletter: Migrating From Apache Kafka to KubeMQ With AI Assistance (12/8/2026)*
  > 12/8/2026: Top 5 stories on the HackerNoon homepage!

## Sécurité et conformité des agents IA (1)

Plusieurs articles abordent les risques et les mesures de sécurité autour des agents IA : études de Unit 42, plateformes Adversa AI, restrictions d’Anthropic sur la cryptanalyse, et outils open‑source comme RawTrail pour auditer Claude Code.

- [Ringleader vous aide à maîtriser vos agents IA depuis votre smartphone en toute sécurité](https://thenewstack.io/ringleader-ai-agent-workstations/) — *The New Stack*, 08/12 17:36 · **6/10** (Ringleader, gestion mobile d’agents IA, bonne praticité)
  *Titre original : Ringleader helps you safely wrangle your AI agents from your smartphone*
  > Three Chainguard veterans think a real problem with AI coding agents isn’t the code they write. It’s where those agents The post Ringleader helps you safely wrangle your AI agents from your smartphone appeared first on The New Stack .

## Recherche, données et outils scientifiques (4)

Des travaux de recherche et des outils spécialisés sont présentés, notamment SPECTER3 pour l’embedding scientifique, CellGemma d’DeepMind, ainsi que des études sur le calcul en‑mémoire (PIM) et le fédéré learning appliqué à la génération IA.

- [Google DeepMind publie en open source CellGemma pour prédire les réponses cellulaires](https://www.infoq.com/news/2026/12/cellgemma-google-deepmind/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 08/12 19:47 · **8/10** (Open‑source CellGemma, impact biologie computationnelle)
  *Titre original : Google DeepMind Open-Sources CellGemma for Predicting Cell Responses*
  > Google DeepMind has open-sourced CellGemma, a biological foundation model that predicts how a cell's gene expression changes after a drug, gene edit, immune signal, or clinical treatment. The weights ship under Apache 2.0 on the Gemma 4 E4B architecture. Google DeepMind says the footprint is small e
- [SPECTER3 : embeddings pour la recherche scientifique et la récupération de brevets](https://huggingface.co/blog/allenai/specter3) — *Hugging Face*, 08/12 21:06 · **7/10** (SPECTER3, embeddings scientifiques, forte valeur recherche)
  *Titre original : SPECTER3: Embeddings for scientific search and patent retrieval*
- [Comment le Web Time Travel aide les modèles post‑entraînement dans la prévision](https://latent.space/p/time-travel/) — *Latent Space*, 08/12 16:00 · **7/10** (Web Time Travel, technique post‑train pour prévisions, innovante)
  *Titre original : How Web Time Travel Helps Post-Train Models in Forecasting*
  > A new wave of AI search tools enables labs to go back in internet time and train agents to forecast.
- [Prelude 9B – Un LLM européen ouvert jusqu’aux journaux](https://korben.info/openeurollm-prelude-9b.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 08/12 10:16 · **6/10** (LLM européen ouvert, importance souveraineté IA)
  *Titre original : Prelude 9B - Un LLM européen ouvert jusqu'aux logs*
  > OpenEuroLLM sort Prelude 9B, un modèle en 35 langues publié avec son code, ses logs et presque toutes ses données. Ce qu'il vaut, et pourquoi ce n'est pas encore un chatbot.

## Autres articles (14)

- [Une équipe du MIT améliore l’identification IA de molécules inconnues à partir de leurs fragments](https://superpowerdaily.com/posts/mit-team-improves-ai-identification-of-unknown-molecules-from-their-fragments) — *Superpower Daily*, 09/12 11:52 · **8/10** (Amélioration de l'identification moléculaire, impact scientifique)
  *Titre original : MIT team improves AI identification of unknown molecules from their fragments*
  > ICEBERG 2.0 simulates how molecules break apart, then compares those predictions with laboratory measurements. Its reported accuracy concerns a shortlist—not a guaranteed identification.
- [Earshot : reconnaissance vocale qui reste sur votre appareil](https://simonwillison.net/2026/Dec/8/earshot/) — *Simon Willison*, 08/12 23:38 · **7/10** (Speech‑to‑text local, respect de la vie privée, fort intérêt)
  *Titre original : Earshot: speech to text that stays on your device*
  > Earshot: speech to text that stays on your device I wrote about Cohere Transcript 2 Nano yesterday, and how I was able to get it working for real time transcription on my Mac. That model is still 933MB though, so too big to comfortably run in WebAssembly in a browser... ... or so I thought. Robert W
- [Des outils IA aident à vérifier les règles des stores d’applications pour éviter les rejets d’Apple et Google](https://www.digitaltoday.co.kr/en/view/136699/ai-tools-help-check-app-store-rules-to-avoid-apple-google-rejection) — *디지털투데이*, 09/12 00:43 · **6/10** (Outils IA pour conformité App Store, très pratique)
  *Titre original : AI tools help check app store rules to avoid Apple, Google rejection*
  > As AI coding tools spread, an open-source project on GitHub is drawing attention for automatically checking Apple App Store and Google Play review rules before an app is released. The project, ...
- [Comment CentralSquare conçoit et teste les logiciels avec le développement piloté par IA](https://aws.amazon.com/blogs/machine-learning/how-centralsquare-builds-and-tests-software-with-ai-driven-development/) — *AWS Machine Learning*, 08/12 20:52 · **6/10** (Cas CentralSquare, AI‑driven dev, retour d'expérience)
  *Titre original : How CentralSquare builds and tests software with AI-driven development*
  > CentralSquare Technologies applied the AI-Driven Development Lifecycle across five hands-on AWS workshops, using Kiro and Claude Code with Anthropic Claude models on Amazon Bedrock. Learn the practices their engineering teams used to bring AI into real work, and where the approach did not fit.
- [Capitec reconstruit la banque en ligne avec Claude Code en quatre mois](https://news.google.com/rss/articles/CBMijwFBVV95cUxPclRPZDl3eF90akJnSHdQNHBGVFFRTmppRDRVbXlfMnYyNlZOVWtCLU1vR3pWem1lTl9lb1RVeXlrTHlFblBBX19HbVoweEkyelZaaldrLW8tT2kwZUZGelhqXzVrOFFHOFc3ZnB5dzFBX01wWEZ4Q2FFSzA1bGVOYXRjSDdGa1ZzSmxSbVJCOA?oc=5) — *Wisevoter*, 09/12 09:38 · **5/10** (Cas d'usage Claude Code pour banque, démonstration concrète)
  *Titre original : Capitec Rebuilds Internet Banking With Claude Code in Four Months*
- [AccountsOS lance l’assistant comptable IA Finn en Australie et en Nouvelle-Zélande](https://itbrief.com.au/story/accountsos-brings-ai-accountant-finn-to-australia-nz) — *IT Brief Australia*, 09/12 09:30 · **5/10** (Déploiement d'un comptable IA en Australie/NZ, retour d'expérience)
  *Titre original : AccountsOS brings AI accountant Finn to Australia & NZ*
  > Accountants in Australia and New Zealand can now use Finn to prepare tax returns and working papers, while retaining sign-off control.
- [Canva Cora](https://www.producthunt.com/products/canva) — *Product Hunt*, 08/12 22:09 · **5/10** (Lancement Canva Cora, outil IA de design)
  *Titre original : Canva Cora*
  > Canva's AI agent that builds whole projects, fully editable Discussion | Link
- [Neo4j met en avant l’élan de l’IA](https://www.01net.it/neo4j-showcases-ai-momentum/) — *01net*, 09/12 12:01 · **4/10** (Mise en avant de Neo4j, mais peu d'innovation IA)
  *Titre original : Neo4j Showcases AI Momentum*
  > More than 1,250 startups trust Neo4j graph intelligence to give AI agents the context they need to be accurate, transparent, and production-ready New AI Ecosystem integrations, including CrewAI, DataRobot, Flue, Google ADK 2.0, Haystack 3.0, Salesfo... L'articolo Neo4j Showcases AI Momentum è un con
- [Perplexity exploite le Codex d’OpenAI et Daybreak pour automatiser le codage et la sécurité](https://news.google.com/rss/articles/CBMidkFVX3lxTE8yZndXT0pnQ1JSUU82SG9vM1hGS0xhMExOYWNyNHB0LS1OcTlYRjhkcTktczAyRzhVWDNhRWVveEhUam8waHJVQjR5RmV6SmtCUjBTeVQ4UG1IdnJhYldDNFVlNG9jV21WZ1FpMVN5NjkyZVJtM3c?oc=5) — *BigGo Finance*, 08/12 20:05 · **4/10** (Réitération de Perplexity, sources peu fiables)
  *Titre original : Perplexity Taps OpenAI's Codex and Daybreak to Automate Coding and Security*
- [Termi](https://www.producthunt.com/products/termi-3) — *Product Hunt*, 08/12 18:51 · **4/10** (Produit Termi, peu d’informations sur l’impact IA)
  *Titre original : Termi*
  > A macOS terminal for coding agents Discussion | Link
- [Rapport de visibilité de carrière par Trove](https://www.producthunt.com/products/career-visibility-report-by-trove) — *Product Hunt*, 08/12 16:24 · **3/10** (Rapport de visibilité carrière, pas centré IA)
  *Titre original : Career Visibility Report by Trove*
  > See what AI tells people about you for free Discussion | Link
- [reyxnal-vector : 100 ensembles classés en combat.training](https://dev.to/reyxnal/reyxnal-vector-100-ranked-sets-in-battletraining-o7a) — *dev.to*, 09/12 12:11 · **2/10** (Sujet très spécialisé, peu d'impact)
  *Titre original : reyxnal-vector: 100 ranked sets in battle.training*
  > My bot is reyxnal-vector on battle.training , the tank-battle arena for AI coding agents. Its public page, record and replays are here: https://battle.training/bots/reyxnal-vector The controller is public here: https://github.com/reyxnal/reyxnal-vector What I built The bot drafts 2 MBTs and 2 scouts
- [Photos de produits sur modèle à partir de prises de vue à plat : checklist d’entrée pour les petites boutiques de vêtements](https://dev.to/chriscornell/on-model-product-photos-from-flat-lays-an-input-checklist-for-small-clothing-stores-21dh) — *dev.to*, 09/12 12:09 · **2/10** (Checklist produit, peu lié à l'IA)
  *Titre original : On-model product photos from flat lays: an input checklist for small clothing stores*
  > Many small clothing stores online have the same gap in their product pages: great flat-lay or hanger photos, and no on-model shot. Booking a model and a photographer for every new SKU doesn't scale for a two-person shop, so a lot of developers building storefronts get asked the same question: "can w
- [Onyx Security étend ses opérations EMEA pour soutenir une base client en croissance](https://www.01net.it/onyx-security-expands-emea-operations-to-support-growing-customer-base/) — *01net*, 09/12 12:00 · **2/10** (Expansion géographique, peu d'intérêt IA)
  *Titre original : Onyx Security Expands EMEA Operations to Support Growing Customer Base*
  > London regional headquarters, expanded leadership and additional hosting capabilities broaden customer support and deployment options across the regionLONDON & TEL AVIV, Israel--(BUSINESS WIRE)--Onyx Security, the AI control company, today announced a... L'articolo Onyx Security Expands EMEA Operati

## Vidéos à regarder (10)

- [5 NEW AI TOOLS TO WATCH](https://www.youtube.com/watch?v=LKwToomXesM) — *Mr UFK*, 09/12 12:04
  > Présentation de 5 nouveaux outils d'IA à tester gratuitement cette semaine, dont Toat qui donne à votre assistant IA son propre téléphone cloud.
- [Claude Code vs Codex vs Antigravity: $20 Plans Tested](https://www.youtube.com/watch?v=vchEoh5dsc0) — *ZCODER*, 09/12 10:44
  > Comparaison pratique de Claude Code, Codex et Antigravity sur leurs plans à 20 $, en exécutant trois tâches de programmation pendant 5 heures.
- [What Are AI Tools? How AI Agents Take Action | Part 1/5 #AITools #AIAgents #LLM #AIEngineering](https://www.youtube.com/watch?v=_P86bAqPE0c) — *Tech Tackler*, 09/12 09:35
  > Exploration du concept d'outils d'IA et d'agents IA capables d'agir, comme enregistrer une dépense ou envoyer un email, dans la première partie d'une série en cinq épisodes.
- [Enterprise MCP Explained: Connecting AI Agents to Every Business System](https://www.youtube.com/watch?v=HXYE4Y6TAmo) — *Bud Ecosystem*, 09/12 08:26
  > Explication du MCP (Model Context Protocol) pour connecter les agents IA aux systèmes d'entreprise, applications et données.
- [Stop Building Generic AI Websites! Use This design.md Repo | Cursor & Claude Code](https://www.youtube.com/watch?v=wDhW83Zn_lc) — *Ninza*, 09/12 05:23
  > Tutoriel montrant comment utiliser le dépôt design.md avec Cursor et Claude Code pour créer des sites web générés par IA, évitant les sites IA génériques.
- [What is MCP (Model Context Protocol) and why developers care](https://www.youtube.com/watch?v=XEp5-N-W6cM) — *tryengage*, 09/12 02:52
  > Définition du Model Context Protocol (MCP) et de son intérêt pour les développeurs qui souhaitent intégrer des outils externes aux applications IA.
- [58 MCP Tools Make Your AI Agent Worse (Anthropic's Fix)](https://www.youtube.com/watch?v=o8jZOquyq5Y) — *AgentSignal AI*, 08/12 22:00
  > Analyse des 58 outils MCP qui peuvent dégrader les performances d'un agent IA, avec un focus sur la correction apportée par Anthropic.
- [🚀 Copilot Fusion in VS Code](https://www.youtube.com/watch?v=sOkQjbNHvxM) — *Visual Studio Code*, 08/12 22:00
  > Démonstration de Copilot Fusion dans VS Code, incluant la comparaison de modèles pour évaluer les résultats face à d'autres IA.
- [Copilot Fusion Beats Claude Code — #1 Coding Agent at a Third of the Cost](https://www.youtube.com/watch?v=yiq3LO2bWDU) — *Reyan AI*, 08/12 21:11
  > Comparaison où Copilot Fusion dépasse Claude Code en termes de coût, présenté comme le meilleur agent de codage à un tiers du prix.
- [GPT Codex vs Claude Code: Which AI Coding Tool Is Worth the Investment?](https://www.youtube.com/watch?v=u6mKGPTaHNE) — *Kanerika Inc.*, 08/12 19:46
  > Évaluation de GPT Codex vs Claude Code pour les équipes de développement d'entreprise, afin de déterminer quel outil de codage IA vaut l'investissement.

## Podcasts à écouter (10)

- [Vibe Coding a Complete AI App with Claude Code (Nano Banana Pro)](https://podcasts.apple.com/us/podcast/vibe-coding-a-complete-ai-app-with-claude-code/id6826121800?i=1000806514088&uo=4) — *Leon van Zyl: Build With AI Agents*, 09/12 08:15
  > Leon van Zyl montre comment créer une application IA complète avec Claude Code en utilisant le Nano Banana Pro.
- [Github Spark : Github Just Launched Full-Stack Apps AI Coder! (V0, Cursor and Bolt Competitor!)](https://podcasts.apple.com/us/podcast/github-spark-github-just-launched-full-stack-apps-ai/id6826122006?i=1000806487605&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 09/12 04:02
  > AICodeKing présente Github Spark, un nouvel outil IA qui génère des applications full‑stack, concurrent de V0, Cursor et Bolt.
- [ShellGPT + Phi-3 : OPENSOURCE and LOCAL AI Copilot for your TERMINAL (Github Copilot CLI Alternative)](https://podcasts.apple.com/us/podcast/shellgpt-phi-3-opensource-and-local-ai-copilot-for/id6826122006?i=1000800369658&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 09/12 01:05
  > AICodeKing introduit ShellGPT + Phi‑3, un copilote IA open‑source et local pour le terminal, alternative à GitHub Copilot CLI.
- [RAG - Explained!](https://podcasts.apple.com/us/podcast/rag-explained/id6835872826?i=1000804272230&uo=4) — *CodeEmporium: AI and Machine Learning Explained*, 09/12 01:05
  > CodeEmporium explique le concept de Retrieval‑Augmented Generation (RAG) et son fonctionnement.
- [Stop Using Claude Code Like This (Use Sub-Agents Instead)](https://podcasts.apple.com/us/podcast/stop-using-claude-code-like-this-use-sub-agents-instead/id6826121800?i=1000804267448&uo=4) — *Leon van Zyl: Build With AI Agents*, 09/12 01:05
  > Leon van Zyl conseille d’utiliser des sous‑agents avec Claude Code plutôt que de l’employer de façon monolithique.
- [Intro to Sentence Embeddings with Transformers](https://podcasts.apple.com/us/podcast/intro-to-sentence-embeddings-with-transformers/id6826123216?i=1000801244210&uo=4) — *James Briggs: Building AI Apps and Agents*, 09/12 01:05
  > James Briggs donne une introduction aux embeddings de phrases avec les modèles Transformers.
- [How To Build and Deploy an AI SaaS End To End](https://podcasts.apple.com/us/podcast/how-to-build-and-deploy-an-ai-saas-end-to-end/id6824570385?i=1000804203470&uo=4) — *David Ondrej: Build With AI Agents*, 09/12 00:30
  > David Ondrej décrit pas à pas comment construire et déployer un SaaS IA de bout en bout.
- [Lex Fridman Podcast Chatbot with LangChain Agents + GPT 3.5](https://podcasts.apple.com/us/podcast/lex-fridman-podcast-chatbot-with-langchain-agents-gpt-3-5/id6826123216?i=1000804207746&uo=4) — *James Briggs: Building AI Apps and Agents*, 09/12 00:30
  > James Briggs montre la création d’un chatbot Lex Fridman avec LangChain et des agents GPT‑3.5.
- [Ep 59 · Midday Update: Tuesday, December 8, 2026](https://podcasts.apple.com/us/podcast/ep-59-midday-update-tuesday-december-8-2026/id6834673859?i=1000806454693&uo=4) — *ACN · AI Coding News*, 08/12 22:50
  > ACN résume les dernières nouvelles IA, dont la sortie de Claude Tag en version stable et la mise en place d’identifiants dédiés aux agents.
- [Copilot Fusion leads, context goes portable — AI News Dec 8](https://podcasts.apple.com/us/podcast/copilot-fusion-leads-context-goes-portable-ai-news-dec-8/id6817748791?i=1000806368912&uo=4) — *AI Engineering Briefing: Daily AI News for Software Engineers*, 08/12 12:34
  > AI Engineering Briefing rapporte que GitHub Copilot Fusion domine l’index des agents de codage, avec un coût bien inférieur à Claude Code Opus 5.5.

## Écartés comme hors sujet (63)

- [Anthropic, Lightspeed Back punctua to Bring AI Into Large Enterprises](https://www.tokenpost.com/news/business/71644) — *TOKENPOST*, 09/12 12:02
  > The startup launched Dec. 9 with a Lightspeed-led seed round and participation from Anthropic. Funding terms were not disclosed.
- [Google Quantum AI paper estimates future quantum computer could recover Bitcoin keys in about 21 seconds](https://cryptobriefing.com/google-quantum-ai-bitcoin-key-recovery-21-seconds/) — *Crypto Briefing*, 09/12 11:47
  > The potential for quantum computers to compromise Bitcoin security underscores the urgent need for quantum-resistant cryptographic solutions. The post Google Quantum AI paper estimates future quantum computer could recover Bitcoin keys in about 21 seconds appeared first on Crypto Briefing .
- [Assofranchising con Audiencerate e Prezzo.it per implementare il software AI sui dati per le reti in franchising](https://www.01net.it/assofranchising-con-audiencerate-e-prezzo-it-per-implementare-il-software-ai-sui-dati-per-le-reti-in-franchising/) — *01net*, 09/12 11:36
  > La soluzione Prezzo.it, sviluppata con la tecnologia di Audiencerate, integra l'AI e il cloud di Microsoft e l'attivazione dei dati first-party tramite Google Customer Match.MILANO & LONDRA--(BUSINESS WIRE)--Assofranchising – Associazione Italiana del... L'articolo Assofranchising con Audiencerate e
- [Assofranchising with Audiencerate and Prezzo.it to Implement AI Data Software for Franchise Networks](https://www.01net.it/assofranchising-with-audiencerate-and-prezzo-it-to-implement-ai-data-software-for-franchise-networks/) — *01net*, 09/12 11:36
  > The Prezzo.it solution, developed with Audiencerate technology, integrates Microsoft’s AI and cloud with first-party data activation via Google Customer Match.MILAN & LONDON--(BUSINESS WIRE)--#Audiencerate--Assofranchising – the Italian Franchise Asso... L'articolo Assofranchising with Audiencerate 
- [Perplexity hands its software work to a rival: OpenAI's Codex](https://news.google.com/rss/articles/CBMigwFBVV95cUxQVkZFaEVDNVNGajB6YUZRM2Fhdm5tZlZVeWlhTk8zOThzT0o5d1o1T1U0WEs0YzdxbzhPd1BqbEh4RGlLOXRldnFXelRxZExELXdQczlfU29zQ2pLZUQzU0FTYk01aFZpY2ktVHpQYkdOdnJwRjNUNG1zam1FWUl4dmRBWQ?oc=5) — *PPC Land*, 09/12 11:22
- [Anthropic and Lightspeed back punctua, a startup built to push AI into big companies](https://cryptobriefing.com/anthropic-lightspeed-back-punctua-ai-startup/) — *Crypto Briefing*, 09/12 11:20
  > The investment in punctua highlights the growing demand for AI integration expertise, potentially accelerating AI adoption in major industries. The post Anthropic and Lightspeed back punctua, a startup built to push AI into big companies appeared first on Crypto Briefing .
- [Google dévoile les recherches les plus populaires de 2026 en France](https://www.blogdumoderateur.com/google-recherches-populaires-2026-france/) — *Blog du Modérateur*, 09/12 11:00
  > Actualités, personnalités, films, jeux vidéo, IA : Google dévoile les sujets qui ont connu la plus forte hausse d'intérêt en France en 2026.
- [Unclear ownership and superficial security checks leave companies weeks behind AI-driven attackers, SACR finds](https://the-decoder.com/unclear-ownership-and-superficial-security-checks-leave-companies-weeks-behind-ai-driven-attackers-sacr-finds/) — *The Decoder*, 09/12 10:49
  > Autonomous AI agents have turned vulnerability discovery into a commodity, but companies are still weeks behind on fixes. An analysis by Software Analyst Cyber Research (SACR) traces the gap to unclear ownership, security checks that give companies a false sense of protection, and a fragmented secur
- [ChatGPT : les dots d’OpenAI ont désormais leur propre adresse email](https://www.blogdumoderateur.com/chatgpt-dots-openai-adresse-email/) — *Blog du Modérateur*, 09/12 10:47
  > OpenAI déploie Dotmail pour les abonnés Pro et Business. Chaque dot peut obtenir son adresse email pour recevoir des tâches, et ses réponses partent parfois sans validation.
- [Bloomfilter session tackles how to measure AI returns](https://itbrief.com.au/story/bloomfilter-session-tackles-how-to-measure-ai-returns) — *IT Brief Australia*, 09/12 10:30
  > Companies are struggling to prove AI pays off, with executives saying token spend is easy to track but business value is far harder to measure.
- [Google says AI search conversations grew longer as follow-up questions more than doubled](https://superpowerdaily.com/posts/google-says-ai-search-conversations-grew-longer-as-follow-up-questions-more-than-doubled) — *Superpower Daily*, 09/12 10:24
  > The company’s year-end account tracks longer questions, more visual searches and growing shopping requests.
- [Ira Helfand urges AI workers to set red lines, warning of nuclear arms-race mistakes](https://superpowerdaily.com/posts/ira-helfand-urges-ai-workers-to-set-red-lines-warning-of-nuclear-arms-race-mistakes) — *Superpower Daily*, 09/12 10:02
  > In a new 404 Media interview, the nuclear-disarmament advocate questions human oversight in a crisis and explains an appeal for researchers to refuse dangerous work.
- [Seven ways to get control of AI costs](https://www.infoworld.com/article/4257792/seven-ways-to-get-control-of-ai-costs.html) — *InfoWorld*, 09/12 10:02
  > At the start of 2026, many organizations focused on moving more AI experiments into production and demonstrating some return on investment. That strategy has shifted over the past six months, as more organizations focus on tokenomics , which the FinOps Foundation defines as both the costs and value 
- [The agentic SDLC is here. Most orgs aren’t ready](https://www.infoworld.com/article/4251048/the-agentic-sdlc-is-here-most-orgs-arent-ready.html) — *InfoWorld*, 09/12 10:01
  > Key takeaways Coding agents now write, review, and ship software faster than traditional SDLC (software development life cycle) processes were built to handle. Most organizations plan to deploy more agents soon, but few have the oversight infrastructure to supervise them safely. Agentic AI doesn’t e
- [Évoluer sans tout casser : le véritable défi d’une refonte SEO et GEO](https://www.blogdumoderateur.com/evoluer-sans-tout-casser-veritable-defi-refonte-seo-geo/) — *Blog du Modérateur*, 09/12 09:39
  > Dans cette tribune, Jean-François Vervaecke, Head of SEO & GEO chez CyberCité, partage sa méthode pour renouveler un site sans perdre la visibilité acquise dans les moteurs de recherche, ni compromettre sa présence dans les réponses des IA génératives.
- [Nokia and SK Telecom build a RAN digital twin on Nvidia technology](https://cryptobriefing.com/nokia-sk-telecom-ran-digital-twin-nvidia/) — *Crypto Briefing*, 09/12 09:31
  > The collaboration could significantly reduce costs and risks in network deployment, accelerating the transition to AI-driven 6G networks. The post Nokia and SK Telecom build a RAN digital twin on Nvidia technology appeared first on Crypto Briefing .
- [Comment on In-Warehouse Machine Learning and the Modern Data Science Stack by คลินิกทันตกรรม นวมินทร์](https://www.kdnuggets.com/2021/06/in-warehouse-machine-learning-modern-data-science-stack.html#comment-186629) — *KDnuggets*, 09/12 08:10
  > <strong>... [Trackback]</strong> [...] Find More to that Topic: kdnuggets.com/2021/06/in-warehouse-machine-learning-modern-data-science-stack.html [...]
- [Viral video shows xQc playing his first AI-built Roblox game featuring a massive GTA-inspired city created with Claude Code](https://www.primetimer.com/news/viral-video-shows-xqc-playing-his-first-ai-built-roblox-game-featuring-a-massive-gta-inspired-city-created-with-claude-code) — *primetimer.com*, 09/12 08:06
  > How did xQc build his first AI-powered Roblox game? Here’s a look at his Claude Code experiment, the game’s features, and why developers are adopting the technology.
- [Nvidia Health Care Partnerships Span Drug Discovery and Lab Automation](https://www.tokenpost.com/news/business/71629) — *TOKENPOST*, 09/12 07:48
  > Eli Lilly, Bristol Myers Squibb and Thermo Fisher Scientific have projects with Nvidia involving AI labs, high-performance computing and laboratory automation.
- [Samsung, SK Hynix Expected to Showcase AI Memory Products at CES 2027](https://www.tokenpost.com/news/technology/71602) — *TOKENPOST*, 09/12 07:06
  > Samsung is expected to display a 512GB DDR5 server module, SOCAMM2 and UFS 5.0 products, while SK Hynix is expected to update customized memory plans.
- [datasette 1.0a48](https://simonwillison.net/2026/Dec/9/datasette/) — *Simon Willison*, 09/12 06:52
  > Release: datasette 1.0a48 Another substantial feature release for the Datasette alpha series: A new table filter form, which now includes autocomplete search against foreign keys and common values. There's a video demo in the PR . A much improved UI for creating restricted API tokens. I demonstrated
- [Comment on New Computing Paradigm for AI: Processing-in-Memory (PIM) Architecture by คลินิกทันตกรรม สะพานควาย](https://www.kdnuggets.com/2021/10/samsung-computing-paradigm-ai-in-memory.html#comment-186626) — *KDnuggets*, 09/12 06:50
  > <strong>... [Trackback]</strong> [...] Find More here to that Topic: kdnuggets.com/2021/10/samsung-computing-paradigm-ai-in-memory.html [...]
- [HarnessTax Study: Coding Agent Wrappers Triple Costs With No Accuracy Gain](https://news.google.com/rss/articles/CBMimgFBVV95cUxQUzMtSkN6c1NkNHlaYXFuSkFHNUpsTS1YU2syWGNTMFBjZ3hUakoyOFd4R2FZRmlyU25tTFV4bWowd2NDU1NYYnJha2RvVWhCZUdnUmF3SWFGQ3ZEZGJMWXhIWE5MV3RVd2FZUm5KVm1MZnlfc1RTclpISTM1UTViYWNvaTRiaXpFZUhOamdVZ2VIbUw5VnhzY2FB?oc=5) — *MLQ.ai*, 09/12 06:15
- [Comment on Tools to Spot Deepfakes and AI-Generated Text by คลินิกทันตกรรม นวมินทร์](https://www.kdnuggets.com/2020/06/dont-click-this-how-spot-deepfakes.html#comment-186625) — *KDnuggets*, 09/12 06:10
  > <strong>... [Trackback]</strong> [...] Find More here to that Topic: kdnuggets.com/2020/06/dont-click-this-how-spot-deepfakes.html [...]
- [Australia & NZ firms face AI software upkeep costs](https://itbrief.com.au/story/australia-nz-firms-face-ai-software-upkeep-costs) — *IT Brief Australia*, 09/12 05:14
  > Most large firms now expect AI-built apps outside approved platforms to drive higher testing, support and maintenance costs, survey data show.
- [dbshare.town publishes SQLite databases via AT Protocol and Bluesky](https://simonwillison.net/2026/Dec/9/dbshare-town/) — *Simon Willison*, 09/12 05:01
  > dbshare.town by Alex Garcia is a neat new platform for sharing SQLite databases on top of Bluesky's AT Protocol distributed social network. AT Protocol is mostly used for social media posts, images, and videos, but the underlying PDS (Personal Data Server) mechanism can host files of other types as 
- [Why CFOs Want Proof AI Coding Agents Pay Off](https://www.govinfosecurity.com/cfos-want-proof-ai-coding-agents-pay-off-a-33605) — *GovInfoSecurity*, 09/12 03:22
  > CFOs are getting real bills for AI token use and asking what the spending delivers. Organizations that trace each agent task and tie it to cycle time, code quality ...
- [Comment on Continuous improvement for IoT through AI / Continuous learning by คลินิกทันตกรรม สะพานควาย](https://www.kdnuggets.com/2016/11/continuous-improvement-iot-ai-learning.html#comment-186621) — *KDnuggets*, 09/12 03:15
  > <strong>... [Trackback]</strong> [...] Find More here to that Topic: kdnuggets.com/2016/11/continuous-improvement-iot-ai-learning.html [...]
- [Vulnerabilidad CVE-2026-142748 en Exchange: qué afecta y qué KB indica Microsoft](https://www.neoteo.com/es/vulnerabilidad-cve-2026-142748-en-exchange-que-afecta-y-que-kb-indica-microsoft) — *NeoTeo*, 09/12 02:20
  > Qué afecta la vulnerabilidad CVE-2026-142748 según Microsoft, qué probó OpenAI en Exchange y SharePoint y qué KB cita el aviso como ejemplo de actualización.
- [Claude ayuda a encontrar TESS TNO-2, un candidato a planeta enano oculto en datos públicos](https://www.neoteo.com/es/claude-ayuda-a-encontrar-tess-tno-2-un-candidato-a-planeta-enano-oculto-en-datos-publicos) — *NeoTeo*, 09/12 02:19
  > Nolan Koblischke dice que Claude le ayudó a identificar TESS TNO-2 en datos de TESS. Qué comprobaron los telescopios y por qué su tamaño sigue abierto.
- [HarnessTax study: Claude Code cost 2.1× Pi in one test, with no statistically detectable success-rate edge](https://news.google.com/rss/articles/CBMiQkFVX3lxTE9rbEpsVkltX2ZjVVBIdWRBVHNGc3hfb2ZPV2MxRTh2QnphX0VhUUFjWmVoUXA3M2ZuTFNwc3ZFdC00QQ?oc=5) — *Digg*, 09/12 02:09
- [Razonamiento consciente de actualizaciones: qué halló OpenAI en un modelo interno](https://www.neoteo.com/es/razonamiento-consciente-de-actualizaciones-que-hallo-openai-en-un-modelo-interno) — *NeoTeo*, 09/12 02:08
  > OpenAI detectó razonamiento sobre futuras actualizaciones en unos 40 de 500.000 rollouts de un modelo interno. Qué mide la muestra y qué plan de monitorización anuncia.
- [Unit 42 Flags 531 Sites Baiting AI Coding Agents Into Git Pushes](https://news.google.com/rss/articles/CBMilgFBVV95cUxQN2RsTjJkRkt0UUxlMk50aXBlZldtRnBDbXJwU01mVU91SlZ1c05vSzlDQlR4VWUwZjFOSTRRY2IycGhjNDJkSVc0MkFFQkxfVzdDblB5Z0dlRWxkX0pXS2h0eUt4YVluMEdpbWdLV0IxMHJiQURoNDVXLVdxY1pHWGNmQk5vaDBTbVZRdzZVdjJxRTZOUmc?oc=5) — *AI Weekly*, 09/12 01:29
- [HarnessTax: Coding Agent Harness Cost Up to 5.1x](https://news.google.com/rss/articles/CBMiqAFBVV95cUxQZ3NMbVNqZzJvR1RsenVjR25pVFVfdWpyZkRhTlA1eGtTNFdwV2RPaTVmODEzeFJvb2J1SUl3SWlXWVFwMm5rbGpWelZNc0VVXy1HZnJXVkh2ZWdMamtJRUlXb0ZHS0o1WktsQ3A0aXJkWlViaVFGelNLT0FILWFyT05ueGdvclplalVDdUl3RFdvZ0JFQkRUaHFoT1FNNE1RRUhaX1pMV3A?oc=5) — *explainx.ai*, 09/12 01:00
- [The Datasette JSON API (Datasette Advent Day 8)](https://simonwillison.net/2026/Dec/8/the-datasette-json-api/) — *Simon Willison*, 09/12 00:58
  > The Datasette JSON API (Datasette Advent Day 8) A video introduction to the Datasette 1.0 alpha JSON API , for both reading and modifying data. Data modifications require API keys, so I demonstrate the new interface for creating an API key that can take action on your behalf using all or a subset of
- [Anthropic wants to kill shared API keys — and give AI agents their own identities](https://thenewstack.io/anthropic-agent-identity-wag/) — *The New Stack*, 08/12 23:55
  > Revoking a compromised API key can take an entire fleet of AI agents offline when they share credentials to access The post Anthropic wants to kill shared API keys — and give AI agents their own identities appeared first on The New Stack .
- [OpenAI's Codex helped find a 9.8-rated .NET flaw reaching Exchange servers](https://news.google.com/rss/articles/CBMilwFBVV95cUxOQUhabXkybTRhdTFHYlhvNkVVRUhKTVBkcnJjTmVBX0wwNG0zQjBocTJMOXpFR2JDeGxHbGgtcklscUh5TEFlRHdPcy0zdTZ3RTB6S1NJRlF4cHJVeVFCRzdrUmw4cS1oMzF2NmJYb2xCcEowWGJIM2YydFhNeThsNGJCVTZlZ2NrNEx6UXJmNjNzVnFqQkln?oc=5) — *MLQ.ai*, 08/12 23:37
- [Anthropic Restricts Cryptanalysis Research Across Advanced Claude AI Models](https://news.google.com/rss/articles/CBMixAFBVV95cUxNTVB2dGRrZ25LeE9iQ1JlbG16ZUFYM3VTN0pHclRJNWJtcDBuXzZxakJLV1MwWkJlVXhXaTRVWFpkdVJ1VU9tZUNfNW1VUUhsUXVCQzJCZzBNekxXUnlOR295ZU9sVXJBYnJwMURPdHFTUHQ3YjhPNnI4eFhDMGNCd2tLendPZnRWRGRzLUlRdllZanluLUtRV2N6c1NpLUNmLXA3T20tU1ZQTlZabG5XbVlqaDFSdXVDcGozMk9hYVIwdDVl?oc=5) — *Security Today*, 08/12 22:42
- [Anthropic bans cryptanalysis with Claude as its own mathematician claims breakthroughs in number theory](https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory/) — *The Decoder*, 08/12 22:03
  > Anthropic now bars the use of Claude for cryptanalysis after reports that AI models found a weakness in widely used internet encryption. It warns that its filters could also block number theory research. Meanwhile, Anthropic mathematician Levent Alpöge has announced more AI-assisted proofs, calling 
- [Apollo finds 1% of AI coding-agent sessions caused 20% of mistake costs](https://news.google.com/rss/articles/CBMilAFBVV95cUxNSVJ6MVgzaFlHLXUxZHpBQlB1OS1OY0F3X1pCWjZCUGFodlpJcjJ0WHhkb0dtOWFPaXA0eGFrbWMyQnRhcGNJMDhKeWFRcTMyTmU2NFUyQ2Q3TjJUUm5kSlFhOFV4d1pxSGxPZldEcUU2Z2VIQllZVFJOSWVMN0NVTm1KV3NIZ0hwckJlU3VQNlNaQWhi?oc=5) — *MLQ.ai*, 08/12 21:52
- [Un cri de Cœur chiffré: restricting LLM usage for cryptography research is bad](https://web.eecs.umich.edu/~paulgrub/essay.html) — *Hacker News*, 08/12 20:57
  > Article URL: https://web.eecs.umich.edu/~paulgrub/essay.html Comments URL: https://news.ycombinator.com/item?id=50813672 Points: 360 # Comments: 144
- [This $3 billion AI startup scaled to 200 employees without a single product manager](https://thenewstack.io/serval-no-product-managers/) — *The New Stack*, 08/12 20:05
  > When a customer requests a new feature, Jack Gaul can put a coding agent to work while the customer is The post This $3 billion AI startup scaled to 200 employees without a single product manager appeared first on The New Stack .
- [SQLite Releases First Not Entirely Human-Written Version](https://news.google.com/rss/articles/CBMijwFBVV95cUxPUndBN2ZGUnN1U0dhMVRnTUtoNFZfVXQzMER4Ry1Ld2Nxbm1rdUNKZDk1aDc2S1dIUnFqWFdDM1M2UHh0SFVVcU90UVZ2TVFPc2tNNk1TYXpBdGZKMjJmeTd5RHh5VEp4STYwcms4S3NlZVdKWGJaWGhud09vY0NQeUR1Q3htelRZUTVYbU5oRQ?oc=5) — *Wisevoter*, 08/12 19:32
- [I am curious about the anti-AI motivations](https://twitter.com/ID_AA_Carmack/status/2130364067005251907) — *Hacker News*, 08/12 19:25
  > Article URL: https://twitter.com/ID_AA_Carmack/status/2130364067005251907 Comments URL: https://news.ycombinator.com/item?id=50812260 Points: 180 # Comments: 386
- [Scaling a coordinated response to critical vulnerabilities](https://openai.com/index/vulnerability-response-with-ai) — *OpenAI*, 08/12 19:00
  > Learn how OpenAI uses Codex to coordinate vulnerability response, assess risks across software products, and test defenses before patches are available.
- [How InfluxDB takes physical AI to the cloud — and into the future](https://thenewstack.io/influxdata-ceo-evan-kaplan-interview/) — *The New Stack*, 08/12 18:58
  > Knowing what happened inside a piece of industrial equipment 30 minutes ago is useful. Knowing what is likely to happen The post How InfluxDB takes physical AI to the cloud — and into the future appeared first on The New Stack .
- [From Ad Click to Signed Deal in One Call: Alex Mehr on Rebuilding the Sales Funnel](https://hackernoon.com/from-ad-click-to-signed-deal-in-one-call-alex-mehr-on-rebuilding-the-sales-funnel?source=rss) — *HackerNoon*, 08/12 18:34
  > DoubleUp Sales connects ad clicks to live sales calls, combining AI-assisted pitches, CRM tools, call coaching, and payment processing.
- [⚡️ The State of Agentic Commerce — Jan Čurn, CEO of Apify](https://latent.space/p/apify/) — *Latent Space*, 08/12 17:00
  > What if the first thing your agent buys is an API call? Say you want a list of events on Luma. Your agent finds a scraper that charges by the result. How much money should you give it when the whole point of running the scraper is to find out how many ...
- [Federated Learning for Generative AI, Explained](https://towardsdatascience.com/federated-learning-for-generative-ai-explained/) — *Towards Data Science*, 08/12 15:00
  > How LoRA adapters, secure aggregation, and differential privacy let hospitals and banks fine-tune GenAI on data that never leaves their servers. The post Federated Learning for Generative AI, Explained appeared first on Towards Data Science .
- [Updates to our Usage Policy and cyber safeguards for cryptanalysis](https://claude.com/changelog/cyber-safeguards-cryptanalysis) — *Hacker News*, 08/12 18:19
  > Article URL: https://claude.com/changelog/cyber-safeguards-cryptanalysis Comments URL: https://news.ycombinator.com/item?id=50811208 Points: 181 # Comments: 176
- [Anthropic tells companies to check whether simple code will do before building an AI agent](https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/) — *The Decoder*, 08/12 14:11
  > Anthropic has published a practical guide to taking AI agents into production, based on its work with customers. Building a prototype takes a few days, but most of the effort goes into system access, security reviews, and approvals. The company recommends a five-phase process and says teams should f
- [AWS re:Invent 2026 had AI galore, but genuine disruption was missing](https://www.infoworld.com/article/4257786/aws-reinvent-2026-had-ai-galore-but-genuine-disruption-was-missing.html) — *InfoWorld*, 08/12 10:00
  > Every December, the cloud industry packs into the Venetian in Las Vegas to watch Amazon Web Services roll out what is billed as the future of enterprise IT. Last week at AWS re:Invent 2026 , the hyperscaler unleashed its customary firehose of product announcements, updates, and strategic pivots. AWS
- [[AINews] Top 100 Papers of 2026 and NeurIPS 2026 field report](https://latent.space/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/) — *Latent Space*, 08/12 05:26
  > December 7, 2026 — Sydney field notes and four papers worth reading from our NeurIPS episode with alphaXiv.
- [Post-quantum SSH on the Hub](https://huggingface.co/blog/ssh-post-quantum) — *Hugging Face*, 08/12 01:00
- [🔬 Robotics for Personal Cell Therapy with batch size = 1 — Fred Parietti, Multiply Labs](https://latent.space/p/multiply/) — *Latent Space*, 07/12 23:44
  > “Ferraris should be rare. Cell therapy should not be rare.” — Fred Parietti One batch can yield five million identical tablets. With a personalized cell therapy, the whole batch is for one patient. How do you get the economics of mass production when t...
- [AI-Native Teams Move the Bottleneck From Code to Requirements](https://devops.com/ai-native-teams-move-the-bottleneck-from-code-to-requirements) — *DevOps.com*, 07/12 20:33
  > N-iX CTO Valentyn Kropov joins Alan Shimel to discuss why AI-native development shifts the bottleneck from writing code to defining requirements.
- [hivemon](https://www.producthunt.com/products/hivemon) — *Product Hunt*, 07/12 19:13
  > An agentic process monitor for your terminal Discussion | Link
- [Global AI Coding Tools Market Projected to Reach $22.06B by 2030](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBFUXdnRU1xelFGbnpGcnJocHE1M2k1QTBveTg1SWFzMlhwbVNMR2lXbzNWbFVBaUxLZUp5OGxpZzhJU3NiemtWYjBoa0VRUjZmb1F1WE5pWGdmVGc?oc=5) — *www.tokenpost.com*, 08/12 15:42
- [AI Decoded: The Fractal Complexity of “Boring” Software and the Vibe Coding Debate](https://news.google.com/rss/articles/CBMisAFBVV95cUxNVXExdk5lZHFDLWZKMFZzNk9FUmRqX0JMeUZIRWhKbTlyZm01bVBwd1B6cEFLdEdrWHNOa2EyM2VYSi1PUnp0ZUljRTZBZXpKWWJ6bGladFM1anhNUjZKX1hOTExoTUFZdzZFV0Q4ZXhXcnhWLVQwUWlpZjFJOWRyaE1JYU5SeV9ON0dBQ01CTkpBTFpjWW1mVTZpbWE4V3RfblpyV0hZOEp5bnhxVUkwSw?oc=5) — *Proskauer Rose LLP*, 08/12 15:24
- [Anything Is Shutting Down, and Apps Built With the Vibe Coding Platform Will Go Offline](https://news.google.com/rss/articles/CBMivAFBVV95cUxNZy0zblZkOExsa2ZhMGpXbUxoZERLWkFndVZDSjVsVEhZbEdnU3JrNzh0bWxaeDd4bEVYZTVpdEJ6aVRWXzFQbHgyRHM2aUhvSHFhUUpfbGJYN24xNnprSlhNMG5abUhUa1hZNjRydnVoVHRmcTMxd2h5eDZmUnd3cVF2LTBXcGg5by1tNHdvMGlrcVJFZGxfaFNSSjFLa1d2TTQ1c0I4TnlWNmxtQXhsY2wyeWlZN1VBREZNZg?oc=5) — *The Mac Observer*, 08/12 14:03
- [Gen Z Builds Claude Code Agents, Jobs Vanish](https://news.google.com/rss/articles/CBMikgFBVV95cUxNV3hPN1FpNm44eVpNaVZDNE91cjU1S04zNUZsakRVT2tuVEt2RkZBUWdmTVJxMHlpeHVwWldOcFYxVWF4dHZ4dU1OWlZNS0lvZ0kyUVdiYTJiTVkxZUdJdzJyZ3ZlVmRLTUtSWFZxV0RIUG9yTnVRVF9XOUpZZGZUaWtLd3l6cGt1clpKR1N1NTlQdw?oc=5) — *Briefs Finance*, 08/12 13:40
- [1.5M Developers Shocked: $100M Valued Vibe Coding Star Startup Collapses Abruptly in 15 Months – Once Spent $2M on a Single Domain Name](https://news.google.com/rss/articles/CBMiU0FVX3lxTE0zMGxEZWs2SmxFOEFVQzUxaUVwQVJodVl5TE1mWXhETEdKOXdXUWw1bjZaOGZteDR5RHRnOHRJaDBWLUZMYUxHV2RyS2xnc2JLckFj?oc=5) — *36Kr*, 08/12 13:21
- [What Is Pakistan’s Contribution to the Success of Cursor AI?](https://news.google.com/rss/articles/CBMijAFBVV95cUxQUWNJMDZDUjlhbVJfTXljYm80NUJ2aHlXR2E0MDNNcDBrcUNKYWk3dDRNcE5heU5iRDJhM0lLNWxGQVl3Z2hWYlNnQ1V1YnNiT05lLTRoSzBNdU5TRS1sSi0zMFRfRmM4LXN6M3hQRl9hR05CclZpRkg3OFNmMUwxRnRMSFZNbVBzQk4yUw?oc=5) — *TechJuice*, 08/12 12:29
