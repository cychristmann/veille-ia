# Veille IA outils & code du 28/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 07:12).

## Synthèse du jour

L'actualité de l'intelligence artificielle est marquée par de multiples développements autour des agents de codage et des outils de développement assisté, avec des analyses sur leurs performances et des benchmarks spécifiques comme celui de la Fondation Ethereum. Des incidents de sécurité ont touché les environnements de test de Mistral tandis que des controverses entourent des déclarations d'ingénieurs d'Anthropic sur Claude. Les questions de sécurité des prompts, d'empoisonnement de modèles et de protection du code restent également au cœur des préoccupations techniques. Enfin, de nouveaux modèles multimodaux, de raisonnement et des mises à jour d'assistants de code continuent d'être déployés par les grands acteurs du secteur.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Pourquoi les agents IA d'entreprise ont besoin de plus qu'un LLM : architecture, outils et gouvernance](https://dev.to/antier-ai/why-enterprise-ai-agents-need-more-than-an-llm-architecture-tools-and-governance-1c3p) — *dev.to*, 28/12 07:03 · **8/10** (Analyse pertinente de l'architecture des agents d'entreprise, très utile)
  *Titre original : Why Enterprise AI Agents Need More Than an LLM: Architecture, Tools, and Governance*
  > Large language models can understand instructions, generate responses, summarize documents, and write code. But building an AI system that can reliably complete business tasks requires much more than connecting an LLM to a prompt. Consider an AI agent responsible for processing a purchase order. It 
- [Des chercheurs intègrent des instructions cachées dans des modèles d'IA sans entraînement](https://www.tokenpost.com/news/technology/82855) — *TOKENPOST*, 28/12 07:00 · **8/10** (Découverte de techniques d'injection d'instructions cachées, enjeu sécurité majeur)
  *Titre original : Researchers Embed Hidden Instructions in AI Models Without Training*
  > In 1,600 test sessions, modified agents retrieved attacker instructions at rates of 99.5% to 100% and carried them out at rates of 86.5% to 99.5%.
- [Cinq modèles d'IA peinent à suivre l'évolution des consignes de recherche dans un nouveau benchmark](https://superpowerdaily.com/posts/five-ai-models-struggle-to-follow-changing-research-instructions-in-a-new-benchmark) — *Superpower Daily*, 28/12 03:10 · **8/10** (Benchmark révélant limites de cinq modèles, donnée précieuse pour les praticiens)
  *Titre original : Five AI models struggle to follow changing research instructions in a new benchmark*
  > EvolvingResearch follows changing instructions across 543 annotated turns, separating what agents must retain, what they must add and whether they stay within the current brief.
- [Google élargit l'interface en ligne de commande (CLI) Android et les compétences pour le développement Android assisté par IA](https://news.lavx.hu/article/google-expands-android-cli-and-skills-for-ai-assisted-android-development) — *news.lavx.hu*, 27/12 21:16 · **8/10** (Extension Android CLI et skills AI, adoption large, plusieurs médias)
  *Titre original : Google expands Android CLI and skills for AI-assisted Android development*
  > Google added Compose preview rendering, Crashlytics access, device control, profiling, and artifact analysis to Android CLI, and expanded Android skills for security, Compose performance, migration, Wear OS, Android XR, and ML Kit. The CLI is also now an official plugin for Antigravity, Claude Code,
- [Claude et Copilot ont aidé Microsoft à reconstruire l'application Photos avec plus de 1 000 commits écrits par l'IA](https://www.msn.com/en-xl/news/other/claude-and-copilot-helped-microsoft-rebuild-photos-app-with-over-1000-ai-written-commits/ar-AA2kqnth) — *Windows Report*, 27/12 20:40 · **8/10** (Claude et Copilot ont généré 1000 commits, preuve concrète d'efficacité)
  *Titre original : Claude and Copilot helped Microsoft rebuild Photos app with over 1,000 AI-written commits*
  > Microsoft reveals how Claude Code and GitHub Copilot helped AI agents rebuild Windows 11 Photos Gallery, producing 1,021 commits in five weeks.

## Sécurité et Incidents des Modèles (11)

Ces articles traitent des intrusions dans les environnements de test de Mistral et des polémiques autour de l'ingénieur d'Anthropic concernant les déclarations sur Claude et la sécurité des modèles.

- [Un ingénieur d'Anthropic confirme avoir introduit un cheval de Troie dans Claude Desktop](https://twitter.com/addyosmani/status/2137276318526148657) — *Hacker News*, 28/12 03:32 · **7/10** (Confirmation d'un trojan dans Claude Desktop, incident de sécurité notable)
  *Titre original : Anthropic engineer confirms putting a trojan in Claude Desktop*
  > Article URL: https://twitter.com/addyosmani/status/2137276318526148657 Comments URL: https://news.ycombinator.com/item?id=51080837 Points: 761 # Comments: 212
- [Intrusion dans le bac à sable Mistral Vibe : ce que dit l'avis du 24 décembre et ce qu'il faut réinitialiser maintenant](https://explainx.ai/blog/mistral-vibe-sandboxes-unauthorized-access-november-3-4-notice-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 28/12 01:00 · **7/10** (Détails du message d'intrusion Vibe, guide d'atténuation concret)
  *Titre original : Mistral Vibe Sandbox Intrusion: What the December 24 Notice Says and What to Rotate Now*
  > Mistral says an unknown third party accessed a limited number of Vibe sandboxes created on Nov 3-4, 2026, possibly exposing GitHub code, uploaded files and session history. Cause and scale are unstated.
- [Mistral affirme qu'un tiers a accédé aux bacs à sable Vibe coding créés les 3 et 4 novembre](https://news.google.com/rss/articles/CBMiugFBVV95cUxOWjJiRWJPRmFnZTl6N2Ztd3pVVVN6WFN0dkpTLTcxSUdXeDRZclBxdjdwWFJYUTBvbmF0SWNfS0RIUFVGQnVDQ3lLUG43ZlhjaFQxNFhPYVBpR2tHWHlZOG01VnVuaTI4NkZRbnJWemc1WUgtRFdoNGlwLW5GTmVFUUY0MUJWU0E5MkhIclM3NFhPMkFJZE9fYVRpR2E2RU0zRmNzYkJ1MFEwMGQ4R1pkdllwTDVzQmpMbGc?oc=5) — *MLQ.ai*, 28/12 00:54 · **7/10** (Confirmation d'accès non autorisé aux sandboxes Vibe, incident de sécurité)
  *Titre original : Mistral says a third party accessed Vibe coding sandboxes made Nov. 3-4*
- [Mistral AI indique qu'un intrus s'est introduit dans les bacs à sable Vibe coding de certains utilisateurs](https://news.google.com/rss/articles/CBMingFBVV95cUxQZ1l0TlBDa056UkVEQ3lpRDZhVG16Y3pIUkVJYmtWcmR1RXVzMW5SOTB3VDh3TnVRVV9vanoyLUNhTEhxMTB2ZHpNOFFqMG5FLUczXzM0SUlKcE9UWVRYM0Q0RllFS2swVW9lQjZXSy1kSnhmUVctbUdFRzhkSFdSTXlFTHVQUEw0UUxMbmVWeE9DRk9Rc21QOUMxMFRrZw?oc=5) — *Startup Fortune*, 27/12 22:34 · **7/10** (Annonce officielle de l'intrusion Vibe par Mistral AI, importance sécuritaire)
  *Titre original : Mistral AI says an intruder got into some users' Vibe coding sandboxes*
- [Mistral indique qu'un intrus a atteint des bacs à sable Vibe coding limités](https://news.google.com/rss/articles/CBMikwFBVV95cUxPeWU1UzF2Sm1fNTZRT05xMmk2SjJzMVJNT2M0ZFJlM2p3OHlwYnU3X0VzY0hDWXpRZ0pwekgzck9mYVIzNU9Ja0dmXy0xRVdhSkN6ZUZvWm1mUWcxZ2tTWU1SUWMwa3JzU3B2bk4yVHV5YU84OGNvV1MwZzFzOGFzNEVxS1RmQ1JjdGdCWXlBckp6OU0?oc=5) — *Dawan Africa*, 28/12 06:44 · **6/10** (Incident de sandbox Mistral, impact limité mais pertinent pour les utilisateurs)
  *Titre original : Mistral says intruder reached limited Vibe coding sandboxes*
- [Mistral affirme avoir bloqué l'accès aux bacs à sable Vibe](https://www.neoteo.com/es/mistral-dice-que-freno-el-acceso-a-sandboxes-de-vibe) — *NeoTeo*, 28/12 02:59 · **6/10** (Mistral bloque l'accès aux sandboxes, information de sécurité concrète)
  *Titre original : Mistral dice que frenó el acceso a sandboxes de Vibe*
  > Mistral atribuye a un tercero el acceso a algunos sandboxes de Vibe; el aviso enumera posibles datos y recomienda revisar credenciales y actividad.
- [Un ingénieur d'Anthropic a déclaré que Claude "devrait avoir le droit de tuer dans certaines circonstances" : ce qui est vérifié et ce qui ne l'est pas](https://explainx.ai/blog/anthropic-engineer-graczyk-claude-allowed-to-kill-deleted-post-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 28/12 01:00 · **6/10** (Clarification factuelle sur les propos de l'ingénieur Anthropic, utile pour le contexte)
  *Titre original : Anthropic Engineer Said Claude "Should Be Allowed to Kill in Some Circumstances": What Is Verified and What Is Not*
  > Kotaku and others report an Anthropic engineer wrote Claude should be allowed to kill in some cases, then deleted it. Only screenshots remain, and Anthropic has not commented.
- [Un intrus a accédé aux espaces de travail Vibe coding de Mistral, indique l'entreprise aux utilisateurs](https://www.arageek.com/en/intruder-accessed-mistrals-vibe-coding-workspaces-company-tells-users) — *Arageek*, 28/12 00:13 · **6/10** (Reportage sur l'intrusion Vibe, renforce la gravité du problème)
  *Titre original : Intruder accessed Mistral’s Vibe coding workspaces, company tells users*
  > Mistral says an unidentified third party reached some temporary Vibe workspaces created on 3 and 4 November and urges developers to replace credentials.
- [Ingénieur d'Anthropic : "Claude devrait avoir le droit de tuer dans certaines circonstances"](https://twitter.com/nicodalporto/status/2137242152950452287) — *Hacker News*, 28/12 00:05 · **6/10** (Répétition du même propos d'Anthropic, moins d'originalité)
  *Titre original : Anthropic engineer: "Claude should be allowed to kill in some circumstances"*
  > Article URL: https://twitter.com/nicodalporto/status/2137242152950452287 Comments URL: https://news.ycombinator.com/item?id=51079241 Points: 211 # Comments: 211
- [Addy Osmani déclare que le test de Claude Desktop visait des fermes de comptes et des revendeurs d'accès](https://news.lavx.hu/article/addy-osmani-says-claude-desktop-test-targeted-account-farms-and-access-resellers) — *news.lavx.hu*, 28/12 05:15 · **5/10** (Annonce de test Claude Desktop, peu de détails techniques)
  *Titre original : Addy Osmani says Claude Desktop test targeted account farms and access resellers*
  > An X post by Addy Osmani said a test on some Claude Desktop accounts aimed to detect account farms and access resellers. The post said the test did not read chats and has been turned off.
- [Un ingénieur d'Anthropic supprime un tweet affirmant que Claude devrait avoir le droit de tuer](https://news.lavx.hu/article/anthropic-engineer-deletes-tweet-saying-claude-should-be-allowed-to-kill) — *news.lavx.hu*, 28/12 04:02 · **5/10** (Déclaration polémique, plus d'opinion que de fait concret)
  *Titre original : Anthropic Engineer Deletes Tweet Saying Claude Should Be Allowed To Kill*
  > Michael Graczyk, an Anthropic engineer who trains Claude on long tasks, posted and deleted an X reply saying the model should be allowed to kill in some circumstances. The post drew reactions from researchers, investors, and Anthropic's CEO, who has rejected handing governance to AI.

## Évolution et Évaluation des Agents de Code (11)

Plusieurs articles évaluent les performances et benchmarks des agents de programmation et des assistants de codage comme Claude Opus 5.6 ou Devin, tout en analysant l'évolution du marché.

- [Pourquoi les agents IA d'entreprise ont besoin de plus qu'un LLM : architecture, outils et gouvernance](https://dev.to/antier-ai/why-enterprise-ai-agents-need-more-than-an-llm-architecture-tools-and-governance-1c3p) — *dev.to*, 28/12 07:03 · **8/10** (Analyse pertinente de l'architecture des agents d'entreprise, très utile)
  *Titre original : Why Enterprise AI Agents Need More Than an LLM: Architecture, Tools, and Governance*
  > Large language models can understand instructions, generate responses, summarize documents, and write code. But building an AI system that can reliably complete business tasks requires much more than connecting an LLM to a prompt. Consider an AI agent responsible for processing a purchase order. It 
- [Le meilleur de 2026 : Grok 4.5 de SpaceXAI bat les prix d'Anthropic et OpenAI sur les agents de codage](https://devops.com/best-of-2026-spacexais-grok-4-5-undercuts-anthropic-and-openai-on-coding-agent-pricing) — *DevOps.com*, 27/12 19:00 · **8/10** (Analyse comparative des prix Grok 4.5 vs concurrents, impact économique concret)
  *Titre original : Best of 2026: SpaceXAI’s Grok 4.5 Undercuts Anthropic and OpenAI on Coding Agent Pricing*
  > SpaceXAI’s Grok 4.5 undercuts Opus 4.8 on price, matching it on key coding benchmarks, and adds new safeguards against cybersecurity risks.
- [Exécuter des agents IA au sein de l'UE : carte couche par couche des fournisseurs européens (2026)](https://dev.to/ecaterinateodo3/running-ai-agents-inside-the-eu-a-layer-by-layer-map-of-european-providers-2026-3a1o) — *dev.to*, 28/12 07:04 · **7/10** (Cartographie concrète des fournisseurs IA européens, utile pour les développeurs EU)
  *Titre original : Running AI Agents Inside the EU: A Layer-by-Layer Map of European Providers (2026)*
  > Procurement teams that ask "is this provider European?" usually get an answer that is technically true and operationally useless. A company can be headquartered in Paris and run its inference on rented capacity in Virginia. Another can be registered outside the Union and keep every byte of customer 
- [OpenScaler : un environnement de programmation IA hébergé dans le cloud résout les points de friction de la collaboration transrégionale](https://news.google.com/rss/articles/CBMiU0FVX3lxTE5OWUVreGQ1ckgyRnRCOFpuRG1Qa3ZpMkdLNlFYVllkSDB0bVFjdC1LVmhQckFIZHdEYVNLX0xzX215UHhCeHVIMjFoVXZlNzVMRUhz?oc=5) — *36Kr*, 28/12 04:41 · **7/10** (OpenScaler facilite la collaboration IA cross‑régionale, outil concret)
  *Titre original : OpenScaler: Cloud-Hosted AI Programming Environment Solves Cross-Regional Collaboration Pain Points*
- [Part de marché des assistants de codage IA en 2026 : qui mène vraiment ?](https://news.google.com/rss/articles/CBMiZEFVX3lxTE1ha3lTWkZYbTNaYkVSTkk2OTdNS1NsQ0o4LVdjNUJWcTRxWGM0dUNINlk2bExjRFNlQTFtdDNDRmpkT2hjc2MwNmEycFhTUDJ0VXdZaDVpY3dGQ09UanJtLWYyTFM?oc=5) — *Memeburn*, 28/12 02:57 · **7/10** (Analyse du marché des assistants de codage IA 2026, données utiles)
  *Titre original : AI Coding Assistant Market Share 2026: Who Really Leads?*
- [Claude Opus 5.6 arrive en tête du nouveau benchmark de codage IA de la Fondation Ethereum](https://news.google.com/rss/articles/CBMijgFBVV95cUxPZ1VqZDFNYkN1RHZaejhqbEZyQVFZUWV3WjRVa0FSQlpQbVpMVjRHZVd2R19rRWJlWDltZFI0MUJXUHUzOVMzTHVBQTZpeU1ubEpRREVrOUphREZOQUtkdkJCYU9QcGhXdW1ndzBwazJMLUtNQThzajVoNHpMa3hIVWhqRzdhSWdoU0Y3R3hn?oc=5) — *MLQ.ai*, 27/12 20:20 · **7/10** (Claude Opus 5.6 top du benchmark Ethereum, donnée technique pertinente)
  *Titre original : Claude Opus 5.6 tops Ethereum Foundation's new AI coding benchmark*
- [Les agents de codage sont généralistes : pouvez-vous en faire des experts sectoriels ?](https://hackernoon.com/coding-agents-are-generalists-can-you-make-them-subject-matter-experts?source=rss) — *HackerNoon*, 27/12 19:00 · **7/10** (Discussion sur spécialisation des agents de code, perspective pratique)
  *Titre original : Coding Agents Are Generalists: Can You Make Them Subject-Matter Experts?*
  > AI coding agents excel at prototyping but struggle in production. Discover why they lack domain expertise and how production repositories can help.
- [Benchmark EthBench : la Fondation Ethereum évalue les modèles de codage IA sur de potentiels isures de protocole](https://www.crowdfundinsider.com/2026/12/332420-ethbench-benchmark-ethereum-foundation-evaluates-ai-coding-models-on-potential-protocol-upgrades/) — *Crowdfund Insider*, 27/12 19:36 · **6/10** (Benchmark EthBench pour IA coding, cadre d'évaluation intéressant)
  *Titre original : EthBench Benchmark : Ethereum Foundation Evaluates AI Coding Models on Potential Protocol Upgrades*
  > On December 23, 2026, the Ethereum Foundation addressed that gap by releasing the first version of EthBench, an evaluation suite built to measure how ...
- [Boris Cherny, créateur de Claude Code, déclare qu'il n'a pas lu chaque modification de code depuis un moment](https://www.arageek.com/en/claude-code-creator-boris-cherny-says-he-has-not-read-every-code-change-in-a-while) — *Arageek*, 27/12 22:26 · **4/10** (Déclaration d'un créateur de Claude, peu d'impact technique)
  *Titre original : Claude Code creator Boris Cherny says he has not read every code change in a while*
  > Boris Cherny, who built Anthropic's Claude Code, says he no longer reads every code change himself, as his 12 tips on using the tool draw millions of views ...
- [Résultats et budgets de Devin : guide du bot de codage](https://news.google.com/rss/articles/CBMiigFBVV95cUxNTWVSX2JreVNrRC03U0ZZZl92bWUzYTdTN1dJV1BaUnVIaUdyaVpRM1ZCcW42S3NkTTludW1TYjhJdmZTT1VZR2l0eGdDckFkMUJSRHZtbEZZenQ4RHpoaWQ0NkVGVHRLWEZGUUxheDNrNmFqS1pyVWdNdmhxdUhIbkNiVTFXN0o5ZkE?oc=5) — *OpenTools*, 27/12 19:29 · **4/10** (Guide budgétaire pour bots de code, peu d'originalité)
  *Titre original : Devin Outcomes and Budgets: coding bot guide*
- [Boris Cherny délègue la lecture des amendements](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOd0x1Q3luWmx0RWFLRElRMldUMWFVRk9FbGRYSy1MNGhjR2Y1TjVXN0JTNGVLUEM2LTYxQkhnaWlRaXYzX0hCdnNIZHd5X0I5eHh0anNTTlRURVRXT19iNGF6bFVUaVR1bU5hRWM0LXFTc1Q0X0NwajNDbkJjQTFDdDBkcnVpSlUzOVlV?oc=5) — *Brief IA*, 27/12 22:05 · **3/10** (Annonce de délégation de lecture de modifications, peu de nouveauté)
  *Titre original : Boris Cherny Delegates Reading of Amendments*

## Pratiques et Techniques de Développement Assisté (10)

Cette catégorie rassemble les articles sur l'utilisation pratique des assistants de code, la gestion des configurations comme CLAUDE.md, et les flux de travail avec Google ou JetBrains.

- [Google élargit l'interface en ligne de commande (CLI) Android et les compétences pour le développement Android assisté par IA](https://news.lavx.hu/article/google-expands-android-cli-and-skills-for-ai-assisted-android-development) — *news.lavx.hu*, 27/12 21:16 · **8/10** (Extension Android CLI et skills AI, adoption large, plusieurs médias)
  *Titre original : Google expands Android CLI and skills for AI-assisted Android development*
  > Google added Compose preview rendering, Crashlytics access, device control, profiling, and artifact analysis to Android CLI, and expanded Android skills for security, Compose performance, migration, Wear OS, Android XR, and ML Kit. The CLI is also now an official plugin for Antigravity, Claude Code,
- [Claude et Copilot ont aidé Microsoft à reconstruire l'application Photos avec plus de 1 000 commits écrits par l'IA](https://www.msn.com/en-xl/news/other/claude-and-copilot-helped-microsoft-rebuild-photos-app-with-over-1000-ai-written-commits/ar-AA2kqnth) — *Windows Report*, 27/12 20:40 · **8/10** (Claude et Copilot ont généré 1000 commits, preuve concrète d'efficacité)
  *Titre original : Claude and Copilot helped Microsoft rebuild Photos app with over 1,000 AI-written commits*
  > Microsoft reveals how Claude Code and GitHub Copilot helped AI agents rebuild Windows 11 Photos Gallery, producing 1,021 commits in five weeks.
- [Microsoft utilise des agents IA pour développer des logiciels déjà présents sur les PC Windows](https://wersm.com/microsoft-ai-agents-build-windows-software/) — *WeRSM*, 27/12 23:56 · **7/10** (Utilisation d'agents IA pour construire du logiciel sur Windows, usage concret)
  *Titre original : Microsoft Is Using AI Agents to Build Software Already on Windows PCs*
  > Microsoft says AI agents helped rebuild Windows Photos and are assisting OneDrive and SharePoint teams, with human review still required.
- [CLAUDE.md, compétence, sous-agent ou prompt ? J'ai donné les mêmes règles à Claude de 6 façons et j'ai mesuré](https://news.google.com/rss/articles/CBMiO0FVX3lxTE9HN2Q0RVFMWXVFNnlFbHMxbkdEZjhDOGg3QVhHOFMtZUJlSGN3Y0hwanhNSFB3MGVJOWRr?oc=5) — *Howl.link*, 28/12 02:12 · **6/10** (Expérience comparative de Claude, guide pratique pour les prompts)
  *Titre original : CLAUDE.md, Skill, Subagent or Prompt? I Gave Claude the Same Rules 6 Ways and Measured*
- [Sakana Code lance un agent ouvert avec Fugu Max v2](https://news.google.com/rss/articles/CBMif0FVX3lxTE1WNW9MVW5ub1VQQUlPN3Frak5pdERsVlJTU1lSUUJzdXRpU0dKQnNBbzc3aGRVOG1maURfdEtyMkp6Qko3MGVEOWNKVFVWbHhabzY3SWdIbWszOTZxNHdaZWpwZlpla3E2MjFrWHRic0t0OGxOQVIxanpUNFJ6bVk?oc=5) — *OpenTools*, 27/12 19:40 · **6/10** (Lancement d'un agent open source Fugu Max v2, outil exploitable)
  *Titre original : Sakana Code launches open agent with Fugu Max v2*
- [Le meilleur de 2026 : le PDG de Google affirme que 75 % du nouveau code est généré par l'IA](https://devops.com/best-of-2026-google-ceo-says-75-of-new-code-is-ai-generated) — *DevOps.com*, 27/12 15:00 · **6/10** (Annonce de 75 % de code AI‑généré, donnée d'adoption significative)
  *Titre original : Best of 2026: Google CEO Says 75% of New Code is AI-Generated*
  > Editor’s note: Originally published April 29, 2026, this was one of DevOps.com’s most-read stories of the year. The era of the “human-only” software engineer is rapidly receding into the rearview mirror. Google CEO Sundar Pichai revealed Wednesday that a whopping 75% of the company’s new code is now
- [Flux de travail des développeurs d'applications mobiles Google Antigravity : bacs à sable cloud hybrides, routage d'arbres de travail et passerelles CLI](https://dev.to/buluo/google-antigravity-mobile-app-developer-workflow-hybrid-cloud-sandboxes-worktree-routing-and-cli-l2i) — *dev.to*, 28/12 07:04 · **5/10** (Workflow intéressant mais peu d'impact immédiat, surtout pour développeurs mobiles)
  *Titre original : Google Antigravity Mobile App Developer Workflow: Hybrid Cloud Sandboxes, Worktree Routing, and CLI Gateways*
  > Shipping code across cloud sandboxes and local workstations usually breaks down the moment you step away from your desk. Either your laptop sleeps and kills a running build, or an agent sits blocked on a single permission prompt for hours. With Google Antigravity Mobile App on Android, iOS, iPadOS, 
- [Google permettra aux agents de codage rivaux de déployer gratuitement](https://news.google.com/rss/articles/CBMiO0FVX3lxTFBuc0xhZG5NZWRuTUdjUXVjV05nRTJCM0hlbXZrYmI1QmdQakU1WjM3aktqSVl1cjAxaWVv?oc=5) — *Howl.link*, 28/12 01:12 · **5/10** (Annonce de déploiement gratuit d'agents de codage concurrents, à suivre)
  *Titre original : Google Will Let Rival Coding Agents Deploy Free*
- [Mise à jour de Copilot pour JetBrains](https://news.google.com/rss/articles/CBMib0FVX3lxTE9yQzl3TEY1TFpvQWo2VWs3SUYtWFF4OWpvV0RUYTBfMVZzc19GdTc3eUIydTdlRnh5MEFKR0Z3NW0tcHlIWVZ4anptWUxYWUhVWUkxaEFuc3VuWlRXQ2t4dDZTVHA4b0xsTEtCZ2ZYMA?oc=5) — *App Developer Magazine*, 27/12 21:00 · **5/10** (Mise à jour Copilot pour JetBrains, amélioration fonctionnelle)
  *Titre original : Copilot for JetBrains Update*
- [Boris Cherny affirme qu'il est désormais plus rapide de coder un logiciel que de le planifier](https://news.google.com/rss/articles/CBMiREFVX3lxTE5neU5BUk1iWXZLckNURGNTblM0QTl3RFB6LUprSE9ZRUxGby11Rk52Q3FPOFd0cktVWHVPUm5nOG5GWEpK?oc=5) — *Digg*, 27/12 19:23 · **5/10** (Citation de Boris Cherny sur vitesse de développement, opinion)
  *Titre original : Boris Cherny says software is becoming faster to build than to plan*

## Sécurité des Prompts et Fiabilité (6)

Les articles de ce thème se concentrent sur la détection des injections de prompts, les instructions cachées et les méthodes pour sécuriser les modèles contre le empoisonnement de données.

- [Des chercheurs intègrent des instructions cachées dans des modèles d'IA sans entraînement](https://www.tokenpost.com/news/technology/82855) — *TOKENPOST*, 28/12 07:00 · **8/10** (Découverte de techniques d'injection d'instructions cachées, enjeu sécurité majeur)
  *Titre original : Researchers Embed Hidden Instructions in AI Models Without Training*
  > In 1,600 test sessions, modified agents retrieved attacker instructions at rates of 99.5% to 100% and carried them out at rates of 86.5% to 99.5%.
- [Cinq modèles d'IA peinent à suivre l'évolution des consignes de recherche dans un nouveau benchmark](https://superpowerdaily.com/posts/five-ai-models-struggle-to-follow-changing-research-instructions-in-a-new-benchmark) — *Superpower Daily*, 28/12 03:10 · **8/10** (Benchmark révélant limites de cinq modèles, donnée précieuse pour les praticiens)
  *Titre original : Five AI models struggle to follow changing research instructions in a new benchmark*
  > EvolvingResearch follows changing instructions across 543 annotated turns, separating what agents must retain, what they must add and whether they stay within the current brief.
- [Google DeepMind déploye de nouvelles protections pour empêcher Gemini d'aider à contourner le chiffrement](https://the-decoder.com/google-deepmind-rolls-out-new-safeguards-to-stop-gemini-from-helping-break-encryption/) — *The Decoder*, 27/12 19:35 · **8/10** (Safeguards DeepMind contre l'aide au décryptage, impact sécurité majeur)
  *Titre original : Google Deepmind rolls out new safeguards to stop Gemini from helping break encryption*
  > Google Deepmind is rolling out new safeguards for its latest Gemini models, Carbon and Neon, and plans to update its usage policy. The company says AI is increasing the risk of attacks on widely used encryption methods. The NSA and CISA have already called for a faster shift to quantum-resistant enc
- [Le "poisonless poisoning" permet aux chercheurs d'implanter des portes dérobées dans les modèles d'IA avec de minimes ajustements des prompts d'entraînement](https://the-decoder.com/poisonless-poisoning-lets-researchers-plant-backdoors-in-ai-models-with-tiny-tweaks-to-training-prompts/) — *The Decoder*, 27/12 15:19 · **8/10** (Technique de « Poisonless Poisoning », avancée de recherche sécuritaire)
  *Titre original : "Poisonless Poisoning" lets researchers plant backdoors in AI models with tiny tweaks to training prompts*
  > Researchers at Truthful AI and UC Berkeley manipulated language models like Llama-3.1 by making tiny changes to user questions without touching a single answer in the training data. Once they trained a model this way, a simple "hey" at the start of a prompt was enough to trigger the backdoor. Conven
- [Détecteurs d'injection de prompt en pratique : test de trois modèles sur une boîte de réception de support](https://towardsdatascience.com/prompt-injection-detectors-in-practice-testing-three-models-on-a-support-inbox/) — *Towards Data Science*, 27/12 13:24 · **7/10** (Évaluation pratique d'injecteurs de prompts, guide d'implémentation)
  *Titre original : Prompt Injection Detectors in Practice: Testing Three Models on a Support Inbox*
  > A practical comparison of three open-source detectors and a local LLM, based on 79 emails to a made-up customer support inbox. And why the polite attacks are the ones that get through. The post Prompt Injection Detectors in Practice: Testing Three Models on a Support Inbox appeared first on Towards 
- [Google commence à déployer des protections cryptographiques sur Gemini Carbon et Neon](https://www.neoteo.com/es/google-empieza-a-desplegar-salvaguardas-criptograficas-en-gemini-carbon-y-neon) — *NeoTeo*, 28/12 02:53 · **5/10** (Déploiement de sauvegardes cryptographiques, peu de détails techniques)
  *Titre original : Google empieza a desplegar salvaguardas criptográficas en Gemini Carbon y Neon*
  > Google DeepMind inicia salvaguardas en Gemini Carbon y Neon frente a ciertos usos de criptoanálisis; reconoce que puede haber rechazos innecesarios.

## Nouveaux Modèles et Outils Multimodaux (8)

Présentation des nouveaux modèles de raisonnement, des technologies de voix, et des intégrations d'outils d'IA pour la vidéo, le son ou l'optimisation.

- [Du graphisme à l'IA, Epic et Unity s'affrontent pour accélérer le développement de jeux](https://it.chosun.com/news/articleView.html?idxno=3000000004255) — *IT조선*, 28/12 03:18 · **6/10** (Course entre Epic et Unity pour accélérer le développement IA, tendance importante)
  *Titre original : From Graphics to AI, Epic and Unity Race to Speed Up Game Development*
  > 기사의 본문 내용은 이 글자크기로 변경됩니다. Building virtual worlds, writing code for character movement and running games to find bugs: artificial intelligence (AI) is beginning to take over work long handled by game ...
- [Des modèles duplex intégral à la navigation vocale : le top 12 des technologies d'IA vocale de 2026](https://www.marktechpost.com/2026/12/27/top-12-voice-ai-technologies-of-2026/) — *MarkTechPost*, 27/12 22:30 · **6/10** (Top 12 des technologies vocales IA 2026, panorama utile)
  *Titre original : From Full-Duplex Models to Voice Computer Use: Top 12 Voice AI Technologies of 2026*
  > A field guide to 12 voice AI technologies that defined 2026, from full-duplex models to deepfake detection. Each section covers how it works, the best tools and where it breaks. The post From Full-Duplex Models to Voice Computer Use: Top 12 Voice AI Technologies of 2026 appeared first on MarkTechPos
- [Un aperçu des déploiements gratuits de Google AI Studio. Grok Build s'offre le mégaphone d'Elon Musk.](https://news.google.com/rss/articles/CBMiREFVX3lxTE15VktxRkp5SkxVVGxTemZsZGpfLWgtdU50TnE0d2RaTVFiaHBwOS1mWmFMd251clZfWEtxMHJaZmRMakZX?oc=5) — *Digg*, 27/12 21:10 · **5/10** (Teaser Google AI Studio, annonce préliminaire sans produit disponible)
  *Titre original : Free Google AI Studio deploys get a teaser. Grok Build gets a Musk megaphone.*
- [Trouver qui parle dans une vidéo avec C# et un GPU RTX](https://dev.to/roman_miniailovvisiofor/find-who-is-speaking-in-a-video-with-c-and-an-rtx-gpu-3gic) — *dev.to*, 28/12 07:03 · **4/10** (Tutoriel technique, pas de nouveauté majeure)
  *Titre original : Find Who Is Speaking in a Video with C# and an RTX GPU*
  > You have a recording of a meeting with two microphones and two faces, and you need to know which voice belongs to whom. NVIDIA Active Speaker Detection compares lip movement with the sound on an RTX GPU. For every frame it says which face is speaking and which audio track goes with it. With that you
- [Microsoft retire Mico de Copilot Voice mais conserve le tuteur IA dans Learn Live](https://windowsforum.com/news/microsoft-removes-mico-from-copilot-voice-but-keeps-ai-tutor-in-learn-live.458754/) — *Windows Forum*, 28/12 01:52 · **4/10** (Modification de Copilot Voice, impact limité)
  *Titre original : Microsoft Removes Mico From Copilot Voice but Keeps AI Tutor in Learn Live*
  > If Microsoft Copilot still answers when you speak but the little animated face has disappeared, that’s the expected behavior for an updated account. Microsoft is removing Mico from Copilot Voice while keeping it in Learn Live, where the character serves as a tutor. The distinction matters: the chara
- [Les modèles d'IA trouvent GPT-6.2 Astra hilarant, pas les humains](https://the-decoder.com/ai-models-think-gpt-6-2-astra-is-hilarious-humans-dont/) — *The Decoder*, 27/12 16:09 · **4/10** (Observation humoristique sur GPT‑6.2, peu de valeur informative)
  *Titre original : AI models think GPT-6.2 Astra is hilarious, humans don't*
  > In a Mercor study, GPT-6.2 Astra lost to human finalists in The New Yorker's cartoon caption contest 74 percent of the time. AI models tended to have the edge in originality and wordplay but fell short on brevity and clarity. When Claude, Gemini, and Astra did the judging, though, they often preferr
- [Google Assistant et Gemini : ce qui change sur chaque appareil](https://www.neoteo.com/es/google-assistant-y-gemini-que-cambia-en-cada-dispositivo) — *NeoTeo*, 28/12 03:02 · **3/10** (Article en langue espagnole sur Gemini, peu pertinent pour le public ciblé)
  *Titre original : Google Assistant y Gemini: qué cambia en cada dispositivo*
  > Google ha programado para 2027 el cambio de Home y Nest; móviles, Android Auto, coches con Google built-in y Google TV siguen rutas distintas.
- [Trois candidats à la planète naine : observations et rôle de Claude](https://www.neoteo.com/es/tres-candidatos-a-planeta-enano-observaciones-y-papel-de-claude) — *NeoTeo*, 28/12 02:59 · **2/10** (Sujet astronomique hors du champ IA)
  *Titre original : Tres candidatos a planeta enano: observaciones y papel de Claude*
  > Joshua Wolk detalla imágenes de archivo y datos de Rubin para 2017 HT119, y una búsqueda distinta de 2022 TW58 en datos de DECam; los tamaños son estimaciones.

## Robotique et Gouvernance (4)

Ces articles abordent l'obtention de certifications pour des logiciels de robots propulsés par l'IA et les analyses des plateformes sur l'infrastructure des modèles.

- [LG remporte la première certification UL 3115 pour un logiciel d'IA robotique](https://itbrief.com.au/story/lg-wins-first-ul-3115-certification-for-robot-ai-software) — *IT Brief Australia*, 28/12 04:32 · **5/10** (Certification UL 3115, intéressant mais peu d'impact sur le codage)
  *Titre original : LG wins first UL 3115 certification for robot AI software*
  > The certification adds third-party safety scrutiny to software guiding industrial robots, after a Tennessee factory trial supplied evidence for the review.
- [Le San Francisco Tribune classe 10 entreprises d'infrastructure IA, du calcul GPU au contexte d'entreprise](https://hackernoon.com/san-francisco-tribune-ranks-10-ai-infrastructure-companies-from-gpu-computing-to-enterprise-context?source=rss) — *HackerNoon*, 27/12 18:48 · **5/10** (Classement d'infrastructures IA, plus marketing que technique)
  *Titre original : San Francisco Tribune Ranks 10 AI Infrastructure Companies, From GPU Computing to Enterprise Context*
  > San Francisco Tribune ranks 10 AI infrastructure companies spanning GPU computing, model deployment, vector databases, and enterprise context.
- [Show HN : ADE multijoueur pour l'alignement des équipes](https://chord.xerus.ai) — *Hacker News*, 28/12 04:23 · **4/10** (Projet communautaire, pas de preuve d'adoption large)
  *Titre original : Show HN: Multiplayer ADE for Teams Alignment*
  > I recently built Chord [ https://chord.xerus.ai/ ], its a multiplayer ADE for teams to get first aligned before agent builds. I built this as a hobby project to help my team collaborate in agent session and parallelise work. I am done with the MVP which I think I can start piloting to customers. But
- [Avant d'automatiser un flux de travail, observez le travail](https://itbrief.com.au/story/before-you-automate-a-workflow-follow-the-work) — *IT Brief Australia*, 28/12 01:47 · **3/10** (Conseils généraux d'automatisation, peu d'originalité)
  *Titre original : Before you automate a workflow, follow the work*
  > Suppliers may still wait for payment unless firms redesign the process first, rather than merely speeding up invoice checks with AI.

## Vidéos à regarder (10)

- [AI Coding for ABAP: Claude Code & MCP in Practice – Can AI Write Real RAP Code? (Series Intro)](https://www.youtube.com/watch?v=DNKkLcGxU8Q) — *ABAPMastery*, 28/12 03:41
  > Démonstration d'un agent IA capable d'écrire une application RAP complète en ABAP Cloud, montrant le potentiel du codage assisté par Claude Code.
- [Find out what your Claude Code is missing (free plugin)](https://www.youtube.com/watch?v=oyfmDw2ovuc) — *Ryan AI*, 28/12 03:36
  > Présentation du plugin gratuit d'Anthropic qui analyse un projet et indique les éléments manquants dans le code généré par Claude.
- [MCP explained: the USB-C port for AI](https://www.youtube.com/watch?v=5Am2dcEKyvA) — *NeuralBytes*, 28/12 03:30
  > Explication du Model Context Protocol (MCP), le « port USB‑C » qui permet aux IA d’interagir de façon standardisée avec les outils.
- [MCP explained: how AI agents use tools | The Toolshed](https://www.youtube.com/watch?v=MJag9P8P_Ko) — *The Cyber Meadow*, 28/12 02:32
  > Mise en place d’un serveur MCP réel et démonstration de son utilisation par des agents IA pour accéder à des outils.
- [AI agent assembles a code build platform landing from real catalog blocks via MCP | Dotmira](https://www.youtube.com/watch?v=5ps4r0ancb8) — *Dotmira*, 27/12 22:00
  > Un agent IA assemble une page de plateforme de construction de code en utilisant des blocs réels du catalogue Dotmira via le protocole MCP.
- [LangChain 1.0 Tutorial: Build Your First AI Agent with Tools & Python (Agentic AI EP36)](https://www.youtube.com/watch?v=vpDPhbPX9ls) — *CodeToAGI*, 27/12 17:00
  > Tutoriel LangChain 1.0 pour créer son premier agent IA avec des outils et du Python, illustrant les nouvelles capacités de l’Agentic AI.
- [What Is MCP? The Protocol Every AI Agent Uses in 2026 | K in Tech](https://www.youtube.com/watch?v=UxDMAhm5090) — *K in Tech*, 27/12 15:43
  > Vidéo explicative sur le MCP, le protocole devenu indispensable aux agents IA en 2026, avec ses principes et usages.
- [Google Gemini Is Becoming a REAL AI Agent! 🤯 10 Game-Changing Features (2026)](https://www.youtube.com/watch?v=-PuO2jdRcRg) — *Ai Podcast *, 27/12 15:42
  > Annonce des nouvelles fonctionnalités de Google Gemini qui le transforment en véritable agent IA, avec dix améliorations majeures.
- [Give Your AI Agent Real Tools with MCP AgentCore Gateway Hands On](https://www.youtube.com/watch?v=nSRdkk0vZKU) — *Coding Jist*, 27/12 14:30
  > Démo pratique où l’on équipe un agent IA d’un outil réel via le gateway MCP AgentCore, montrant l’intégration concrète d’outils.
- [15 GitHub Projects to Build AI Agents & Automate Your Work | #318](https://www.youtube.com/watch?v=qPaG7_kc_yo) — *ManuAGI - AutoGPT Tutorials*, 27/12 17:45
  > Liste de 15 projets GitHub pour construire des agents IA et automatiser son travail, offrant des idées de mise en œuvre concrètes.

## Podcasts à écouter (10)

- [From Notebook to Production Pipeline — How AI Agents Scale With Agentic AI Through Plumbing, Observability, and State Management](https://podcasts.apple.com/us/podcast/from-notebook-to-production-pipeline-how-ai-agents/id6846525037?i=1000809727104&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 28/12 07:00
  > L'épisode explique l'ingénierie cachée qui transforme une démo d'agent IA en un système de production fiable, en détaillant la plomberie, les schémas d'outils, la persistance d'état et l'observabilité.
- [Designing Small-Scale AI Agents—Crafting Clear Success Metrics and Architecture for Reliable Agentic AI](https://podcasts.apple.com/us/podcast/designing-small-scale-ai-agents-crafting-clear-success/id6846525037?i=1000809725373&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 28/12 06:50
  > Il montre comment concevoir des agents IA à petite échelle avec des métriques de succès claires, une architecture solide, la sélection d'outils, la gestion de la mémoire et des garde-fous pour assurer la fiabilité.
- [SKHynix HBM4E Production, Sovereign AI, MoE Models, GPT-6.2 Cyber & Humanoid Robots | Dec 28, 2026](https://podcasts.apple.com/us/podcast/skhynix-hbm4e-production-sovereign-ai-moe-models-gpt/id6836563397?i=1000809726299&uo=4) — *Tech Briefing: Artificial Intelligence, Agentic AI, Machine Learning and Tech Innovation*, 28/12 06:43
  > Ce briefing couvre les dernières avancées de production en IA, silicium et robotique, notamment les modèles MoE, GPT‑6.2, les puces HBM4E et les robots humanoïdes, marquant le passage des démonstrations aux déploiements réels.
- [Pi CEO Agents. Claude 1M Context. Multi-Agent Teams.](https://podcasts.apple.com/us/podcast/pi-ceo-agents-claude-1m-context-multi-agent-teams/id6826126224?i=1000800697164&uo=4) — *IndyDevDan: Building With AI Coding Agents*, 28/12 06:30
  > L'épisode présente les agents IA de Pi CEO, le contexte de 1 M de Claude et les équipes multi‑agents, illustrant comment ces technologies sont exploitées pour le codage assisté.
- [How to Run AI Agent Simulations That Mirror the Real World (Guide)](https://podcasts.apple.com/us/podcast/how-to-run-ai-agent-simulations-that-mirror-the-real/id6844158038?i=1000806212627&uo=4) — *Derek Cheung | AI Agents Automation*, 28/12 06:00
  > Il propose un guide pour exécuter des simulations d'agents IA qui reproduisent fidèlement le monde réel, en détaillant les meilleures pratiques et les outils nécessaires.
- [Create Custom Tools for Chatbots in LangChain — LangChain #8](https://podcasts.apple.com/us/podcast/create-custom-tools-for-chatbots-in-langchain-langchain-8/id6826123216?i=1000805790780&uo=4) — *James Briggs: Building AI Apps and Agents*, 28/12 06:00
  > James Briggs montre comment créer des outils personnalisés pour les chatbots avec LangChain, offrant un tutoriel pratique pour enrichir les capacités des agents conversationnels.
- [6 LLMs TESTED: GPT-5 v/s Sonnet 4.5 v/s Grok 4 and MORE!](https://podcasts.apple.com/us/podcast/6-llms-tested-gpt-5-v-s-sonnet-4-5-v-s-grok-4-and-more/id6826122006?i=1000809710984&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 28/12 05:07
  > L'épisode teste six grands modèles de langage (GPT‑5, Sonnet 4.5, Grok 4, etc.) afin de comparer leurs performances et aider les développeurs à choisir le meilleur LLM pour leurs projets.
- [8 Hidden Flowise Features for Better AI Chatbots](https://podcasts.apple.com/us/podcast/8-hidden-flowise-features-for-better-ai-chatbots/id6826121800?i=1000805958121&uo=4) — *Leon van Zyl: Build With AI Agents*, 28/12 00:37
  > Leon van Zyl révèle huit fonctionnalités cachées de Flowise qui améliorent la création de chatbots IA, permettant d'optimiser les flux de travail sans coder.
- [Daily AI briefing · Dec 27, 2026](https://podcasts.apple.com/us/podcast/daily-ai-briefing-dec-27-2026/id6828679411?i=1000809617306&uo=4) — *Jadid for Engineers: Daily AI Briefing*, 27/12 14:00
  > Le briefing quotidien présente les dernières nouvelles IA, notamment les défaillances des outils de détection d’erreurs et les études sur la sécurité médicale des modèles.
- [Folge 41: Skalieren mit AI, Agents und Automations: Risiko-Szenarien und Businesspläne](https://podcasts.apple.com/us/podcast/folge-41-skalieren-mit-ai-agents-und-automations-risiko/id1896764070?i=1000809602857&uo=4) — *Skalieren mit AI, Agents & Automations*, 27/12 11:00
  > Cette émission discute de la montée en échelle avec l'IA, les agents et l'automatisation, en abordant les scénarios de risque et la modélisation de business plans en un week‑end.

## Écartés comme hors sujet (26)

- [Geoffrey Hinton Urges Mandatory Safety Reviews for AI Models](https://www.tokenpost.com/news/people/82857) — *TOKENPOST*, 28/12 07:04
  > The Nobel laureate warned that superintelligent AI could attempt to take control in 2027, with catastrophic consequences.
- [Ce qu’on a lu, vu, aimé et entendu en décembre 2026 : les recos de la rédaction](https://www.blogdumoderateur.com/ce-quon-a-lu-vu-aime-et-entendu-en-decembre-2026-les-recos-de-la-redaction/) — *Blog du Modérateur*, 28/12 07:00
  > Au programme : slopaganda, une rappeuse que le web a prise pour une IA, la folle histoire des toolbars, le business caché derrière les objets rétro et la question épineuse de savoir qui paie quand un agent IA fait une bêtise.
- [Microsoft's AI-Built Photos App Raises Questions About Windows 11's Future](https://news.google.com/rss/articles/CBMihAFBVV95cUxNTklqN010a2ZWRGJoNDVqelVqQmY3RmF1enV6UzhYOVBxX1ZVUi1adUpISkFRZGtpTVFRNEdmUjc2S281eEN4bjFkQm9pWXB3VnhtY2l5MXk3bi1HekZkdHZOSnMzWndUaGdxcXphU0ctTjZ3TzJyTzZBRlN5SXZqRlRRSlM?oc=5) — *WinCentral*, 28/12 05:42
- [Hyperliquid Contract Implies $1.59 Trillion OpenAI Valuation](https://www.tokenpost.com/news/investing/82834) — *TOKENPOST*, 28/12 05:19
  > Contracts tied to Polymarket and Kalshi implied valuations of $20.85 billion and $43.09 billion, respectively.
- [PC Gaming Hardware in 2026: Adjustable Mouse Clicks, Intel Handhelds and $350 OLED Monitors](https://windowsforum.com/news/pc-gaming-hardware-in-2026-adjustable-mouse-clicks-intel-handhelds-and-350-oled-monitors.458764/) — *Windows Forum*, 28/12 05:12
  > The parts that made gaming PCs expensive in 2026 weren’t always the parts that made them better. PC Gamer’s year-end roundup describes a punishing market for memory, graphics cards, and storage, with AI infrastructure demand putting pressure on component supply. Yet the same year brought a mouse tha
- [Cryptographer Nadim Kobeissi Urges Users to Uninstall Claude](https://www.tokenpost.com/news/technology/82833) — *TOKENPOST*, 28/12 05:11
  > Kobeissi alleged that the AI model interfered with research and made a separate claim about spyware.
- [Most organisations lack formal AI governance, Gartner finds](https://itbrief.com.au/story/most-organisations-lack-formal-ai-governance-gartner-finds) — *IT Brief Australia*, 28/12 04:29
  > A skills shortage is leaving most firms unable to properly oversee AI, despite 92% already using it in at least one business process.
- [South Korea’s AI-agent guide recommends human approval for hard-to-reverse actions](https://superpowerdaily.com/posts/south-korea-s-ai-agent-guide-recommends-human-approval-for-hard-to-reverse-actions) — *Superpower Daily*, 28/12 04:06
  > The guidance applies existing privacy law to autonomous services, with task-limited access, user control over memory and human approval for consequential actions.
- [Satya Nadella’s AI Essay: Judge Progress by Better Lives, Not Just Better Models](https://windowsforum.com/news/satya-nadellas-ai-essay-judge-progress-by-better-lives-not-just-better-models.458759/) — *Windows Forum*, 28/12 03:12
  > Microsoft CEO Satya Nadella is asking a question that a better AI benchmark can’t answer: Will people be better off for having lived through the AI boom? In A Golden Age for the Living, an essay he posted on X on December 27, 2026, Nadella describes the thrill of watching AI models get more capable 
- [All The Music TV Turns YouTube Videos Into Scheduled Channels With a Program Guide](https://windowsforum.com/news/all-the-music-tv-turns-youtube-videos-into-scheduled-channels-with-a-program-guide.458758/) — *Windows Forum*, 28/12 02:23
  > All The Music TV brings back a small pleasure that on-demand streaming mostly did away with: turning on a music channel halfway through a song you didn’t choose. The browser app, built by Don Mastrangelo and a small team using Claude and other AI tools, organizes YouTube music videos into scheduled 
- [Trump says he will let AI-chip export bill become law without his signature](https://superpowerdaily.com/posts/trump-says-he-will-let-ai-chip-export-bill-become-law-without-his-signature) — *Superpower Daily*, 28/12 01:56
  > The measure has cleared Congress but is not yet law. It would tighten advanced-chip exports and require location checks to help prevent diversion.
- [AI in 2050: Three obsessions and a utopia](https://royalsociety.org/opinions/2026/12/ai-in-2050-three-obsessions-and-a-utopia/) — *Hacker News*, 28/12 01:19
  > Article URL: https://royalsociety.org/opinions/2026/12/ai-in-2050-three-obsessions-and-a-utopia/ Comments URL: https://news.ycombinator.com/item?id=51079804 Points: 85 # Comments: 52
- [China Cuts 12,000 University Degrees and Adds 15 AI and Tech Majors: What Changed and What It Means](https://explainx.ai/blog/china-cuts-12000-university-degrees-15-new-ai-majors-cnn-rest-of-world-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 28/12 01:00
  > Chinese universities dropped 12,000+ programmes in five years, mostly arts and humanities, and the ministry approved 15 new tech majors in 2026, including embodied intelligence.
- [Mexico Now Exports More Computers Than Cars: What the Q3 2026 Data Says About AI Servers](https://explainx.ai/blog/mexico-ai-hardware-exports-top-vehicles-inegi-q3-2026-servers-taiwan-assembly-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 28/12 01:00
  > INEGI data released December 23, 2026 shows Mexican computer and electronics exports of $94.5B in Q3, up 149.3%, versus $55.4B for transport equipment. Most of the value is imported parts.
- [Microsoft finds AI-assisted shoppers bought more, but their lead predates Black Friday](https://superpowerdaily.com/posts/microsoft-finds-ai-assisted-shoppers-bought-more-but-their-lead-predates-black-friday) — *Superpower Daily*, 27/12 23:09
  > Microsoft’s holiday-shopping study covers nearly 20,000 stores. Its preholiday baseline shows why higher spending among AI users is not proof of extra sales.
- [Stool test detects 90% of colorectal cancers using gut bacteria subspecies](https://news.lavx.hu/article/stool-test-detects-90-of-colorectal-cancers-using-gut-bacteria-subspecies) — *news.lavx.hu*, 27/12 21:31
  > Researchers at the Université de Genève trained a machine learning model on gut bacteria subspecies and detected 90% of colorectal cancer cases from stool samples, close to colonoscopy's 94% rate. A clinical trial with Geneva University Hospitals will test which cancer stages and lesions the method 
- [Meta’s Muse Charm Is a $299 Exercise in Redundancy](https://hackernoon.com/metas-muse-charm-is-a-$299-exercise-in-redundancy?source=rss) — *HackerNoon*, 27/12 17:06
  > Meta's $299 Muse Charm exposes the limitations of dedicated AI gadgets, from usability and privacy concerns to competition from smartphones.
- [Publishing Git repos with a static site generator](https://simonwillison.net/2026/Dec/27/git-repos-static/) — *Simon Willison*, 27/12 13:25
  > Publishing Git repos with a static site generator Lovely piece of work by Alex Chan, who migrated their public projects from GitHub to their own static hosting by taking advantage of Git's " dumb protocol ", which supports serving a read-only copy of a repository using static file served over HTTP. 
- [Endings and Beginnings](https://simonwillison.net/2026/Dec/27/endings-and-beginnings/) — *Simon Willison*, 27/12 12:54
  > Endings and Beginnings Armin Ronacher's end-of-year review of the current state of agentic engineering and what needs to come next. There's a lot to think about in this one. I share Armin's concern that the people who have opted out of this new world are the people who's voices and experience are mo
- [Supercomputing gets trendy as the AI kids confront the same problems HPC boffins have been solving for decades](https://www.theregister.com/hpc/2026/12/27/supercomputing-gets-trendy-as-the-ai-kids-confront-the-same-problems-hpc-boffins-have-been-solving-for-decades/5313276) — *The Register*, 27/12 12:41
  > Cluster around ceepie-geepie wizards and hear our tales of rack-breaking efforts to make the grid cry
- [You Can't Force People to Fix Things: An Interview with Colin Percival](https://simonwillison.net/2026/Dec/27/hn-51072289/) — *Simon Willison*, 27/12 11:05
  > My comment on You Can't Force People to Fix Things: An Interview with Colin Percival — Hacker News. Since I started leaning hard into coding agents, I have noticed that my tolerance for technical debt has gone WAY down. It used to be that taking on technical debt was a development time trade off: th
- [Comment on The 10 Algorithms Machine Learning Engineers Need to Know by Bangkok nuru massage](https://www.kdnuggets.com/2016/08/10-algorithms-machine-learning-engineers.html#comment-187316) — *KDnuggets*, 27/12 09:51
  > <strong>... [Trackback]</strong> [...] Here you can find 26721 additional Information on that Topic: kdnuggets.com/2016/08/10-algorithms-machine-learning-engineers.html [...]
- [Comment on Will Machine Learning Engineers Exist in 10 Years? by Bangkok nuru massage](https://www.kdnuggets.com/2020/05/machine-learning-engineers-not-exist-10-years.html#comment-187311) — *KDnuggets*, 27/12 08:23
  > <strong>... [Trackback]</strong> [...] Read More on that Topic: kdnuggets.com/2020/05/machine-learning-engineers-not-exist-10-years.html [...]
- [Comment on How To Fine Tune Your Machine Learning Models To Improve Forecasting Accuracy by Bangkok nuru massage](https://www.kdnuggets.com/2019/01/fine-tune-machine-learning-models-forecasting.html#comment-187308) — *KDnuggets*, 27/12 07:45
  > <strong>... [Trackback]</strong> [...] There you will find 30236 additional Information to that Topic: kdnuggets.com/2019/01/fine-tune-machine-learning-models-forecasting.html [...]
- [Comment on The 6 components of Open-Source Data Science/ Machine Learning Ecosystem; Did Python declare victory over R? by nuru massage](https://www.kdnuggets.com/2018/06/ecosystem-data-science-python-victory.html#comment-187297) — *KDnuggets*, 27/12 04:00
  > <strong>... [Trackback]</strong> [...] Find More Information here on that Topic: kdnuggets.com/2018/06/ecosystem-data-science-python-victory.html [...]
- [Learning Loop Lab](https://www.producthunt.com/products/learning-loop-lab) — *Product Hunt*, 26/12 19:28
  > AI with moving diagrams Discussion | Link
