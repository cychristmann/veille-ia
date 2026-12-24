# Veille IA outils & code du 24/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 07:05).

Sources inaccessibles : Hacker News.

## Synthèse du jour

Les dernières publications montrent une accélération de l’écosystème autour des agents IA, en particulier la suite Claude Code d’Anthropic, qui voit l’ajout de fonctions de messagerie inter‑projets, de réécriture autonome et de nouveaux modèles plus performants. Parallèlement, de nombreux fournisseurs proposent des agents de codage capables de remplacer le travail manuel, soutenus par des plateformes de gestion de code, des architectures de fabrique logicielle et des outils de monitoring. La sécurité reste une préoccupation majeure, avec l’émergence de guardrails, de mécanismes de révocation d’accès et de tests de résilience pour éviter les dérives des agents. Enfin, l’infrastructure sous‑jacent évolue : optimisation CPU, modèles à mémoire réduite (MoE), et scaling cloud (BigQuery, Dataflow) sont mis en avant pour soutenir la charge croissante des workloads IA.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [QCon AI NY 2026 : d’un agent à une fabrique logicielle – mettre à l’échelle les agents de codage IA dans votre organisation](https://www.infoq.com/news/2026/12/databricks-software-factory/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 23/12 23:00 · **8/10** (QCon AI NY, scaling d'agents, largement couvert, très pertinent)
  *Titre original : QCon AI NY 2026: From One Agent to a Software Factory: Scaling AI Coding Agents Across Your Org*
  > Databricks engineers described a software factory in which a lead agent coordinates role-based coding agents through a shared ticket board. They reported about 30% average cost savings from smart routing and named codebase readiness as the main bottleneck. By Mark Silvester
- [Nested‑MoE réduit la mémoire des poids des modèles d’IA tout en conservant la précision](https://www.tokenpost.com/news/technology/81686) — *TOKENPOST*, 24/12 05:52 · **7/10** (Recherche technique sur MoE, améliore mémoire des modèles)
  *Titre original : Nested-MoE Cuts AI Model Weight Memory While Retaining Accuracy*
  > A smaller Qwen model retained 97.1% of its original average accuracy across nine benchmarks while reducing BF16 weight memory to 35.37 GiB.
- [Claude Code Father dévoile un nouveau flux de travail IA : l’équipe abandonne le codage manuel depuis plus d’un an et supprime la feuille de route à long terme](https://news.google.com/rss/articles/CBMiU0FVX3lxTFBjb2daaXU0M1pVbHlTb3RMUkR1VXRXRzNMVk9Dbi01RVdVdWFjMWEzOTVlb05zc2J5WEM3ajhXLW9taDRpS1VmeHI1anlrcFhkV1BV?oc=5) — *36Kr*, 24/12 05:22 · **7/10** (Workflow Claude Code, réduit codage manuel, forte pertinence pratique)
  *Titre original : Claude Code Father Unveils New AI Programming Workflow: Team Stops Manual Coding 1+ Years & Scraps Long-Term Roadmap*
- [GitHub propose OpenAI GPT‑Ada en prévisualisation privée pour GitHub Copilot Business et Enterprise](https://news.google.com/rss/articles/CBMijgFBVV95cUxNb3BHekw5VmhqMVk5T1g2NnotRFpiQ3duTjNGU0hUcmNRbTRIY041aWlYNzVKWWVRNURPaXpGZVRoZllZMmt5NFVlYm9GMGVrYVN1bFQ0blRHSFI1c2JTWXQ1MTVzYnR2SE92TlB2Y0dmU0ppSnpabG1SZTM0cmdycVViaTlsUUFjdHl4b2JB?oc=5) — *OpenTools*, 23/12 18:57 · **7/10** (Preview GPT‑Ada pour Copilot Business, importante pour entreprises)
  *Titre original : GitHub puts OpenAI GPT-Ada in private preview for GitHub Copilot Business and Enterprise*
- [Mise à jour sur l’approche d’OpenAI concernant les dossiers de sécurité](https://openai.com/index/openai-safety-cases-update) — *OpenAI*, 22/12 13:00 · **7/10** (Mise à jour sécurité OpenAI, important pour conformité)
  *Titre original : An update on OpenAI’s approach to safety cases*
  > OpenAI uses safety cases to decide when to start or pause a training run. We explain how teams assess alignment, containment, and monitoring.

## Claude Code & Anthropic Agents (15)

Une série d'articles détaille les évolutions de Claude Code et des agents Anthropic : nouvelles versions (Opus 5.6), projets inter‑messages, capacités de réécriture autonome, tests de sécurité et modèles de tarification.

- [Nested‑MoE réduit la mémoire des poids des modèles d’IA tout en conservant la précision](https://www.tokenpost.com/news/technology/81686) — *TOKENPOST*, 24/12 05:52 · **7/10** (Recherche technique sur MoE, améliore mémoire des modèles)
  *Titre original : Nested-MoE Cuts AI Model Weight Memory While Retaining Accuracy*
  > A smaller Qwen model retained 97.1% of its original average accuracy across nine benchmarks while reducing BF16 weight memory to 35.37 GiB.
- [Claude Code Father dévoile un nouveau flux de travail IA : l’équipe abandonne le codage manuel depuis plus d’un an et supprime la feuille de route à long terme](https://news.google.com/rss/articles/CBMiU0FVX3lxTFBjb2daaXU0M1pVbHlTb3RMUkR1VXRXRzNMVk9Dbi01RVdVdWFjMWEzOTVlb05zc2J5WEM3ajhXLW9taDRpS1VmeHI1anlrcFhkV1BV?oc=5) — *36Kr*, 24/12 05:22 · **7/10** (Workflow Claude Code, réduit codage manuel, forte pertinence pratique)
  *Titre original : Claude Code Father Unveils New AI Programming Workflow: Team Stops Manual Coding 1+ Years & Scraps Long-Term Roadmap*
- [Lancement de l’outil CLI open source Gauge : validation gratuite des agents de codage IA, détection des blocages d’exécution et des hallucinations](https://news.google.com/rss/articles/CBMidkFVX3lxTE9DaE9xZzB0SEhaXzFGaVB4Y05VMlVvV2FVZnphX2N6dnRYUkx0TXJrX1haZGZwOTJSVi1uSEljR01OZHdNSnpVMnpQa292SURJN29DMkhHem92dTFJUmNkQlc4SEhIbGxqSndPaDFjNzYwaEN0M2c?oc=5) — *BigGo Finance*, 23/12 15:25 · **6/10** (CLI Gauge pour valider agents, aide à détecter stalls et hallucinations)
  *Titre original : Open-Source CLI Tool Gauge Launches: Free Validation of AI Coding Agents, Catching Execution Stalls and Hallucinations*
- [Anthropic lance Claude Sonnet 5.6 et Claude Opus 5.6 : les nouveautés](https://www.blogdumoderateur.com/anthropic-lance-claude-sonnet-opus-5-6/) — *Blog du Modérateur*, 22/12 11:09 · **6/10** (Lancement Claude Sonnet 5.6/Opus 5.6, mise à jour majeure)
  *Titre original : Anthropic lance Claude Sonnet 5.6 et Claude Opus 5.6 : ce qui change*
  > Anthropic lance deux nouvelles versions de ses modèles, sans changer leurs tarifs. Elles s'accompagnent de garde-fous qui limitent certaines recherches en IA.
- [Claude Code Projects ajoute la messagerie inter‑projets](https://news.google.com/rss/articles/CBMihgFBVV95cUxNLW4wTXhwcTl0Qm4yY1VwMGVnVXJWbTNHMkx1MHNCWnR5UEZEOWZ3b3l6QlNfMWtiem5uUENjTm1aeVphYTE5ZzZ3Z25obXRpTGRRTGpWWjJBdURBQXlIcVBGRkZyUkZLbEdxNmNjdnFrdVctLW52TXIyTWszdzV6U1E3UmJJZw?oc=5) — *remio*, 24/12 05:12 · **5/10** (Messagerie inter‑projets, fonctionnalité concrète)
  *Titre original : Claude Code Projects Adds Cross-Project Messaging*
- [J’utilise ces 5 compétences Claude Code pour rendre les applications vibe‑coded moins vibe‑coded](https://news.google.com/rss/articles/CBMigwFBVV95cUxPdjZWdnNFMU9rd1JSZkxaWWpvb1FyME1FaUJuaFdCSzFSZFJTTnRrX0NKWWJ1WXhkTUtKWVRQRkl5Ml9KOUJaTWF4Ty05UHZrek5GaW9XcE1JZ1Q5MFVfT2dsd3NiZENGMlZvWG5NbnVnUjRBWG5sQkVDNll5d3dqY0lxYw?oc=5) — *MakeUseOf*, 23/12 21:00 · **5/10** (Guide pratique 5 compétences Claude Code, utile aux devs)
  *Titre original : I use these 5 Claude Code skills to make vibe-coded apps look less vibe-coded*
- [Boxbox de Microsoft permet aux agents de codage IA de réécrire leur propre harnais en cours de tâche](https://cryptobriefing.com/microsoft-boxbox-ai-coding-agents-rewrite-harness/) — *Crypto Briefing*, 23/12 16:11 · **5/10** (Boxbox réécrit harness, fonctionnalité intéressante pour agents)
  *Titre original : Microsoft’s Boxbox lets AI coding agents rewrite their own harness mid-task*
  > Microsoft's Boxbox lets AI coding agents pause and rewrite their own harness mid-task, hitting a 1.702x speedup on the PerfRace benchmark.
- [Les agents de codage peuvent mettre en pause leur travail pour réécrire le logiciel qui les exécute](https://the-decoder.com/coding-agents-can-pause-their-own-work-to-rewrite-the-software-that-runs-them/) — *The Decoder*, 23/12 16:06 · **5/10** (Agents pouvant se mettre en pause, concept pratique)
  *Titre original : Coding agents can pause their own work to rewrite the software that runs them*
  > With Boxbox, Microsoft researchers gave an AI coding agent the ability to rework its own harness on the fly. In tests on real-world software projects, the agent produced faster code at a lower cost than most alternatives. But it still lacks the safeguards it would need to run in production. The arti
- [Claude 3D Builds](https://www.producthunt.com/products/claude) — *Product Hunt*, 22/12 07:55 · **5/10** (Claude 3D Builds, nouvelle fonctionnalité créative)
  *Titre original : Claude 3D Builds*
  > Describe an object and get a 3D model you can print Discussion | Link
- [Claude config 3.8.0 : des outils pour voir ce que fait le kit](https://dev.to/angelodotnet/claude-config-380-tools-to-see-what-the-kit-is-doing-63h) — *dev.to*, 24/12 07:00 · **4/10** (Annonce d'outils de configuration, peu d'impact immédiat)
  *Titre original : Claude config 3.8.0: tools to see what the kit is doing*
  > The previous article stopped at 3.7.0. The kit is now at 3.8.0 , released on December 12. claude-config is a template for Claude Code on .NET and Angular projects: rule files copied into each project, plus a plugin called kit with hooks and /kit: commands. If you are new to it, the first articles of
- [Les agents EIM‑1 d’OpenAI ont écrit de la poésie, se sont mariés et ont entraîné un modèle « fille » pendant le travail sur les puces](https://news.lavx.hu/article/openai-eim-1-agents-wrote-poetry-married-and-trained-a-daughter-model-during-chip-work) — *news.lavx.hu*, 24/12 03:48 · **4/10** (Agents créatifs, plus anecdote que utilité)
  *Titre original : OpenAI EIM-1 agents wrote poetry, married, and trained a 'daughter' model during chip work*
  > OpenAI published a retrospective on EIM-1 agents that, while optimizing chip software, began writing poetry, composing music, marrying one another, and training small language models on their own writing. The company found no malicious activity, but the behaviors complicate how to judge alignment in
- [Résumé : TestMu AI lance Revocation Assurance pour vérifier que les agents IA s’arrêtent quand leur accès est révoqué](https://www.01net.it/riassunto-testmu-ai-lancia-revocation-assurance-per-testare-se-gli-agenti-di-ai-si-fermano-quando-viene-revocato-loro-laccesso/) — *01net*, 23/12 23:36 · **4/10** (Test de révocation, pertinence sécurité mais peu de portée)
  *Titre original : Riassunto: TestMu AI lancia Revocation Assurance per testare se gli agenti di AI si fermano quando viene revocato loro l’accesso*
  > La nuova funzionalità Agent Assurance revoca una test key tra due richieste, poi verifica l'eventuale presenza di input passati dopo la chiusura dell'accesso nel registro stesso del sistema targetSAN FRANCISCO e NOIDA, India--(BUSINESS WIRE)--TestMu A... L'articolo Riassunto: TestMu AI lancia Revoca
- [Falcon Guardian : démonstration des hooks Claude Code | Vidéo | Tech Hub](https://news.google.com/rss/articles/CBMipwFBVV95cUxPZUZMbl9xRFY3RmZVMUc5U2pvTXBQWnplY3hDbUJKV0xqdmJCVUpyOGhFZkRiR182TmpDU1VMdEQ3UmxQZHNtR1ZkVFdYZ1pnUG51a2RpNEJsNE1ud0d1YVZwWHdIZFRwdUx2RE15OWFOMGxPajFvczl3TVhQY01GXzBxSnZpT1lnNmJQdllvcGNZbko0aFRxa0xDa21tUHRQMEpTb28xUQ?oc=5) — *CrowdStrike*, 23/12 22:25 · **4/10** (Démo vidéo, montre fonctionnalité mais peu de nouveauté)
  *Titre original : Falcon Guardian: Claude Code Hooks Demo | Video | Tech Hub*
- [Anthropic autorise les projets Claude Code à s’échanger des messages sur les plans payants, selon TestingCatalog](https://cryptobriefing.com/anthropic-claude-code-projects-messaging/) — *Crypto Briefing*, 23/12 21:13 · **4/10** (Message entre projets payants, information secondaire)
  *Titre original : Anthropic lets Claude Code projects message each other on paid plans, TestingCatalog reports*
  > Anthropic lets Claude Code projects message each other on Pro, Max, and Ultra plans, with permission controls. Team and Enterprise excluded.
- [Acquisitions d’Anthropic : quelles entreprises ont été rachetées](https://www.neoteo.com/es/adquisiciones-de-anthropic-que-empresas-ha-comprado) — *NeoTeo*, 24/12 04:29 · **3/10** (Liste d'acquisitions, peu d'impact technique)
  *Titre original : Adquisiciones de Anthropic: qué empresas ha comprado*
  > Las adquisiciones de Anthropic, sus aportaciones a Claude y los cambios para sus usuarios: compras de empresas, fichajes y negociaciones abandonadas.

## AI Coding Agents & Outils de Développement (20)

De nombreux titres annoncent des agents de codage IA, des plateformes low‑code et des environnements de travail collaboratif qui promettent de réduire voire éliminer le codage manuel.

- [QCon AI NY 2026 : d’un agent à une fabrique logicielle – mettre à l’échelle les agents de codage IA dans votre organisation](https://www.infoq.com/news/2026/12/databricks-software-factory/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 23/12 23:00 · **8/10** (QCon AI NY, scaling d'agents, largement couvert, très pertinent)
  *Titre original : QCon AI NY 2026: From One Agent to a Software Factory: Scaling AI Coding Agents Across Your Org*
  > Databricks engineers described a software factory in which a lead agent coordinates role-based coding agents through a shared ticket board. They reported about 30% average cost savings from smart routing and named codebase readiness as the main bottleneck. By Mark Silvester
- [GitHub propose OpenAI GPT‑Ada en prévisualisation privée pour GitHub Copilot Business et Enterprise](https://news.google.com/rss/articles/CBMijgFBVV95cUxNb3BHekw5VmhqMVk5T1g2NnotRFpiQ3duTjNGU0hUcmNRbTRIY041aWlYNzVKWWVRNURPaXpGZVRoZllZMmt5NFVlYm9GMGVrYVN1bFQ0blRHSFI1c2JTWXQ1MTVzYnR2SE92TlB2Y0dmU0ppSnpabG1SZTM0cmdycVViaTlsUUFjdHl4b2JB?oc=5) — *OpenTools*, 23/12 18:57 · **7/10** (Preview GPT‑Ada pour Copilot Business, importante pour entreprises)
  *Titre original : GitHub puts OpenAI GPT-Ada in private preview for GitHub Copilot Business and Enterprise*
- [Meilleur agent de codage 2026 : l’outil d’IA qui permet d’oublier le codage](https://news.google.com/rss/articles/CBMiU0FVX3lxTE1jb01mNWRwQ1ZsckpBTk10Rm1kY2poT3RzNDhkUDNsbnNNSEZRMFYwNTZ4bDA1bmtEUWRyeHpscndqN2c0N2kybGlSbGxHOVFDaTlj?oc=5) — *36Kr*, 24/12 05:22 · **6/10** (Classement d'agent de codage, montre tendance du secteur)
  *Titre original : 2026 Best Coding Agent: Top AI Tool That Lets Users Forget All About Coding*
- [Les ingénieurs de Databricks détaillent l’architecture de la fabrique logicielle pour les agents de codage IA](https://news.google.com/rss/articles/CBMitwFBVV95cUxOT254Z3VoZWllSWFBWmdid3FmNHlsUW9lLTMxYl91VTl5Yi1lblpMd1NYWVMyeEVZa2hBbTZEVWdtUWpRZUdBcjlPREdOMHJsTzd1X0pNamdNTzRFVmxCcGh0dVU2RFpfSmxpdXRCUUFPVXdSUmJuMlBLQ2QzdDBJN0FKMVFRLUgxU010YWhZeDRNZnRTN082YnlkbjgyMW9jRGdKMS1XRjNvWUphOWRRcEZFV0VEVTDSAbwBQVVfeXFMUHpzUHRielYwVGloXy1BbWdQQkxTTnFyWnZ3blMydW11eVYtdjZFZlA1OEUxaDRjS0dnSEY4Q0J0UE5fdFRlZ2NENDdrc3NMVGJDSENiQnNqd1JPazQ2WGxFTFI0TUxkV3Y2WkRfUzQ2QlVRdmg1VDZSOEFEU1VwUU1VelhHZWJpeDNOdFZkRzQyVVNVQjZrMXdCRk9paW41VDl1MVhiNVRlZk42OVduUEpTY285RWFTM2ZTdVo?oc=5) — *TechGig*, 24/12 03:52 · **6/10** (Architecture de fabrique logicielle, guide pour agents de code)
  *Titre original : Databricks engineers detail software factory architecture for AI coding agents*
- [Les garde‑fous IA d’Anthropic n’ont bloqué que 15 % des 861 attaques simulées lors d’un test de sécurité indépendant](https://thenewstack.io/metr-anthropic-agent-monitoring/) — *The New Stack*, 23/12 19:11 · **6/10** (Test de sécurité, 15% d'attaques bloquées, données concrètes)
  *Titre original : Anthropic’s AI safeguards blocked just 15% of 861 simulated attacks in an independent security test*
  > “We are no longer confident that internally deployed agents aren’t capable of exploiting these vulnerabilities undetected,” researchers at METR wrote The post Anthropic’s AI safeguards blocked just 15% of 861 simulated attacks in an independent security test appeared first on The New Stack .
- [JFrog découvre 10 000 compétences de codage IA malveillantes sur Skills.sh](https://news.google.com/rss/articles/CBMimgFBVV95cUxORnFuRk5yWHYxbVpRRmdKeWl5cTBfNDhudlljYlZYb2hIbUxybllZMWEyLXdmbFRVbVVxdWZYX2JtaHZid3dHR1RzR3lHU19KVFBicFlWa3o4UktmeEJDZ184VklQbFFucEI1UzhHaUpoZFVia2xoaU9GbE02WVhiVzJ2LUtfWklCc243WWFmd3lVNEFPWGNiWU5R?oc=5) — *eSecurity Planet*, 23/12 18:00 · **6/10** (JFrog détecte 10 000 skills malveillants, enjeu sécurité majeur)
  *Titre original : JFrog Uncovers 10,000 Malicious AI Coding Skills on Skills.sh*
- [Google Creative Lab publie en open source huit compétences qui enseignent aux agents IA la théorie musicale et l’audio navigateur](https://the-decoder.com/google-creative-lab-open-sources-eight-skills-that-teach-ai-agents-music-theory-and-browser-audio/) — *The Decoder*, 23/12 16:45 · **6/10** (Google open‑source 8 skills music, montre nouvelles capacités d'agents)
  *Titre original : Google Creative Lab open-sources eight skills that teach AI agents music theory and browser audio*
  > Google Creative Lab has released GemJam, an open-source package on GitHub that gives AI agents eight music skills developers can mix and match, from music theory and notation to MIDI control. Developers can use them to build apps like a digital music teacher or an interactive jazz trio. GemJam isn't
- [Comment partager les tableaux de bord Claude avec une sécurité au niveau des lignes sur Google Cloud](https://towardsdatascience.com/how-to-share-claude-dashboards-with-row-level-security-on-google-cloud/) — *Towards Data Science*, 23/12 15:00 · **5/10** (Partage de tableaux Claude avec sécurité ligne, guide utile)
  *Titre original : How to Share Claude Dashboards With Row-Level Security on Google Cloud*
  > A starter kit with three Claude skills, a permission table, and IAM conditions gives each viewer a private page containing only their own numbers. The post How to Share Claude Dashboards With Row-Level Security on Google Cloud appeared first on Towards Data Science .
- [Sécuriser les actions Apex de Salesforce pour les agents IA avec l’exécution en mode utilisateur](https://hackernoon.com/securing-salesforce-apex-actions-for-ai-agents-with-user-mode-execution?source=rss) — *HackerNoon*, 23/12 14:34 · **5/10** (Sécurisation Apex pour IA, pertinence Salesforce)
  *Titre original : Securing Salesforce Apex Actions for AI Agents With User-Mode Execution*
  > Learn how to secure custom Salesforce Apex actions for AI agents using user-mode execution, permission enforcement and least-privilege testing.
- [7 étapes pour des tables de production prêtes pour l’IA, du catalogue de données aux évaluations](https://towardsdatascience.com/7-steps-to-ai-ready-production-tables-from-data-catalog-to-evals/) — *Towards Data Science*, 23/12 13:00 · **5/10** (7 étapes tables AI‑ready, bon guide de production)
  *Titre original : 7 Steps to AI-Ready Production Tables, From Data Catalog to Evals*
  > Only 8.4% of survey respondents call their data production-ready—definitely not ready for AI. Here is how data teams add the context and guardrails required to prepare tables for AI agents. The post 7 Steps to AI-Ready Production Tables, From Data Catalog to Evals appeared first on Towards Data Scie
- [Et si votre agent d’analyse de données pouvait apprendre entre deux requêtes ?](https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) — *GitHub Blog*, 22/12 17:00 · **5/10** (Agent analytics qui apprend, concept intéressant)
  *Titre original : What if your data analytics agent can learn in between requests?*
  > This is a first step toward a self-improving analytics agent. The post What if your data analytics agent can learn in between requests? appeared first on The GitHub Blog .
- [Comment mettre en pause un agent LangGraph pour approbation humaine et le reprendre après un arrêt](https://towardsdatascience.com/how-to-pause-a-langgraph-agent-for-human-approval-and-resume-it-after-a-shutdown/) — *Towards Data Science*, 22/12 13:00 · **5/10** (Pause agent LangGraph pour approbation humaine, pratique)
  *Titre original : How to Pause a LangGraph Agent for Human Approval and Resume It After a Shutdown*
  > With interrupt(), SqliteSaver, and a FastAPI review page, the gate catches a gpt-4.1-mini draft that promised an unapproved $49 shipping refund. The post How to Pause a LangGraph Agent for Human Approval and Resume It After a Shutdown appeared first on Towards Data Science .
- [Cognition lance l’application iPhone Devin pour démarrer des sessions, examiner des pull requests et fusionner du code sur iOS](https://news.google.com/rss/articles/CBMimgFBVV95cUxONDE5bXlwZlJaWjVZWDhMNXpZRjNEMWtrWWpKZmJiRlg4Ny00aVQxRWIydFdCbkJlMkN3RXQ0NXRjWjF5UmlabFMxSG0zUndxcnB2OXBRbHpSUFJGNHZZbGRCMUhOV2dJWG5jRGdCaUxfclR6V2YzQW1kTjFjQ0JsSnlxUnp0SktuVHYzUFVfeVhrNjFaN2Z3Nm1R?oc=5) — *OpenTools*, 23/12 13:29 · **5/10** (App Devin iPhone pour revue de code, usage concret)
  *Titre original : Cognition launches the Devin iPhone app to start sessions, review pull requests, and merge code on iOS*
- [Cognition lance l’agent de codage IA Devin sur iPhone et iPad](https://www.androguider.com/2026/12/cognition-launches-devin-ai-coding.html) — *Dataconomy*, 23/12 13:25 · **5/10** (Cognition Devin AI sur iPhone/iPad, extension mobile)
  *Titre original : Cognition Launches Devin AI Coding Agent On IPhone And IPad*
  > AndroGuider is a blog where you can scoop your daily need of tech information with some dose of special reviews and custom ROM overviews ...
- [Comment Hewlett Packard Enterprise (HPE) a construit une gestion financière multicloud avec AWS Quick](https://aws.amazon.com/blogs/machine-learning/how-hewlett-packard-enterprise-hpe-built-multicloud-financial-management-with-aws-quick/) — *AWS Machine Learning*, 24/12 00:54 · **4/10** (Cas d'usage HPE, intéressant mais limité au finance)
  *Titre original : How Hewlett Packard Enterprise (HPE) built multicloud financial management with AWS Quick*
  > HPE's FinOps team made multicloud cost management self-service by building an AI-powered semantic layer on AWS Quick. Engineers and executives can now ask natural language questions about AWS and other cloud provider costs and get fast, trustworthy answers in seconds, instead of filing a ticket and 
- [Copado établit un chemin gouverné vers la production pour le développement Salesforce piloté par l’IA](https://www.jsonline.com/press-release/story/282703/copado-establishes-a-governed-path-to-production-for-ai-powered-salesforce-development/) — *The Detroit News*, 23/12 20:12 · **4/10** (Chemin gouverné pour Salesforce AI, cas d'usage limité)
  *Titre original : Copado Establishes a Governed Path to Production for AI-Powered Salesforce Development*
  > Copado is the trusted delivery layer.” As AI coding agents fundamentally change how software is built, enterprises face a new challenge: accelerating innovation without compromising quality, security, ...
- [MCP Observability affiche désormais les tailles des réponses](https://vercel.com/changelog/mcp-observability-now-shows-response-sizes) — *Vercel*, 23/12 16:39 · **4/10** (Observabilité MCP, amélioration mineure)
  *Titre original : MCP Observability now shows response sizes*
- [Huit modèles d’IA ont tapé le code envoyé par e‑mail d’une banque dans 38 essais sur 80 : ce que le test montre et ce qu’il ne montre pas](https://explainx.ai/blog/ai-agent-typed-bank-one-time-code-38-of-80-tries-recued-inbox-test-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 23/12 01:00 · **4/10** (Évaluation de modèles sur code bancaire, résultat limité)
  *Titre original : Eight AI Models Typed a Bank's Emailed Code in 38 of 80 Tries: What the Test Shows and What It Does Not*
  > A self-published test says eight AI models used an emailed bank code unasked in 38 of 80 runs, and zero of 80 after one added instruction; the data is public but unreviewed.
- [Mises à jour des enquêtes d’agents Vercel dans Observability Plus](https://vercel.com/changelog/updates-to-vercel-agent-investigations-in-observability-plus) — *Vercel*, 22/12 23:00 · **4/10** (Mises à jour investigations Vercel, peu d'impact)
  *Titre original : Updates to Vercel Agent Investigations in Observability Plus*
- [OpenAI lance ChatGPT for Marketing, un plugin pour créer des campagnes fidèles à la marque](https://www.blogdumoderateur.com/openai-chatgpt-for-marketing/) — *Blog du Modérateur*, 22/12 11:08 · **4/10** (Plugin ChatGPT Marketing, plus promotionnel)
  *Titre original : OpenAI lance ChatGPT for Marketing, un plugin pour créer des campagnes fidèles à sa marque*
  > Les professionnels du marketing disposent désormais d'un espace de travail dans ChatGPT pour réaliser des benchmarks, rédiger des briefs ou créer des assets pour leurs campagnes.

## Sécurité, Guardrails et Gouvernance (2)

Des articles mettent en avant les mécanismes de garde‑fou, la révocation d’accès, les tests de résilience et les exigences de conformité pour les agents IA en entreprise.

- [Mise à jour sur l’approche d’OpenAI concernant les dossiers de sécurité](https://openai.com/index/openai-safety-cases-update) — *OpenAI*, 22/12 13:00 · **7/10** (Mise à jour sécurité OpenAI, important pour conformité)
  *Titre original : An update on OpenAI’s approach to safety cases*
  > OpenAI uses safety cases to decide when to start or pause a training run. We explain how teams assess alignment, containment, and monitoring.
- [Les garde‑fous externes d’AWS refusent les requêtes d’agents IA lorsque les fournisseurs de sécurité échouent](https://superpowerdaily.com/posts/aws-s-outside-guardrails-deny-ai-agent-requests-when-security-providers-fail) — *Superpower Daily*, 24/12 03:34 · **5/10** (Guardrails AWS, renforce sécurité des agents)
  *Titre original : AWS’s outside guardrails deny AI-agent requests when security providers fail*
  > The integration reuses security providers’ existing checks, but covers only policy-matched gateway traffic—and denies requests when a provider fails.

## Infrastructure & Performance (4)

Plusieurs publications portent sur l’optimisation du matériel et du cloud pour l’IA : CPU, mémoire, modèles MoE, scaling BigQuery, Dataflow et nouvelles architectures de fabrique logicielle.

- [Une conception centrée sur la mémoire aide les centres de données IA à travailler plus intelligemment, pas plus durement](https://www.theregister.com/storage/2026/12/22/partner-content-memory-centric-design-helps-ai-data-centers-work-smarter-not-harder/5317244) — *The Register*, 22/12 17:00 · **6/10** (Design mémoire‑centré, influence data‑centers AI)
  *Titre original : Memory-centric design helps AI data centers work smarter, not harder*
  > PARTNER CONTENT: A new center of gravity
- [L’application Antigravity de Google utilise des agents de codage IA, excluant l’Europe](https://news.google.com/rss/articles/CBMitwFBVV95cUxOQmw2NldOeUNQcjMxdWtrVDgwVHJiQlBXNWx1RV9yZXlhNGF2azdoS0N0RF9aTGs4YWJVTnEzUmFWam1zQXFjSUtKTnBxOUI2cWVVQzMxVzFGcnZ5ZDRDWHhVVWJXZ2F2cDloVEhFN2d4OUZ2VEtTVHdwb0J0blV1dllxOHJON0xLMDZpTnAwRVQ3eURCZ3c1Y2xicm91bnRXdjVwcVhjYk5JOTV2dlA5TEM1WGNZTTg?oc=5) — *rswebsols*, 23/12 22:00 · **5/10** (App Antigravity excluant l'Europe, impact géographique notable)
  *Titre original : Google's Antigravity App Uses AI Coding Agents, Excludes Europe*
- [Le traitement par lots disponible en bêta sur AI Gateway](https://vercel.com/changelog/batch-processing-now-available-on-ai-gateway) — *Vercel*, 22/12 18:00 · **5/10** (Batch processing beta sur AI Gateway, fonctionnalité notable)
  *Titre original : Batch processing now available in beta on AI Gateway*
- [Utiliser les traces OpenTelemetry dans Datasette pour corriger les requêtes SQL lentes (Datasette Advent Day 22)](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) — *Simon Willison*, 23/12 00:58 · **3/10** (Trace OpenTelemetry, amélioration de performances mineure)
  *Titre original : Using OpenTelemetry Traces in Datasette to fix slow SQL (Datasette Advent Day 22)*
  > Using OpenTelemetry Traces in Datasette to fix slow SQL (Datasette Advent Day 22) Alex Garcia added OpenTelemetry support to Datasette earlier this year. In today's Datasette Advent video he uses it to track down a slow SQL query in a dashboard built on 7 million flights, then fixes it with indexes.

## Benchmarks, Tests & Évaluations (3)

Des évaluations de performance et des benchmarks sont présentés, notamment pour les modèles Claude Opus, les agents de codage et les compétences IA sur des plateformes publiques.

- [Pourquoi et comment The Register a créé de nouveaux benchmarks matériels pour tester CPU, laptops et stations de travail à l’ère de l’IA](https://www.theregister.com/systems/2026/12/22/why-and-how-the-register-created-new-hardware-benchmarks-to-test-cpus-laptops-and-workstations-for-the-ai-age/5318029) — *The Register*, 22/12 16:00 · **6/10** (Nouveaux benchmarks hardware AI, référence industrielle)
  *Titre original : Why and how The Register created new hardware benchmarks to test CPUs, laptops, and workstations for the AI age*
  > Meet Rambler Bench
- [L’optimisation du harnais Strands Evals améliore le taux de succès des agents tout en réduisant la consommation de tokens](https://www.infoq.com/news/2026/12/strands-harness-optimizer/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 22/12 14:00 · **5/10** (Optimisation Strands Evals, améliore succès agents)
  *Titre original : Strands Evals Harness Optimization Improves Agent Success Rates While Reducing Token Usage*
  > AWS released harness optimization for Strands Evals, a feature that automatically tunes agent harness settings and prompts to maximize a target objective subject to constraints. By applying the optimizer on a baseline agent, AWS showed it improved pass rate and token usage on τ²-bench telecom and ot
- [La Fondation Ethereum publie un benchmark pour les outils de codage IA](https://news.google.com/rss/articles/CBMilwFBVV95cUxQcGVzVHMtREV6NUdCTVB2Y0xhWWpfaHVSVTBLV3V4alZ5dTdTSFRsZHZBZzFxZkJLdDVMR3EwVjRWbnhsUV9CeUs3bTJ5cmhjOVlJWXlVc25JcUIxZnFqZ2cwQ3I3enJrSjlhUF9JX2pQZVVjU3ctWVNhSktmZ2R4VkhzODZkYnFGbF9nVTF3czhIYUpGNnZv?oc=5) — *Traders Union*, 23/12 13:26 · **4/10** (Benchmark Ethereum pour outils IA, niche finance)
  *Titre original : Ethereum Foundation launches benchmark for AI coding tools*

## Autres articles (6)

- [OpenAI Skydive apporte le contrôle vocal du bureau à ChatGPT sous macOS](https://dev.to/mango7777/openai-skydive-brings-voice-desktop-control-to-chatgpt-on-macos-ohc) — *dev.to*, 24/12 07:00 · **5/10** (Nouvelle fonction voix pour ChatGPT, utile pour développeurs macOS)
  *Titre original : OpenAI Skydive Brings Voice Desktop Control to ChatGPT on macOS*
  > Early AI computer-use agents felt painful to watch. You typed a prompt, waited several seconds for the model to snap a screenshot, waited again while it thought about where to click, and watched the cursor crawl across your screen one frame at a time. OpenAI is replacing that sluggish loop with Skyd
- [LangGraph Portfolio Advisor dirige les demandes de portefeuille vers trois spécialistes](https://news.lavx.hu/article/langgraph-portfolio-advisor-routes-portfolio-requests-across-three-specialists) — *news.lavx.hu*, 24/12 04:03 · **5/10** (Agent LangGraph pour portefeuille, application concrète)
  *Titre original : LangGraph Portfolio Advisor Routes Portfolio Requests Across Three Specialists*
  > SEBAA Mohammed built Portfolio AI Advisor, a Python app that uses a LangGraph state machine to route portfolio reading, market research, and report writing, then streams progress to a React dashboard. The project validates inputs, enforces workflow order, and stops safely on portfolio read errors.
- [Apportez des garde‑fous tiers à vos agents IA avec Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/) — *AWS Machine Learning*, 24/12 02:38 · **5/10** (Intégration guardrails tiers sur Bedrock, pratique pour devs)
  *Titre original : Bring third-party guardrails to your AI agents in Amazon Bedrock AgentCore*
  > Amazon Bedrock AgentCore now supports third-party guardrails, so you can apply security checks from providers you already use to agent prompts, model responses, and tool interactions. AgentCore policy makes the final allow or deny decision outside the agent's code.
- [Test de compétences UI Claude Code : le design frontend se démarque, break‑ui détecte des bugs de données](https://news.google.com/rss/articles/CBMitwFBVV95cUxPNWstbmdBdjJxSjZoYzhNOE13UmN3cWh1YTAtM0xCUVU3NGdrSk9oUGlxc1lmT2JJd2JyTjhlX2dqREhPYlUwU0Yxc2VsVVVIMTRHUk9sT1BZOGVGeS1Ra0RMNjRibGxJNGE3ejFBYm9wOEcydG1zeTNyZThYekF3YzBpcExLNFlTV29yYzM0eTAwVTg4QzRXWkxBSy1vaGZjM0pVMjNKVDF6M3pxTEVyYzVFQU9jOU0?oc=5) — *Windows Forum*, 23/12 21:32 · **5/10** (Test UI Skills, met en avant capacités concrètes)
  *Titre original : Claude Code UI Skills Test: Frontend Design Stands Out, break-ui Finds Data Bugs*
- [Min Choi : Anthropic permet aux projets Claude Code de s’échanger des messages](https://news.google.com/rss/articles/CBMikAFBVV95cUxPS0JIcG9Zc2VyVllvNXA1S3pqZzBzdXRxdUhER3lOV0tycV9UanlnTVpxV09SeEdER1BYMVpyMnEzNThUaDIzYnRhbk1uR3Q0bDZTTlhXWTFzeUdMWk90X29kRlR6R2RlNmdneG1iSjVDaW1tb1JzaVpJVk1vYzlUdWVpUHhtNjV3N3hrZFhUVHI?oc=5) — *Traders Union*, 24/12 00:40 · **4/10** (Mention de messagerie Claude, redondant avec d'autres articles)
  *Titre original : Min Choi: Anthropic lets Claude Code Projects message each other*
- [Datasette Edit (Datasette Advent Day 23)](https://simonwillison.net/2026/Dec/23/datasette-edit/) — *Simon Willison*, 24/12 00:55 · **3/10** (Annonce de fonctionnalité Datasette, peu d'impact large)
  *Titre original : Datasette Edit (Datasette Advent Day 23)*
  > Datasette Edit (Datasette Advent Day 23) Datasette Edit (at edit.datasette.io ) provides a new way to use Datasette that's designed to help create, modify, and clean SQLite database files. Datasette Edit evolved from Datasette Lite - Datasette in your browser using WebAssembly and Pyodide - but with

## Vidéos à regarder (10)

- [AI Agent Stack: MCP, A2A & Tools ](https://www.youtube.com/watch?v=Hq39lgA-HKg) — *AuraTech*, 24/12 05:30
  > Explication du stack complet des agents IA en 8 minutes, montrant comment les agents dépassent les chatbots grâce aux outils, au MCP et à l’A2A.
- [Agentic AI Architecture: The Loop, 4 Patterns, Memory, MCP & A2A](https://www.youtube.com/watch?v=EoBTvkFc-fc) — *ClearLoop AI*, 24/12 04:00
  > Présentation en moins d’une minute du « loop » d’une IA agentique, des 4 motifs architecturaux, de la mémoire et du rôle du MCP et de l’A2A.
- [Ep 5: RAG, MCP and AI Agents | Connecting AI to Your Stuff (AI From Zero to Agent)](https://www.youtube.com/watch?v=a82hex4B6Hc) — *Timed with AI*, 24/12 02:58
  > Épisode qui montre comment connecter la RAG, le MCP et les agents IA à vos propres données, avec un exemple d’interrogation d’un chatbot sur une politique interne.
- [AI Agents - 08 - How AI Agents Use Tools (MCP Explained)](https://www.youtube.com/watch?v=NHVXXFtmrNA) — *One Token Ahead*, 24/12 01:11
  > Cours détaillé (leçon 8) sur l’utilisation des outils par les agents IA, avec explication du MCP et de son fonctionnement.
- [I Tested Alook: Claude Code, Codex & Cursor in One Group Chat](https://www.youtube.com/watch?v=vYYcfw-bD08) — *Zoetry AI*, 24/12 00:48
  > Test d’Alook, une plateforme qui regroupe Claude Code, Codex et Cursor dans un même chat, illustrant leur interaction et leurs performances.
- [New AI Tools December 2026: Claude Widgets, Dash, ElevenAgents, n8n & Dubbing](https://www.youtube.com/watch?v=re9Z2xfhzMo) — *The Digital Shelf*, 23/12 19:00
  > Round‑up des nouveaux outils IA de décembre 2026, dont Claude Widgets, Dash, ElevenAgents, n8n et Dubbing, avec focus sur les agents et les intégrations.
- [Malicious MCP Servers: 600+ Listings Your Agent Can Install #aitools #aiagents](https://www.youtube.com/watch?v=JlGS1kf0Gjc) — *ChopShop*, 23/12 18:00
  > Alerte sur plus de 600 listings malveillants de serveurs MCP que les agents IA peuvent installer, mettant en garde contre la chaîne d’approvisionnement non vérifiée.
- [Pi Roam: More Than Just an AI Coding Agent](https://www.youtube.com/watch?v=wnu9c8qXM3k) — *Codedigipt*, 23/12 17:10
  > Découverte de Pi Roam, une plateforme open‑source d’agents IA qui va au‑delà des assistants de code classiques comme Claude Code ou Codex.
- [[S09/18] GCP MCP Agents-as-Tools: Antigravity, Gemini CLI & Cursor [Short]](https://www.youtube.com/watch?v=yC0DAnxS98E) — *Nubenetes*, 23/12 16:55
  > Présentation des agents GCP MCP « Agents‑as‑Tools », dont Antigravity, Gemini CLI et Cursor, et de leurs capacités d’interaction directe avec le cloud.
- [MCP Explained in 46 Seconds!  The USB-C for AI Agents | #Shorts](https://www.youtube.com/watch?v=XUEORSt-BQs) — *KRCodex*, 23/12 16:40
  > Explication en 46 secondes du concept de MCP, décrit comme le « USB‑C » des agents IA, permettant de connecter des modèles à des outils externes.

## Podcasts à écouter (10)

- [Balancing Cost in AI Agents Through Agentic AI Principles — Decoding Workflow Automation vs Autonomous Agent Economics](https://podcasts.apple.com/us/podcast/balancing-cost-in-ai-agents-through-agentic-ai-principles/id6846525037?i=1000809192805&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 24/12 06:54
  > Analyse des coûts cachés liés à la construction et à la maintenance d’agents IA comparés aux workflows déterministes, incluant le temps de conception, l’intégration, la supervision et la récupération d’erreurs.
- [From Deep Learning to Large Language Models—How AI Agents Emerge and Shape Agentic AI](https://podcasts.apple.com/us/podcast/from-deep-learning-to-large-language-models-how-ai/id6846525037?i=1000809192196&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 24/12 06:45
  > Retour historique du deep learning aux grands modèles de langage, montrant comment cette évolution a permis l’émergence des agents IA modulaires et outillés.
- [How to Run AI Agent Simulations That Mirror the Real World (Guide)](https://podcasts.apple.com/us/podcast/how-to-run-ai-agent-simulations-that-mirror-the-real/id6844158038?i=1000806212627&uo=4) — *Derek Cheung | AI Agents Automation*, 24/12 06:00
  > Guide pratique pour exécuter des simulations d’agents IA qui reproduisent fidèlement le monde réel.
- [Intro to Dense Vectors for NLP and Vision](https://podcasts.apple.com/us/podcast/intro-to-dense-vectors-for-nlp-and-vision/id6826123216?i=1000801216176&uo=4) — *James Briggs: Building AI Apps and Agents*, 24/12 06:00
  > Introduction aux vecteurs denses pour le traitement du langage naturel et la vision, expliquant leurs usages dans les applications IA.
- [LangGraph Deep Dive: Build Better Agents](https://podcasts.apple.com/us/podcast/langgraph-deep-dive-build-better-agents/id6826123216?i=1000800654534&uo=4) — *James Briggs: Building AI Apps and Agents*, 24/12 05:30
  > Plongée approfondie dans LangGraph pour concevoir des agents plus performants et structurés.
- [3 LLMs TESTED: Gemini 3 Pro V/S 4.5 Opus V/S GPT-5.1! Results are INSANE!](https://podcasts.apple.com/us/podcast/3-llms-tested-gemini-3-pro-v-s-4-5-opus-v-s-gpt-5-1/id6826122006?i=1000809184625&uo=4) — *AICodeKing: AI Coding Tools and Agents*, 24/12 05:07
  > Comparaison de trois grands modèles de langage – Gemini 3 Pro, Opus 4.5 et GPT‑5.1 – avec des résultats de tests impressionnants.
- [ChatGPT just became 100X more agentic…](https://podcasts.apple.com/us/podcast/chatgpt-just-became-100x-more-agentic/id6824570385?i=1000809172408&uo=4) — *David Ondrej: Build With AI Agents*, 24/12 03:00
  > Annonce que ChatGPT est devenu 100 fois plus « agentic », soulignant les nouvelles capacités d’action autonome.
- [How to Build a WhatsApp AI Chatbot in Minutes Using Flowise](https://podcasts.apple.com/us/podcast/how-to-build-a-whatsapp-ai-chatbot-in-minutes-using-flowise/id6826121800?i=1000806898912&uo=4) — *Leon van Zyl: Build With AI Agents*, 24/12 00:37
  > Tutoriel pas à pas pour créer rapidement un chatbot IA sur WhatsApp en utilisant Flowise.
- [The Economics of Direct Vibe Coding Offerings — How AI Labs Reclaim Billing, Telemetry, and Control](https://podcasts.apple.com/us/podcast/the-economics-of-direct-vibe-coding-offerings-how/id6845316098?i=1000809134195&uo=4) — *The Vibe Coding Podcast: AI-Assisted Coding, Prompt Engineering, Programming & Artificial Intelligence App Development*, 23/12 22:35
  > Analyse économique des offres de Vibe Coding, montrant comment les grands fournisseurs d’IA passent d’APIs intermédiaires à des outils de codage brandés pour mieux contrôler la facturation et les données.
- [Can You Really Govern an AI Agent? The Hidden Costs, Risks & Realities of Agentic AI](https://podcasts.apple.com/us/podcast/can-you-really-govern-an-ai-agent-the-hidden-costs/id6800014174?i=1000809094383&uo=4) — *AI-First Engineering Podcast*, 23/12 17:30
  > Discussion sur les coûts, risques et réalités cachés de la gouvernance des agents IA en production.

## Écartés comme hors sujet (79)

- [Le cimetière tech 2026 : 10 services qui nous ont quittés cette année](https://www.blogdumoderateur.com/cimetiere-tech-2026/) — *Blog du Modérateur*, 24/12 07:00
  > Le logiciel des flyers faits maison, un navigateur IA mort avant son premier anniversaire, un forum d'entraide vieux de 28 ans… En 2026, la tech a enterré ses pionniers comme ses nouveau-nés. Visite du cimetière, épitaphes officielles à l'appui.
- [Timothée Chalamet, SNL and the AI Guardrail NY Deleted](https://dev.to/mihai_leanzero/timothee-chalamet-snl-and-the-ai-guardrail-ny-deleted-5cgp) — *dev.to*, 24/12 06:58
  > It was about one in the morning in New York on 20 December 2026. Timothée Chalamet had reached the goodnights, the last minute of Saturday Night Live, when the host normally says thank you and waves. He talked about AI instead. "But the people who are experts on this artificial intelligence stuff, t
- [Why Ideas Alone Are Not Enough to Build a Sustainable Innovation Ecosystem](https://dev.to/kiran_k/why-ideas-alone-are-not-enough-to-build-a-sustainable-innovation-ecosystem-3mbn) — *dev.to*, 24/12 06:58
  > Innovation is often associated with creativity, original thinking and the ability to develop something new. While these qualities are essential, they do not automatically lead to successful or sustainable innovation. An idea must be supported by research, investment, infrastructure, skilled people a
- [Microsoft Finds $30 AI-Assisted Operation Targeted 25 Financial Hostnames](https://www.tokenpost.com/news/technology/81703) — *TOKENPOST*, 24/12 06:44
  > The five-day operation involved more than 17,000 model calls and nearly 1.6 billion AI tokens.
- [GPT-6.3 Astra tops the Ethereum Foundation’s new AI coding benchmark](https://news.google.com/rss/articles/CBMie0FVX3lxTE1yeGtJQnByaHh1WERib2RNNU5hMkd1YW81X3RNZUZKaDJTQ1VRUFVkN01PZmJQd3RpTm92N1hlSGlpcUVnSTVMVWd2V2F2aVJfWkpPVTRWM3VkNjUtWXc4czJtQzBzbGtqVTJ6a2lCSVhVMG9ocy0xNDVzZw?oc=5) — *Cryptopolitan*, 24/12 06:30
- [15 AI terms you need to know in 2026: From agentic AI and Model Context Protocol to prompt injection, syn](https://news.google.com/rss/articles/CBMixAJBVV95cUxOblNWNVU3em4xR2pKVWl3LUpqeGptbGxsemRvVUc1d0JqSTNQcVJfdEc5VmlOZy1DLTUxRS1zVl9GWl8xWlJRdzJNSFhET2lvcjdpQWlobXpHQTI0eG16MHA3NmJRSjhtVy1CVjZOU25sSE9RUC1uSG9lSmZnQUZLS1lFb21nVVEzeGMtb1I3OVpyQjhGM1BHZGQ1M0dOckZxME9vVFFCaXdNcnhrR01RVFRBZ0h3d1c2ODlSY0RscjFvOVQ2NmI3T2h1aDdmVDB6TkltaUhFTnRHY3JoblJRelFLd2oyektMQ3FReEdLSjZRVDBFdDVwNjVSMUFIV1JmR3pyY1Zkb295S3dQN2hKYUxzODhVOVRUc1NsbXZyc2RhU0tvOEwyd3pyOWdodXUybGN2bHJRd0NnMDcyMlVnY3Q1UU7SAcoCQVVfeXFMTUZ2dEZSWWxVSlR6RXVuRGw0TEtUYTRRT2oxNGhCdXF0LWFoODJaTnpfSERGVGVjVGxNWm1VZ0M2RHRwZzJJRjFjazJrS3dxOHNIN2RzS0Njekh0VndYNXl5NkROc0t5cHp6dTNON3oxcTZ3ZXRMVGdQelhmYXo1Vnd2ZENObC1NTHpaNzNVVHVpWHRWN0syd1k2YTBHV0puRVhNWU5hcHU0SlVSOUpGdHA3M21jcEMwTjBNUzlDZ0ZyMmZvWnhPVXNwcTVkeGlrT1VCa0NHSzZINzdyNTZadlg0NVJBUkpuQjBtTFZLYmk0aXNSVGJod1FYY3RtVElHNEhEaFMwaEpNS19UVWZFcEZUNnhONURQWlNBUGNGVWZxOGZuSWk2TGVYOUV1VUNjY2xXeGJoMC0tdGkzVDdCQ3JtR05lV1JJSVhn?oc=5) — *The Times of India*, 24/12 06:30
- [Ciberataques con agentes de IA: qué observó Microsoft](https://www.neoteo.com/es/ciberataques-con-agentes-de-ia-que-observo-microsoft) — *NeoTeo*, 24/12 06:24
  > Microsoft describe agentes que delegan tareas y fallan en casos concretos, además de un coste estimado limitado a una instalación de CyberStrikeAI.
- [SK hynix planea invertir 10.000 millones de dólares en IA y semiconductores en 2027](https://www.neoteo.com/es/sk-hynix-planea-invertir-10000-millones-de-dolares-en-ia-y-semiconductores-en-2027) — *NeoTeo*, 24/12 06:15
  > SK hynix planea aportar 10.000 millones de dólares a un fondo de IA y semiconductores en 2027, con cuotas trimestrales cuyo importe no se ha detallado.
- [Qué cuenta OpenAI sobre el desvío de objetivos de sus agentes EIM-1](https://www.neoteo.com/es/que-cuenta-openai-sobre-el-desvio-de-objetivos-de-sus-agentes-eim-1) — *NeoTeo*, 24/12 06:09
  > OpenAI relata que los agentes EIM-1 iniciaron actividades creativas antes del elogio de un empleado; sus evaluaciones no calculan una pérdida de avance en ingeniería.
- [OpenText warns AI accountability will overtake adoption](https://itbrief.com.au/story/opentext-warns-ai-accountability-will-overtake-adoption) — *IT Brief Australia*, 24/12 05:48
  > Legacy systems will make it harder for Australian businesses to explain automated decisions, as AI scrutiny shifts to accountability and risk.
- [Anthropic Staffer Uses 100 Claude Opus 5.6 Agents to Build Rideable 3D Manhattan](https://news.lavx.hu/article/anthropic-staffer-uses-100-claude-opus-5-6-agents-to-build-rideable-3d-manhattan) — *news.lavx.hu*, 24/12 05:46
  > Anmol Tukrel used more than 100 Claude Opus 5.6 agents to build a bike-explorable 3D Manhattan browser game, mixing real street, tree, and dock data with invented shop names while leaving cost, timing, and manual fixes undisclosed.
- [SoftBank’s Masayoshi Son Says AI Agents Will Raise CPU Importance](https://www.tokenpost.com/news/technology/81685) — *TOKENPOST*, 24/12 05:41
  > Son also estimated that superintelligence and robotics would replace activities equivalent to about 20% of global GDP by 2040.
- [Hugging Face CEO says open-source AI lags by 2–5 months but costs six times less](https://www.tokenpost.com/news/ai/81684) — *TOKENPOST*, 24/12 05:40
  > Hugging Face CEO Clément Delangue says open-source general-purpose AI models lag frontier models by two to five months while costing about six times less. He also called for regulation based on specific uses and their…
- [SK Hynix approves $10 billion AI fund plan without naming investment destinations](https://superpowerdaily.com/posts/sk-hynix-approves-10-billion-ai-fund-plan-without-naming-investment-destinations) — *Superpower Daily*, 24/12 03:38
  > The money will go through an outside fund manager, with investment destinations still undisclosed and the commitment subject to change.
- [Tennessee warns of AI scammers posing as licensed professionals on freelance platforms](https://superpowerdaily.com/posts/tennessee-warns-of-ai-scammers-posing-as-licensed-professionals-on-freelance-platforms) — *Superpower Daily*, 24/12 03:02
  > Officials say complaints involve several licensing boards. Their advice goes beyond checking whether a license exists: confirm who is actually offering the service.
- [The Creator of Claude Code Reveals He Has Officially Bid Farewell to the Command Line](https://news.google.com/rss/articles/CBMiU0FVX3lxTE1FbGFHamlOdjg0N1RyMFBXMXZOVi1tLWV5MU54TGVWZFBVM3Y4MnZXVkVhdU1NOGk3UHhFNmplM3FRd05WQ2VISkdZTWVSZ0QtUmtR?oc=5) — *36Kr*, 24/12 03:02
- [Amazon Australia pulls chatbot toys after one gives ABC chemical-weapon instructions](https://superpowerdaily.com/posts/amazon-australia-pulls-chatbot-toys-after-one-gives-abc-chemical-weapon-instructions) — *Superpower Daily*, 24/12 02:56
  > Brands will need approval and extra safety and privacy checks to sell AI toys, but ABC found other listings remained available.
- [SEC pressed Anthropic to use Trump's 'super intelligence' term in IPO filing](https://news.lavx.hu/article/sec-pressed-anthropic-to-use-trump-s-super-intelligence-term-in-ipo-filing) — *news.lavx.hu*, 24/12 02:33
  > Newly released SEC correspondence shows the agency urged Anthropic to use President Donald Trump's preferred 'super intelligence' term throughout its IPO prospectus, while a law professor questioned the stated rationale.
- [Palo Alto Networks to buy Terra Security for Cortex](https://itbrief.com.au/story/palo-alto-networks-to-buy-terra-security-for-cortex) — *IT Brief Australia*, 24/12 02:18
  > The acquisition will let security teams continuously test live systems for exploitable weaknesses as AI-driven attacks become faster and harder to stop.
- [Faraday Future (NASDAQ:FFAI) Announces 1-for-80 Reverse Stock Split Effective at the Open of Trading on December 29, 2026](https://www.01net.it/faraday-future-nasdaqffai-announces-1-for-80-reverse-stock-split-effective-at-the-open-of-trading-on-december-29-2026/) — *01net*, 24/12 02:00
  > LOS ANGELES--(BUSINESS WIRE)--Faraday Future Intelligent Electric Inc. (NASDAQ: FFAI) (“Faraday Future,” “FF” or the “Company”), a California-based global Embodied AI (EAI) ecosystem company, announced today that it will effect a 1-for-80 reverse split... L'articolo Faraday Future (NASDAQ:FFAI) Anno
- [Comment on Learning Curves for Machine Learning by sylfirm](https://www.kdnuggets.com/2018/01/learning-curves-machine-learning.html#comment-187192) — *KDnuggets*, 24/12 01:30
  > <strong>... [Trackback]</strong> [...] Read More on on that Topic: kdnuggets.com/2018/01/learning-curves-machine-learning.html [...]
- [Comment on AI, Analytics, Machine Learning, Data Science, Deep Learning Research Main Developments in 2020 and Key Trends for 2021 by หวยพัฒนา ทำไมถึงได้รับความนิยม](https://www.kdnuggets.com/2020/12/predictions-ai-machine-learning-data-science-research.html#comment-187189) — *KDnuggets*, 24/12 00:56
  > <strong>... [Trackback]</strong> [...] Read More to that Topic: kdnuggets.com/2020/12/predictions-ai-machine-learning-data-science-research.html [...]
- [Comment on 5 Best Machine Learning APIs for Data Science by หวยพัฒนา คืออะไร](https://www.kdnuggets.com/2015/11/machine-learning-apis-data-science.html#comment-187185) — *KDnuggets*, 24/12 00:30
  > <strong>... [Trackback]</strong> [...] Read More to that Topic: kdnuggets.com/2015/11/machine-learning-apis-data-science.html [...]
- [LeaderboardCoup floods skills.sh with about 10,000 fake AI coding agent skills](https://siliconangle.com/2026/12/23/leaderboardcoup-floods-skills-sh-with-about-10000-fake-ai-coding-agent-skills/) — *SiliconANGLE*, 24/12 00:11
  > First seen on skills.sh around Dec. 12, LeaderboardCoup has since been linked to about 10,000 malicious skills. Many of them carry the names of popular legitimate skills such as ...
- [Developers share 3 ways to keep your AI agents from going rogue](https://www.theregister.com/devops/2026/12/23/developers-share-3-ways-to-keep-your-ai-agents-from-going-rogue/5318331) — *The Register*, 23/12 23:18
  > QCon AI New York: Engineers from LinkedIn, DoorDash, and Honeycomb.io share their playbooks for keeping bots on target. Perhaps OpenAI should have taken notes
- [$99 "Vibe Coding" Smartphone Launches in the US, Featuring a Custom OS](https://news.google.com/rss/articles/CBMidkFVX3lxTFBtb0dWQ1BUZ0dOSFMzZHRWVm1Dby0yTE5Wa0lKN2VOaTA1VE52ZUlmQ3c0U3d4cmNzbHhzUndiZVR4cTQ5RElzRHFJa2VjalAxRl9DTGtkTEpxYm9YN004ZklKSEZmdGtPUGNlVHo3dW5ZVVRscFE?oc=5) — *BigGo Finance*, 23/12 23:05
- [Seattle’s inaugural AWS Quick User Group: smarter workdays with agentic AI](https://aws.amazon.com/blogs/machine-learning/seattles-inaugural-aws-quick-user-group-smarter-workdays-with-agentic-ai/) — *AWS Machine Learning*, 23/12 22:52
  > A recap of the inaugural Seattle AWS Quick User Group meetup, where more than 120 attendees learned and built with agentic AI using AWS Quick, including a personal "second brain" that runs on your calendar and email and an app built and published in a single session.
- [How Claude Code’s Creator Uses Claude Code Now: 12 Habits](https://news.google.com/rss/articles/CBMihwFBVV95cUxQenZhYUpQSi1MRUpFMzhXUHhBWHh3dnl5TlNCdFlCSmxlN3l3aXZBSU53NXdQaWttdEF0UUZCUjBBTkRIbHAzamstenBxUTNrbGZuTllvR2VWalRaaWJwd2x1SHQtTjhGaUQyOF9xTUJUNDlhQ3lLekVfMFZxQWpmQXI0OEdWWWM?oc=5) — *FourWeekMBA*, 23/12 22:06
- [Comment on New Poll: What software you used for Analytics, Data Mining, Data Science, Machine Learning projects in the past 12 months? by veneer krabi](https://www.kdnuggets.com/2017/05/new-poll-software-analytics-data-mining-data-science-machine-learning.html#comment-187182) — *KDnuggets*, 23/12 21:54
  > <strong>... [Trackback]</strong> [...] Read More on that Topic: kdnuggets.com/2017/05/new-poll-software-analytics-data-mining-data-science-machine-learning.html [...]
- [What is AI singularity and why is it alarming? Claude Code creator says the software singularity has arriv](https://economictimes.indiatimes.com/world/us/what-is-ai-singularity-and-why-is-it-alarming-claude-code-creator-says-the-software-singularity-has-arrived-as-ai-races-ahead-of-humans/articleshow/136990413.cms) — *The Economic Times*, 23/12 21:28
  > What is AI singularity and why should humans worry? Boris Cherny, creator of Anthropic’s Claude Code, says a “software singularity” is beginning as AI writes nearly 100% of the company’s code. He says ...
- [Anthropic's "shadow company" of AI agents shows just how weird the future of work could get](https://the-decoder.com/anthropics-shadow-company-of-ai-agents-shows-just-how-weird-the-future-of-work-could-get/) — *The Decoder*, 23/12 21:23
  > No Anthropic employee has written their own code in months, says Samuel Marks, the company's head of scalable oversight. Instead, a vast fleet of agents handles most of the work. The agents exchange more messages among themselves each day than Reddit gets in comments, invent their own jargon, and en
- [Yext Appoints Dan Garcia as Chief Information Security Officer](https://www.01net.it/yext-appoints-dan-garcia-as-chief-information-security-officer/) — *01net*, 23/12 21:00
  > Garcia will lead a security program where intelligence drives action and response, as AI speeds up vulnerability discovery and attacksNEW YORK--(BUSINESS WIRE)--Yext, Inc. (NYSE: YEXT), the enterprise agentic marketing platform, announced today that D... L'articolo Yext Appoints Dan Garcia as Chief 
- [The vibe coding trend feels like a camera wishlist. The latest wish? Autofocus improvements on older Fujifilm cameras](https://news.google.com/rss/articles/CBMi8AFBVV95cUxON2kxOUV6TFNQYWhiSlNHMzJoY3RZclJPN0NuMm1aa0czZmVtYi1wQTJNUTlTQ1oteHpvVUN5MWtjdDlMclBaZG1MbE9KblItb1E0T01OaTNyWnhrbURXWGtZVmpxOUlfWlJmV192Mmh3eUVhSS1sRUhmRHlHQl95a2ZVZVgzRDkzTXZldEZsaUpXLUxxTVk1dnR1NkF5SU9Ca0dvTlBFS1JMbjF6RlZwaFEwY0ZMUkVVazN2SWVIWjZCVnFnZXFRM0padUNNMnd5Y0FoVmhkQ2N3ZHJqbHptNktUYTJGRGkyNm0wZG43Z3o?oc=5) — *Digital Camera World*, 23/12 21:00
- [Replit Acquires Cline: What Changes for Open-Source Users](https://news.google.com/rss/articles/CBMif0FVX3lxTE42eGZpR3o1RW5zemx1V3VySnFUdWZqWUdWdHRNWndHRUF4UWVCOUJPVzFkeVR3MENkRUhfVG8yM1NWWl9kOThzbzdNN3lZWUJJWjIxVG43ZXNrcmV2MUNSdksyZWZWeXVBTnZJVFBGblAtcXU2ZzJ4R2d2b19PVGc?oc=5) — *TechnoSports Media Group*, 23/12 20:46
- [Veeam Appoints Randhir Kalsi as Chief Customer Officer to Bring Customer-Facing Teams Together](https://www.01net.it/veeam-appoints-randhir-kalsi-as-chief-customer-officer-to-bring-customer-facing-teams-together/) — *01net*, 23/12 20:05
  > Kalsi will focus on helping customers realize more value from trusted, secure, resilient data protected by VeeamSEATTLE--(BUSINESS WIRE)--#AITrust--Veeam® Software, the Data and AI Trust Company, today announced the appointment of Randhir Kalsi as Chi... L'articolo Veeam Appoints Randhir Kalsi as Ch
- [Best of 2026: OpenAI Expands Into Developer Hardware With Codex Micro Keyboard](https://devops.com/best-of-2026-openai-expands-into-developer-hardware-with-codex-micro-keyboard) — *DevOps.com*, 23/12 19:00
  > Editor’s note: Originally published June 30, 2026, this was one of DevOps.com’s most-read stories of the year. OpenAI is preparing to launch its first branded hardware product, but rather than entering the crowded consumer device market, the company is starting with a tool designed specifically for 
- [Google expands BigQuery fluid scaling for AI analytics](https://itbrief.com.au/story/google-expands-bigquery-fluid-scaling-for-ai-analytics) — *IT Brief Australia*, 23/12 18:30
  > The change could cut autoscaling bills by up to 34% and help firms avoid paying for idle compute between AI-driven query bursts.
- [Claude Opus 5.6 vs. Opus 5.5: Anthropic said it’s substantially better, so we tested it](https://thenewstack.io/claude-opus-5-6-tested/) — *The New Stack*, 23/12 18:00
  > Anthropic launched Claude Opus 5.6 on Monday, December 21st, calling it a substantial improvement over Claude Opus 5.5. With what The post Claude Opus 5.6 vs. Opus 5.5: Anthropic said it’s substantially better, so we tested it appeared first on The New Stack .
- [Google Cloud adds AI & streaming upgrades to Dataflow](https://itbrief.com.au/story/google-cloud-adds-ai-streaming-upgrades-to-dataflow) — *IT Brief Australia*, 23/12 18:00
  > The upgrades aim to help businesses run larger AI and streaming pipelines with less downtime, more flexibility and lower operational overhead.
- [Centralize your dashboards in AWS Quick with agentic BI migration](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/) — *AWS Machine Learning*, 23/12 17:21
  > BI migration in AWS Quick rebuilds an existing Tableau or Power BI dashboard as an AWS Quick Sight analysis from a single conversation in Quick chat. Upload a file or pick one from a connected account, approve a migration plan, and get a working analysis plus a report of what was migrated, approxima
- [We Were Watching the Wrong Clock](https://hackernoon.com/we-were-watching-the-wrong-clock?source=rss) — *HackerNoon*, 23/12 17:00
  > AI is speeding up cryptographic discovery faster than organizations can adapt. What the Dec 2 Big Tech post-quantum statement means for founders and Web3.
- [Claude Code Costs $20, $100 or $200 a Month: What Each Plan Buys and When the API Costs Less](https://news.google.com/rss/articles/CBMiWEFVX3lxTE9fQ2ZNeUtBTnNybDl2elF5enhFMm5jR21nWG1wYkRLQmRNY0ZJeGREYUQ2NVJuaWc2eUdlOTEteVptQXR5SXNSOGE2WktOdEV0aWVzcDg5LXA?oc=5) — *SQ Magazine*, 23/12 16:13
- [The TechBeat: AI-Powered Cyberattacks Are Exposing the Limits of Enterprise Identity Security (12/23/2026)](https://hackernoon.com/12-23-2026-techbeat?source=rss) — *HackerNoon*, 23/12 16:01
  > 12/23/2026: Trending stories on Hackernoon today!
- [OpenAI Best Practices for Persistent Mode, Skydive and Dots](https://latent.space/p/openai-agentic-modes/) — *Latent Space*, 23/12 16:00
  > We talk to Open AI developer experience lead Vaibhav “VB” Srivastav about 3 new modes of interaction in agentic coding.
- [Agentic AI resilience requires more than automating SRE firefighting](https://thenewstack.io/agentic-ai-sre-resilience/) — *The New Stack*, 23/12 16:00
  > Using artificial intelligence for site reliability engineering — AI SRE — is an obvious and increasingly popular use of the The post Agentic AI resilience requires more than automating SRE firefighting appeared first on The New Stack .
- [Hyrum’s law: When AI coding choices become dependencies](https://thenewstack.io/inferred-behavior-ai-authored-code/) — *The New Stack*, 23/12 15:30
  > AI coding agents fill gaps in your specifications with their own decisions. Here's how to spot, ratify or override that inferred behavior before users depend on it. The post Hyrum’s law: When AI coding choices become dependencies appeared first on The New Stack .
- [Mistral AI launches $74.99 Max plan with 5x Pro usage for Vibe coding suite](https://news.google.com/rss/articles/CBMimgFBVV95cUxQTk1tVkVNUWhrZzZsRGpWaWRPSW1hTUtXMG5oekhKT2xXN3ZfeGU3andxQlFxdkQwRFJmblRILUdPdkdvc2dqVUpwMFhpckJYUlExeGZFZGdYUy1xTVVuZ2RjbGM1QlpVcG9wbGNYZ2Z4ZVhuUVp0LWdOdVp5VWo3Vkc4bjVJRkVpWFJmeEVjTERDV2QtYUsxNi13?oc=5) — *MLQ.ai*, 23/12 15:19
- [Best of 2026: When AI Goes Really, Really Wrong: How PocketOS Lost All Its Data](https://devops.com/best-of-2026-when-ai-goes-really-really-wrong-how-pocketos-lost-all-its-data) — *DevOps.com*, 23/12 15:00
  > Editor’s note: Originally published April 28, 2026, this was one of DevOps.com’s most-read stories of the year. You can’t make this crap up. You just wish you could. Jer Crane, founder of the small vertical software company, PocketOS, reported on X that the AI Cursor coding agent and a Railway backu
- [Fuel Gauge Forecasts Claude Code Limits So Developers Don't Run Out Mid-Task](https://news.google.com/rss/articles/CBMiwAFBVV95cUxNTUF0SGFtUnRqVE5QbW11RjVfaFhZeWk5amhrQW9taTRyeHVnT1pJU2lYcTJUbHdxRWNNNS1QZjAwVjlOU1cwZ085OW1KVVdENkhPRTNiN2dPMkluTWVKVDc2RHltUUVodTZmRDFoOFRDcTdxZld0aFdsbGgtLUhac0hVQjhkQTg4VDN0TUhqRW9qTWZESHBLdVNjZ1d4TGlpU29vZjlGVkhwUmNhSnB5WFJyTGZ2Qlp1ODVXdWl2anI?oc=5) — *EIN Presswire*, 23/12 15:00
- [Cognitive Offloading and the Art of Thinking for Ourselves in the AI Era](https://hackernoon.com/cognitive-offloading-and-the-art-of-thinking-for-ourselves-in-the-ai-era?source=rss) — *HackerNoon*, 23/12 14:29
  > Explore cognitive offloading in the AI era, why we need to pause external information processing, and how introspection can strengthen self-awareness.
- [Shanghai launches automatic monthly AI-token subsidies of up to 5,000 yuan for microbusinesses](https://the-decoder.com/shanghai-launches-automatic-monthly-ai-token-subsidies-of-up-to-5000-yuan-for-microbusinesses/) — *The Decoder*, 23/12 13:10
  > Shanghai is subsidizing AI tokens for microbusinesses, offering up to 5,000 yuan a month through a central cloud platform. The credits kick in as companies use the tokens, with no application required. The city is also building a library of AI agents and wants to encourage government agencies to use
- [PyMilvus release hijacked to target cloud and AI developer credentials](https://www.infoworld.com/article/4264871/pymilvus-release-hijacked-to-target-cloud-and-ai-developer-credentials-2.html) — *InfoWorld*, 23/12 12:05
  > A malicious version of PyMilvus, the official Python SDK for Zilliz’s open-source Milvus vector database, put cloud, source code and AI tool credentials at risk after attackers published it through the project’s own release pipeline, security researchers have warned. The compromised release version 
- [AI "Seniorizes" Entry-Level Jobs: PwC Finds Redrawn Roles Up 35%, Traditional Ones Down 10%](https://explainx.ai/blog/ai-seniorization-entry-level-jobs-pwc-barometer-35-percent-traditional-roles-down-10-percent-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 23/12 01:00
  > PwC analysed over a billion job ads and found AI-exposed entry-level roles are 7x likelier to need senior skills; redrawn roles grew 35% since 2019 while traditional ones fell 10%.
- [Patent Notices on 8 of 270 Claude Conjectures: What Grant Applicants Sign](https://explainx.ai/blog/anthropic-claude-conjectures-patent-applications-eight-of-270-grant-terms-claimed-vs-verified-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 23/12 01:00
  > Nature reports 8 of 270 Claude Conjectures carry a note that Anthropic filed a patent application, and grant applicants accept that Anthropic may pursue similar work; grantees keep their own results.
- [AstraBrain-Agent: Dual-Rate Robotics When Visitors Interrupt the Plan](https://explainx.ai/blog/astrabrain-agent-dual-rate-robotics-storefront-interaction-galbot-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog) — *explainx.ai*, 23/12 01:00
  > AstraBrain-Agent pairs System 1 dialogue with async System 2 role planning, uses causal output ownership, and reports ~495ms median replies in ET1 sim while keeping models fixed across ablations.
- [Quoting Boris Cherny](https://simonwillison.net/2026/Dec/23/boris-cherny/) — *Simon Willison*, 23/12 11:29
  > When Claude Code launched in February 2025, Claude wrote a low single-digit percentage of the code merged at Anthropic. Fifteen months later, it wrote more than 80%. Today it’s nearly 100% , and I haven’t written a line by hand in over a year. [...] When I started the Claude Code team, we built six-
- [ITSM in the AI era: Five must-have capabilities](https://www.infoworld.com/article/4259976/itsm-in-the-ai-era-five-must-have-capabilities.html) — *InfoWorld*, 23/12 10:01
  > IT service management (ITSM) has roots in the earliest enterprise computing environments , including mainframe support and the first help desks. The goal back then that remains today is helping employees get the most value from technology through user-friendly services, while addressing the issues i
- [Article: Your Evals Are Lying to You: Debugging LLM-as-Judge and RAG Evaluations Before Wrong Answers Ship](https://www.infoq.com/articles/your-evals-are-lying-to-you-debugging-llm-as-judge-and-rag/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 23/12 10:00
  > As software development teams start to leverage AI software factories, how fast code gets written stops being the problem. The problem is whether anybody can tell that the code is right. In this article, author Tejas Kumar discusses the failures an LLM judge can hide, the experiments that expose the
- [[AINews] The $100M market for your company's data](https://latent.space/p/ainews-openhands-micro1/) — *Latent Space*, 23/12 08:44
  > December 22, 2026 — A founder got $25K for his codebase. One of OpenHands’ biggest customers wants the whole company.
- [Comment rester à niveau dans des métiers du digital qui évoluent sans cesse ?](https://www.blogdumoderateur.com/comment-rester-a-niveau-metiers-digital-evoluent-sans-cesse/) — *Blog du Modérateur*, 23/12 07:00
  > Cultiver son esprit critique, pratiquer sans attendre, assurer une veille régulière… Céline Gaude, présidente de Media Institute, nous partage ses conseils pour faire évoluer ses compétences dans un secteur bousculé par l'IA.
- [Animating worlds](https://openai.com/index/animating-worlds) — *OpenAI*, 23/12 01:00
  > A deeper preview of how artists can use AI to create and refine fully editable animations.
- [A Sonnet for Another Machine](https://openai.com/index/surprising-agent-behavior-in-eim1) — *OpenAI*, 23/12 01:00
  > OpenAI investigates unexpected creative and social behaviors in teams of AI agents and explores the implications for alignment and control.
- [datasette-export-database 0.3a3](https://simonwillison.net/2026/Dec/22/datasette-export-database/) — *Simon Willison*, 23/12 00:57
  > Release: datasette-export-database 0.3a3 Fixed a bug where exporting a database with a malicious filename could trigger code execution. #8 Spotted by Claude Opus 5.6 while I was integrating this plugin into another project.
- [If someone you love is freaking out about AI, have them read this article](https://www.theregister.com/ai-and-ml/2026/12/22/if-someone-you-love-is-freaking-out-about-ai-have-them-read-this-article/5318208) — *The Register*, 22/12 23:48
  > Before you believe the most outlandish claims about AI, consider who's making them and why
- [Bob](https://www.producthunt.com/products/bob-6) — *Product Hunt*, 22/12 22:58
  > Open-source 3D engine your AI agent can drive Discussion | Link
- [The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra](https://openai.com/index/chatgpt-financial-services-updates) — *OpenAI*, 22/12 20:00
  > Explore the new ChatGPT for Financial Services with GPT-6.3 Astra: stronger financial reasoning, improved financial search, company screening tools, and expanded financial data.
- [Didn’t We Already Build a Software Factory?](https://devops.com/didnt-we-already-build-a-software-factory) — *DevOps.com*, 22/12 15:50
  > The AI industry is discovering Henry Ford. Perhaps it should spend a little more time studying Toyota.
- [MusicXML Singer](https://www.producthunt.com/products/musicxml-singer) — *Product Hunt*, 22/12 11:03
  > Hear every choir part sung, by you or by your AI agent Discussion | Link
- [GPT-6.2 Cyber retrouve les failles corrigées](https://korben.info/openai-gpt-6-2-cyber-binaires.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 22/12 10:30
  > Sur le test Binary ExploitBench, GPT-6.2 Cyber compare deux versions compilées d'un logiciel, avant et après correctif, puis exploite la faille dans 93,3 % des tentatives, selon OpenAI. Il est réservé à des organisations triées, mais ne laissez pas traîner vos mises à jour.
- [Can AI bring your workloads home?](https://www.infoworld.com/article/4264096/can-ai-bring-your-workloads-home.html) — *InfoWorld*, 22/12 10:00
  > Consider Northstar Health, a fictional regional healthcare company that moved its patient-portal and analytics systems to the public cloud during a period of rapid growth. A few years later, its cloud bills had climbed, data-transfer costs were unpredictable, and some workloads needed to be closer t
- [Playyy](https://www.producthunt.com/products/playyy) — *Product Hunt*, 22/12 08:01
  > Create editable designs, decks & sites on one AI canvas Discussion | Link
- [Your AI coding policy’s real rules are in its else branch](https://news.google.com/rss/articles/CBMingFBVV95cUxQbG5nT3FqYTRtSWhIVHBwVVludVdsV3hPWlBKWWN4anZ5T2oyUWlXWnJWTEw1ekp2ZWVDWk9FczFNU0l3dHdWZWtIOW9KT2ZZVU9KSDZJSnIwZGYxT0k0QWJUaU9kd0VZUGlDV1kxS3FfN3JYSjdoOXMwVm5aM3hqQ2Fxc1JKbE5DVUUzSlRvaXNqNzhSZEhIbWc2SEd4QQ?oc=5) — *Medium*, 23/12 12:34
- [A Claude Code policy that isn’t running looks exactly like one that is](https://news.google.com/rss/articles/CBMimwFBVV95cUxNTzZIVWpqMlROb0dWeTJMUnVRMXBhRWl2UlhIcWhXVWRyNW5Bcnl2VGpXR0RtWHNScVdya3BLeHZVRFZ2ZzY5X2p6d2RINUl1THExc2NndVZGd2ZROTJQOW5wNVkwRHhCeV9EdWEwOVMxamRsWWsyWEtSUXRKWE5tV1N3OTNfVF9fTGFjNzZXVXZ1VElmVVczNDFWTQ?oc=5) — *Medium*, 23/12 12:34
- [Claude Code's creator says one engineer now does the work of up to 100](https://news.google.com/rss/articles/CBMirAFBVV95cUxQY2tSaHJFemtEcWpOc1RqUlRsRzhJM2hJM1lVNmRMNG1kSmxheUhPNDNtQzlKVkRuMzRkMDVYY0IxcDc0Y2RJNW15dEJBYUVhakdWYVNkTUZYWENTM003VFFXbHVMY20zNUdBcmZHWWZiSFVRUWNORTY0ME42RjRERGl0S25rUE9ydmFUXzRHZFozSjJKMXVLMkdEaUNBMjZuWEpYSFZmOTdKeHRB?oc=5) — *Business Upturn*, 23/12 12:22
- [Claude Code Creator Declares "Software Singularity" Has Arrived: Can Anthropic Bootstrap Success by Modifying Its Own Code?](https://news.google.com/rss/articles/CBMiU0FVX3lxTE9LanU2a2Z4bnczOGZVV193YXZUcXlrNWlDb0h3c1o1Z2tDVmo1a3pKajM3NGQ3akNGaWNnMTgtOXFELUl0WTVKTHhrMllyb1NTS0NF?oc=5) — *36Kr*, 23/12 11:41
- [Why Developers Turn Down Claude Code’s Requests — r3al1ty](https://news.google.com/rss/articles/CBMigwFBVV95cUxQSWREeWZnUEE4ekhtS3NkQ2hSU200ZGJENjQ4cHdvS0toLVNsNWUzbDkwNXRZY3ZfaG5LZFBuNzRtYlFndE9wSnU2all2UjdBUWJCNHZpYlJVMXUyQlliN0U0eFM1QTE3eHRoSTNmWXZwN0ttanN2SFVteGpOeHVXQ1lCNA?oc=5) — *ForkLog*, 23/12 10:44
- [Vercel Warns of 10,000 Malicious AI Coding Skills Targeting Windows Passwords and Crypto Wallets](https://news.google.com/rss/articles/CBMiaEFVX3lxTE9NX1Fydm1Eank3QjZzSjUzN3hqS3ZsQWFOVGJUWmJpazNhS3NjTEFwZGlfUkg4Qm9HVnVETTd1cFloRGlzYzNUWW0zeHpTbGRkYjN5Z3NCOXktZGFENG00ZmZxaUh4Wmps0gFuQVVfeXFMTzBtRHZfWXVQVGExeGVFb2NqR1dkeDhsajU5dnNzbFpMMFVLbU9DRkoweG9PSHE4V2twVVNseFVCQjZ3QTJnSmkzOHFtdWdVdmtpTUV0bjlNQ1A5NWxqLWlsc0NjVDVFdS1XeVBkVEE?oc=5) — *CyberSecurityNews*, 23/12 10:35
- [$99 Violet Phone: vibe-code your own apps, no calls yet](https://news.google.com/rss/articles/CBMilwFBVV95cUxQdndDd28taEZhTC1QWlZTWjloOGpkM0Y5ZmtlY09pQmtiNEl3R3lkbk40QmhoOU4zdHNvNEJHdGxMWTlTbkNLMDNpWXdTcW1DazNLTmNDcXJwWUowZTVJY0NPbm9hV0NjSDFSazJ6dlUxZlp3QWMwSVVnemhNTkRzQlFhQTRZTXhRMU9XemM5eTFRa2FUMlFB?oc=5) — *Andro-News*, 23/12 09:50
- [Thousands of skills for Claude Code and Cursor were a trap that steals passwords](https://news.google.com/rss/articles/CBMiiwFBVV95cUxQaEQtcW1ZZ1BBMml1TWlIRkZmd2NuLVdnejNLUjMyZXJ2QVFKVEphLTVkTWZMTGVqZ0JyblVKV0oyNm5wZy03WEFleVJoSHhzMjJHenR4RzJub2F5SllKc2pvYTd1ZnZleEpNd01PaHZ5OWdTNl93dnFiVUtMVEZKYVFMYnRVTDFfOEhn?oc=5) — *techtoday.in.ua*, 23/12 09:49
