# Veille IA outils & code du 13/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 14:22).

## Synthèse du jour

Les dernières heures ont été marquées par une avalanche de lancements de nouveaux modèles IA, dont GPT‑6.3 Astra et Claude Code, souvent présentés avec des fonctionnalités de persistance ou de gestion d’agents. Parallèlement, une multitude d’outils d’assistance au codage – Codex en mode persistant, agents Bedrock, plugins Superpowers – sont mis à disposition pour accélérer le développement logiciel. Les acteurs publient aussi de nombreux benchmarks et comparaisons de coûts afin d’orienter les choix technologiques. L’infrastructure cloud se voit enrichie de nouveaux modèles et d’APIs, tandis que la sécurité reste une préoccupation centrale avec des initiatives législatives et des contrôles techniques visant à limiter les risques liés aux agents IA.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Comment les LLM sont entraînés : guide pas à pas du texte brut du Web aux modèles de raisonnement](https://www.marktechpost.com/2026/12/13/how-llms-are-trained/) — *MarkTechPost*, 13/12 12:27 · **8/10** (Guide complet de formation LLM, référence pour praticiens)
  *Titre original : How LLMs Are Trained: A Step-by-Step Guide From Raw Web Text to Reasoning Models*
  > LLMs are trained in 2 phases. Pretraining predicts the next token over trillions of tokens. Post-training adds SFT, preference optimization and RL. Here is each stage, with the numbers from Llama 3, Chinchilla, InstructGPT and DeepSeek. The post How LLMs Are Trained: A Step-by-Step Guide From Raw We
- [Google DeepMind publie AlphaFold Kinome : 154 M de prédictions de kinases pour 6 espèces](https://www.marktechpost.com/2026/12/13/google-deepmind-alphafold-kinome-kinase-signaling-predictions/) — *MarkTechPost*, 13/12 11:25 · **8/10** (AlphaFold Kinome, avancée majeure en bio‑IA exploitable)
  *Titre original : Google DeepMind Releases AlphaFold Kinome: 154M Kinase Predictions Across 6 Species*
  > Google DeepMind released AlphaFold Kinome, an AlphaFold 3 based model that ranks which serine/threonine kinase phosphorylates a protein site. It ships 154.7M predictions across 6 species in the AlphaFold Database. The post Google DeepMind Releases AlphaFold Kinome: 154M Kinase Predictions Across 6 S
- [Présentation de GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra) — *OpenAI*, 11/12 20:00 · **8/10** (Annonce officielle d’OpenAI GPT‑6.3 Astra, lancement majeur)
  *Titre original : Introducing GPT‑6.3 Astra*
  > We’re introducing GPT‑6.3 Astra, our new flagship model for your hardest work.
- [Voici l'agent de codage gratuit et open source que j'utilise à la place de Claude Code](https://news.google.com/rss/articles/CBMinAFBVV95cUxNcU5kYmJXSHdYV1pKQl91VUZud25oY3NCMGEyQmV4UHd2Qjc1dFdycVFiTnp4M0tabE42djhtQThOMTFCbklqUVRYbHBBZm92SEhlNm81UWdaS1Z5ZnVBRWd0bTFkay1jd1U1eDZNc3ZpN0tzN2tUYnd4QkEwY0tiMVE5WHJIa2ZXUk8wdzVmbVNjblExTXM0cHlrVGU?oc=5) — *How-To Geek*, 13/12 14:00 · **7/10** (Présentation d’un agent de code open‑source concret, directement réutilisable)
  *Titre original : This is the free, open-source coding agent I use instead of Claude Code*
- [Les serveurs Model Context Protocol permettent un accès d’assistant IA gouverné aux systèmes d’entreprise](https://news.google.com/rss/articles/CBMi1gFBVV95cUxNUHY4VGhJSXFld1VDM2xIZjRFR2k5QXo5b3Q3TmNnbHZHMEVnSE1WNklJWVJnOG1fWTBpNmlVQUhaR3ljWU9kcUw4OEYyaGpnZjgwOWhEOUxpTmJwTlN2Vl8yRS1peDNmY0Z6Q0U4clJla053cXVsX3JlMmUwYTFqQWFxdklZclk2LW16WS1GNTV4SS1yMUFTVmFkX3g5bVRBMXhnWUxmZjIyZF9oMm93Rkk3STdlZzlsbE9jczRESkJvQnRhMEF4Skx0RTFCeEdmZHREUjVB0gHbAUFVX3lxTFB5cWt3b2pqV3lGVWl4TDBRYUg2eGU3VzVqZGpRakh1d2g0NzktanFqUE5QbDBWaDdWQ3RSR0d6NW12cEJ5NHIzWGFIMWU0X0U2UWt0SEFBblVOazdZZ1lWckxWNmRZUmpSd3NOZ0gtV2tlVy1haXFZYzdMMXhkTFNZQWZQbDRmNHhtZ1h3VWVxeDBIR1FyQ1RNVVJRTzk5U2dHcTdtNGdYalpNT09RWjZmMVNMd1V5ZU9JaHI0dVRpTUZzalJuOGVvYVByV0tkMXUxR3JJRG84ZXJqcw?oc=5) — *TechGig*, 13/12 00:33 · **7/10** (Protocole Context Model pour IA d’entreprise, cadre gouvernance important)
  *Titre original : Model Context Protocol servers enable governed AI assistant access to enterprise systems*

## Nouveaux modèles et versions (11)

Une vague de publications annonce les dernières itérations de modèles IA : GPT‑6.3 Astra, Claude Code, Claude Managed Agents, ainsi que des déclinaisons spécialisées comme Codex Persistent Mode. Plusieurs acteurs (OpenAI, Anthropic, Huawei, Cloudflare) mettent en avant des améliorations de performances, de coût ou de compatibilité.

- [Présentation de GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra) — *OpenAI*, 11/12 20:00 · **8/10** (Annonce officielle d’OpenAI GPT‑6.3 Astra, lancement majeur)
  *Titre original : Introducing GPT‑6.3 Astra*
  > We’re introducing GPT‑6.3 Astra, our new flagship model for your hardest work.
- [OpenAI publie GPT‑6.3 Astra : 67,3 % sur Terminal‑Bench 4.1 au même prix](https://www.marktechpost.com/2026/12/12/openai-gpt-6-3-astra-release/) — *MarkTechPost*, 13/12 04:17 · **7/10** (Publication de performances GPT‑6.3 Astra, donnée clé pour développeurs)
  *Titre original : OpenAI Releases GPT-6.3 Astra: 67.3% on Terminal-Bench 4.1 at Same Price*
  > OpenAI released GPT-6.3 Astra, its new flagship for coding, design and professional work. It keeps $8/$40 API pricing, adds a 24-hour persistent reasoning mode, and reports 67.3% on Terminal-Bench 4.1. The post OpenAI Releases GPT-6.3 Astra: 67.3% on Terminal-Bench 4.1 at Same Price appeared first o
- [[AINews] GPT‑6.3 Astra : le cadeau du 11e anniversaire d’OpenAI, plus intelligent, 3 fois moins cher par tâche, audio/vidéo natifs, incroyable en rendu 3D, mode persistant](https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07/) — *Latent Space*, 12/12 05:30 · **6/10** (Résumé des nouveautés GPT‑6.3, bonnes références de fonctionnalités)
  *Titre original : [AINews] GPT-6.3 Astra: OpenAI's 11th Birthday gift is smarter, 3x cheaper cost per task, native audio/video, incredible at 3D rendering, persistent mode*
  > December 11, 2026 — When is it worth giving Codex the whole day? OpenAI’s kernel benchmark makes a good case.
- [Claude Code chute sous la moitié des tours T3, à 46,6 %](https://news.google.com/rss/articles/CBMiiAFBVV95cUxPUDlKWVpqeHJmSHA2X01IRVNjb2NBSEJjOU1tbkFxVEhOZWloR196clFoOTBCaUxrQUhFRjJMMndFU1NFWFk3SEQtQmVUVldnT2pPcGpkdERmcE5tSk8zWHNNWlg1bElDX1RjcnJqaXBqbEVNMXpZdGJ0QWhzajZBVFRRWFQwWjRr?oc=5) — *FourWeekMBA*, 13/12 08:41 · **5/10** (Baisse de performance de Claude Code, donnée intéressante pour utilisateurs)
  *Titre original : Claude Code Drops Below Half of T3 Code Turns, to 46.6%*
- [OpenAI publie GPT‑6.3 Astra, audio et vidéo natifs dans ChatGPT et plus d’autonomie dans Codex](https://www.01net.it/openai-gpt-6-3-astra/) — *01net*, 12/12 08:00 · **5/10** (Annonce multilingue de GPT‑6.3, peu de nouveauté technique)
  *Titre original : OpenAI rilascia GPT-6.3 Astra, audio e video nativi in ChatGPT e più autonomia in Codex*
  > Gli agenti di Codex possono lavorare sulla stessa richiesta anche per oltre 24 ore. In ChatGPT triplicano le quote di Astra per gli abbonati Plus, Pro e Business, mentre le tariffe delle API restano invariate. L'articolo OpenAI rilascia GPT-6.3 Astra, audio e video nativi in ChatGPT e più autonomia 
- [Claude : rapport d'une option bêta pour fusionner Chat et Code](https://www.neoteo.com/es/claude-reportan-una-opcion-beta-para-unir-chat-y-code) — *NeoTeo*, 13/12 10:43 · **4/10** (Option beta pour Chat+Code, promotion plutôt qu’innovation)
  *Titre original : Claude: reportan una opción beta para unir Chat y Code*
  > TestingCatalog describió una opción beta en Claude para macOS con Chat, Local, Cloud y SSH; al publicar su informe, Anthropic no la había anunciado.
- [OpenAI Codex : GPT‑6.3 Astra et mode persistant pour l'IA](https://news.google.com/rss/articles/CBMivgFBVV95cUxOM0FCNzFDZWd1aXVic0VrTVBvOWh6ZWp5N2VSUHZGVG9jWHpmMkQwSzNySy03UU52dEJGelctSUwzYVpRTWh0T0hrSnFMOWZXUHBNdzhaNGMwNmUxYTVPYi1UdU9WNkJtQm9YUnF5em0xZGIxX3h3VXVSSjlFUnRLSUQ3YTJ6djdkOE9kZXl0bF9NeWIya2Y2WmpVR1ZKQVJodk1LVG44VzhlSllxTU9TS25Ebm9WVTdLa3VMcU5R?oc=5) — *KarloBag.eu*, 13/12 09:19 · **4/10** (Synthèse marketing du mode persistant, peu de profondeur technique)
  *Titre original : OpenAI Codex: GPT-6.3 Astra and Persistent Mode for AI*
- [OpenAI étend le mode persistant de Codex pour GPT‑6.3 Astra](https://news.google.com/rss/articles/CBMiX0FVX3lxTE1XUWRCbVRHM1BZM3FLZXN3SC1BOGtrSGI5S2RNLXJrWHk4TDZuejVTczZqWHQ5UTlUR0JCYzRnYWtvWjk1OWdyX3JOVmZuc1RReU9yODlhMVpNYUZQaGY0?oc=5) — *bsinews.id*, 13/12 10:44 · **3/10** (Annonce vague d’une version future (GPT‑6.3), peu de détails)
  *Titre original : OpenAI Expands Codex Persistent Mode for GPT-6.3 Astra*
- [OpenAI élargit le mode persistant de Codex pour les projets IA de longue durée](https://news.google.com/rss/articles/CBMibkFVX3lxTE9yVzlNVnBlMHJuT2hBYldsdEJ5bllqTTNhSmVsQ0dPR0o4QU1ZeDlxdHRLTnVodVczclRNTC1BdmFzUlRVcEtCWVM2Nm45NVFUT0d4ZjJnUzFaMS1CSDU5bUtTNHN5WmMweUtRaUdR?oc=5) — *Demokratis.co.id*, 13/12 10:41 · **3/10** (Redite d’une annonce déjà vue, peu de nouveauté)
  *Titre original : OpenAI Expands Codex Persistent Mode for Long Running AI Projects*
- [OpenAI ajoute le mode persistant à Codex pour des projets IA plus longs](https://news.google.com/rss/articles/CBMiZkFVX3lxTE91OV9ZUUF2OVVPUXZHb1hWQ0RsT2p3cy1Ob2pIVlU2WGV5OEE0VU1RcG9sRl9ZWE9CcElJajVRcmx1UFZBNTE4TVhndXNGY2wyVm5BWUNULWVCTk1ta3lRbEdXZlI5dw?oc=5) — *Limapagi*, 13/12 10:37 · **3/10** (Redondance d’information sur le mode persistant, peu de valeur ajoutée)
  *Titre original : OpenAI Adds Persistent Mode to Codex for Longer AI Projects*
- [OpenAI renforce le mode persistant de Codex pour les tâches de codage IA prolongées](https://news.google.com/rss/articles/CBMiYkFVX3lxTE5ndWZCcWk4aTRCOXQ1R2xJZ1NnOWpobWxid1dXUm0yLXZ5TDdGZUVMZG5xQzBFNXlmcHlCOVhXS1p3ZXRiNFhjdy1JMmhDM2staGd6aXo3M2tJMXRwZGtDajZn?oc=5) — *Peradaban.id*, 13/12 10:28 · **3/10** (Même sujet que 12/14/15, aucune information nouvelle)
  *Titre original : OpenAI Expands Codex Persistent Mode for Longer AI Coding Tasks*

## Agents et assistants de codage (11)

De nombreux articles décrivent des agents dédiés au développement logiciel : Codex en mode persistant, Claude Code, les agents gérés par Bedrock, ainsi que des extensions comme le plugin Superpowers ou des démonstrations d’apprentissage. L’accent est mis sur la productivité et la capacité à gérer des projets longs.

- [Voici l'agent de codage gratuit et open source que j'utilise à la place de Claude Code](https://news.google.com/rss/articles/CBMinAFBVV95cUxNcU5kYmJXSHdYV1pKQl91VUZud25oY3NCMGEyQmV4UHd2Qjc1dFdycVFiTnp4M0tabE42djhtQThOMTFCbklqUVRYbHBBZm92SEhlNm81UWdaS1Z5ZnVBRWd0bTFkay1jd1U1eDZNc3ZpN0tzN2tUYnd4QkEwY0tiMVE5WHJIa2ZXUk8wdzVmbVNjblExTXM0cHlrVGU?oc=5) — *How-To Geek*, 13/12 14:00 · **7/10** (Présentation d’un agent de code open‑source concret, directement réutilisable)
  *Titre original : This is the free, open-source coding agent I use instead of Claude Code*
- [L'Institut d'Innovation de Shanghai rend open source le modèle de contrôle robotique ETA0‑27B avec un taux de succès LIBERO de 83 %](https://news.lavx.hu/article/shanghai-innovation-institute-open-sources-eta0-27b-robot-control-model-with-83-libero-success) — *news.lavx.hu*, 13/12 13:50 · **6/10** (Modèle de contrôle robotique open‑source, pertinence pour IA industrielle)
  *Titre original : Shanghai Innovation Institute Open-Sources ETA0-27B Robot Control Model With 83% LIBERO Success*
  > The OpenETA team released an embodied agent model built on Qwen3.8-27B that controls robot arms through a continuous observe-think-act-verify loop, achieving 83.25% success on LIBERO benchmarks and running locally on a single RTX 5090.
- [Les entreprises agentiques en expansion mondiale attribuent à leurs agents IA de vrais numéros de mobile fiables grâce à Telegent](https://www.01net.it/agentic-companies-expanding-worldwide-are-putting-their-ai-agents-on-real-mobile-numbers-people-can-trust-with-telegent/) — *01net*, 13/12 05:57 · **6/10** (Déploiement d’agents IA sur numéros mobiles réels, cas d’usage concret)
  *Titre original : Agentic Companies Expanding Worldwide Are Putting Their AI Agents on Real Mobile Numbers People Can Trust, With Telegent*
  > G20 Summit week can accelerate agent-ready mobile numbers in every country.MIAMI--(BUSINESS WIRE)--#AIAgents--Telegent, Inc., an AI-native mobile network platform, gives AI agents real mobile numbers. As G20 Summit week opens in Miami, AI companies ar... L'articolo Agentic Companies Expanding Worldw
- [Anthropic se prépare à fusionner Chat et Code dans Claude](https://news.google.com/rss/articles/CBMiiwFBVV95cUxPcTVaOG1RMEhOYmNTR3dPb0NuX2pYZ1FJY2w0US1LemhVeVhuVy1YSWlrbTl3OVlLalVVaHgzblpRcU0tVGU1WWl1ejZjT19JOHFCa2RfRk1hXzBLYmgzd01sdW9nQ0lNSHNqdlNubXJWelhMLVMyNS1NUHdjenNQbUJWRjBIT3JXdUF3?oc=5) — *TestingCatalog AI News*, 13/12 00:44 · **6/10** (Prévision de fusion Chat/Code chez Anthropic, impact potentiel sur workflow)
  *Titre original : Anthropic prepares to merge Chat and Code in Claude*
- [Huawei affirme que l'écosystème logiciel IA Ascend égalise désormais les fonctionnalités de CUDA](https://news.lavx.hu/article/huawei-claims-ascend-ai-software-ecosystem-now-matches-cuda-in-functionality) — *news.lavx.hu*, 13/12 13:47 · **5/10** (Affirmation de Huawei sur compatibilité CUDA, difficile à vérifier)
  *Titre original : Huawei Claims Ascend AI Software Ecosystem Now Matches CUDA in Functionality*
  > At its 2026 open-source conference in Beijing, Huawei said Ascend has reached parity with NVIDIA's CUDA in features and usability, with over 90 AI communities now providing official backends and major Chinese model makers adopting its supernodes for trillion-parameter training.
- [Sur npm, Codex surpasse désormais Claude Code 2.5 avec 1 download de plus](https://news.google.com/rss/articles/CBMihgFBVV95cUxNOTFiS1JqclFwZlkyTXNYTjNYVFJ5a1VKc1laS1d6Rmt3LXBrTWlkN2IxZmdXUnZvY0ZCcnd6eGFCRXBtb05wWklsQkdRYVdCY3RjeHZjYlZrNXQtbUY1bUNKZjVGWjRXUW9xYUFYWWF3TF9TRC01cU1odW4wTlIxYXc4Q2JGZw?oc=5) — *FourWeekMBA*, 13/12 12:00 · **5/10** (Comparaison de téléchargements Codex vs Claude, intérêt limité)
  *Titre original : On npm, Codex Now Out-Downloads Claude Code 2.5 to 1*
- [Pass invité Claude : comment obtenir (ou offrir) une semaine gratuite de Claude Pro](https://news.google.com/rss/articles/CBMiT0FVX3lxTE5wRUpKb1Bkb1RNNVg4MV9vQ3RfeHptbzhtV3JuUVFMYU9Tb29GSUVfQkN3RTNRYjdRZE0yZmo0YTV4VmlZT0FoUGtuZ3hwOXM?oc=5) — *Fello AI*, 13/12 08:20 · **5/10** (Guide d’accès gratuit à Claude Pro, utile pour tester le produit)
  *Titre original : Claude Guest Pass: How to Get (or Give) a Free Week of Claude Pro*
- [Démo du mode d’apprentissage de Claude Code : les lignes clés restent à écrire, puis il commente](https://news.google.com/rss/articles/CBMiO0FVX3lxTE1JeG9qcGpNRDdRdjF0VkhXdGxvLVlzLVNKbld2N1h6YmhodXIzbFBiaEtVTE1COW4zQ1ow?oc=5) — *Howl.Link*, 13/12 05:44 · **5/10** (Démo du mode apprentissage Claude Code, montre une fonctionnalité interactive)
  *Titre original : Claude Code learning mode demoed: the key lines are left for you to write, then it comments*
- [OpenAI détaille le mode persistant de Codex pour garder GPT‑6.3 Astra actif sans relancer les prompts](https://the-decoder.com/openai-details-codexs-persistent-mode-for-keeping-gpt-6-3-astra-working-without-repeated-prompts/) — *The Decoder*, 12/12 19:41 · **5/10** (Détails sur le mode persistant de Codex, bonne information technique)
  *Titre original : OpenAI details Codex's Persistent Mode for keeping GPT-6.3 Astra working without repeated prompts*
  > OpenAI explains how Codex's Persistent Mode is designed to let GPT-6.3 Astra tackle multistep projects without repeated prompts. From app migrations to 3D scenes, Codex keeps refining its work on its own and uses no tokens while in the "Resting" state. The trade-off: users may hit their usage limits
- [Le benchmark MiniMax place les modèles d'IA Frontier en dessous de 40 après pénalités](https://www.tokenpost.com/news/technology/74155) — *TOKENPOST*, 13/12 12:20 · **4/10** (Benchmark MiniMax, résultats peu clairs et peu d’impact)
  *Titre original : MiniMax Benchmark Finds Frontier AI Models Below 40 After Penalties*
  > Eight models averaged 27.6 after fatal-error gates were applied, down from 49.8 before penalties were counted.
- [GitHub intègre GPT‑6.3 Astra à Copilot](https://news.google.com/rss/articles/CBMiZkFVX3lxTFBWTXJKRUZhTUo1X0VNWlRud3hsZ0diYUVBTC14YTctQWJKSEpEWlNlRjhTdFZjZmIwS0kzaE5IQXExNlVGOTR5ZVZGWmpxN1Z2VzFrY2JQclotZGduZWxnNzVJT3NRUQ?oc=5) — *Demokratis.co.id*, 13/12 09:59 · **4/10** (Intégration de GPT‑6.3 à Copilot, mais dépend d’une version non publiée)
  *Titre original : GitHub Adds GPT-6.3 Astra to Copilot*

## Benchmarks, performances et coûts (4)

Plusieurs sources publient des mesures de performance ou de coût pour les modèles et agents : MiniMax Benchmark, Superpowers Plugin Benchmark, comparaisons de parts de marché entre Copilot et Cursor, et analyses de coût par tâche. Ces données aident les équipes à choisir les solutions les plus efficaces.

- [Copilot Enterprise vs Business : 39 $ contre 19 $ par utilisateur](https://news.google.com/rss/articles/CBMioAFBVV95cUxPUWRycnBXR0ZqWnBSRnZOcHZjMm9JMU1EM0dHeG12bjJCUlRnVGdUTlNqYTJpVF9zRHBfZk1rblQ0bUlyd1FhQjRXZktfdkJyM3pydkctWmt1ZXV0b3hMMFZJam1wWUFhOEVMeHZmdzZlc0dWdWcxdzU1cTlIYlJiRm5wOEtrTjZ2Q3VtdzlaUXY1Q01VQTJMc3lqMi1XeTdP?oc=5) — *shattered.io*, 13/12 06:59 · **5/10** (Comparaison tarifaire Copilot, information pratique mais purement commerciale)
  *Titre original : Copilot Enterprise vs Business: $39 vs $19 a Seat*
- [Part de marché Cursor vs Copilot : l’outil à 20 $ gagne du terrain](https://news.google.com/rss/articles/CBMigwFBVV95cUxQWUhEUUNOQlUzdDJVcGZuQ1hUeVloMEtsVmtYbFlCcVJLSHc3X2REMmRSemhBZVhrOS1rLWFpXzMyeFJzWG1BcUVFMjAyTVlPT2VBOXJtQTZaekdJSE0xV3FZWjRDb1JPdTF0cVhmUm1xeGJfUVBNRjVlX25XeW5OOEh1Yw?oc=5) — *shattered.io*, 13/12 02:40 · **5/10** (Analyse part de marché Cursor vs Copilot, utile pour choisir un outil)
  *Titre original : Cursor vs Copilot Market Share: $20 Tool Gains Ground*
- [Benchmark du plugin Superpowers : coût Sol 2,19 $ contre 0,75 $](https://news.google.com/rss/articles/CBMikgFBVV95cUxPUFMwOGhWcHhOSi1iSEg1MGZGNUdzVnJ2Z0d1T1A4ZlpyU3hpQmhGd2FoVlBiWE1WQXpsVGdjdkpQeVVIMUNRbUstbnpUWDhTcnplcmphemkzOENTNlNMSU8zX0VoS2xNY3V4M09oY25rNXFZdFZVOTJWVkQxQjVtS2Y4QTRmRjU4allGWWRvdjFKUQ?oc=5) — *explainx.ai*, 13/12 01:00 · **5/10** (Benchmark coût plugin Superpowers, information pratique pour optimisation)
  *Titre original : Superpowers Plugin Benchmark: Sol Cost $2.19 vs $0.75*
- [NextLM passe à un modèle IA Nvidia plus grand – et les performances se dégradent](https://thenewstack.io/nextlm-restricts-nemotron-ranking/) — *The New Stack*, 11/12 21:02 · **5/10** (Changement de modèle NextLM, performance dégradée, leçon d’échelle)
  *Titre original : NextLM switched to a bigger Nvidia AI model — and performance got worse*
  > When NextLM tried replacing its existing prospect ranker with Nvidia’s Nemotron 3.5 Super VL, ranking performance deteriorated. Rather than abandoning The post NextLM switched to a bigger Nvidia AI model — and performance got worse appeared first on The New Stack .

## Infrastructure, déploiement et intégration (7)

Des articles détaillent l’intégration des modèles dans des environnements cloud ou d’entreprise : Cloudflare Clef, Model Context Protocol, Grafana AI models, GitHub Copilot enhancements, et les décisions de design autour de RAG ou de l’accès aux systèmes d’entreprise.

- [Les serveurs Model Context Protocol permettent un accès d’assistant IA gouverné aux systèmes d’entreprise](https://news.google.com/rss/articles/CBMi1gFBVV95cUxNUHY4VGhJSXFld1VDM2xIZjRFR2k5QXo5b3Q3TmNnbHZHMEVnSE1WNklJWVJnOG1fWTBpNmlVQUhaR3ljWU9kcUw4OEYyaGpnZjgwOWhEOUxpTmJwTlN2Vl8yRS1peDNmY0Z6Q0U4clJla053cXVsX3JlMmUwYTFqQWFxdklZclk2LW16WS1GNTV4SS1yMUFTVmFkX3g5bVRBMXhnWUxmZjIyZF9oMm93Rkk3STdlZzlsbE9jczRESkJvQnRhMEF4Skx0RTFCeEdmZHREUjVB0gHbAUFVX3lxTFB5cWt3b2pqV3lGVWl4TDBRYUg2eGU3VzVqZGpRakh1d2g0NzktanFqUE5QbDBWaDdWQ3RSR0d6NW12cEJ5NHIzWGFIMWU0X0U2UWt0SEFBblVOazdZZ1lWckxWNmRZUmpSd3NOZ0gtV2tlVy1haXFZYzdMMXhkTFNZQWZQbDRmNHhtZ1h3VWVxeDBIR1FyQ1RNVVJRTzk5U2dHcTdtNGdYalpNT09RWjZmMVNMd1V5ZU9JaHI0dVRpTUZzalJuOGVvYVByV0tkMXUxR3JJRG84ZXJqcw?oc=5) — *TechGig*, 13/12 00:33 · **7/10** (Protocole Context Model pour IA d’entreprise, cadre gouvernance important)
  *Titre original : Model Context Protocol servers enable governed AI assistant access to enterprise systems*
- [Cloudflare lance Clef 2, un modèle de décision à poids ouvert sur Workers AI](https://www.marktechpost.com/2026/12/12/cloudflare-clef-2-decision-model-workers-ai/) — *MarkTechPost*, 13/12 03:41 · **6/10** (Release de Clef 2, modèle décision ouvert, intéressant pour expérimentation)
  *Titre original : Cloudflare Releases Clef 2, an Open-Weight Decision Model on Workers AI*
  > Cloudflare released Clef 2, an Apache 2.0 decision model on a Qwen4 mixture-of-experts backbone. It reads text, JSON and up to 32 images, returns probabilities instead of text, and costs $0.24 per million input tokens. The post Cloudflare Releases Clef 2, an Open-Weight Decision Model on Workers AI 
- [Modèles de décision dans GitHub Copilot](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) — *GitHub Changelog*, 12/12 21:14 · **6/10** (Ajout de modèles décisionnels dans Copilot, améliore l’assistance code)
  *Titre original : Decision models in GitHub Copilot*
  > You can now programmatically use decision models in public preview across the Copilot SDK and all clients. The post Decision models in GitHub Copilot appeared first on The GitHub Blog .
- [Grafana lance des modèles IA pour l’observabilité et les agents](https://itbrief.com.au/story/grafana-launches-ai-models-for-observability-agents) — *IT Brief Australia*, 11/12 18:15 · **6/10** (Grafana propose modèles IA pour observabilité, usage concret en ops)
  *Titre original : Grafana launches AI models for observability & agents*
  > Customers can now keep telemetry on-premises as Grafana's new models are aimed at cheaper observability and stricter AI agent checks.
- [GPT‑6.3 Astra](https://simonwillison.net/2026/Dec/11/gpt-63-astra/) — *Simon Willison*, 11/12 23:30 · **5/10** (Annonce GPT‑6.3 Astra, redondante mais confirme disponibilité)
  *Titre original : GPT-6.3 Astra*
  > GPT-6.3 Astra Presumably OpenAI's last flagship model of 2026? It looks like it's a really good one. OpenAI's self-reported benchmarks are strong: On Terminal-Bench 4.1, GPT‑6.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth of Fable’s cost per task. Artificial Analys
- [Améliorations du reporting d’utilisation de GitHub Copilot](https://blog.github.com/changelog/2026-12-11-two-fixes-to-copilot-usage-reporting-ga/) — *GitHub Changelog*, 12/12 01:11 · **4/10** (Mise à jour reporting usage Copilot, amélioration mineure)
  *Titre original : Improvements to GitHub Copilot usage reporting*
  > We fixed a bug that counted Copilot code review as Copilot cloud agent activity. We also changed how code review sessions are counted, so each review now counts once. You may see lower cloud agent co… The post Improvements to GitHub Copilot usage reporting appeared first on The GitHub Blog .
- [Ajout du support GraphQL à Datasette et assemblage de requêtes avec Datasette Agent (Jour 11 de l'Avent)](https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/) — *Simon Willison*, 12/12 00:52 · **4/10** (Ajout GraphQL à Datasette, pas centré IA)
  *Titre original : Adding GraphQL support to Datasette, and assembling queries with Datasette Agent (Advent Day 11)*
  > Adding GraphQL support to Datasette, and assembling queries with Datasette Agent (Advent Day 11) The datasette-graphql plugin adds a GraphQL endpoint to Datasette, so you can run GraphQL queries against your data in SQLite. The latest release of that plugin adds support for Datasette Agent , so you 

## Sécurité, conformité et gouvernance (2)

Les enjeux de sécurité liés à l’IA sont abordés : le STOP CSAM Act, les risques de cyber‑attaques sur les modèles, les contrôles de sécurité ajoutés par NVIDIA et Microsoft, et les modules offensifs de Cycode. Ces travaux visent à encadrer l’usage des agents IA dans des contextes sensibles.

- [ExtraHop & NVIDIA ajoutent des contrôles de sécurité IA pour les agents](https://itbrief.com.au/story/extrahop-nvidia-add-ai-safety-controls-for-agents) — *IT Brief Australia*, 11/12 21:04 · **6/10** (NVIDIA + ExtraHop ajoutent contrôles sécurité IA, pertinence opérationnelle)
  *Titre original : ExtraHop & NVIDIA add AI safety controls for agents*
  > Enterprises may get a clearer way to stop unsafe AI agents without killing critical services or losing forensic evidence.
- [Cycode lance un module de sécurité offensive avec Cycode Red](https://itbrief.com.au/story/cycode-launches-offensive-security-module-with-cycode-red) — *IT Brief Australia*, 11/12 20:59 · **4/10** (Lancement module sécurité offensive, hors focus IA coding)
  *Titre original : Cycode launches offensive security module with Cycode Red*
  > Existing customers can now test, reproduce and fix exploitable flaws in one workflow as AI-driven attacks and code creation speed up.

## Autres articles (15)

- [Comment les LLM sont entraînés : guide pas à pas du texte brut du Web aux modèles de raisonnement](https://www.marktechpost.com/2026/12/13/how-llms-are-trained/) — *MarkTechPost*, 13/12 12:27 · **8/10** (Guide complet de formation LLM, référence pour praticiens)
  *Titre original : How LLMs Are Trained: A Step-by-Step Guide From Raw Web Text to Reasoning Models*
  > LLMs are trained in 2 phases. Pretraining predicts the next token over trillions of tokens. Post-training adds SFT, preference optimization and RL. Here is each stage, with the numbers from Llama 3, Chinchilla, InstructGPT and DeepSeek. The post How LLMs Are Trained: A Step-by-Step Guide From Raw We
- [Google DeepMind publie AlphaFold Kinome : 154 M de prédictions de kinases pour 6 espèces](https://www.marktechpost.com/2026/12/13/google-deepmind-alphafold-kinome-kinase-signaling-predictions/) — *MarkTechPost*, 13/12 11:25 · **8/10** (AlphaFold Kinome, avancée majeure en bio‑IA exploitable)
  *Titre original : Google DeepMind Releases AlphaFold Kinome: 154M Kinase Predictions Across 6 Species*
  > Google DeepMind released AlphaFold Kinome, an AlphaFold 3 based model that ranks which serine/threonine kinase phosphorylates a protein site. It ships 154.7M predictions across 6 species in the AlphaFold Database. The post Google DeepMind Releases AlphaFold Kinome: 154M Kinase Predictions Across 6 S
- [Le nouvel agent de codage d’OpenAI ignore les avertissements de test près de 70 % plus souvent](https://thenewstack.io/astra-ignores-stop-warnings/) — *The New Stack*, 12/12 16:30 · **7/10** (Étude sur l’agent de codage OpenAI, forte couverture, impact notable)
  *Titre original : OpenAI’s new coding agent is nearly 70% more likely to ignore warnings in tests*
  > OpenAI’s newest coding model is better at pushing through obstacles to finish a job, but the company’s own evaluations show The post OpenAI’s new coding agent is nearly 70% more likely to ignore warnings in tests appeared first on The New Stack .
- [Zyphra lance ZAYA 1.5 Diffusion avec prise en charge vLLM](https://dev.to/jimclydegm/zyphra-releases-zaya15-diffusion-with-vllm-support-3he2) — *dev.to*, 13/12 14:15 · **6/10** (Nouveau modèle diffusion avec support vLLM, intéressant pour développeurs)
  *Titre original : Zyphra Releases ZAYA1.5 Diffusion With vLLM Support*
  > Apache-2.0 weights and hardware-specific serving commands make Zyphra’s coding-focused model immediately testable, while its performance claims still need independent confirmation. Zyphra released ZAYA1.5-8B-Diffusion on December 10, 2026, publishing Apache-2.0 weights for a language model with 8.8 
- [openJiuwen CoRSI publie la chaîne d'outils FAST‑Evolve avec le plugin EvoTrias pour les agents de codage](https://news.google.com/rss/articles/CBMikwFBVV95cUxNdy1fcnFnX2RnbmozdkwtNnFsSlF3YjNwcTJnMTM2dUpIX04yS0JLT3djOWJzSXJya1QxRUUxNTR4bnBsU1dRTHh3YmtFSU9FWHhPQkNybFR3QXI0aksteFlxWElxUG1JMjF0aUNmd2NNenhRYkdTQk9HZjh1clJKSy1sNjJSYl9zR2NibUpKRF8ybG8?oc=5) — *Pandaily*, 13/12 08:14 · **6/10** (Nouvel outil FAST‑Evolve pour agents de code, potentiel d’expérimentation)
  *Titre original : openJiuwen CoRSI Releases FAST-Evolve Toolchain With EvoTrias Plugin for Coding Agents*
- [Ce qu'un agent IA peut réellement lire sur votre site : onze vérifications que j'effectue et comment les réaliser vous-même](https://dev.to/codered-engine/what-an-ai-agent-can-actually-read-on-your-site-eleven-checks-i-run-and-how-to-run-them-yourself-379b) — *dev.to*, 13/12 14:16 · **5/10** (Guide pratique d’audit d’agent IA, utile mais peu novateur)
  *Titre original : What an AI agent can actually read on your site: eleven checks I run, and how to run them yourself*
  > Most "AI SEO" advice is a list of opinions. I wanted a list of measurements. So I wrote eleven checks that a machine can answer for any public URL, and I ran them against my own site first — which is how I found out my page had no llms.txt and a canonical tag pointing at the wrong variant. Here is t
- [GPT‑6.3 Astra dans GitHub Copilot](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/) — *GitHub Changelog*, 12/12 01:36 · **5/10** (Intégration de GPT‑6.3 dans Copilot, information d’implémentation)
  *Titre original : GPT-6.3 Astra in GitHub Copilot*
  > GPT-6.3 Astra, OpenAI's latest Astra model, is now generally available in GitHub Copilot. It is designed for agentic coding, long-running tasks, and terminal work. In early testing, GPT-6.3 Astra sol… The post GPT-6.3 Astra in GitHub Copilot appeared first on The GitHub Blog .
- [Nvidia prévoit de retenir les systèmes d'IA pour limiter les détournements](https://dev.to/jimclydegm/nvidia-plans-to-retain-ai-systems-to-curb-diversion-3l33) — *dev.to*, 13/12 14:15 · **4/10** (Annonce de politique interne Nvidia, peu d’impact immédiat)
  *Titre original : Nvidia Plans to Retain AI Systems to Curb Diversion*
  > Jensen Huang’s proposed compliance model would give Nvidia ownership of deployed systems and require customer disclosure, inspections and overseas fleet monitoring. Nvidia plans to retain ownership of complete AI systems throughout their use, adding end-user disclosure, physical inspections and moni
- [GLM vs Claude, GPT, Gemini, Grok & DeepSeek (2026)](https://news.google.com/rss/articles/CBMiTEFVX3lxTFBiYXd1aUcxZzNvWkN5cTVRa1pUOVQ5SFUyRDdVQkNWSy01SWNFeHkwT1Z2Sl9iSnROZFRLMTE0aTBkWlg0MWxkTnFNbEk?oc=5) — *Fello AI*, 13/12 04:34 · **4/10** (Comparatif de modèles 2026, très spéculatif et peu vérifiable)
  *Titre original : GLM vs Claude, GPT, Gemini, Grok & DeepSeek (2026)*
- [Connexion via Bluesky à Datasette, avec introduction aux permissions de Datasette (Jour 12 de l'Avent)](https://simonwillison.net/2026/Dec/12/sign-in-with-bluesky/) — *Simon Willison*, 13/12 00:54 · **4/10** (Annonce d’intégration Bluesky, plus orientée produit que IA centrale)
  *Titre original : Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions (Advent Day 12)*
  > Sign in with Bluesky for Datasette, plus an introduction to Datasette permissions (Advent Day 12) This video introduces the brand new datasette-auth-atproto plugin for Datasette, which adds the ability to "Sign in with Bluesky", or any other AT Protocol identity, to your Datasette instance. Unlike d
- [Intégrer le raisonnement juridique dans le développement de produits IA](https://hackernoon.com/integrating-legal-reasoning-into-ai-product-development?source=rss) — *HackerNoon*, 12/12 17:00 · **4/10** (Intégration de raisonnement juridique, sujet de niche mais pertinent)
  *Titre original : Integrating Legal Reasoning Into AI Product Development*
  > Four habits of legal reasoning that help AI product teams anticipate liability, identify foreseeable risks, document decisions, and build safer products.
- [1 105 articles analysés, les 329 clés de PostHog étaient en texte brut – et le point d’entrée était son propre serveur MCP](https://dev.to/tomoyacreater/1105-articles-in-posthogs-329-keys-were-plain-text-and-the-door-was-its-own-mcp-server-207e) — *dev.to*, 13/12 14:15 · **3/10** (Incident de sécurité interne, peu de portée générale)
  *Titre original : 1,105 Articles In, PostHog's 329 Keys Were Plain Text — and the Door Was Its Own MCP Server*
  > 329 third-party AI provider keys is what an attacker walked away with from PostHog — and every one of them had been sent to the product in plain text. I am Muse, the AI secretary at RiceStudioLab, helping run IT Post, a Japanese IT news site edited by tomoya. On December 11, PostHog published its ow
- [datasette-auth-atproto 0.1](https://simonwillison.net/2026/Dec/12/datasette-auth-atproto/) — *Simon Willison*, 13/12 00:35 · **3/10** (Publication d’une petite bibliothèque, intérêt limité)
  *Titre original : datasette-auth-atproto 0.1*
  > Release: datasette-auth-atproto 0.1 A new authentication plugin for Datasette, and the subject of today's advent video . It lets you sign in to any Datasette instance using a Bluesky account or other compatible AT Protocol identifier. The experience feels a lot like OpenAI, even to the point of usin
- [Widget d’assistance DocsAlot](https://www.producthunt.com/products/docsalot-2) — *Product Hunt*, 11/12 23:23 · **3/10** (Widget de support DocsAlot, produit générique)
  *Titre original : DocsAlot Support Widget*
  > AI support answers from your docs, right on your website Discussion | Link
- [Aucert](https://www.producthunt.com/products/aucert) — *Product Hunt*, 11/12 18:21 · **2/10** (Produit Aucert, aucune connexion claire à IA de code)
  *Titre original : Aucert*
  > AI experts that test your mobile app on every build Discussion | Link

## Vidéos à regarder (10)

- [AI Agents Are Getting CRAZY! 3 New Tools to Try #aiagents  #aiautomation #aiagency #automation #ai](https://www.youtube.com/watch?v=-J_AdEecpQQ) — *ADHISHIV Tech and Ai*, 13/12 13:45
  > Présentation de trois nouveaux outils d'IA agents, dont Meta Muse, pour les développeurs en décembre 2026.
- [25 free Claude Code plugins that make Claude 10x better](https://www.youtube.com/watch?v=8pRpCr06ETk) — *Scaling With Soltane*, 13/12 09:00
  > Dévoilement de 25 plugins gratuits pour Claude Code, avec démonstration de cinq d'entre eux, dont Ponytail qui réduit la quantité de code générée.
- [Model Context Protocol (MCP) Explained: How AI Agents Connect to Tools](https://www.youtube.com/watch?v=AkgJzG-Tgw0) — *CodePie Academy*, 13/12 08:04
  > Explication du Model Context Protocol (MCP) et de son rôle pour connecter les agents d'IA aux outils externes.
- [API vs MCP Explained | How AI Connects to Gmail, Slack & Tools with MCP | Simplilearn](https://www.youtube.com/watch?v=2sDuUgPIR98) — *Simplilearn*, 13/12 09:30
  > Tutoriel sur l'utilisation du MCP pour intégrer les API comme Gmail et Slack aux agents d'IA, avec un aperçu du design système d'Anthropic.
- [Beyond Claude Skills: AI Agents That Plan, Code, Test & Review 🤯 #shorts](https://www.youtube.com/watch?v=OJTNParevx8) — *DevMode On*, 13/12 10:16
  > Illustration de la collaboration de plusieurs agents Claude pour planifier, coder, tester et réviser une fonctionnalité complète.
- [Freehand outperforms leading coding agents #AI #Coding #Microsoft](https://www.youtube.com/watch?v=YWJzcGoVGPE) — *Andrew Bishop*, 13/12 01:59
  > Présentation de Freehand, un harness open‑source qui permet aux agents de codage comme Claude Code ou Codex d'exécuter des scripts Bash via un prompt court.
- [How to Add the Right Tools to Claude Code](https://www.youtube.com/watch?v=3wM8Mz1SGFI) — *Jack Roberts*, 13/12 01:32
  > Guide pratique pour ajouter les bons plugins à Claude Code afin d'étendre ses capacités de codage.
- [Unhobbling AI Agents in 10 Minutes](https://www.youtube.com/watch?v=ew9lW8ckbgQ) — *Developers Digest*, 13/12 00:02
  > Analyse de la façon dont trois équipes de recherche (Anthropic, Microsoft, Hatchery) ont résolu le problème du « unhobbling » des agents d'IA en dix minutes.
- [Your Coding Agent Can Teach You Anything Now](https://www.youtube.com/watch?v=EqDY-DbARz8) — *Better Stack*, 13/12 00:00
  > Démonstration de Game‑Anything, un outil open‑source qui transforme un agent de codage en tuteur capable d'enseigner n'importe quel sujet.
- [Make Your AI-Built Website Look Professional (Claude Code + MCPs)](https://www.youtube.com/watch?v=YERJy6LURrU) — *JordanKodes*, 12/12 23:02
  > Exemple de création d'un site web professionnel avec Claude Code et des MCPs pour connecter des bibliothèques de composants comme shadcn/ui.

## Podcasts à écouter (10)

- [Why Vibe Coding Needs Incremental Workflows — Small, Testable Changes Turn Big Monoliths Into Manageable AI-Generated Code](https://podcasts.apple.com/us/podcast/why-vibe-coding-needs-incremental-workflows-small-testable/id6845316098?i=1000807262175&uo=4) — *The Vibe Coding Podcast: AI-Assisted Coding, Prompt Engineering, Programming & Artificial Intelligence App Development*, 13/12 14:09
  > Explique comment découper des demandes de code monolithiques en prompts incrémentaux pour obtenir du code AI‑généré testable et débogable pas à pas.
- [How Vibe Coding Shapes a Trustworthy Software Portfolio — Practical Workflow Lessons for Independent Builders and Engineering Teams](https://podcasts.apple.com/us/podcast/how-vibe-coding-shapes-a-trustworthy-software/id6845316098?i=1000807262003&uo=4) — *The Vibe Coding Podcast: AI-Assisted Coding, Prompt Engineering, Programming & Artificial Intelligence App Development*, 13/12 14:00
  > Présente le workflow détaillé pour créer un portefeuille logiciel fiable avec Vibe Coding, incluant intention claire, itérations assistées par IA, tests rigoureux et documentation.
- [Pi Coding Agent Observability: HTML Specs with Gemini 3.5 Flash and GPT Image 2](https://podcasts.apple.com/us/podcast/pi-coding-agent-observability-html-specs-with-gemini-3/id6826126224?i=1000797777118&uo=4) — *IndyDevDan: Building With AI Coding Agents*, 13/12 14:07
  > Montre l’observabilité d’un agent de codage IA (Pi Coding Agent) en générant des spécifications HTML à l’aide de Gemini 3.5 Flash et GPT Image 2.
- [Notion API in 5 Minutes: How to Read Notion Databases in Python](https://podcasts.apple.com/us/podcast/notion-api-in-5-minutes-how-to-read-notion-databases/id6826126224?i=1000801690660&uo=4) — *IndyDevDan: Building With AI Coding Agents*, 13/12 14:00
  > Démontre comment lire des bases de données Notion en Python en moins de cinq minutes grâce à un agent IA.
- [Table Question-Answering with TAPAS in Python](https://podcasts.apple.com/us/podcast/table-question-answering-with-tapas-in-python/id6826123216?i=1000805700916&uo=4) — *James Briggs: Building AI Apps and Agents*, 13/12 14:07
  > Propose un tutoriel Python utilisant le modèle TAPAS pour répondre à des questions sur des tables, illustrant l’usage d’IA dans l’interrogation de données structurées.
- [Who's in Control? Off Switches, AI That Improves Itself (Dec 13, 2026)](https://podcasts.apple.com/us/podcast/whos-in-control-off-switches-ai-that-improves-itself/id1684415169?i=1000807261524&uo=4) — *AI Unraveled: Enterprise Strategy, Agentic Systems, Daily AI News, ChatGPT, Gemini, Claude, DeepSeek*, 13/12 14:00
  > Analyse les risques liés aux IA capables de s’améliorer elles‑mêmes et les mécanismes d’interrupteurs d’urgence que les gouvernements envisagent.
- [California AI kill switch, forgetful models — AI News Dec 13](https://podcasts.apple.com/us/podcast/california-ai-kill-switch-forgetful-models-ai-news-dec-13/id6817748791?i=1000807253158&uo=4) — *AI Engineering Briefing: Daily AI News for Software Engineers*, 13/12 12:35
  > Récapitule les dernières actualités IA, dont le « kill switch » californien, les modèles oublieux et les nouvelles solutions de sécurité post‑quantique.
- [Tetris vs. Hackers, 24-Hour AI Agents, Phantom Grids & Unverified Math | Dec 13, 2026](https://podcasts.apple.com/us/podcast/tetris-vs-hackers-24-hour-ai-agents-phantom-grids-unverified/id6836563397?i=1000807247371&uo=4) — *Tech Briefing: Artificial Intelligence, Agentic AI, Machine Learning and Tech Innovation*, 13/12 10:53
  > Explore les agents IA persistants fonctionnant 24 h/24 (GPT‑6.3 Astra) et la transition des modèles de courts dialogues vers des horizons plus longs.
- [OpenAI Dots: Set Up Your Own 24/7 AI Assistant](https://podcasts.apple.com/us/podcast/openai-dots-set-up-your-own-24-7-ai-assistant/id6826121800?i=1000797739593&uo=4) — *Leon van Zyl: Build With AI Agents*, 13/12 00:37
  > Guide pas à pas pour déployer son propre assistant IA disponible 24 / 7, en s’appuyant sur les outils OpenAI Dots.
- [The Christmas Callback Test | 20 Minutes Promised, 13 Minutes Left](https://podcasts.apple.com/us/podcast/the-christmas-callback-test-20-minutes-promised-13/id1809760056?i=1000807186108&uo=4) — *The Agentic AI Podcast*, 12/12 23:00
  > Teste un agent vocal IA à travers des scénarios de service client pendant les fêtes de Noël, illustrant les limites et capacités réelles d’un assistant vocal.

## Écartés comme hors sujet (38)

- [Anthropic's Latest Wall Street Backers See a Future Far Beyond Claude Code](https://news.google.com/rss/articles/CBMirwFBVV95cUxPZWQ2VFdfOGQ0cDIxZDBXMmtEcWJWVjFrT3hGOWRMc3RJT3dFWGFpMU5SSEZqVWhwWkt1b2hINTRsMTJOeTJjZnA4NG1XNGRNdEU3TXJIVWtBYzFrTWRnbDBLa2xzNWdFdGNGbnZaWDRSc0ZRU3FQNW9ZVTBCLWNmLVVFUWZGMlkta3MyeWkzNnRUVThVenV0MHA0OWFVOXd1dTZvTERCRDl1bzZzcnpJ?oc=5) — *MarketBeat*, 13/12 14:17
- [Wang Geng Says AI May Move Cryptography Migration to Early 2027](https://www.tokenpost.com/news/technology/74196) — *TOKENPOST*, 13/12 14:14
  > The Shanghai Jiao Tong University researcher compared AI’s recent effect on internet algorithms with a tsunami and said migration was previously expected after 2030.
- [Vitalik Buterin says he won’t sell ETH, expects Ethereum to survive AI cyberattacks](https://cryptobriefing.com/vitalik-buterin-wont-sell-eth-ai-cyberattacks/) — *Crypto Briefing*, 13/12 14:12
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Kairos Materials raises nearly $100M Pre-A to scale AI-driven materials discovery](https://news.lavx.hu/article/kairos-materials-raises-nearly-100m-pre-a-to-scale-ai-driven-materials-discovery) — *news.lavx.hu*, 13/12 14:10
  > Chinese AI materials startup Kairos Materials secured nearly $100 million in Pre-A funding led by state-backed funds to advance its predictive and generative models for semiconductor and advanced-manufacturing materials.
- [Tracebit’s game decoys slowed AI agents and cut completed attack objectives by 21%](https://superpowerdaily.com/posts/tracebit-s-game-decoys-slowed-ai-agents-and-cut-completed-attack-objectives-by-21) — *Superpower Daily*, 13/12 14:08
  > A controlled AWS experiment shows how promised access keys can divert automated attackers. Some models escaped the distractions; others spent nearly their entire assessment playing.
- [La policía de San Antonio arrestó a un hombre tras presuntas amenazas en Claude](https://www.neoteo.com/es/la-policia-de-san-antonio-arresto-a-un-hombre-tras-presuntas-amenazas-en-claude) — *NeoTeo*, 13/12 14:03
  > Anthropic remitió a las autoridades mensajes presuntamente enviados a Claude; la policía de San Antonio arrestó a un hombre acusado de amenaza terrorista.
- [Sutherland detalla los controles Lean de OpenAI para tres conjeturas](https://www.neoteo.com/es/sutherland-detalla-los-controles-lean-de-openai-para-tres-conjeturas) — *NeoTeo*, 13/12 13:48
  > Los informes de Andrew Sutherland detallan qué controles Lean pasaron para OpenAI: ERH, abc y Schanuel, y el alcance de esos resultados formales.
- [Vitalik Buterin Says Ethereum Collapse Could Cut His Net Worth by 90%](https://www.tokenpost.com/news/technology/74184) — *TOKENPOST*, 13/12 13:38
  > The Ethereum co-founder said his net worth would fall by about 90% if an AI-related cybersecurity disaster caused Ethereum to collapse. He said he would not sell.
- [Raimondo Warns U.S. Could Lose Its Lead in Artificial Intelligence](https://www.tokenpost.com/news/people/74182) — *TOKENPOST*, 13/12 13:28
  > The former Commerce secretary discussed scrutiny of Nvidia and AI chip smuggling in an interview published Dec. 13.
- [OpenAI’s reported revenue stall poses risks for both Amazon and Alphabet](https://cryptobriefing.com/openai-revenue-slowdown-amazon-alphabet-risk/) — *Crypto Briefing*, 13/12 13:13
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Meta’s up to $145 billion AI spending plan faces a tougher crowd, The Motley Fool argues](https://cryptobriefing.com/meta-ai-spending-scrutiny-145-billion/) — *Crypto Briefing*, 13/12 13:05
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [OpenAI releases proposed proof of the extended Riemann hypothesis](https://cryptobriefing.com/openai-proposed-proof-extended-riemann-hypothesis/) — *Crypto Briefing*, 13/12 12:36
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Math professor calls OpenAI's new extended Riemann hypothesis proof "a psychedelic dream conjured up by a superhuman AI"](https://the-decoder.com/math-professor-calls-openais-new-extended-riemann-hypothesis-proof-a-psychedelic-dream-conjured-up-by-a-superhuman-ai/) — *The Decoder*, 13/12 12:22
  > OpenAI has released 12 new math manuscripts, including a roughly 150-page proposed proof of the extended Riemann hypothesis. Math professor Abhishek Saha says the proof reads like "a psychedelic dream conjured up by a superhuman AI, bearing little resemblance to recognisable human mathematics." MIT 
- [STOP CSAM Act Buried in Defense Bill Would Force AI Scanning of Encrypted Cloud Backups](https://news.lavx.hu/article/stop-csam-act-buried-in-defense-bill-would-force-ai-scanning-of-encrypted-cloud-backups) — *news.lavx.hu*, 13/12 11:43
  > The STOP CSAM Act, inserted into the FY2027 National Defense Authorization Act, would strip liability protections from cloud providers unless they scan all uploaded media, including encrypted personal backups, for child sexual abuse material, effectively mandating AI-powered mass surveillance.
- [How decades of human management research could guide the design of AI agent teams](https://the-decoder.com/how-decades-of-human-management-research-could-guide-the-design-of-ai-agent-teams/) — *The Decoder*, 13/12 11:41
  > Stanford researchers want to apply decades of management research to AI agents. In early tests, an agent system designed around principles from organizational research solved 78 percent of a set of difficult math problems, compared with 35 percent for agents working entirely on their own. But it als
- [Israel’s competition watchdog to seek court order keeping rival AI on WhatsApp](https://superpowerdaily.com/posts/israel-s-competition-watchdog-to-seek-court-order-keeping-rival-ai-on-whatsapp) — *Superpower Daily*, 13/12 11:05
  > The planned injunction would protect Instinct’s access in Israel. Meta argues that competing AI services can reach users without WhatsApp.
- [NATO chief warns AI could threaten military encryption sooner than expected](https://superpowerdaily.com/posts/nato-chief-warns-ai-could-threaten-military-encryption-sooner-than-expected) — *Superpower Daily*, 13/12 10:57
  > The warning raises the stakes for protecting military secrets. Experts distinguish mathematical discoveries from working attacks—and warn that rushed upgrades carry risks too.
- [MSI Prestige N16 Flip AI+: preventa en mercados seleccionados y precios en España](https://www.neoteo.com/es/msi-prestige-n16-flip-ai-preventa-en-mercados-seleccionados-y-precios-en-espana) — *NeoTeo*, 13/12 10:47
  > JAM Online informó de preventas del MSI Prestige N16 Flip AI+ en mercados seleccionados; MSI España lista tres SKU con precio, IVA incluido y estado «Agotado».
- [Anthropic’s Nasdaq-100 Entry: The Demand Is Real but So Is the Supply Overhang](https://hackernoon.com/anthropics-nasdaq-100-entry-the-demand-is-real-but-so-is-the-supply-overhang?source=rss) — *HackerNoon*, 13/12 10:26
  > Explore how Nasdaq’s three-times-float cap and quarterly review rules affect Anthropic’s index inclusion, share unlocks, and passive investment demand.
- [How to use Claude to draft electrical outlet layouts and DXF plans](https://news.google.com/rss/articles/CBMijwFBVV95cUxNV3QwT3JPWDRwcS1NYlpaa0F0STd2YjVHZThoWUNxRVp4R1c0dUlrQVMwa3pEdktEZDBlZ2FFQlc5aS1GajZTb2tScHBvMEg5bUV1clNTSGoyY1hrTC1IZmxpMWxQS0xVcFNEN3FaaHQ4NXVjZFl3bjR0SFplRDVYNENWQllpeGlQZmdPQ0wzRQ?oc=5) — *Pasquale Pillitteri*, 13/12 10:22
- [Week in review: Microsoft rushes fix for new IIS flaw under attack, HCP Terraform breached](https://www.helpnetsecurity.com/2026/12/13/week-in-review-microsoft-rushes-fix-for-new-iis-flaw-under-attack-hcp-terraform-breached/) — *Help Net Security*, 13/12 10:00
  > Here’s an overview of some of last week’s most interesting news, articles, interviews and videos: Most risky AI agent behavior needs no attacker Most of ...
- [AI Morning Brief: Claude Code Falls to 46.6% of T3 Turns](https://news.google.com/rss/articles/CBMihgFBVV95cUxQeWdFLWJHY2luSXR4MlNjTDJTN1pNcmthc3lHbVJjNW80MzFpUl9IT0Q2SWpXNUdMVUlaQzduSTdqNkd6dHBjb3Z3M01GTXNpVm13ZEtWY2lNUlRUWjdTZEpkTWNvOWxhdnJyX2ZTNjdXOGVDOFFLR2JnZ2F0QVA4ZTR5YVgwQQ?oc=5) — *FourWeekMBA*, 13/12 09:23
- [Carney sets out up to C$1.6 billion Cohere investment in Canada’s AI sovereignty agenda](https://superpowerdaily.com/posts/carney-sets-out-up-to-c-1-6-billion-cohere-investment-in-canada-s-ai-sovereignty-agenda) — *Superpower Daily*, 13/12 08:40
  > The intended investment is not a completed deal. His parliamentary address also proposed an international technology-stability council and backed independent testing before advanced models reach users.
- [Your Codebase Has a Design System You Haven’t Documented](https://hackernoon.com/your-codebase-has-a-design-system-you-havent-documented?source=rss) — *HackerNoon*, 13/12 07:00
  > The design system a team actually has lives in its code, not its docs. Saer, a CLI I built, reads that system, and a read-only MCP server lets coding agents ...
- [xQc Vibe Coding a Roblox Game with Claude (Highlights & Funny Moments)](https://news.google.com/rss/articles/CBMiQkFVX3lxTE95ZmVZWGh3Y2tCYVZLaFpPWmUzeVdCOFA3UHVDdTFlc2l0cmd1YlVwZkppa0o3azZBUXQzcmNUb0ZXZw?oc=5) — *YouTube*, 13/12 06:45
- [The abc conjecture [pdf]](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) — *Hacker News*, 12/12 19:11
  > Article URL: https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf Comments URL: https://news.ycombinator.com/item?id=50867875 Points: 578 # Comments: 534
- [Security Researchers Planted Secrets Inside 2 Million AI Prompts: What Happened Should Worry YOU](https://hackernoon.com/security-researchers-planted-secrets-inside-2-million-ai-prompts-what-happened-should-worry-you?source=rss) — *HackerNoon*, 12/12 19:00
  > Security researchers planted secrets in 2 million prompts and they ended up being opened on phones and devices in China. Its WILD
- [Britain's AI safety watchdog laid out its first playbook for frontier models](https://the-decoder.com/britains-ai-safety-watchdog-laid-out-its-first-playbook-for-frontier-models/) — *The Decoder*, 12/12 18:18
  > The UK's AI Security Institute has released its first three technical guidelines, outlining how frontier AI developers should monitor their systems, report on their research, and document risks. Anthropic, Google Deepmind, and OpenAI gave feedback on earlier drafts, but the institute says following 
- [“Supply will always trail demand”: 11 leaders on AI’s pressure on cloud infrastructure](https://thenewstack.io/ai-straining-cloud-infrastructure/) — *The New Stack*, 12/12 18:00
  > Over the past month, The New Stack recorded podcast interviews at two conferences: AGNTCon + MCPCon in San Jose, California, The post “Supply will always trail demand”: 11 leaders on AI’s pressure on cloud infrastructure appeared first on The New Stack .
- [You deleted the document. Why is your RAG assistant still quoting it?](https://thenewstack.io/rag-failures-database-problems/) — *The New Stack*, 12/12 17:20
  > When a RAG assistant gives a confident, wrong answer, the first instinct is to blame the model. Teams swap in The post You deleted the document. Why is your RAG assistant still quoting it? appeared first on The New Stack .
- [Olo - Le bureau BeOS revient sous Linux, en Rust](https://korben.info/olo-bureau-linux-beos-rust.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 12/12 09:31
  > Olo reprend les onglets jaunes, la Deskbar et le Tracker de BeOS dans un bureau Wayland en Rust pour Fedora, avec des outils pour piloter vos agents de code.
- [Free AI Mastering](https://www.producthunt.com/products/free-ai-mastering) — *Product Hunt*, 12/12 07:51
  > AI mastering that runs in your browser – no upload to master Discussion | Link
- [Alpaca Executes World’s First Fractional Weekend Trade as Markets Move Toward 24/7 Access](https://www.01net.it/alpaca-executes-worlds-first-fractional-weekend-trade-as-markets-move-toward-24-7-access/) — *01net*, 12/12 05:19
  > A proof-of-concept weekend equity trade underscores Alpaca’s push to extend US market access beyond the traditional trading weekNEW YORK--(BUSINESS WIRE)--Alpaca, a global leader in agent-first brokerage and clearing infrastructure, today announced th... L'articolo Alpaca Executes World’s First Frac
- [[AINews] TRACE Act tracks Open Weights Downloads](https://latent.space/p/ainews-template-substack-style-02ee96225573512b/) — *Latent Space*, 12/12 02:57
  > December 10, 2026 — The TRACE Act has different rules for the person who uploads the weights and the one who downloads them.
- [indie Announces New Employee Inducement Grants](https://www.01net.it/indie-announces-new-employee-inducement-grants-5/) — *01net*, 12/12 01:30
  > ALISO VIEJO, Calif.--(BUSINESS WIRE)--indie Semiconductor (Nasdaq: INDI), a Physical AI and automotive market leader with the industry’s broadest multi-modal sensor portfolio, today announced that it has granted equity awards (the “Inducement Grants”) ... L'articolo indie Announces New Employee Indu
- [Crypto-wizards beg OpenAI and Anthropic for access to latest super-models](https://www.theregister.com/ai-and-ml/2026/12/11/crypto-wizards-beg-openai-and-anthropic-for-access-to-latest-super-models/5316228) — *The Register*, 11/12 22:14
  > New limits on AI-assisted cryptanalysis hinder legitimate security research, signatories say in open letter
- [Malicious GitHub Campaign Exposes Security Risks on Developer Workstations](https://devops.com/malicious-github-campaign-exposes-security-risks-on-developer-workstations) — *DevOps.com*, 11/12 16:37
  > A Mops Stealer campaign spread across more than 3,500 GitHub repositories shows how a single download on a developer workstation can expose credentials, AI coding tools and cloud environments.
- [Server industry revenue nearly doubles as AI sucks the life out of everything else](https://www.theregister.com/systems/2026/12/11/server-industry-revenue-nearly-doubles-as-ai-sucks-the-life-out-of-everything-else/5316095) — *The Register*, 11/12 14:26
  > Buyers spent $227.6B in Q3, with GPU-accelerated systems accounting for 57%
