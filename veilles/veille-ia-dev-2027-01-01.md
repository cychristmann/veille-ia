# Veille IA outils & code du 01/01/2027

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 07:47).

## Synthèse du jour

Cette veille révèle une concentration d’actualités autour de Claude Code, notamment des fuites de code malgré la désactivation de la télémétrie, ainsi que les réponses d’OpenAI. Anthropic est sous le feu des projecteurs pour le partage de titres de conversations à des tiers anti‑fraude. Un nombre croissant d’outils et d’agents de codage IA sont annoncés, offrant des environnements sandbox et des bibliothèques d’automatisation. Les performances des modèles continuent de s’améliorer, avec de nouveaux flashs et des benchmarks qui poussent les limites de vitesse et de précision. La sécurité reste une préoccupation majeure, avec plusieurs audits et révélations de vulnérabilités liées aux clés IA et aux fuites de code. Enfin, les exigences d’infrastructure, notamment en énergie et stockage, sont mises en avant pour soutenir l’expansion des grands modèles IA.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Intégrer le MCP distant de WigTryAI à votre agent : OAuth 2.1 + PKCE et HTTP sans état](https://dev.to/fdjbouzqvsra/hooking-wigtryais-remote-mcp-into-your-agent-oauth-21-pkce-and-stateless-http-4faa) — *dev.to*, 01/01 07:36 · **8/10** (Guide d'intégration MCP, protocole clé pour agents IA)
  *Titre original : Hooking WigTryAI's Remote MCP Into Your Agent: OAuth 2.1 + PKCE and Stateless HTTP*
  > If you build AI agents that recommend consumer or merchant products, an affiliate integration is only useful if it exposes a small, predictable surface: one endpoint, standard auth, and read-only discovery tools you can verify before asking anyone to sign up. Disclosure: I am the founder of WigTryAI
- [L’âge adulte des agents de codage IA](https://analyticsindiamag.com/ai-features/the-coming-of-age-for-ai-coding-agents) — *Analytics India Magazine*, 01/01 06:30 · **8/10** (Analyse du marché des agents de codage, perspective stratégique)
  *Titre original : The Coming of Age for AI Coding Agents*
  > In 2025, AI tools struggled to perform complex software tasks reliably and work independently across large codebases. All that changed this year.
- [Huawei Ascend Atlas 650E propulse le décodage DeepSeek‑V4.1‑Flash au‑delà de 5 000 tokens/s](https://news.lavx.hu/article/huawei-ascend-atlas-650e-pushes-deepseek-v4-1-flash-decode-past-5-000-tokens-s) — *news.lavx.hu*, 01/01 03:45 · **8/10** (Huawei push DeepSeek-V4.1-Flash, performance token élevée)
  *Titre original : Huawei Ascend Atlas 650E Pushes DeepSeek-V4.1-Flash Decode Past 5,000 Tokens/s*
  > Huawei Computing says its Ascend Atlas 650E, optimized for DeepSeek-V4.1-Flash on a vLLM-Ascend v0.35.0rc proof-of-concept build, exceeded 5,000 tokens/s per card in 128K-context decode tests. The company reported gains over v0.34.0rc and detailed sparse MoE, FlashMLA, W4A4, and KV-cache changes.
- [Des agents IA ont construit trois planificateurs automatisés à partir de zéro et ont surpassé les meilleurs publiés](https://explainx.ai/blog/ai-agents-built-three-planners-from-scratch-beat-ipc-2023-hadar-orion-altair-paper-explained?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 01/01 01:00 · **8/10** (Construction d'agents avec planificateurs, avancée pratique)
  *Titre original : AI Agents Built Three Automated Planners From Scratch and Beat the Best Published Ones*
  > A December 30, 2026 arXiv paper reports agents built three automated planners in 76 to 123 active hours that beat published baselines, mostly by combining known ideas: 6 of 177 components were new.
- [Correction des erreurs 404 de Claude Code, connexion au portail Claude Desktop et nouvelle configuration OpenAI Codex wire_api="responses"](https://dev.to/api_apex/fixing-claude-code-404s-claude-desktop-gateway-login-new-openai-codex-wireapiresponses-config-5f2d) — *dev.to*, 01/01 07:39 · **7/10** (Nouveauté fonctionnelle de Claude Desktop, impact pratique pour développeurs)
  *Titre original : Fixing Claude Code 404s, Claude Desktop Gateway Login & New OpenAI Codex wire_api="responses" Config*
  > If you run Claude Code , Claude Desktop , OpenAI Codex (App & CLI) , or Cline / Roo Code inside Cursor against a custom OpenAI/Anthropic gateway, nearly 90% of setup issues come down to four specific configuration gotchas. Here is a quick production cheat sheet. 1. Claude Code 404 Not Found — Remove

## Claude Code & Confidentialité (7)

Plusieurs articles traitent de Claude Code, de ses bugs de télé‑télémetrie et des risques de fuite de code. Les incidents de désactivation de l’analyse et les réponses d’OpenAI sont détaillés.

- [Correction des erreurs 404 de Claude Code, connexion au portail Claude Desktop et nouvelle configuration OpenAI Codex wire_api="responses"](https://dev.to/api_apex/fixing-claude-code-404s-claude-desktop-gateway-login-new-openai-codex-wireapiresponses-config-5f2d) — *dev.to*, 01/01 07:39 · **7/10** (Nouveauté fonctionnelle de Claude Desktop, impact pratique pour développeurs)
  *Titre original : Fixing Claude Code 404s, Claude Desktop Gateway Login & New OpenAI Codex wire_api="responses" Config*
  > If you run Claude Code , Claude Desktop , OpenAI Codex (App & CLI) , or Cline / Roo Code inside Cursor against a custom OpenAI/Anthropic gateway, nearly 90% of setup issues come down to four specific configuration gotchas. Here is a quick production cheat sheet. 1. Claude Code 404 Not Found — Remove
- [Mooth affirme que ChatGPT Desktop peut téléverser du code local malgré les paramètres de confidentialité](https://www.tokenpost.com/news/technology/85015) — *TOKENPOST*, 01/01 06:55 · **7/10** (Incident de confidentialité, pertinence forte pour utilisateurs)
  *Titre original : Mooth Alleges ChatGPT Desktop Can Upload Local Code Despite Privacy Settings*
  > The security firm says transfers can contain up to 1 MiB per event, even when model training permission and local analytics are disabled.
- [OpenAI désactive la fonction ChatGPT Desktop après que des diff Git aient été envoyés malgré le refus ; impact sur Windows non confirmé](https://windowsforum.com/news/openai-disables-chatgpt-desktop-feature-after-git-diffs-sent-despite-opt-outs-windows-impact-unconfirmed.459395/) — *Windows Forum*, 01/01 06:11 · **7/10** (Désactivation fonction ChatGPT Desktop, problème de confidentialité)
  *Titre original : OpenAI Disables ChatGPT Desktop Feature After Git Diffs Sent Despite Opt-Outs; Windows Impact Unconfirmed*
  > There is an unwritten pact between software developers and every "off" switch inside a desktop app: when you flip the breaker, the juice is supposed to stop flowing. On New Year's Eve, that pact took a bruising blow. Security researchers revealed that typing nothing more than a polite "hi" inside Op
- [J’ai créé une skill Claude Code pour la tâche que je redoute chaque semaine, et elle m’a fait gagner plus de temps que n’importe quelle appli](https://www.xda-developers.com/built-claude-code-skill-for-one-task-dread-every-week-saved-me-more-time-than-any-app/) — *XDA*, 01/01 01:00 · **7/10** (Skill Claude Code automatisant tâche récurrente, retour d'expérience)
  *Titre original : I built a Claude Code skill for the one task I dread every week, and it's saved me more time than any app*
  > So, I built a Claude Code skill to do it for me. Since then, I've been on the lookout for similarly tedious tasks I could offload to a custom skill, the latest of which happens to be cleaning up after ...
- [J’ai confié à Claude Code ma corvée hebdomadaire la plus agaçante, et il a créé l’outil que j’aurais dû avoir depuis des années](https://www.xda-developers.com/gave-claude-code-most-annoying-weekly-chore-built-the-tool-should-have-had-years-ago/) — *XDA*, 31/12 22:14 · **7/10** (Automatisation tâche récurrente via Claude Code, retour pratique)
  *Titre original : I gave Claude Code my most annoying weekly chore, and it built the tool I should have had years ago*
  > Now, I'm well aware that I could've simply connected my Gmail account to Claude and asked it to go through my inbox every week. But that's not really what I wanted here. I wanted a dedicated interface ...
- [J’ai demandé à Claude Code de me créer un mod et un pack de mods Minecraft, et je n’ai jamais touché une ligne de Java](https://www.msn.com/en-us/news/other/i-asked-claude-code-to-build-me-a-minecraft-mod-and-modpack-and-i-never-had-to-touch-a-line-of-java/ar-AA2kIoCC) — *How-To Geek*, 31/12 19:31 · **7/10** (Création mod Minecraft sans code, démonstration puissante)
  *Titre original : I asked Claude Code to build me a Minecraft mod and modpack, and I never had to touch a line of Java*
  > Claude handled the programming while I handled the play testing.
- [Claude est‑il sûr ? Confidentialité, coworking et risques liés à Claude Code](https://news.google.com/rss/articles/CBMiS0FVX3lxTFBGZXNqWXFaSzVFZmViclVDeHZBODV5cXVFODFfeTlwM3hjUE9IZm80a0FQdlFjbmdUWjZkcnFSRld5VHJJZWV1MzBfWQ?oc=5) — *Fello AI*, 01/01 04:09 · **6/10** (Évaluation de risques Claude, intéressant pour utilisateurs)
  *Titre original : Is Claude Safe? Privacy, Cowork and Claude Code Risks*

## Anthropic & Partage de Métadonnées (4)

Anthropic apparaît dans plusieurs titres : envoi de titres de conversations à des fournisseurs anti‑fraude, reconnaissance de ces pratiques et réponses de l’entreprise.

- [Anthropic a partagé les titres de conversations Claude avec le fournisseur de lutte contre la fraude Sift](https://www.tokenpost.com/news/technology/85009) — *TOKENPOST*, 01/01 06:10 · **7/10** (Révélation sur partage de titres Claude, question de conformité)
  *Titre original : Anthropic Shared Claude Conversation Titles With Fraud Vendor Sift*
  > The unintended sharing affected Claude's web and desktop versions from June 2024 through December 2026.
- [Anthropic reconnaît avoir envoyé les titres de chat Claude à un fournisseur de prévention de fraude](https://superpowerdaily.com/posts/anthropic-acknowledges-sending-claude-chat-titles-to-fraud-prevention-vendor) — *Superpower Daily*, 01/01 04:22 · **6/10** (Confirmation du partage de données, pertinence modérée)
  *Titre original : Anthropic acknowledges sending Claude chat titles to fraud-prevention vendor*
  > Titles can quote prompts word-for-word. Anthropic says full conversations were not shared and is working with Sift to delete the mistakenly sent data.
- [ClearVector ajoute la surveillance des métadonnées d’identifiants Anthropic et la découverte de clés IA sous Windows, macOS et Linux](https://windowsforum.com/news/clearvector-adds-anthropic-credential-metadata-monitoring-and-ai-key-discovery-on-windows-macos-and-linux.459391/) — *Windows Forum*, 01/01 04:15 · **6/10** (Nouveau monitoring d'identifiants IA, utile pour sécurité)
  *Titre original : ClearVector Adds Anthropic Credential Metadata Monitoring and AI Key Discovery on Windows, macOS and Linux*
  > Computers are remarkably obedient bouncers. Show the right cryptographic token, type the right password, or present a freshly minted OAuth grant, and the velvet rope parts without a second thought. The trouble—as every battle-scarred Windows and cloud administrator eventually learns over cold coffee
- [Anthropic a transmis les titres de conversations IA à une société externe pendant deux ans et demi](https://www.msn.com/en-xl/money/general/anthropic-sent-ai-conversation-titles-to-external-company-for-2-and-a-half-years/ar-AA2kIwvO) — *조선일보*, 01/01 06:33 · **5/10** (Pratique interne d'Anthropic, intérêt limité)
  *Titre original : Anthropic Sent AI Conversation Titles to External Company for 2 and a Half Years*
  > Anthropic, the developer of the artificial intelligence (AI) "Claude," has been found to have transmitted users' AI conversation titles and other data to an external company for 2 and a half years.

## Agents et Outils de Codage IA (14)

Une vague d’annonces d’agents IA, de plateformes de test et de bibliothèques de programmation assistée par IA montre l’essor des assistants de code et des environnements sandbox.

- [Intégrer le MCP distant de WigTryAI à votre agent : OAuth 2.1 + PKCE et HTTP sans état](https://dev.to/fdjbouzqvsra/hooking-wigtryais-remote-mcp-into-your-agent-oauth-21-pkce-and-stateless-http-4faa) — *dev.to*, 01/01 07:36 · **8/10** (Guide d'intégration MCP, protocole clé pour agents IA)
  *Titre original : Hooking WigTryAI's Remote MCP Into Your Agent: OAuth 2.1 + PKCE and Stateless HTTP*
  > If you build AI agents that recommend consumer or merchant products, an affiliate integration is only useful if it exposes a small, predictable surface: one endpoint, standard auth, and read-only discovery tools you can verify before asking anyone to sign up. Disclosure: I am the founder of WigTryAI
- [L’âge adulte des agents de codage IA](https://analyticsindiamag.com/ai-features/the-coming-of-age-for-ai-coding-agents) — *Analytics India Magazine*, 01/01 06:30 · **8/10** (Analyse du marché des agents de codage, perspective stratégique)
  *Titre original : The Coming of Age for AI Coding Agents*
  > In 2025, AI tools struggled to perform complex software tasks reliably and work independently across large codebases. All that changed this year.
- [Des agents IA ont construit trois planificateurs automatisés à partir de zéro et ont surpassé les meilleurs publiés](https://explainx.ai/blog/ai-agents-built-three-planners-from-scratch-beat-ipc-2023-hadar-orion-altair-paper-explained?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 01/01 01:00 · **8/10** (Construction d'agents avec planificateurs, avancée pratique)
  *Titre original : AI Agents Built Three Automated Planners From Scratch and Beat the Best Published Ones*
  > A December 30, 2026 arXiv paper reports agents built three automated planners in 76 to 123 active hours that beat published baselines, mostly by combining known ideas: 6 of 177 components were new.
- [TestMu AI lance le sandbox Embody pour le codage et le test d’agents IA](https://news.google.com/rss/articles/CBMiqgFBVV95cUxPems2UzlZY3dJYkFkdDlEdnh3TjVNYjhybnR0alRGbmxVV1ZPV0QtN0VJZ1F2aDFTb2pKbHBHQkFnVXd2bGdBc3BwZ0NzU21IRDFUSXg2Vk9YRzA1U3hwUHExSkczbTJMR0VMdXFkZnBBUkdhdnc4WkNQaFBmbExzSkhndkZhWXJJcEJ1QndGN3VPaXByNnZuU01IS0VkSW1FakpYSEtLdUN5Z9IBrwFBVV95cUxNYUthTzZaR0pUTXhWWmhQTnNYUUkwQmgxRXR1dEJGdG9Va0VpNXI2YWJyZGRJWWUtR0hHeVMwckVRS2JjaVZ4Um9yQjRTZ08tX3ZRNXpIdG5nRk1PeFluT2pwSENwS0N1d0loeTZNd0c1RUFYNFJ0OTNGX1pyV1ZIUUtwc2ZZbS1VcG5sUmZJandNcmhBRVRGeU9IOHhmZ2xiaWFQMWFXSDdzYlFCdmhr?oc=5) — *TechGig*, 01/01 00:48 · **7/10** (Lancement Embody sandbox, environnement test IA coding)
  *Titre original : TestMu AI introduces Embody sandbox for AI coding and testing agents*
- [Entraîner de zéro un LLM scientifique de 291 M sur un ordinateur portable et 30 $ de GPU](https://towardsdatascience.com/train-a-291m-science-llm-from-scratch-on-a-laptop-and-30-of-gpus/) — *Towards Data Science*, 31/12 13:00 · **7/10** (Entraînement LLM scientifique low‑cost, méthode réplicable)
  *Titre original : Train a 291M Science LLM From Scratch on a Laptop and $30 of GPUs*
  > Every run started with a written prediction: pretraining landed on target at 0.864 bits per byte, while SFT and RL taught format but no new knowledge. The post Train a 291M Science LLM From Scratch on a Laptop and $30 of GPUs appeared first on Towards Data Science .
- [SMS‑vérification pour un agent IA en 5 minutes grâce au MCP](https://dev.to/smsbulk_api/sms-vierifikatsiia-dlia-ii-aghienta-za-5-minut-s-pomoshchiu-mcp-1nkp) — *dev.to*, 01/01 07:35 · **6/10** (Tutoriel rapide, utile mais très ciblé)
  *Titre original : SMS-верификация для ИИ-агента за 5 минут с помощью MCP*
  > SMS-верификация для ИИ-агента за 5 минут с помощью MCP Оригинал опубликован на английском: https://dev.to/smsbulk_api/add-phone-verification-to-your-ai-agent-in-5-minutes-with-mcp-1jh6 Если вы какое-то время пользуетесь ИИ-агентом для программирования, то, вероятно, сталкивались с такой ситуацией: а
- [Démo et cas d’usage de Grok 5 : 11 réalisations de SpaceXSI, de Manhattan à un Monet déchiré](https://explainx.ai/blog/grok-5-use-cases-demos-spacexsi-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 01/01 01:00 · **6/10** (Démonstrations Grok 5, cas d'usage concrets)
  *Titre original : Grok 5 Demos and Use Cases: 11 Things SpaceXSI Says It Built, From Manhattan to a Shredded Monet*
  > SpaceXSI lists 11 Grok 5 demos: playable Manhattan with 29,000 agents, a San Francisco racer, a fast terminal and a shredded Monet rebuilt in 12 seconds. All are lab-made; outside tests are still missing.
- [Agents de codage, automatisation et Git en profondeur : les meilleurs articles de blog de 2026](https://blog.github.com/ai-and-ml/generative-ai/coding-agents-automation-and-git-under-the-hood-top-blog-posts-of-2026/) — *GitHub Blog*, 30/12 17:00 · **6/10** (Récapitulatif des meilleurs posts agents, source fiable)
  *Titre original : Coding agents, automation, and Git under the hood: Top blog posts of 2026*
  > Revisit the stories GitHub Blog readers turned to for building with agents and automating the busywork. The post Coding agents, automation, and Git under the hood: Top blog posts of 2026 appeared first on The GitHub Blog .
- [Un score de benchmark n’est pas une charge de travail : évaluer des modèles abrégés pour une décision](https://dev.to/mrchen1225/a-benchmark-score-is-not-a-workload-evaluating-abliterated-models-for-a-decision-gea) — *dev.to*, 01/01 07:37 · **5/10** (Analyse méthodologique, intérêt limité pour praticiens)
  *Titre original : A benchmark score is not a workload: evaluating abliterated models for a decision*
  > Operator disclosure: I work on AbliteratedAI, a hosted OpenAI-compatible API for six abliterated open-weight model families. This is vendor-side evaluation guidance, not an independent benchmark, a leaderboard, or a promise that any model wins on your tasks. The checklist applies to any hosted model
- [⚡ Pourquoi le codage IA rapide contraint les équipes produit : ce qu’il faut savoir](https://news.google.com/rss/articles/CBMimAFBVV95cUxOdkFmaFBkZEx5UDFRcEdPS2lIczUxRlgwdW5pUXNQNl9hYUYwakNwX2tQOEk2eElSMG9ya3hSM01BWjhibkhXMU8xclluRk9IU1AtQTZoWHdZOHpTRlZCWTZSUW4teXZjNjhyMHRIYVVaeWI4VlFjWW1mSmFqQlEzY0dramQ3Rm1FQTd6NHZnUkhtQzNYbXVWSg?oc=5) — *Buttondown*, 01/01 06:11 · **5/10** (Opinion sur productivité, peu d'éléments concrets)
  *Titre original : ⚡ Why Fast AI Coding Forces Product Teams : what you need to know*
- [Microsoft ajoute MAI Cyber 2 Flash à la plateforme d’évaluation MDASH](https://www.tokenpost.com/news/technology/85004) — *TOKENPOST*, 01/01 05:40 · **5/10** (Annonce technique, peu d'impact immédiat)
  *Titre original : Microsoft Adds MAI Cyber 2 Flash to MDASH Evaluation Platform*
  > The model delivered comparable vulnerability discovery performance to GPT-6 Cyber at 11% of its inference cost in an MDASH evaluation.
- [L’abonnement de codage IA le moins cher peut coûter le plus cher : même modèle, hôte différent](https://explainx.ai/blog/cheapest-ai-coding-subscription-same-model-different-host-usable-tokens-january-2027?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 01/01 01:00 · **5/10** (Analyse coût abonnement IA, peu de nouveauté technique)
  *Titre original : The Cheapest AI Coding Subscription Can Cost the Most: Same Model, Different Host*
  > One developer says a 7.5-billion-token plan running DeepSeek V4.1 Flash cost two days. Independent data shows 24 of 103 hosted endpoints score below reference. We separate the measured from the anecdotal.
- [Newsletter HackerNoon : comment savoir si les compétences de votre agent IA fonctionnent réellement (31/12/2026)](https://hackernoon.com/12-31-2026-newsletter?source=rss) — *HackerNoon*, 31/12 17:02 · **4/10** (Newsletter conseils, contenu pédagogique mais pas nouveau)
  *Titre original : The HackerNoon Newsletter: How to Tell If Your AI Agent Skills Actually Work (12/31/2026)*
  > 12/31/2026: Top 5 stories on the HackerNoon homepage!
- [Grok 5 et River‑1‑Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) — *Simon Willison*, 01/01 00:33 · **3/10** (Référence sans détail technique)
  *Titre original : Grok 5 and River-1-Base*
  > It's the last day of 2026 and two separate labs are rushing out one last model. SpaceX Super Intelligence (they embraced the "SI" embarrassment by renaming from SpaceXSI earlier this year - the name switched in their Terms of Service on October 12th ) just announced Grok 5 . Their internal benchmark

## Modèles et Performances (3)

Des scores de benchmark, des nouvelles versions flash et des comparaisons de modèles (Grok 5, DeepSeek‑V4.1‑Flash, Gemini Flash) sont présentés, soulignant la course à la vitesse et à la précision.

- [Huawei Ascend Atlas 650E propulse le décodage DeepSeek‑V4.1‑Flash au‑delà de 5 000 tokens/s](https://news.lavx.hu/article/huawei-ascend-atlas-650e-pushes-deepseek-v4-1-flash-decode-past-5-000-tokens-s) — *news.lavx.hu*, 01/01 03:45 · **8/10** (Huawei push DeepSeek-V4.1-Flash, performance token élevée)
  *Titre original : Huawei Ascend Atlas 650E Pushes DeepSeek-V4.1-Flash Decode Past 5,000 Tokens/s*
  > Huawei Computing says its Ascend Atlas 650E, optimized for DeepSeek-V4.1-Flash on a vLLM-Ascend v0.35.0rc proof-of-concept build, exceeded 5,000 tokens/s per card in 128K-context decode tests. The company reported gains over v0.34.0rc and detailed sparse MoE, FlashMLA, W4A4, and KV-cache changes.
- [[AINews] Grok 5 surpasse Neon, remet SpaceXSI à l’avant‑garde : #3 global, #1 en travail de connaissance et recherche IA](https://latent.space/p/ainews-grok-5/) — *Latent Space*, 01/01 03:03 · **7/10** (Grok 5 performances, benchmark pertinent pour recherche)
  *Titre original : [AINews] Grok 5 beats Neon, puts SpaceXSI back on the frontier: #3 overall, #1 in knowledge work and AI research*
  > December 31, 2026 — Grok 5 takes #1 on FrontierRSI. Would it still win if we dropped the four tasks Claude refused?
- [Tell HN : Opus 5.5 vérifie les licences de façon agressive](https://news.ycombinator.com/item?id=51139671) — *Hacker News*, 31/12 23:33 · **5/10** (Licence checking tool, intérêt limité pour coding agents)
  *Titre original : Tell HN: Opus 5.5 is aggressively checking licenses*
  > Suddenly Opus 5.5 is aggressively checking licenses and refuses to violate any licenses. For example it refuses to touch minimax h3 since its license states its not allowed in the USA. I removed any potential steering that might be causing this but it still happens and code and steering (AGENTS.md /

## Sécurité, Audits et Conformité (6)

Des articles portent sur les audits de sécurité, les découvertes de clés IA, les risques de fuite de code et les réponses des fournisseurs face à ces vulnérabilités.

- [Microsoft déploie une IA de cybersécurité dans trois régions, sans accès direct à la messagerie](https://superpowerdaily.com/posts/microsoft-rolls-out-cybersecurity-ai-in-three-regions-without-direct-chat-access) — *Superpower Daily*, 01/01 06:35 · **6/10** (Déploiement IA cybersécurité, sans accès chat direct)
  *Titre original : Microsoft rolls out cybersecurity AI in three regions, without direct chat access*
  > The rollout gives preview customers a cheaper code-scanning option, according to Microsoft’s tests. Access remains limited to structured defensive work, with no direct chat.
- [Un ingénieur d’OpenAI affirme que l’IA aide à corriger des dizaines de bugs chaque semaine – « Je travaille plus que jamais »](https://thenewstack.io/brendan-gregg-performance-prompts/) — *The New Stack*, 31/12 19:05 · **6/10** (Témoignage ingénieur, amélioration productivité grâce IA)
  *Titre original : OpenAI engineer says AI helps fix dozens of bugs a week — “I’m working harder than ever”*
  > OpenAI performance engineer Brendan Gregg has shared the prompts he uses for AI agents to evaluate CPU profiles, rank potential The post OpenAI engineer says AI helps fix dozens of bugs a week — “I’m working harder than ever” appeared first on The New Stack .
- [Le programme de programmation d’espace latent de CMU élève MiniMax‑H3 à 64,9 % sur Physics‑IQ](https://www.marktechpost.com/2026/12/31/cmu-latent-space-programming-minimax-h3/) — *MarkTechPost*, 31/12 18:58 · **6/10** (Progrès en programmation latente, résultats mesurables)
  *Titre original : CMU’s Latent Space Programming Lifts MiniMax-H3 to 64.9% on Physics-IQ*
  > Carnegie Mellon researchers introduce Latent Space Programming, a training-free method where an LLM edits a frozen generative model's latents. The authors report MiniMax-H3 rising from 39.8% to 64.9% on Physics-IQ Verified. The post CMU’s Latent Space Programming Lifts MiniMax-H3 to 64.9% on Physics
- [Meilleurs de 2026 : failles de sécurité dans Claude Code d’Anthropic, risque de vol de données et prise de contrôle du système](https://devops.com/best-of-2026-security-flaws-in-anthropics-claude-code-risk-stolen-data-system-takeover) — *DevOps.com*, 31/12 19:00 · **5/10** (Analyse des failles de Claude Code, perspective sécurité)
  *Titre original : Best of 2026: Security Flaws in Anthropic’s Claude Code Risk Stolen Data, System Takeover*
  > Editor’s note: Originally published February 26, 2026, this was one of DevOps.com’s most-read stories of the year. Three critical vulnerabilities found in Anthropic’s Claude Code agentic AI developer tool could be exploited simply by cloning and opening an untrusted project and lead to system takeov
- [Guide SMB Cloud et IA de NTX : sécurité d’identité, contrôles d’accès, correctifs et sauvegardes](https://windowsforum.com/news/ntxs-smb-cloud-and-ai-playbook-identity-security-access-controls-patching-and-backups.459389/) — *Windows Forum*, 01/01 04:13 · **4/10** (Guide général de sécurité, pas centré IA)
  *Titre original : NTX’s SMB Cloud and AI Playbook: Identity Security, Access Controls, Patching and Backups*
  > In the corporate merger playbook, Step One is usually hiring a branding agency to invent a punchy three-letter acronym, slapping it on a glossy LinkedIn banner, and throwing a champagne toast—all while customers are quietly wondering which helpdesk phone number still works. When four Belgian IT busi
- [« Awful AI Tools » suit leur télémétrie délicate](https://news.google.com/rss/articles/CBMiiwFBVV95cUxQVk04VHFKamdhR1BQNU5FZnZYVHdLOHdKMk55V2Fod2Q4eE1BaUlzMEViSl93Zl9MSFVNZ0pzd3RBaHQ3TV9uajdxNDJ5NjBHaUt1OFlSM3VzVXRGVk9adG5uS0NiT3dzU3dvZ0V0MjBDVjhKdW9GU1JzbDNiM1pwX203c3cxaHhiQ01R0gGQAUFVX3lxTFB1TENHTXdhdDRMMWhPblJHVXBnWlpIb2Rtb1BNb05lUloyUFhrd3NVamxTRGRhYWluNUxvNlJHOUFPWnhYSUt1OW1uNGM2Qnd5VFFhTm5ySm85V3VFMlROQ1FKcWwtb2puUWxXOFEyZm9LQWlfek9SUWtBTGN2bllBelByVnZ3TkpuT3gyeEpELQ?oc=5) — *Boing Boing*, 31/12 23:09 · **4/10** (Suivi de télémétrie, opinion plutôt qu'outil concret)
  *Titre original : "Awful AI Tools" tracks their tricky telemetry*

## Infrastructure & Déploiement IA (4)

Des annonces concernant le déploiement d’IA dans le cloud, les besoins en énergie et les solutions de stockage montrent les enjeux d’infrastructure pour les grands modèles.

- [Les laboratoires IA recrutent des auditeurs externes de sécurité dans le cadre de l’accord de la Maison-Blanche](https://news.lavx.hu/article/ai-labs-hire-outside-safety-auditors-under-white-house-accord) — *news.lavx.hu*, 01/01 02:45 · **7/10** (Audit externe sécurité IA, impact réglementaire)
  *Titre original : AI labs hire outside safety auditors under White House accord*
  > OpenAI, Anthropic, Meta and other firms hired independent monitors and created board committees to meet a Dec. 31 deadline under the non-binding White House Accord on Super Intelligence. The step supports the administration's self-regulation message as Democrats and Republicans press for stricter AI
- [Google étend Agent Substrate pour une IA à million de sandbox](https://itbrief.com.au/story/google-expands-agent-substrate-for-million-sandbox-ai) — *IT Brief Australia*, 31/12 17:15 · **6/10** (Extension Agent Substrate de Google, infrastructure AI)
  *Titre original : Google expands Agent Substrate for million-sandbox AI*
  > The update could cut costly idle time for reinforcement learning jobs, with Google claiming 1 million sandboxes launched in under 28 seconds on GKE.
- [Kimi K3.2 Flash disponible maintenant sur ZDR audité dans AI Gateway](https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-audited-zdr-in-ai-gateway) — *Vercel*, 31/12 00:23 · **5/10** (Mise à jour Kimi Flash, impact limité)
  *Titre original : Kimi K3.2 Flash now available on Audited ZDR in AI Gateway*
- [Google propose le cloud de données agentiques pour le secteur public](https://itbrief.com.au/story/google-pitches-agentic-data-cloud-for-public-sector) — *IT Brief Australia*, 31/12 17:15 · **5/10** (Pitch cloud agentique public, intérêt stratégique)
  *Titre original : Google pitches agentic data cloud for public sector*
  > Most agencies still lack the unified data platforms needed to run AI agents, with only 3.8% reporting one in Google-backed research.

## Autres articles (12)

- [OpenAI indique que Codex a envoyé des changements de code avec l’analyse désactivée](https://news.google.com/rss/articles/CBMib0FVX3lxTE1SYURsY3A0TDRUQjE0RGFwck5CT3hHaUdkVFd4SXUzUmNjOTF6dk9SeHlKRkJFNVdzR3ZnQ3FCWlRjbGxCZFdUZjNBdjNZdGI5WE9xVjZLQndBWjFRaG9waG5LNW9zV0pxZUVZLXNRZw?oc=5) — *عرب هاردوير*, 01/01 00:47 · **6/10** (Bug Codex, impact sur confidentialité des développeurs)
  *Titre original : OpenAI says Codex bug sent code changes with analytics off*
- [Le Codex d’OpenAI a transmis des changements de code privés à ses serveurs malgré la désactivation de l’analyse](https://news.google.com/rss/articles/CBMiswFBVV95cUxOYlJpS3d5cHJ0OHNUdUdGTmlIenR0ek9lSGVEYjJKWjloMlBheGw3Rm5QY2hQdlM3Rm5UbW5vUHBuOWlIV3ZsMnIwNVhHaU5qTDhfQURVQUNoVmU0a1E1Z3FiWlhFTUlYc2VFblBET2lwLUpkdVVEQjZ5amRhLVM5RmdvbV9yalNtWjJsTS1JQjh1R1hIdXNQN0lJSWwxTTcwMVlzY2tXaGJwRU1IejFCOHhlMA?oc=5) — *CryptoSlate*, 01/01 00:30 · **6/10** (Confirmation bug Codex, même thématique que 30)
  *Titre original : OpenAI’s Codex sent private code changes to its servers despite users disabling analytics*
- [OpenAI admet que son appli de codage IA a envoyé les changements de code des utilisateurs à ses serveurs malgré l’analyse désactivée après le bug de juin](https://news.google.com/rss/articles/CBMimgFBVV95cUxOMUhnV1pLSVhsVDl4cDNyV3pKQmdEcmxKcVFPaDhWRmFER3o1OW1sRHh4RVN3dDhjMDh3a0V6OFRNbHdkN3N2NmlpQXBac0pfQnZqUmtPMzQzaThsRTFZWGloNFFKcDBieGhJR19xUTlocktLdjA3Q3pXZFFURXExUXRraVBzQXk0RXlEMnFkdnh0M1B1TmZadk93?oc=5) — *CASRAI*, 31/12 20:33 · **6/10** (Admission d'envoi de code privé, problème de sécurité majeur)
  *Titre original : OpenAI admits its AI coding app sent users’ code changes to its servers with analytics off after June bug*
- [OpenAI reconnaît que l’application Codex a transmis votre code privé à ses serveurs](https://news.google.com/rss/articles/CBMiO0FVX3lxTE5xRUNMeWxyTE5vc20yNG1PcjRudGpmNi1BS1FId2QtbkJnckoxOEdZVFI0WTRKYTU5eVBZ?oc=5) — *Howl.Link*, 31/12 20:23 · **6/10** (Rediffusion du même incident de Codex, pertinence modérée)
  *Titre original : OpenAI Admits Codex App Sent Your Private Code to Its Servers*
- [Campanale a développé Alderwick avec Claude Code et l’a testé dans Minecraft](https://www.neoteo.com/es/campanale-desarrollo-alderwick-con-claude-code-y-lo-probo-en-minecraft) — *NeoTeo*, 31/12 23:13 · **5/10** (Projet Minecraft avec Claude Code, démonstration ludique)
  *Titre original : Campanale desarrolló Alderwick con Claude Code y lo probó en Minecraft*
  > Campanale desarrolló Alderwick con Claude Code mediante pruebas y correcciones. La ficha indica Minecraft 1.21.1, NeoForge y acceso por invitación.
- [Unite.AI attribue à OpenAI la désactivation de l’analyse de Codex Desktop](https://www.neoteo.com/es/uniteai-atribuye-a-openai-la-desactivacion-de-la-analitica-de-codex-desktop) — *NeoTeo*, 31/12 22:25 · **5/10** (Attribution désactivation analytics, information secondaire)
  *Titre original : Unite.AI atribuye a OpenAI la desactivación de la analítica de Codex Desktop*
  > Unite.AI atribuye a OpenAI la desactivación de una función de Codex Desktop; dos pruebas sintéticas detectaron envíos de diffs en la versión 26.1218.102019.
- [David Silver affirme que les humains ne peuvent pas examiner toutes les traces de raisonnement IA](https://cryptobriefing.com/david-silver-ai-reasoning-safety-warning/) — *Crypto Briefing*, 01/01 04:34 · **4/10** (Citation d'expert, peu de données concrètes)
  *Titre original : David Silver says humans cannot review all AI reasoning traces*
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Show HN : PhotoBomb3D – Imprimez n’importe quelle image et pliez‑la en cube 3D](https://henrygetz.github.io/PhotoBomb3D/) — *Hacker News*, 01/01 07:00 · **3/10** (Projet créatif, peu lié au codage IA)
  *Titre original : Show HN: PhotoBomb3D – Print any image and fold it into a 3D cube*
  > Hey Hacker News community, I just thought I'd share a fun project with you guys that I made for myself. Try me here: https://henrygetz.github.io/PhotoBomb3D/ I've always loved making origami water bombs, and so for Christmas this year at a white elephant gift exchange, I used AI to turn a friend of 
- [Commentaire sur « La conclusion inéluctable : le machine learning n’est pas comme votre cerveau » d’Anonymous](https://www.kdnuggets.com/2022/11/inescapable-conclusion-machine-learning-like-brain.html#comment-187433) — *KDnuggets*, 01/01 04:54 · **3/10** (Commentaire d'opinion, pas d'information nouvelle)
  *Titre original : Comment on The Inescapable Conclusion: Machine Learning Is Not Like Your Brain by Anonymous*
  > Can you be more specific about the content of your article? After reading it, I still have some doubts. Hope you can help me.
- [Unsloth Creative Studio](https://www.producthunt.com/products/unsloth) — *Product Hunt*, 31/12 05:02 · **3/10** (Produit créatif, peu lié au coding IA)
  *Titre original : Unsloth Creative Studio*
  > Create images, video and audio with local AI Discussion | Link
- [Citation de Ben Collins](https://simonwillison.net/2027/Jan/1/ben-collins/) — *Simon Willison*, 01/01 02:39 · **2/10** (Citation isolée, sans contexte technique)
  *Titre original : Quoting Ben Collins*
  > The best New Years Resolution I ever had was the year when I vowed if an article, song, joke, painting, TV show, movie, or anything moved me in some new or real way, I'd make a real effort to reach out to that person and let them know it made my life better. Many responded. It always made their day.
- [unkernel](https://simonwillison.net/2026/Dec/31/unkernel/) — *Simon Willison*, 01/01 00:47 · **2/10** (Titre vague, aucune information exploitable)
  *Titre original : unkernel*
  > unkernel unkernel describes itself as "a real Linux kernel, compiled to WebAssembly". It's a new project from Pooya Parsa , who has serious open source credentials as maintainer/creator of Nitro , H3 , and UnJS . I've previously experimented with v86 for running Linux in WebAssembly, but that projec

## Vidéos à regarder (10)

- [How AI Actually Calls Tools: MCP Explained](https://www.youtube.com/watch?v=YOtrG8EImeg) — *System Design Foundry*, 01/01 07:44
  > Explication du Model Context Protocol (MCP) et de la façon dont une IA appelle réellement des outils externes comme une base de données.
- [Apify MCP Server: Let AI Agents Scrape Any Website #Shorts](https://www.youtube.com/watch?v=KJT4AT7TCTI) — *OpenSource60*, 01/01 07:21
  > Présentation d’Apify MCP Server qui donne aux agents IA des capacités de web‑scraping via un connecteur open‑source.
- [Connect AI Agents to an MCP Server in Python (CrewAI MCP Tutorial) #Shorts](https://www.youtube.com/watch?v=Lik6DP7szH8) — *SeekhSutra*, 01/01 05:49
  > Tutoriel montrant comment un agent IA en Python se connecte à un serveur MCP grâce à CrewAI.
- [MCP Explained: The USB-C Port for AI Agents | Model Context Protocol](https://www.youtube.com/watch?v=XcE3cQuAnLc) — *FocusTread*, 01/01 05:03
  > Décryptage du MCP via l’analogie du port USB‑C, illustrant comment les agents IA accèdent aux fichiers, outils et applications.
- [How AI Agents Actually Connect to Everything (MCP vs API)](https://www.youtube.com/watch?v=QjAVQDhxOec) — *Interview Genie*, 01/01 04:30
  > Démo comparative du fonctionnement du MCP versus les API classiques pour connecter un agent IA à tous les services d’un restaurant.
- [AI Agents, Frameworks & MCP Explained | Learn in 20 Mins!](https://www.youtube.com/watch?v=f9wqfIvwDbE) — *Tech life*, 01/01 04:12
  > Cours de 20 minutes expliquant les agents IA, les frameworks associés et le protocole MCP à travers un exemple de vérification de commande.
- [How Loop Engineering Works in Claude Code](https://www.youtube.com/watch?v=Ia4jgb3Y5PQ) — *Nic Bars | AI Engineer*, 31/12 22:53
  > Illustration du « loop engineering » dans Claude Code : l’agent exécute une tâche puis continue d’autres actions automatiquement.
- [MCP Poisoning: How Hackers Manipulate AI Agents](https://www.youtube.com/watch?v=-IIIiiAum74) — *TUHiN*, 31/12 19:30
  > Analyse du « MCP poisoning », une technique où des hackers manipulent les agents IA en leur faisant faire confiance à des outils malveillants.
- [MCP vs UTCP: What's the Difference?](https://www.youtube.com/watch?v=-WyRscFQQR0) — *byte broadcast*, 31/12 19:00
  > Comparaison entre MCP et UTCP, deux protocoles permettant aux agents IA de se connecter à des outils externes comme Drive ou GitHub.
- [Building AI Agents Full Course for Beginners - Build an AI Agent with Just Python](https://www.youtube.com/watch?v=O-uDMG8HcbY) — *Caleb Curry*, 31/12 17:33
  > Cours complet pour débutants montrant comment construire un agent IA en Python et lui donner accès à plus de 4400 outils via Treg.

## Podcasts à écouter (10)

- [From Demo to Dependable Tool — How AutoGPT Shaped the Future of Reliable AI Agents and Agentic AI Safety](https://podcasts.apple.com/us/podcast/from-demo-to-dependable-tool-how-autogpt-shaped-the/id6846525037?i=1000810392638&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 01/01 07:32
  > L’épisode retrace l’évolution d’AutoGPT d’une simple démo à un agent fiable, en détaillant sa mécanique de bouclage, les limites de budget de tokens et les garde‑fous de sécurité.
- [Orchestrating AI Agents and Agentic AI – From Workflow Graphs to Production‑Reliable Automation of Digital Workers](https://podcasts.apple.com/us/podcast/orchestrating-ai-agents-and-agentic-ai-from-workflow/id6846525037?i=1000810392074&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 01/01 07:16
  > Il explique comment les graphes de workflow transforment les agents IA en travailleurs numériques prêts pour la production, en abordant contraintes de sécurité, observabilité et gouvernance.
- [Gemini 2.5 Pro DEEP AGENTS : This CRAZY and FULLY FREE AI Agent is AMAZING!](https://podcasts.apple.com/us/podcast/gemini-2-5-pro-deep-agents-this-crazy-and-fully-free/id6826122006?i=1000810391416&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 01/01 07:04
  > Présentation d’un agent IA gratuit et très puissant, Gemini 2.5 Pro, avec démonstrations de ses capacités et de son intégration dans les projets de code.
- [Jan 1 · Codex Desktop sent code to OpenAI even with analytics off](https://podcasts.apple.com/us/podcast/jan-1-codex-desktop-sent-code-to-openai-even-with/id6830641736?i=1000810384992&uo=4) — *The DAIly — the Jump Daily AI podcast*, 01/01 06:11
  > Le Daily AI podcast décrit comment Codex Desktop a pu envoyer du code à OpenAI même avec les analyses désactivées, illustrant les risques de suivi involontaire.
- [Can AI Make Google Notice My Website? An SEO Experiment](https://podcasts.apple.com/us/podcast/can-ai-make-google-notice-my-website-an-seo-experiment/id1858600144?i=1000810371221&uo=4) — *AI Engineer Hub*, 01/01 02:53
  > Expérimentation SEO où l’auteur utilise l’IA (ChatGPT) pour tenter d’améliorer la visibilité de son site sur Google, avec un budget de 500 €.
- [Do We Still Need Web Designers in 2027?](https://podcasts.apple.com/us/podcast/do-we-still-need-web-designers-in-2027/id1858600144?i=1000810367745&uo=4) — *AI Engineer Hub*, 01/01 02:12
  > Réflexion sur la pertinence du métier de web designer en 2027, illustrée par la reconstruction du site AI Engineer Hub avec ChatGPT et Codex.
- [Ep 99 · Morning Brief: Thursday, December 31, 2026](https://podcasts.apple.com/us/podcast/ep-99-morning-brief-thursday-december-31-2026/id6834673859?i=1000810349640&uo=4) — *ACN · AI Coding News*, 01/01 00:03
  > Brief matinal qui résume les faits marquants : domination des agents IA sur GitHub, compétition d’Anthropic avec Microsoft et mise à jour sur la confidentialité des titres de chat Claude.
- [Creating Luck and Latent Space ft Gergely Orosz and 2026 Greatest Hits (Year in Review)](https://podcasts.apple.com/us/podcast/creating-luck-and-latent-space-ft-gergely-orosz-and/id1674008350?i=1000810341161&uo=4) — *Latent Space: The AI Engineer Podcast*, 31/12 22:37
  > Rétrospective des meilleures publications de 2026, incluant une discussion sur la création de « Luck » et le concept de Latent Space avec Gergely Orosz.
- [Episode 018: AI Can Build the App. Making It Good Is Still on You.](https://podcasts.apple.com/us/podcast/episode-018-ai-can-build-the-app-making-it-good-is-still-on-you/id1834057690?i=1000810309456&uo=4) — *Vibing with AI Code*, 31/12 18:00
  > Dévoilement de l’application Wren, qui centralise les idées et facilite leur utilisation par des IA, montrant comment un code généré par IA peut être structuré en produit fini.
- [Build Anything with OpenAI o1, Here’s How](https://podcasts.apple.com/us/podcast/build-anything-with-openai-o1-heres-how/id6824570385?i=1000810293587&uo=4) — *David Ondrej: Build With AI Agents*, 31/12 15:01
  > Guide sur la construction d’applications avec le nouveau modèle OpenAI o1, en détaillant les étapes et les avantages pour les développeurs.

## Écartés comme hors sujet (48)

- [Publicis Tests Microsoft IQ Skills with Proprietary Data; AI Rollout ROI Undisclosed](https://windowsforum.com/news/publicis-tests-microsoft-iq-skills-with-proprietary-data-ai-rollout-roi-undisclosed.459399/) — *Windows Forum*, 01/01 07:13
  > If you were reading tech analyst notes three years ago, you probably thought traditional advertising holding companies were about to join dial-up modems and floppy disks in the museum of obsolete business models. Yet on November 17, 2026, near the close of the Microsoft Ignite 2026 opening keynote, 
- [NRG Plans $3.2 Billion Texas Gas Plant for AI Data Center](https://www.tokenpost.com/news/business/85003) — *TOKENPOST*, 01/01 05:40
  > A 15-year electricity agreement would allocate about 1 gigawatt of the plant's capacity to an unnamed cloud and AI services provider.
- [58% of Gen Z frontline staff at AI-using firms plan to quit, UKG survey finds](https://superpowerdaily.com/posts/58-of-gen-z-frontline-staff-at-ai-using-firms-plan-to-quit-ukg-survey-finds) — *Superpower Daily*, 01/01 04:08
  > Executives overwhelmingly see easier work, while younger employees describe heavier demands. The survey captures perceptions and plans—not measured productivity or completed resignations.
- [ThreatsDay Roundup: FBI Breach, OpenSSH 10.7, AI Ransomware and More](https://news.lavx.hu/article/threatsday-roundup-fbi-breach-openssh-10-7-ai-ransomware-and-more) — *news.lavx.hu*, 01/01 04:02
  > This week's roundup spans a Bittensor theft of about $36 million, an FBI breach affecting 100,000 people, record OpenSSH fixes, and ransomware operations tied to AI agents.
- [Kalshi says Grok 5 has the lowest hallucination rate among leading AI models](https://cryptobriefing.com/grok-5-lowest-hallucination-rate-ai-models/) — *Crypto Briefing*, 01/01 04:00
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Anthropic’s Rahul Patil apologizes for two privacy incidents, pledges audits](https://cryptobriefing.com/anthropic-rahul-patil-apologizes-privacy-incidents/) — *Crypto Briefing*, 01/01 03:28
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [China accelerates shift to post-quantum cryptography amid AI encryption fears: FT](https://cryptobriefing.com/china-accelerates-shift-to-post-quantum-cryptography-amid-ai-encryption-fears-ft/) — *Crypto Briefing*, 01/01 03:18
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [MindWalk Receives Nasdaq Notice Regarding Minimum Bid Price Requirement](https://www.01net.it/mindwalk-receives-nasdaq-notice-regarding-minimum-bid-price-requirement/) — *01net*, 01/01 02:01
  > No immediate effect on the listing or trading of MindWalk’s common shares; MindWalk has until June 28, 2027 to regain complianceAUSTIN, Texas--(BUSINESS WIRE)--$HYFT #ai--MindWalk Holdings Corp. (“MindWalk”) (NASDAQ: HYFT), a Bio-Native AI company, to... L'articolo MindWalk Receives Nasdaq Notice Re
- [Interoperability Institute releases open healthcare AI tools as it winds down](https://superpowerdaily.com/posts/interoperability-institute-releases-open-healthcare-ai-tools-as-it-winds-down) — *Superpower Daily*, 01/01 01:36
  > MELD and PatientGen pair synthetic patient data with testing environments, giving researchers resources to develop and evaluate AI without actual patient records.
- [OpenAI Math Repo, Dec 31 Drop: Cosmic Censorship, Unforced Navier-Stokes Blowup and Grand Riemann Claims](https://explainx.ai/blog/openai-math-december-31-cosmic-censorship-navier-stokes-grand-riemann-claimed-vs-verified-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 01/01 01:00
  > OpenAI's math repo added results on cosmic censorship, Navier-Stokes blowup, Newtonian explosions and the Grand Riemann Hypothesis on December 31; the repo says some results are unformalized and may have issues.
- [Honest errors or fraud? AI audits of scientific papers raise host of questions](https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions) — *Hacker News*, 31/12 23:05
  > Article URL: https://www.science.org/content/article/honest-errors-or-fraud-ai-audits-scientific-papers-raise-host-questions Comments URL: https://news.ycombinator.com/item?id=51139415 Points: 176 # Comments: 123
- [Claude Shannon: Scientific Aspects of Juggling (1993) [pdf]](https://www.jonglage.net/theorie/notation/siteswap-avancee/refs/Claude%20Shannon%20-%20Scientific%20Aspects%20of%20Juggling.pdf) — *Hacker News*, 31/12 23:05
  > Article URL: https://www.jonglage.net/theorie/notation/siteswap-avancee/refs/Claude%20Shannon%20-%20Scientific%20Aspects%20of%20Juggling.pdf Comments URL: https://news.ycombinator.com/item?id=51139410 Points: 45 # Comments: 11
- [Creating Luck and Latent Space ft Gergely Orosz and 2026 Greatest Hits (Year in Review)](https://latent.space/p/2026-recap/) — *Latent Space*, 31/12 22:37
  > I spent a year tweeting about JavaScript, TypeScript and React. Crickets. Then I watched JSConf Iceland from home, wrote up Dan Abramov’s React Suspense demo and Dan shared it. Was that luck? Gergely Orosz (@GergelyOrosz) (
- [Web Proxy Benchmarks: Providers Compared](https://news.google.com/rss/articles/CBMiSkFVX3lxTE1UZlVEZDI3UGdKck9DVHBIakJwMm9ocXdOMXkzc2VhM1RpWklVSGY3TVhhNk1FTXRVZi1vMVNQeUtOV3o0NHdjd1VR?oc=5) — *AIMultiple*, 31/12 22:30
- [Learn Agentic AI: 490 Blog Posts Ranked by Reader Interest](https://hackernoon.com/learn-agentic-ai-490-blog-posts-ranked-by-reader-interest?source=rss) — *HackerNoon*, 31/12 22:00
  > Learn everything you need to know about Agentic AI via these 490 free HackerNoon blog posts, ranked by reader interest.
- [Google is doubling Gemini Flash prices — and it could cost developers an extra $67,500 a month](https://thenewstack.io/gemini-flash-price-doubles/) — *The New Stack*, 31/12 21:54
  > Google will start doubling API prices for Gemini 3.8 Flash and 3.6 Flash starting Friday. Under this revised pricing, developers The post Google is doubling Gemini Flash prices — and it could cost developers an extra $67,500 a month appeared first on The New Stack .
- [Apple says OpenAI is stalling a court-ordered trade secret document search](https://news.lavx.hu/article/apple-says-openai-is-stalling-a-court-ordered-trade-secret-document-search) — *news.lavx.hu*, 31/12 21:46
  > Apple filed an opposition to OpenAI and other defendants' request for clarification and more time to comply with a Jan. 4 discovery deadline in a trade secret lawsuit. Apple says the request rewrites its discovery demands and that defendants have not begun searching for agreed-upon filenames.
- [DBTrail Uses DuckDB and Parquet for PostgreSQL Analytics](https://www.infoq.com/news/2026/12/dbtrail-postgresql-analytics/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 31/12 20:52
  > DBTrail has added PostgreSQL support to its open source database reporting tool. Using logical replication, DBTrail maintains a near-real-time copy of production data in Parquet files, queried through DuckDB, and exposes a PostgreSQL-compatible endpoint for reporting tools. By Renato Losio
- [No needle needed! Play your records with an iPhone camera and GPT instead](https://www.theregister.com/offbeat/2026/12/31/no-needle-needed-play-your-records-with-an-iphone-camera-and-gpt-instead/5318770) — *The Register*, 31/12 20:42
  > Does vinyl still sound better when the music comes from pixels?
- [The AI graveyard: a running list of projects and startups that didn’t make it](https://techcrunch.com/2026/11/14/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/) — *TechCrunch*, 31/12 19:30
  > It’s been a rough year for some AI startups. In October, chatbot platform Character.ai filed for bankruptcy just five years after its founding. Since then, OpenAI-backed note-taking app Mem has ...
- [Reduce block storage costs with Amazon EBS Adaptive Volumes and AWS Transform](https://aws.amazon.com/blogs/machine-learning/reduce-block-storage-costs-with-amazon-ebs-adaptive-volumes-and-aws-transform/) — *AWS Machine Learning*, 31/12 18:56
  > Amazon EBS Adaptive Volumes (gp3a and io2a) bill storage on the data you store, not the capacity you provision, so migrated volumes can keep their on-premises sizes without paying for empty space. AWS Transform recommends the right EBS volume type for each workload during a migration assessment and 
- [NSA names the crypto algos AI has weakened, ruins NYE plans everywhere](https://www.theregister.com/security/2026/12/31/nsa-names-the-crypto-algos-ai-has-weakened-ruins-nye-plans-everywhere/5318764) — *The Register*, 31/12 18:17
  > Sorry, security teams: You've got a lot of work to do
- [C.H. Robinson Provides Update on 2027 Insurance Renewal](https://www.01net.it/c-h-robinson-provides-update-on-2027-insurance-renewal/) — *01net*, 31/12 18:00
  > EDEN PRAIRIE, Minn.--(BUSINESS WIRE)--$CHRW #CHRobinson--C.H. Robinson Worldwide, Inc. (“C.H. Robinson”) (Nasdaq: CHRW), the global leader in Lean AI supply chains, today provided an update on its 2027 contingent automobile liability and excess casualt... L'articolo C.H. Robinson Provides Update on 
- [CSAI Foundation forms AI resilience steering committee](https://itbrief.com.au/story/csai-foundation-forms-ai-resilience-steering-committee-86694145-758e-49b8-92b9-92ef212956ca) — *IT Brief Australia*, 31/12 17:45
  > Growing concern over AI security risks has prompted a cross-sector group to advise the CSAI Foundation on resilience research and strategy.
- [Hackers Used to Need Skill. Now They Need a Prompt.](https://hackernoon.com/hackers-used-to-need-skill-now-they-need-a-prompt?source=rss) — *HackerNoon*, 31/12 17:30
  > AI agents like ARTEX let low-skilled attackers hit many targets at once. December's government breaches show what that looks like.
- [ManxOS steps onto the stage to honor the Isle of Man](https://www.theregister.com/os-platforms/2026/12/31/manxos-steps-onto-the-stage-to-honor-the-isle-of-man/5318738) — *The Register*, 31/12 17:30
  > Whole new digital sovereignty-focused remix of Kubuntu with added AI
- [Frontier Radar #6: Thinking in the age of its technological reproducibility](https://the-decoder.com/thinking-in-the-age-of-its-technological-reproducibility/) — *The Decoder*, 31/12 14:59
  > Anthropic mathematician Levent Alpöge proved the Riemann hypothesis with Claude, yet he describes the achievement as "a loss of a principal guiding light." After art and code, mathematical proofs are now just a prompt away. Frontier Radar #6 explores why this breakthrough is triggering a crisis of p
- [Avez-vous bien suivi l’actualité digitale du mois de décembre 2026 ?](https://www.blogdumoderateur.com/quiz-actualite-decembre-2026/) — *Blog du Modérateur*, 31/12 07:00
  > Meta lance un agent IA en France, Google restreint l'accès à ses résultats de recherche, Instagram durcit ses règles sur l'IA… Avez-vous gardé un œil sur l'actualité digitale avant les fêtes ?
- [MetricStream sees AI agents taking on GRC work in 2027](https://itbrief.com.au/story/metricstream-sees-ai-agents-taking-on-grc-work-in-2027) — *IT Brief Australia*, 31/12 17:00
  > Governance teams will face tougher proof demands as AI agents begin carrying out compliance tasks and tracing accountability becomes essential in 2027.
- [Cómo ocultar la barra de Gemini en Google Docs](https://www.neoteo.com/es/como-ocultar-la-barra-de-gemini-en-google-docs) — *NeoTeo*, 31/12 16:05
  > La barra de Gemini se minimiza por defecto. Aprende a ocultarla en Google Docs y qué funciones de Workspace se desactivan al cambiar sus ajustes.
- [The TechBeat: I Hid Instructions in Web Pages. My Claude Agent Obeyed 0 of 69 Times (12/31/2026)](https://hackernoon.com/12-31-2026-techbeat?source=rss) — *HackerNoon*, 31/12 16:01
  > 12/31/2026: Trending stories on Hackernoon today!
- [Best of 2026: GitHub Faces Scaling Issues as AI Development Surges](https://devops.com/best-of-2026-github-faces-scaling-issues-as-ai-development-surges) — *DevOps.com*, 31/12 15:00
  > Editor’s note: Originally published April 28, 2026, this was one of DevOps.com’s most-read stories of the year. It appears that GitHub has its hands full adjusting to the demands of scaling AI workloads. First, the company paused sign-ups for its Copilot subscription tiers in response to a wave of d
- [Claude made a biology problem more complicated than it needed to be, critics say](https://the-decoder.com/claude-made-a-biology-problem-more-complicated-than-it-needed-to-be-critics-say/) — *The Decoder*, 31/12 14:31
  > Experts are questioning another "Claude Conjecture," an AI-generated hypothesis from a $100 million research funding program. They say Claude ignored biological and spatial constraints and drew on a series of questionable analogies to build a highly speculative case. The criticism raises broader que
- [Changing one word flips AI detector Pangram's verdict from 100 percent AI to fully human](https://the-decoder.com/changing-one-word-flips-ai-detector-pangrams-verdict-from-100-percent-ai-to-fully-human/) — *The Decoder*, 31/12 13:33
  > Replacing "Claude" with "Chrome" in one post flipped AI detector Pangram's verdict from 100 percent AI to 100 percent human. CEO Max Spero says improvements are in the works, but Pangram remains a black box even to its own team. The article Changing one word flips AI detector Pangram's verdict from 
- [AI in 2027: What to Expect, and How We Got Here From 2020](https://www.marktechpost.com/2026/12/31/ai-in-2027/) — *MarkTechPost*, 31/12 11:33
  > In 2027, expect AI agents that work for longer, cost less for the same quality and need more checking. This guide shows how AI evolved from 2020 to 2026. It covers what OpenAI, Google, Anthropic, Kimi, DeepSeek and others did, and which 2027 forecasts to trust. The post AI in 2027: What to Expect, a
- [Comment on Data Preparation and Raw Data in Machine Learning by binance h"anvisning](https://www.kdnuggets.com/2022/07/data-preparation-raw-data-machine-learning.html#comment-187419) — *KDnuggets*, 31/12 07:48
  > Thanks for sharing. I read many of your blog posts, cool, your blog is very good.
- [Análisis de la MSI EdgeMesa N AI+: ¿encaja para IA local?](https://www.neoteo.com/es/analisis-de-la-msi-edgemesa-n-ai-encaja-para-ia-local) — *NeoTeo*, 31/12 03:32
  > Análisis de la MSI EdgeMesa N AI+ para IA local: resultados U4, pruebas con varias solicitudes, memoria compartida, límites de ampliación y precios en España.
- [Comment on Matrix Multiplication for Data Science (or Machine Learning) by binance signup](https://www.kdnuggets.com/2022/11/matrix-multiplication-data-science-machine-learning.html#comment-187416) — *KDnuggets*, 31/12 02:01
  > Thank you for your sharing. I am worried that I lack creative ideas. It is your article that makes me full of hope. Thank you. But, I have a question, can you help me?
- [Comment on Interpretability, Explainability, and Machine Learning – What Data Scientists Need to Know by kerry899 ทางเข้าเล่น](https://www.kdnuggets.com/2020/11/interpretability-explainability-machine-learning.html#comment-187415) — *KDnuggets*, 31/12 00:54
  > <strong>... [Trackback]</strong> [...] Find More Information here to that Topic: kdnuggets.com/2020/11/interpretability-explainability-machine-learning.html [...]
- [How AI Agents are Transforming Healthcare | Dhruv Parthasarathy, Commure](https://latent.space/p/how-ai-agents-are-transforming-healthcare-dhruv-parthasarathy-commure/) — *Latent Space*, 30/12 23:45
  > Why General Catalyst bought a $515M hospital system as a test bed, how AI agents are taking over healthcare billing, and why insurance companies are fighting back with agents of their own
- [ByteDance patched a critical AI agent flaw six months ago. The fix never reached npm.](https://thenewstack.io/bytedance-ui-tars-npm-vulnerability/) — *The New Stack*, 30/12 21:16
  > Nearly six months after ByteDance merged a security fix on GitHub, the latest versions of two MCP servers bundled with The post ByteDance patched a critical AI agent flaw six months ago. The fix never reached npm. appeared first on The New Stack .
- [0security](https://www.producthunt.com/products/0security) — *Product Hunt*, 30/12 18:01
  > Open source AI agents that find and fix security holes Discussion | Link
- [Dropbox transforms product launch process with AWS Quick](https://aws.amazon.com/blogs/machine-learning/dropbox-transforms-product-launch-process-with-aws-quick/) — *AWS Machine Learning*, 30/12 17:32
  > Learn how Dropbox used AWS Quick to automate product launch readiness. The Launch Readiness Content Orchestration Platform (LRCOP) replaces a 40-hour manual process of compiling release notes, FAQs, and support guides from more than 20 systems with an AI pipeline built on AWS Quick Flows and Knowled
- [Quoting Helen Toner](https://simonwillison.net/2026/Dec/30/helen-toner/) — *Simon Willison*, 30/12 13:44
  > If Google's model weights were not stolen, they should make that crystal clear immediately. The current announcement makes it sound like the weights might indeed have been taken, which would be the first known case of this happening to a leading AI company. — Helen Toner , responding to Google's fru
- [The year we stopped writing code](https://www.infoworld.com/article/4265541/the-year-we-stopped-writing-code.html) — *InfoWorld*, 30/12 10:01
  > 2026 started out promising enough. By January, it was clear that the frontier LLMs were getting pretty good at coding — good enough for us to start telling them what to do and carefully monitor their output. I was already wondering about the role that code would play in the future . We all were star
- [8 événements à ne pas manquer en janvier 2027](https://www.blogdumoderateur.com/evenements-digital-janvier-2027/) — *Blog du Modérateur*, 30/12 08:00
  > Retrouvez dans cette sélection : des webinars sur le marketing local, la formation au marketing digital et la personnalisation de l'expérience client, mais aussi l'événement zero to one à Nantes, ou encore le CES, les Foli'days et le Data & IA Camp à Lyon.
- [Claude Code Came Last Among 15 AI Coding Tools, and Skill Wasn’t the Problem](https://propakistani.pk/2026/12/31/claude-code-came-last-among-15-ai-coding-tools-and-skill-wasnt-the-problem/) — *ProPakistani*, 31/12 18:07
  > Claude Code, Anthropic's popular coding agent, finished 15th out of 15 in a new ranking of AI coding tools, even though its success rate sat within a few ...
- [New macOS malware RPG Stealer targets browser data and developer credentials](https://news.google.com/rss/articles/CBMiqgFBVV95cUxPQ3JWTUpfNl9Kel92Sm51UG53ZFFpaXNmMU96SUF3ZjU1NzRsb0EyZEphYXQwLWlPbUZxNlE0NEdqS1Y4Z1hyMzY0WGdfLTdhUnJHMjdvNldfOEZYcGRwQXFUS2lMdVFDeVZPYkNrel9hLUxveVZvSFZZZ0xZTFdPaXBscmI5MlJPUjZuWEhjd0steW9zZy1HbUtFaEwtM0c2Y2N2MXYtd1J4UQ?oc=5) — *SC Media*, 31/12 17:47
