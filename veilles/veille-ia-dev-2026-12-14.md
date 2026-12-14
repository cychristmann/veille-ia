# Veille IA outils & code du 14/12/2026

50 articles de médias tech anglophones et francophones (blogs d'outils, Hacker News, Product Hunt) publiés ces 48 dernières heures (rapport généré à 15:03).

Sources inaccessibles : MarkTechPost.

## Synthèse du jour

Les dernières heures ont été marquées par une avalanche d’annonces de modèles IA (DeepSeek V4.1‑Flash, GPT‑6.3 Astra) et de nouvelles fonctionnalités autour des agents de codage (GitHub Copilot decision models, ONLYOFFICE SDK, AWS Context tools). En parallèle, la communauté a été secouée par une série de vulnérabilités critiques, notamment le bug Vite exploité pour voler des identifiants de Claude Code, Codex et Gemini, ainsi que le ver « AI Hulud » ciblant les configurations d’agents IA. Du côté de l’infrastructure, on observe des avancées visant à réduire les coûts d’entraînement (VRAMShare, chips Broadcom) et à étendre la scalabilité des bases de données (DuckDB Scales). Enfin, de nombreux outils open‑source et produits SaaS ont vu le jour, allant des agents auto‑hébergés aux extensions de productivité comme Google Antigravity ou Filament.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [OpenAI lance GPT‑6.3 Astra et publie ses tests de sécurité](https://www.neoteo.com/es/openai-lanzo-gpt-63-astra-y-publico-sus-pruebas-de-seguridad) — *NeoTeo*, 14/12 14:39 · **9/10** (Sortie majeure d'OpenAI GPT-6.3 Astra avec des détails sur la sécurité.)
  *Titre original : OpenAI lanzó GPT-6.3 Astra y publicó sus pruebas de seguridad*
  > OpenAI anunció el lanzamiento de GPT-6.3 Astra el 11 de diciembre de 2026. Su System Card compara pruebas sobre permisos, persistencia y Chrome.
- [Des hackers détournent les outils de codage IA pour voler les mots de passe des développeurs et les identifiants cloud](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBsYXNsYzhsWGUxemtaelB2T1BNTGhjaVJ1ZG1Dclp2c2dUTTIzWGZVTm5nY1hxS05XNzVJVXF5TkhjdkhmRTFUcnIyV2ttOTNJa1RDUWkwa1ZmajTSAWBBVV95cUxOX05KU0hPeWIxNmptMkRSbVp0cHNOM3R2M1JxOHY5RGtmeEh3YXdzRGJIbXpfSU1ZNFBHbjkzemlVQ3lFbHdCOVA3N0lxM1V3dm4xeVJ1UHRSeFJlNEtzNnk?oc=5) — *GBHackers News*, 14/12 14:26 · **9/10** (Alerte de sécurité critique concernant les outils de coding par IA.)
  *Titre original : Hackers Hijack AI Coding Tools to Steal Developer Passwords and Cloud Credentials*
- [Des hackers exploitent une vulnérabilité de Vite pour voler les identifiants des outils de codage IA](https://news.google.com/rss/articles/CBMiqwFBVV95cUxNRmFUaDJKa2JfSG5CeHNRLV9Xa0hCWFlQTzNBSFFYWk1oSDJFR0d3ZGhoR2hWYnRFR05fb3Itcl9IeExQemdMWC1XUkdQXy1ucTBiWFRVd0tOLWY0VW1nNE13bnBLNnFXWlhHR0JVaFNPaVJRaWc0UDBGMmlxd3lJeVZaZHl1LTVvQktObFNwNERfam5JMm9OSHYzdlFsVVczZkViZUU3NnZ1YnM?oc=5) — *NewsBytes*, 14/12 13:35 · **9/10** (Exploitation de vulnérabilité Vite, risque immédiat pour les développeurs.)
  *Titre original : Hackers exploit Vite vulnerability to steal AI coding logins*
- [Le ver AI Hulud cible Claude Code, Cursor et Gemini CLI : comment vérifier vos dépôts](https://news.google.com/rss/articles/CBMiqwFBVV95cUxPdE03QnhlOEdzNUhUMEh4cnpSdVBHUHdOV1pFWXBnbUtOb09TYlcwNkxlZDNWNUhoclp0U1Zjb0g5azBuTGt5NEMtX3hWSkxrOTJqaGN4WGtLdTdmemNibkxKNnhqN09GMjcxYzQ3NkdTbzdLQ0NHSk45R0RrbWtKMFI5R09nS1M4NnFxbk1iamNSaktZYTBzREdxRDhOT0lZUElOSGlqQkdvNEk?oc=5) — *OpenTools*, 14/12 13:26 · **9/10** (Menace critique 'Hulud' sur les outils de développement CLI courants.)
  *Titre original : AI Hulud worm targets Claude Code, Cursor and Gemini CLI: how to check your repos*
- [Des hackers exploitent une faille Vite pour voler les identifiants de Claude Code, Codex et Antigravity](https://www.csoonline.com/article/4260355/hackers-exploit-vite-flaw-to-steal-claude-code-codex-and-antigravity-credentials.html) — *CSO Online*, 14/12 12:57 · **9/10** (Détails sur l'exploitation de la faille Vite pour le vol d'accès.)
  *Titre original : Hackers exploit Vite flaw to steal Claude Code, Codex, and Antigravity credentials*
  > Attackers are exploiting a critical Vite vulnerability to steal AI coding tool credentials, plant SSH keys and attempt to gain root access on compromised developer machines.

## Nouveaux modèles et mises à jour (8)

Plusieurs acteurs annoncent des modèles de dernière génération : DeepSeek V4.1‑Flash (articles 4, 12, 25, 36), GPT‑6.3 Astra d’OpenAI (articles 13, 35, 49, 89) et des améliorations associées. Ces modèles sont présentés comme plus rapides, sécurisés ou capables de gérer de nouvelles tâches.

- [OpenAI lance GPT‑6.3 Astra et publie ses tests de sécurité](https://www.neoteo.com/es/openai-lanzo-gpt-63-astra-y-publico-sus-pruebas-de-seguridad) — *NeoTeo*, 14/12 14:39 · **9/10** (Sortie majeure d'OpenAI GPT-6.3 Astra avec des détails sur la sécurité.)
  *Titre original : OpenAI lanzó GPT-6.3 Astra y publicó sus pruebas de seguridad*
  > OpenAI anunció el lanzamiento de GPT-6.3 Astra el 11 de diciembre de 2026. Su System Card compara pruebas sobre permisos, persistencia y Chrome.
- [DeepSeek V4.1‑Flash‑1214 ajoute l’usage de l’ordinateur, entraîné en partie sur Ascend 950DT](https://news.google.com/rss/articles/CBMimgFBVV95cUxQTkRQU24zRklTdnBHMWRYTzN1eTA0b3BXbXlwQ2dhNXFabnNYTkNFRUczQWMwSExEVmNlY3g5dENYS0NNMTctWE83elRWUE5DMHRBNm9QRTVIcmF5UFRwQlJka1VMcHdrcWpjNWNWZmJoaUpEeGZVeUFxYXlsYTdleHVWdUtjak9qSnpxRDlySW9kRGFHRjl0WFpn?oc=5) — *MLQ.ai*, 14/12 14:52 · **8/10** (Mise à jour majeure DeepSeek intégrant des capacités de computer use.)
  *Titre original : DeepSeek's V4.1-Flash-1214 adds computer use, trained partly on Ascend 950DT*
- [GPT‑6.3 Astra dans GitHub Copilot : tarifs, plans et activation](https://news.google.com/rss/articles/CBMikgFBVV95cUxQa1paTU9ic0NQUDZUUWhFVXRqNzF3dWJCdVlDLUd0cU55YkdWVFEzQnM5YmU0bXlqQmZRaWtudjc3WXhlbWdNOFIzNXVxUnNkbDZlcS14X3FUdTUzUDJLRjB2c1NQZUpoblZXZ0E1NmEzRHR0NmdNWTk1Z295MG5ab0hWV1FxdktyY2M5eFg3SEt6Zw?oc=5) — *OpenTools*, 14/12 13:16 · **8/10** (Guide pratique pour activer GPT-6.3 Astra via GitHub Copilot.)
  *Titre original : GPT-6.3 Astra in GitHub Copilot: price, plans and how to turn it on*
- [GPT‑6.3 Astra : les nouveautés du nouveau modèle phare d’OpenAI](https://www.blogdumoderateur.com/gpt-6-3-astra-nouveau-modele-phare-openai/) — *Blog du Modérateur*, 14/12 11:24 · **8/10** (Synthèse claire des nouveautés du dernier modèle phare d'OpenAI.)
  *Titre original : GPT-6.3 Astra : ce qui change avec le nouveau modèle phare d’OpenAI*
  > OpenAI déploie GPT-6.3 Astra dans ChatGPT et Codex. Le modèle perçoit désormais directement le son et le mouvement, et peut travailler seul pendant des heures sur une même demande.
- [GPT‑6.3 Astra, une bête pour la création vidéo et la modélisation 3D](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) — *Simon Willison*, 13/12 23:16 · **8/10** (Analyse impressionnante des capacités vidéo de GPT-6.3 Astra.)
  *Titre original : GPT-6.3 Astra is a beast at video creation and 3D modeling*
  > It's only been generally available for about 48 hours, but it's quickly becoming apparent that one of the most impressive capabilities of OpenAI's new GPT-6.3 Astra is its talent for 2D and 3D animation and modeling. I'll share some of my own experiments and dig into how it achieved these results. 2
- [DeepSeek V4.1‑Flash‑1214 est maintenant disponible sur le Web, l’application et l’API](https://www.neoteo.com/es/deepseek-v41-flash-1214-ya-esta-en-web-app-y-api) — *NeoTeo*, 14/12 14:40 · **7/10** (Disponibilité concrète des outils DeepSeek V4.1-Flash.)
  *Titre original : DeepSeek V4.1-Flash-1214 ya está en Web, App y API*
  > DeepSeek dice que V4.1-Flash-1214 ya está en Web, App y API. Repasamos qué cambia en la API, los cinco benchmarks y los agentes frente a 1017.
- [DeepSeek‑v4.1‑Flash‑1214](https://api-docs.deepseek.com/zh-cn/updates/) — *Hacker News*, 14/12 13:40 · **7/10** (Documentation technique sur la nouvelle version du modèle DeepSeek.)
  *Titre original : DeepSeek-v4.1-Flash-1214*
  > Article URL: https://api-docs.deepseek.com/zh-cn/updates/ Comments URL: https://news.ycombinator.com/item?id=50889013 Points: 397 # Comments: 173
- [DeepSeek met à jour le modèle V4.1 Flash sur le Web, l’application et l’API](https://www.tokenpost.com/news/technology/74537) — *TOKENPOST*, 14/12 13:08 · **7/10** (Mise à jour technique sur la disponibilité de DeepSeek V4.1.)
  *Titre original : DeepSeek Updates V4.1 Flash Model Across Web, App and API*
  > The new DeepSeek-V4.1-Flash-1214 model uses Nvidia and Ascend 950DT systems for joint training. API access and pricing remain unchanged.

## Agents et outils de codage IA (25)

Une vague d’outils d’assistance au développement apparaît : GitHub Copilot enrichi de decision models (31, 43, 101), Claude Code, Cursor et Gemini CLI (29, 33, 40, 41, 57, 59, 61), ONLYOFFICE Agent Skills (18), Booz Allen coding agent (54), et des plateformes d’auto‑hébergement (20).

- [Des hackers détournent les outils de codage IA pour voler les mots de passe des développeurs et les identifiants cloud](https://news.google.com/rss/articles/CBMiW0FVX3lxTFBsYXNsYzhsWGUxemtaelB2T1BNTGhjaVJ1ZG1Dclp2c2dUTTIzWGZVTm5nY1hxS05XNzVJVXF5TkhjdkhmRTFUcnIyV2ttOTNJa1RDUWkwa1ZmajTSAWBBVV95cUxOX05KU0hPeWIxNmptMkRSbVp0cHNOM3R2M1JxOHY5RGtmeEh3YXdzRGJIbXpfSU1ZNFBHbjkzemlVQ3lFbHdCOVA3N0lxM1V3dm4xeVJ1UHRSeFJlNEtzNnk?oc=5) — *GBHackers News*, 14/12 14:26 · **9/10** (Alerte de sécurité critique concernant les outils de coding par IA.)
  *Titre original : Hackers Hijack AI Coding Tools to Steal Developer Passwords and Cloud Credentials*
- [Le ver AI Hulud cible Claude Code, Cursor et Gemini CLI : comment vérifier vos dépôts](https://news.google.com/rss/articles/CBMiqwFBVV95cUxPdE03QnhlOEdzNUhUMEh4cnpSdVBHUHdOV1pFWXBnbUtOb09TYlcwNkxlZDNWNUhoclp0U1Zjb0g5azBuTGt5NEMtX3hWSkxrOTJqaGN4WGtLdTdmemNibkxKNnhqN09GMjcxYzQ3NkdTbzdLQ0NHSk45R0RrbWtKMFI5R09nS1M4NnFxbk1iamNSaktZYTBzREdxRDhOT0lZUElOSGlqQkdvNEk?oc=5) — *OpenTools*, 14/12 13:26 · **9/10** (Menace critique 'Hulud' sur les outils de développement CLI courants.)
  *Titre original : AI Hulud worm targets Claude Code, Cursor and Gemini CLI: how to check your repos*
- [Des hackers exploitent une faille Vite pour voler les identifiants de Claude Code, Codex et Antigravity](https://www.csoonline.com/article/4260355/hackers-exploit-vite-flaw-to-steal-claude-code-codex-and-antigravity-credentials.html) — *CSO Online*, 14/12 12:57 · **9/10** (Détails sur l'exploitation de la faille Vite pour le vol d'accès.)
  *Titre original : Hackers exploit Vite flaw to steal Claude Code, Codex, and Antigravity credentials*
  > Attackers are exploiting a critical Vite vulnerability to steal AI coding tool credentials, plant SSH keys and attempt to gain root access on compromised developer machines.
- [Des hackers exploitent une vulnérabilité Vite pour voler les identifiants des outils de codage IA](https://news.google.com/rss/articles/CBMimwFBVV95cUxQUkJHQXVDTW1vZXRsdmNmcDVPUVNtd1p5WFdmSmFldUhfTFpqenRDNmR1N1pmcjJqdFRENTZiZHc0c2g1WW9qZE1kRnNLWGxGVHl1RW1Lb1RabWRxVS1FZ3gySWIzUmpIaU8wNmx6VkFLelVHLUtERk42NzRLV1JKckptT3JlZEkzbmM4YkR1OU1YTkFYcjlYV1dCcw?oc=5) — *The 420.in*, 14/12 12:47 · **9/10** (Signalement d'une vulnérabilité critique affectant les outils d'IA.)
  *Titre original : ​Hackers Exploit Vite Vulnerability to Steal Credentials from AI Coding Tools*
- [Campagne AI Hulud transforme les fichiers de configuration d’agents de codage IA en voleur d’identifiants](https://devops.com/ai-hulud-campaign-turns-ai-coding-agent-config-files-into-a-credential-stealer) — *DevOps.com*, 14/12 10:27 · **9/10** (Analyse détaillée du ver Hulud ciblant les fichiers de config.)
  *Titre original : AI Hulud Campaign Turns AI Coding Agent Config Files Into a Credential Stealer*
  > AI Hulud demonstrates how attackers can turn trusted AI coding-agent configurations into a supply chain threat. Using stolen GitHub tokens, the campaign plants malicious files in developers’ existing repositories, potentially exposing credentials, cloud secrets and sensitive development infrastructu
- [Les identifiants de Claude, Codex et Gemini ciblés dans une attaque : les systèmes d’entreprise connectés pourraient être exposés ?](https://www.ibtimes.sg/claude-codex-gemini-credentials-targeted-hack-could-connected-company-systems-be-exposed-97501) — *International Business Times, Singapore Edition*, 14/12 14:08 · **8/10** (Incident de sécurité majeur ciblant les accès aux outils de développement.)
  *Titre original : Claude, Codex and Gemini Credentials Targeted in Hack: Could Connected Company Systems Be Exposed?*
  > Hackers exploit a critical Vite flaw to steal Claude, Codex and Gemini credentials, potentially exposing cloud accounts and private developer systems.
- [Des hackers peuvent voler les identifiants de Claude, Codex et Gemini via une faille d’outil développeur : rapport](https://economictimes.indiatimes.com/news/international/world-news/hackers-can-steal-claude-codex-gemini-credentials-through-developer-tool-flaw-report/articleshow/136726515.cms) — *The Economic Times*, 14/12 13:17 · **8/10** (Confirmation médiatique sur le risque de vol de credentials développeurs.)
  *Titre original : Hackers can steal Claude, Codex, Gemini credentials through developer tool flaw: Report*
  > Lupovis has warned of malware targeting Vite development servers reachable over networks. Attackers could run JavaScript and steal credentials for Claude Code, OpenAI Codex and Gemini CLI, plus cloud ...
- [AI Hulud - Le ver qui attend votre prochain git pull](https://korben.info/ai-hulud-ver-agents-ia-depots.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 14/12 10:19 · **8/10** (Vulgarisation efficace d'une menace de sécurité majeure pour codeurs.)
  *Titre original : AI Hulud - Le ver qui attend votre prochain git pull*
  > AI Hulud glisse des fichiers d'agents dans des dépôts déjà utilisés. Essai sur Claude Code : un hook arrivé après coup part sans question.
- [Vite CVE‑2026‑140097 : une seconde porte dérobée traque les identifiants IA](https://news.google.com/rss/articles/CBMiowFBVV95cUxOMTNiWkRaOVBseThaRXpwakpEMlE3T0lmWTNDSmdoeS0xTDdQOVhBS1hhUE9iQU1DdWNtT0hPR1V6Vk9pV2NmbGZ4TjNybk05UENKeEVRd2lGVzN4T3dxVU9xS3RWQ3ZHalZONUlHQWN0UHhBU0hxSG5wWTJDYkMzQkJ2eGNwOFpod3JqZlhGZnFUQ3hsZno3ZHVBeVd3ZnZlVVBN?oc=5) — *OrcaRouter*, 14/12 09:51 · **8/10** (Signalement technique d'une faille de sécurité active.)
  *Titre original : Vite CVE-2026-140097: a second backdoor hunts AI logins*
- [5 agents IA auto‑hébergés que vous pouvez faire tourner sur les niveaux gratuits](https://www.kdnuggets.com/5-self-hosted-ai-agents-you-can-run-on-free-tiers) — *KDnuggets*, 14/12 14:06 · **7/10** (Sélection pratique d'agents IA auto-hébergés gratuits.)
  *Titre original : 5 Self-Hosted AI Agents You Can Run on Free Tiers*
  > This article covers five self-hosted AI agents you can run on free tiers or a home server, from a private document assistant to a coding agent. For each one, you'll see what it's good at, how much ...
- [Modèles de décision GitHub Copilot : ce qu’ils sont et comment les utiliser dans le SDK et le CLI](https://news.google.com/rss/articles/CBMimwFBVV95cUxPUkRKdmU1VF9mT0g0eFlhbmgxbTdVYVl6U0V6aHJ0bGR0RGVMS2R2bER0QUZZR2xuWl9Ja2dQTnNxckN6eFdWeHNZaGlTMzFLbU04eEF1c2R0ZTVEY1duRlVSd1BRLUVmR2U2TjJ3N3dGb2JYS0ZmaHJfblgyUENXODhGdXIyOW9BQVdGQ0lNRGZQVWJqcTl1YWNtbw?oc=5) — *OpenTools*, 14/12 13:20 · **7/10** (Explication technique des modèles décisionnels de GitHub Copilot.)
  *Titre original : GitHub Copilot decision models: what they are and how to use them in the SDK and CLI*
- [GitHub Copilot ajoute les modèles de décision : 32 questions par appel](https://news.google.com/rss/articles/CBMijgFBVV95cUxQbTdrU181dnZ0LVB6VEJhZXd5VHJyVDhYc3VfaEg5UWw4RVZQcmZwMlBYWDZORU9PTEhaZDVlejQ3cWpMOU85TnR0UTVOSUk0Y0toNHRLSC1CMlBiNGhCSjF2dzhQd3R2ZlBjU3czdnFZX0tsOUd5bURMZ0JBMm1vd19mcVoydUNOSXdPRlhn?oc=5) — *FourWeekMBA*, 14/12 12:27 · **7/10** (Analyse fonctionnelle des nouveaux modèles de décision Copilot.)
  *Titre original : GitHub Copilot Adds Decision Models: 32 Questions per Call*
- [ONLYOFFICE Agent Skills : enseigner aux agents IA à s’appuyer sur ses SDK](https://news.google.com/rss/articles/CBMiaEFVX3lxTE9Ia0VhVkVCSFRfTGFTMnNlOUlZTTFZbzZ0eFdVRTJ1OFFuaWFlZUtsZFdnSE5BcUI4UmRlZk00OGhCZ2JaT1hUc2xoX0lXc1VoRklMMEpCN0xxRnJVRUo4c2FpbGVSb3J2?oc=5) — *Techaeris*, 14/12 14:12 · **6/10** (Intégration d'agents IA dans l'écosystème SDK d'ONLYOFFICE.)
  *Titre original : ONLYOFFICE Agent Skills Teach AI Agents to Build on Its SDKs*
- [Le nouvel agent de codage de Booz Allen commence par une conversation, pas par une invite](https://devops.com/booz-allens-new-coding-agent-starts-with-a-conversation-not-a-prompt) — *DevOps.com*, 14/12 10:52 · **6/10** (Nouvelle approche conversationnelle pour un agent de codage.)
  *Titre original : Booz Allen’s New Coding Agent Starts With a Conversation, Not a Prompt*
  > Not necessarily. Booz Allen envisages developers spending less time writing code and more time defining architecture, reviewing plans and supervising AI agents. Human oversight, security testing and code review remain important.
- [AWS ajoute Aurora, Athena et des outils de contexte pour les agents](https://itbrief.com.au/story/aws-adds-aurora-athena-context-tools-for-agents) — *IT Brief Australia*, 14/12 10:15 · **6/10** (Extensions AWS utiles pour les développeurs d'agents IA.)
  *Titre original : AWS adds Aurora, Athena & Context tools for agents*
  > The new features could cut query costs and reduce errors for AI agents handling databases, analytics and company-specific rules.
- [Claude Code se classe #2 sur Open VSX parmi 25 019, 4,8 fois plus populaire que Codex d’OpenAI](https://news.google.com/rss/articles/CBMijAFBVV95cUxNM2xNUi1IWExmeGlfdHpSM1ZGZEFrVVQ2WERjSTY1RlI3OHU0ZUYySEpmeVg3YXg2Q3JkQXdGLUlMa29JU3RselByaEV4QUhtdVY1TDRCVEo3SVBOMFNVMVFuWmJNUVkwRUQxakwtc0ZvMmppSDJiZldaQnJJeDR6bVEzX0wybUZJOXh6ag?oc=5) — *FourWeekMBA*, 14/12 10:14 · **6/10** (Comparatif de popularité et performance entre outils d'IA.)
  *Titre original : Claude Code Is #2 of 25,019 on Open VSX, 4.8x OpenAI’s Codex*
- [Concevoir des interfaces qui mêlent chat et interface graphique](https://www.infoworld.com/article/4259440/weaving-interfaces-that-blend-chat-and-gui.html) — *InfoWorld*, 14/12 10:01 · **6/10** (Réflexion pertinente sur l'UX des interfaces hybrides IA/GUI.)
  *Titre original : Weaving interfaces that blend chat and GUI*
  > In “ Screencasting in the AI era ” I described Bram Studio as an example of what Eric von Hippel’s book Democratizing Innovation calls a user innovation toolkit . Bram Studio has since evolved into a podcast editor as well as a screencast editor. Its method for attaching annotations to transcripts i
- [Scraping de ChatGPT, Gemini et Google AI Mode en production : 30 jours de taux de succès](https://hackernoon.com/scraping-chatgpt-gemini-and-google-ai-mode-in-production-30-days-of-success-rates?source=rss) — *HackerNoon*, 14/12 09:44 · **6/10** (Retour d'expérience concret sur le scraping d'API IA.)
  *Titre original : Scraping ChatGPT, Gemini and Google AI Mode in Production: 30 Days of Success Rates*
  > Compare Bright Data, Oxylabs, and cloro across ChatGPT, Gemini, and Google AI Mode using 30 days of success rates, latency, and failure data.
- [shot‑scraper vidéo, pour aider les agents à créer des vidéos de leur travail (Datasette Advent Day 13)](https://simonwillison.net/2026/Dec/13/shot-scraper-video/) — *Simon Willison*, 14/12 00:45 · **6/10** (Outil pratique facilitant la documentation vidéo pour les agents.)
  *Titre original : shot-scraper video, to help agents make videos of their work (Datasette Advent Day 13)*
  > shot-scraper video, to help agents make videos of their work (Datasette Advent Day 13) Earlier this year I added the shot-scraper video command to my shot-scraper CLI tool for taking screenshots and interacting with web pages from the terminal. shot-scraper video uses a YAML format to describe a seq
- [Le responsable de Codex chez OpenAI montre à xQc comment déployer jusqu’à 128 agents IA sur son jeu](https://news.google.com/rss/articles/CBMiqAFBVV95cUxPSS1WX1JmMGhwdEJfWjVPVWZmS2dUWkc2blhrbWtUU1hSaS1ORUFReVZlSnFreE1vcXFfQmJDcmU4UFloNnc5VHg4YjA5TGJ2UTVKdXUtRG9mMFB4enowZDBVX1hvMjBicjVpN3VUSW5QenZ3UldrQURONU5TemtiUHBaZWpiOGUxejQ0MDRVcUxaTUxwUm9lcW43UDRfRFlRWHdvSUtnOUk?oc=5) — *CryptoSlate*, 14/12 13:30 · **5/10** (Démonstration intéressante des capacités d'agents IA sur Codex.)
  *Titre original : OpenAI’s Codex chief shows xQc how to put up to 128 AI agents to work on his game*
- [Gérer les instructions perdues dans les agents d’entreprise](https://www.infoworld.com/article/4259879/handling-lost-instructions-in-business-agents.html) — *InfoWorld*, 14/12 10:01 · **5/10** (Conseils pratiques pour la robustesse des agents commerciaux.)
  *Titre original : Handling lost instructions in business agents*
  > Business AI agents have a risk of “forgetting” instructions — they sometimes fail to follow the steps required to achieve their task. A requirement defined in the agent might disappear from its memory, remain available but unused, or be ignored in favor of a conflicting instruction. These lost instr
- [Vos données sont‑elles prêtes pour les agents autonomes ?](https://www.infoworld.com/article/4259937/is-your-data-ready-for-autonomous-agents.html) — *InfoWorld*, 14/12 10:00 · **5/10** (Guide de préparation des données pour les futurs agents autonomes.)
  *Titre original : Is your data ready for autonomous agents?*
  > AI is changing how companies need to think about their data. The enterprise is transitioning from humans running queries to hundreds of times more AI agents interacting with data themselves. This explosion of agents can’t be supported by adding ten times as many data engineers. Fortunately AI is now
- [Salesforce et OpenAI dévoilent ChatGPTforce pour les entreprises](https://itbrief.com.au/story/salesforce-openai-launch-chatgptforce-for-business) — *IT Brief Australia*, 14/12 09:30 · **5/10** (Partenariat commercial axé sur l'intégration CRM et IA.)
  *Titre original : Salesforce & OpenAI launch ChatGPTforce for business*
  > Customers can now query Salesforce data in ChatGPT, as the new plugin lets sales and marketing teams act on live pipelines and approvals.
- [Comment créer un projet Headless Hostinger avec votre outil de codage IA](https://news.google.com/rss/articles/CBMipAFBVV95cUxPVzdXb3JJTXpjV25sb2hVNHNlbVZOVVVpdUNzVl9UYW9pczRvZUVXVzhJSzNuZUlURURlRVR4bmQ1eTBqTWNjcTdST2Nadzl3NU9UM3p2bFRxUEU0aG1UbGdNUTFlQlV6REl1SXJya2JSSEtsMkRueGg2QW9oTUFrNnVhTEVPV3h6a1NLTHpGTV9ibWtPWV9NRTBnYTl2c2FmMm10Tg?oc=5) — *Hostinger*, 14/12 05:27 · **5/10** (Tutoriel pratique pour un projet headless avec IA.)
  *Titre original : How to create a Hostinger Headless project with your AI coding tool*
- [Sellbird : agent d’e‑mail à froid open‑source, coûts et risques](https://news.google.com/rss/articles/CBMiswFBVV95cUxNcnVMMU5oQ2lwOEptbTkzZ3RvZFZnVnBnR196LXYtcVJyci04OE1hYjZQTWpxWTQyLUtNZGZTWDBFcGZGdXR0Tk9CQ0xzWHdieEdtcDhCb0ZrOVNyb09sbHdFaVFfckJPZEtSRmtzWUQtMWJveTl0anYwaFJBQmlHRHFvVWNXSndiQll4djk4Q0paVXV2aWVMV3BUblRkTW9JTElBdm5aT3RqX2JTUHdUNjAwTQ?oc=5) — *explainx.ai*, 14/12 01:00 · **4/10** (Outil spécifique d'emailing, cas d'usage assez restreint.)
  *Titre original : Sellbird: Open-Source Cold Email Agent, Cost and Risks*

## Vulnérabilités et menaces ciblant les outils IA (4)

Le secteur fait face à une série d’attaques : exploitation du bug Vite pour voler des identifiants d’outils IA (27, 40, 41, 52, 57, 67, 77), le ver AI Hulud qui transforme les fichiers de configuration en chevaux de Troie (29, 59, 61), et d’autres campagnes de phishing contre les agents de codage.

- [Des hackers exploitent une vulnérabilité de Vite pour voler les identifiants des outils de codage IA](https://news.google.com/rss/articles/CBMiqwFBVV95cUxNRmFUaDJKa2JfSG5CeHNRLV9Xa0hCWFlQTzNBSFFYWk1oSDJFR0d3ZGhoR2hWYnRFR05fb3Itcl9IeExQemdMWC1XUkdQXy1ucTBiWFRVd0tOLWY0VW1nNE13bnBLNnFXWlhHR0JVaFNPaVJRaWc0UDBGMmlxd3lJeVZaZHl1LTVvQktObFNwNERfam5JMm9OSHYzdlFsVVczZkViZUU3NnZ1YnM?oc=5) — *NewsBytes*, 14/12 13:35 · **9/10** (Exploitation de vulnérabilité Vite, risque immédiat pour les développeurs.)
  *Titre original : Hackers exploit Vite vulnerability to steal AI coding logins*
- [Faille critique de Vite exploitée pour voler les identifiants de codage IA alors que la date limite du correctif fédéral approche](https://news.google.com/rss/articles/CBMizAFBVV95cUxQT0MtUEJiSVMyVGw4dmFUZ01OQmVTZThwTHhDSDM4d045QkhHUjJ1OF85QndSQlktS2tnc01hbk5xcEJIaFd1NkRHdjFIT2d2X0hWOXp2UmNLOXJNQUx5N2pEeXlZX0JReDFXRHhxZjhoMWF4cFhldDRobUMwdGp5Y2pqbmlFaks0MmthMVlOWWNyZDhMYlZqbGtrbktZX1VNQ2pyUkVXVEZfSDZpWFJUM3h6NkZlUkgtLWppcnFBMkx2cHJHSEpoTUZrU1M?oc=5) — *InternetNews*, 14/12 11:09 · **9/10** (Urgence concernant le patch de la faille Vite sur les outils IA.)
  *Titre original : Critical Vite Flaw Exploited to Steal AI Coding Credentials as Federal Patch Deadline Arrives*
- [Des attaquants exploitent une faille Vite pour installer une porte dérobée ciblant Claude Code et Codex](https://news.lavx.hu/article/attackers-exploit-vite-flaw-to-plant-backdoor-targeting-claude-code-and-codex) — *news.lavx.hu*, 14/12 10:30 · **9/10** (Menace de sécurité confirmée par plusieurs sources sérieuses.)
  *Titre original : Attackers Exploit Vite Flaw to Plant Backdoor Targeting Claude Code and Codex*
  > Threat actors are exploiting CVE-2026-140097, a critical Vite improper escaping flaw, to plant a backdoor in network-reachable dev servers that steals credentials for AI coding tools and escalates to root. CISA added the flaw to its KEV catalog with a Dec. 14 remediation deadline for federal agencie
- [Des attaquants exploitent une faille critique de Vite pour installer une porte dérobée ciblant Claude Code et Codex](https://news.google.com/rss/articles/CBMigwFBVV95cUxQQVlqTUlacnNyUmJ4dGV5VEN6bGRldGV4TmZLQUZreUJMTHREUGlYaEJMNV82Nzg0eUZBWGlwUU9vLUVjYm1Od0FDejQ5WkdQWno4Q1ZLMjZ3Q2M3dl9BblRVWmlhQnhpM2JXZ0FBQk85OHZzRjluMVVjbmZ6WTB4U2lCMA?oc=5) — *The Hacker News*, 14/12 08:57 · **9/10** (Alerte de sécurité prioritaire sur la faille Vite et Claude Code.)
  *Titre original : Attackers Exploit Critical Vite Bug to Plant Backdoor Targeting Claude Code and Codex*

## Optimisation d’infrastructure et hardware (2)

Des solutions techniques visent à réduire les coûts d’entraînement et à améliorer la scalabilité : VRAMShare permet le partage de mémoire entre GPU Nvidia et AMD (37), les puces AI custom de Broadcom (56), et l’extension distribuée de DuckDB (94).

- [VRAMShare réduit de 20 % l’entraînement IA en permettant aux GPU Nvidia et AMD de partager la VRAM directement](https://news.lavx.hu/article/vramshare-cuts-ai-training-20-by-letting-nvidia-and-amd-gpus-share-vram-directly) — *news.lavx.hu*, 14/12 13:02 · **8/10** (Optimisation matérielle notable réduisant le coût de l'entraînement IA.)
  *Titre original : VRAMShare cuts AI training 20% by letting Nvidia and AMD GPUs share VRAM directly*
  > Kamil Skowron's open-source VRAMShare lets separate Nvidia and AMD GPUs share VRAM directly inside one Linux PC, skipping system RAM. An RTX 3080 and Radeon RX 6800 XT trained a PyTorch model about 20% faster than routing both directions through RAM.
- [Les puces IA sur mesure pourraient apprendre aux clients de Broadcom à s’en passer](https://www.theregister.com/columnists/2026/12/14/custom-ai-chips-could-teach-broadcoms-customers-to-cut-it-out/5316068) — *The Register*, 14/12 10:31 · **4/10** (Analyse sur les puces personnalisées, sujet un peu éloigné.)
  *Titre original : Custom AI chips could teach Broadcom's customers to cut it out*
  > AI does Apple better than Apple does AI

## Plateformes SaaS et extensions AI (1)

De nouveaux services et extensions voient le jour pour exploiter les modèles IA : ONLYOFFICE SDK (18), AWS Aurora/Athena/Context tools (62), Salesforce & OpenAI ChatGPTforce (71), Studocu AI tutor (70), ainsi que des produits grand public comme Google Antigravity (93) et Filament (104).

- [Studocu lance Ace, un tuteur IA gratuit pour les étudiants](https://itbrief.com.au/story/studocu-launches-free-ai-tutor-ace-for-students) — *IT Brief Australia*, 14/12 09:37 · **4/10** (Outil éducatif spécifique, portée limitée pour le développement.)
  *Titre original : Studocu launches free AI tutor Ace for students*
  > Students can now get course-specific revision help at any hour, as the Amsterdam-based platform says its new tutor avoids generic chatbot shortcuts.

## Autres articles (10)

- [OpenAI Codex exécute désormais GPT‑6.3 Astra sur AWS et Google Cloud](https://news.google.com/rss/articles/CBMikAFBVV95cUxQdUcwaU4wS3hQa01GQlJKOXVSWEhEWlV6ODUtS1ZrRnF2dlFvRWZSZDNPUUpPQndqQzBDV0ZMQ1dYT3J2aVVJUGp4QVpfMjFfOUxpQWNyNkVxb01Wa3R4bC12TER3M3pVeFlhVnFENjUxSjkybUIyN1VsUmx3M3ZaTDN5VDdubVVwMXQtdkpGMG8?oc=5) — *FourWeekMBA*, 14/12 11:56 · **8/10** (Déploiement à grande échelle de GPT-6.3 Astra sur le cloud.)
  *Titre original : OpenAI Codex Now Runs GPT-6.3 Astra on AWS and Google Cloud*
- [Qwen-Image-2.1 : ce qui mesure sa vitesse de génération](https://www.neoteo.com/es/qwen-image-21-que-mide-su-velocidad-de-generacion) — *NeoTeo*, 14/12 14:58 · **7/10** (Analyse technique pertinente sur les performances de Qwen-Image-2.1.)
  *Titre original : Qwen-Image-2.1: qué mide su velocidad de generación*
  > El paper de Qwen-Image-2.1 compara tres modos de atención al generar una imagen de 1024 × 1024 con ocho referencias, 40 pasos y una NVIDIA H800.
- [Le plugin Microsoft Foundry est désormais disponible en général dans GitHub Copilot](https://windowsreport.com/microsoft-foundry-plugin-is-now-generally-available-in-github-copilot/) — *Windows Report*, 14/12 10:28 · **7/10** (Disponibilité générale du plugin Microsoft Foundry pour Copilot.)
  *Titre original : Microsoft Foundry plugin is now generally available in GitHub Copilot*
  > Microsoft Foundry plugin is now generally available in GitHub Copilot to bring agent templates, testing, deployment, and project tools.
- [DEPTRUM Nova cible le goulot d’étranglement des données IA incarnées avec un dispositif portable à 10 caméras](https://news.lavx.hu/article/deptrum-nova-targets-embodied-ai-data-bottleneck-with-10-camera-wearable-rig) — *news.lavx.hu*, 14/12 09:17 · **7/10** (Innovation matérielle pour résoudre le bottleneck des données IA.)
  *Titre original : DEPTRUM Nova targets embodied AI data bottleneck with 10-camera wearable rig*
  > DEPTRUM's Nova wearable captures synchronized RGB, depth, and head-hand trajectory data for embodied AI training. The company says the 10-camera rig matches its Libra 3000 robot optics and reaches 5 mm trajectory accuracy.
- [Transformer le savoir de l’entreprise en avantage IA grâce à une couche d’expertise à 5 niveaux](https://towardsdatascience.com/turn-company-knowledge-into-an-ai-advantage-with-a-5-level-expertise-layer/) — *Towards Data Science*, 14/12 13:00 · **6/10** (Méthodologie utile pour structurer l'expertise IA en entreprise.)
  *Titre original : Turn Company Knowledge Into an AI Advantage With a 5-Level Expertise Layer*
  > From documents to recorded judgment calls, five levels of company expertise built in three phases (encode, align, and compound), with a metric for each. The post Turn Company Knowledge Into an AI Advantage With a 5-Level Expertise Layer appeared first on Towards Data Science .
- [Top 20 des modèles d’IA les plus performants en décembre 2026](https://www.blogdumoderateur.com/top-20-modeles-ia-performants-decembre-2026/) — *Blog du Modérateur*, 14/12 11:15 · **6/10** (Classement utile des modèles les plus performants fin 2026.)
  *Titre original : Top 20 des modèles d’IA les plus performants en décembre 2026*
  > Google garde le podium du classement Arena avec Gemini 4 Carbon. Anthropic place neuf modèles dans le top 20 et prend la tête de l'IA agentique avec Claude Fable 5.2.
- [Comparer les versions de politiques bancaires : 5 outils IA pour résumer les changements](https://dev.to/anwkjfh/comparing-bank-policy-versions-5-ai-tools-for-change-summaries-k1b) — *dev.to*, 14/12 14:49 · **5/10** (Comparatif pratique pour l'utilisation d'outils d'IA en entreprise.)
  *Titre original : Comparing Bank Policy Versions: 5 AI Tools for Change Summaries*
  > Comparing Bank Policy Versions: 5 AI Tools for Change Summaries When a bank updates its policies, reviewers need to know more than which document changed. They need a dependable comparison of obligations, thresholds, approval rules, exceptions, controls, and enforcement dates across the current and 
- [Comparer les exécutions de simulation et générer des graphiques à partir des résultats : 5 outils IA pour 2026](https://dev.to/jkl123/compare-simulation-runs-and-generate-charts-from-the-results-5-ai-tools-for-2026-3h34) — *dev.to*, 14/12 14:49 · **5/10** (Guide utile sur les outils d'IA appliqués aux simulations.)
  *Titre original : Compare Simulation Runs and Generate Charts From the Results: 5 AI Tools for 2026*
  > Compare Simulation Runs and Generate Charts From the Results: 5 AI Tools for 2026 Comparing simulation runs becomes much easier when the analysis tool can load multiple result sets, identify meaningful differences, and turn those differences into charts. The right choice depends on where your simula
- [Alternatives à Claude Code en 2026 : 9 options et le plan que vous payez déjà](https://news.google.com/rss/articles/CBMiWEFVX3lxTE1YRi1zbjRteEQ2cV9USklzRFp3bWV3bmZJZTdWYlkxTng4Mk1meVdNZHZWbDhRNHNxZUtwdGUwZV83MmJiYXNCdjA1YmEyakhQUmtEOHFjdDQ?oc=5) — *Fello AI*, 14/12 10:45 · **5/10** (Liste comparative utile pour remplacer Claude Code.)
  *Titre original : Claude Code Alternatives in 2026: 9 Options and the Plan You Already Pay For*
- [Plan d’équipe Claude : coût par siège, limites, accès admin et gestion des données](https://news.google.com/rss/articles/CBMiTkFVX3lxTE1uUlJWWHdqMHBlUDZtR3BJakxHNkdLM0xIMXBBd09fUTdMQklId2FNUjA5WXBtbldMb3p1QU83V1pHbEtqWFJaZVFBSkFxQQ?oc=5) — *Fello AI*, 14/12 07:06 · **5/10** (Informations tarifaires et administratives sur les plans Claude.)
  *Titre original : Claude Team Plan: Cost per Seat, Limits, Admin Access and Your Data*

## Vidéos à regarder (10)

- [How to Use Cline AI Coding Agent in VS Code Free 2027](https://www.youtube.com/watch?v=s9npaYx7FM4) — *Coding with Sudhir*, 14/12 14:45
  > Tutoriel pas à pas montrant comment installer et utiliser gratuitement l'agent de codage Cline AI dans VS Code.
- [Claude vs Codex | Which Boat Looks More Real?](https://www.youtube.com/watch?v=5I44i0UW17g) — *CodeWithMuh | AI Automations*, 14/12 14:45
  > Comparaison entre Claude et Codex où chaque IA génère du JavaScript pour animer un ferry en pleine tempête.
- [The Tools Your AI Agent Is Missing](https://www.youtube.com/watch?v=tDVljYd-1Ag) — *Tech With Tim*, 14/12 13:00
  > Analyse des outils manquants qui limitent les capacités des agents IA, avec des exemples concrets d'extensions utiles.
- [This AI Coding Agent Silently Rewrote Production Code](https://www.youtube.com/watch?v=1M590Ed9HVU) — *tutorialsEU*, 14/12 12:13
  > Démonstration d'un agent de codage IA qui a réécrit silencieusement du code de production, avec tous les tests qui passent.
- [Ranking AI Coding Tools 2026: Claude Code vs Cursor vs Replit vs NonBioS #shorts](https://www.youtube.com/watch?v=Si1Z2_cTq0Y) — *NonBioS*, 14/12 10:26
  > Classement des principaux outils de codage IA en 2026, du S tier au D tier, incluant Claude Code, Codex, Cursor, NonBioS et Replit.
- [Google blocked AI agents from calling Gmail directly](https://www.youtube.com/watch?v=VvdgF1l1f4I) — *Liam Cook AI*, 14/12 10:00
  > Annonce du blocage par Google de l'accès direct des agents IA à l'API Gmail, avec les nouvelles conditions d'utilisation.
- [Four AI Agents That Run a Small Business #Shorts](https://www.youtube.com/watch?v=VUcJMDXqka4) — *Gennoor Tech*, 14/12 09:06
  > Présentation de quatre agents IA déployés sur Microsoft Foundry pour gérer les tâches quotidiennes d'une petite entreprise.
- [Take your AI agent's context with you](https://www.youtube.com/watch?v=4Y0bMLSpsZc) — *Global AI Community*, 14/12 09:00
  > Discussion sur la difficulté de transférer le contexte appris d'un agent IA d'un outil à un autre et les solutions possibles.
- [Can a Free AI Coding Setup Beat Claude Code? 9 Setups Tested](https://www.youtube.com/watch?v=vPbyRvSiUGA) — *AI With Aslam Speaks*, 14/12 03:30
  > Évaluation de neuf configurations d'IA de codage gratuites face à Claude Code, avec tests sur cinq tâches de programmation.
- [Claude Code Voice Dictation: Talk Instead of Typing (Power Moves 30)](https://www.youtube.com/watch?v=7pazSlkwdIM) — *learnaiin60seconds*, 14/12 00:14
  > Démo de la dictée vocale dans Claude Code, permettant de parler plutôt que de taper les prompts.

## Podcasts à écouter (10)

- [The Reliability Frontier of Human Ownership in Vibe Coding — From Specification to Accountability and Auditability](https://podcasts.apple.com/us/podcast/the-reliability-frontier-of-human-ownership-in/id6845316098?i=1000807437465&uo=4) — *The Vibe Coding Podcast: AI-Assisted Coding, Prompt Engineering, Programming & Artificial Intelligence App Development*, 14/12 14:54
  > Analyse la frontière de fiabilité lorsqu'un LLM écrit du code, en abordant limites de contexte, conception de prompts sécurisés, tests, traçabilité et intégration CI.
- [How Vibe Coding Reframes Pair Programming—From Co‑Coding to Human‑Plus‑AI Collaboration](https://podcasts.apple.com/us/podcast/how-vibe-coding-reframes-pair-programming-from-co-coding/id6845316098?i=1000807436574&uo=4) — *The Vibe Coding Podcast: AI-Assisted Coding, Prompt Engineering, Programming & Artificial Intelligence App Development*, 14/12 14:46
  > Explore comment le modèle Vibe Coding transforme le pair‑programming en une collaboration humain‑plus‑IA, en soulignant les gains de prototypage rapide et les risques d’API hallucinated.
- [Pi to Pi: Two-Way Agent Orchestration with the Pi Coding Agent](https://podcasts.apple.com/us/podcast/pi-to-pi-two-way-agent-orchestration-with-the-pi-coding-agent/id6826126224?i=1000798241889&uo=4) — *IndyDevDan: Building With AI Coding Agents*, 14/12 14:37
  > Présente l’orchestration bidirectionnelle entre deux agents de codage Pi, démontrant la coopération entre agents IA pour générer et réviser du code.
- [Hugging Face LLMs with SageMaker + RAG with Pinecone](https://podcasts.apple.com/us/podcast/hugging-face-llms-with-sagemaker-rag-with-pinecone/id6826123216?i=1000801234266&uo=4) — *James Briggs: Building AI Apps and Agents*, 14/12 14:37
  > Montre l’intégration de modèles LLM de Hugging Face avec SageMaker, RAG et Pinecone pour créer des applications IA performantes.
- [Daily AI briefing · Dec 14, 2026](https://podcasts.apple.com/us/podcast/daily-ai-briefing-dec-14-2026/id6828679411?i=1000807436486&uo=4) — *Jadid for Engineers: Daily AI Briefing*, 14/12 14:00
  > Décrit une attaque où des agents de codage sont compromis via le serveur de développement Vite avant même la publication d’une CVE, soulignant les risques de sécurité des agents IA.
- [Mapping the Work Before Building with AI Agents — Structuring Inputs, Outputs, and Decision Logic for Agentic AI](https://podcasts.apple.com/us/podcast/mapping-the-work-before-building-with-ai/id6846525037?i=1000807403786&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 14/12 11:02
  > Explique comment structurer les entrées, sorties et logique décisionnelle avant de bâtir un agent IA, en insistant sur l’inventaire des sources de données et les chaînes de preuves.
- [Preventing Conflicting Guidance in Customer Support — A Deep Dive into Mapping Ownership of Agentic AI, AI Agents, Business, and Artificial Intelligence for Service Firms](https://podcasts.apple.com/us/podcast/preventing-conflicting-guidance-in-customer-support/id6846779639?i=1000807399466&uo=4) — *The Agentic AI for Business Podcast: AI Agents, Business Automation, Autonomous Workflows, Multi-Agent Systems, Enterprise AI*, 14/12 10:57
  > Analyse la prévention des guidances conflictuelles dans le support client en cartographiant la propriété et la responsabilité des agents IA au sein des services.
- [From Infinite Drafts to Integrated Campaigns — How AI Agents Orchestrate Content Creation Beyond Writing, Powered by Agentic AI](https://podcasts.apple.com/us/podcast/from-infinite-drafts-to-integrated-campaigns-how-ai/id6846525037?i=1000807391733&uo=4) — *The AI Agents Podcast: Agentic AI, Autonomous Agents, Multi-Agent Systems, Large Language Models, Workflow Automation, and Co*, 14/12 09:24
  > Décrit le flux complet de création de contenu marketing orchestré par des agents IA, depuis la rédaction jusqu’à la planification, la conformité et l’écoute sociale.
- [Governance of AI Agents — Agentic AI and Artificial Intelligence in Business — Mapping Owners, Accountability and Risk](https://podcasts.apple.com/us/podcast/governance-of-ai-agents-agentic-ai-and/id6846779639?i=1000807390571&uo=4) — *The Agentic AI for Business Podcast: AI Agents, Business Automation, Autonomous Workflows, Multi-Agent Systems, Enterprise AI*, 14/12 09:18
  > Présente un cadre de gouvernance des agents IA en entreprise, combinant directives NIST/EU AI Act et tableaux de bord d’audit pour gérer risques et responsabilité.
- [The Christmas Callback Test | A 20-Minute Promise With Only 13 Minutes Left](https://podcasts.apple.com/us/podcast/the-christmas-callback-test-a-20-minute-promise-with/id1809760056?i=1000807186108&uo=4) — *The Agentic AI Podcast*, 14/12 00:00
  > Test de 20 minutes d’un agent vocal IA dans des scénarios de service client pendant les fêtes, illustrant les limites et capacités d’un agent conversationnel en conditions réelles.

## Écartés comme hors sujet (43)

- [Zotero-mcp-server release hijacked to deliver malware for Windows and macOS](https://cryptobriefing.com/zotero-mcp-server-release-hijacked-malware/) — *Crypto Briefing*, 14/12 14:57
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Dati personali nell’AI: come prevenire la condivisione involontaria di informazioni riservate](https://www.01net.it/ai-dati-personali-cisco-pii-scanner/) — *01net*, 14/12 14:53
  > L’impiego dell’AI generativa e degli agenti nei processi aziendali moltiplica le occasioni di trasmissione involontaria di dati personali. Cisco rilascia PII Scanner, un modello open weights progettato per identificare queste informazioni prima che vengano trasmesse ai sistemi di AI. L'articolo Dati
- [Exascale signs $59 million in three-year AI computing deals with Fluxion](https://superpowerdaily.com/posts/exascale-signs-59-million-in-three-year-ai-computing-deals-with-fluxion) — *Superpower Daily*, 14/12 14:50
  > The agreements cover 416 Nvidia B300 GPUs in U.S. data centers. Service is expected to start in two stages, beginning around year-end.
- [Someone else's will: sleeper agents in open weights and the supply chain nobody audits](https://dev.to/dm_maslennikov/someone-elses-will-sleeper-agents-in-open-weights-and-the-supply-chain-nobody-audits-5ah9) — *dev.to*, 14/12 14:49
  > In my last article I wrote about the abliterated GLM-5.3: a capable open model whose refusals were stripped out within days of release. That was a model with its conscience removed. This one is about the opposite. A model with something added. A model that behaves perfectly, passes every test, helps
- [The conscience of a model is one direction wide](https://dev.to/dm_maslennikov/the-conscience-of-a-model-is-one-direction-wide-3f2d) — *dev.to*, 14/12 14:49
  > Z.ai did something almost no lab does. It launched GLM-5.3 and kept the weights back. The company said the model was the strongest it had ever built at finding software vulnerabilities, and that it needed two more weeks of security testing and hardening before anyone could download it. Two weeks of 
- [OpenAI, Anthropic AI models reportedly find cryptography weaknesses](https://cryptobriefing.com/openai-anthropic-ai-models-reportedly-find-cryptography-weaknesses/) — *Crypto Briefing*, 14/12 14:45
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [La caída de Azure Storage expuso el riesgo de una dependencia compartida](https://www.neoteo.com/es/la-caida-de-azure-storage-expuso-el-riesgo-de-una-dependencia-compartida) — *NeoTeo*, 14/12 14:44
  > Microsoft relacionó la caída de Azure Storage con fallos de Host Agent e indicios de corrupción de memoria; la causa concreta seguía bajo investigación.
- [Goldman Sachs initiates Anthropic coverage with Buy rating and $164 target](https://cryptobriefing.com/goldman-sachs-anthropic-buy-rating/) — *Crypto Briefing*, 14/12 14:37
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Goldman Sachs survey finds hedge funds use AI for efficiency, not returns](https://cryptobriefing.com/goldman-sachs-hedge-funds-ai-efficiency-survey/) — *Crypto Briefing*, 14/12 14:36
  > Read this story on Crypto Briefing . Summaries, ticker tags and the full news feed are in the Crypto Briefing News API, with a free key: cryptobriefing.com/api
- [Applied Digital Prices $1.49 Billion in Notes for Louisiana AI Center](https://www.tokenpost.com/news/technology/74560) — *TOKENPOST*, 14/12 14:19
  > The 8.5% senior secured notes will finance a 150-megawatt facility leased by a Meta subsidiary in Boyce, Louisiana.
- [AI heart-motion analysis reveals genetic links missed by standard scan measures](https://superpowerdaily.com/posts/ai-heart-motion-analysis-reveals-genetic-links-missed-by-standard-scan-measures) — *Superpower Daily*, 14/12 13:54
  > The study analyzed MRI scans from 78,113 people. Its findings connect movement patterns with genetics and future cardiovascular risk—not a proven improvement in patient care.
- [Paul Soliman Outlines BYC Ventures' 2027 AI, Quantum-Security Roadmap](https://www.tokenpost.com/news/technology/74552) — *TOKENPOST*, 14/12 13:50
  > The BYC Ventures CEO said the company is expanding enterprise blockchain and AI deployments, exploring sovereign hardware and accelerating quantum-safe work with CeQureX.
- [Model Context Protocol Market to Reach USD 28.46 Billion by 2035](https://news.google.com/rss/articles/CBMiogFBVV95cUxOM01RLVA5VTQzT1ZOV2xiWVZJYjYwZFFBTzAwOWk4TFpPRkFsR2lYLWtwNzFPd05YMG83UnNPQ1g1UFpYM2l2ZmpqRHdnVEtkR1JIYVF6NlVrdXVNSl83SXlVWHFkSVNPcm5oZ0JGZ3RyNXItcGtnS1VfVE53YUU0eUZwWVg0VDBiWF9oU1JNd19CYUdUREdudG5qQXRDT0JCblE?oc=5) — *openPR.com*, 14/12 13:47
- [AI data buyers target bankruptcy estates with offers for workers’ records, Ars finds](https://superpowerdaily.com/posts/ai-data-buyers-target-bankruptcy-estates-with-offers-for-workers-records-ars-finds) — *Superpower Daily*, 14/12 13:44
  > Solicitations offer nonexclusive deals for entire workplace archives. Google’s Spirit Airlines purchase shows how privacy questions can persist after court approval.
- [Rio Tinto commits to $4 billion in extra copper spending, citing data-center demand](https://superpowerdaily.com/posts/rio-tinto-commits-to-4-billion-in-extra-copper-spending-citing-data-center-demand) — *Superpower Daily*, 14/12 13:37
  > The miner expects Mongolia’s Oyu Tolgoi mine to lead its production growth in 2027. Its demand case looks beyond the current retreat in AI stocks.
- [HyperExcel Raises Bertha AI Inference Card Price to Up to $7,500](https://www.tokenpost.com/news/technology/74544) — *TOKENPOST*, 14/12 13:26
  > The first-generation PCIe card is expected to enter formal mass production in the second half of 2027, with a target of 1,000 cards per month.
- [Radio ga ga replaces screens with analog dials and e-ink display for AI audio](https://www.designboom.com/technology/radio-ga-ga-smartphone-screens-analog-dials-e-ink-display-ai-audio/) — *Hacker News*, 14/12 13:20
  > Article URL: https://www.designboom.com/technology/radio-ga-ga-smartphone-screens-analog-dials-e-ink-display-ai-audio/ Comments URL: https://news.ycombinator.com/item?id=50888828 Points: 17 # Comments: 13
- [Omdia: Global Semiconductor Revenue Forecast to Reach $1.9 Trillion in 2026](https://www.01net.it/omdia-global-semiconductor-revenue-forecast-to-reach-1-9-trillion-in-2026/) — *01net*, 14/12 13:17
  > LONDON--(BUSINESS WIRE)--#AI--Global semiconductor revenue is forecast to reach $1.9 trillion in 2026, according to new research from Omdia. The market reached another record high in 3Q26, rising nearly 19% quarter-over-quarter (QoQ) to hit $521.2 bill... L'articolo Omdia: Global Semiconductor Reven
- [Sangfor aStor All Flash, lo storage per l’AI dai dataset alla memoria delle GPU](https://www.01net.it/sangfor-astor-all-flash-storage-ai-hpc/) — *01net*, 14/12 12:59
  > Con la release 5.3.2R1, Sangfor rinnova l’object storage con accesso diretto alla memoria delle GPU, ricerca vettoriale nativa e versioning dei dataset in stile Git. L'articolo Sangfor aStor All Flash, lo storage per l’AI dai dataset alla memoria delle GPU è un contenuto originale di 01net .
- [Meng Li (@aidisruption)](https://news.google.com/rss/articles/CBMiYEFVX3lxTE53dnFPa2NLWUt2cFJMVVhCODJZV0xmZzNTMGhsM2dHQzRQVTVGdm54bkNadEZvSDhzRWdndU9sOVpCNy15a3NKSXBldEJaTWNTUW9ZZFBLWFJnS1Bod1cxRg?oc=5) — *Substack*, 14/12 12:29
- [Video game traps can delay autonomous AI hackers, though newer models are already finding ways around them](https://the-decoder.com/video-game-traps-can-delay-autonomous-ai-hackers-though-newer-models-are-already-finding-ways-around-them/) — *The Decoder*, 14/12 12:25
  > Digital time sinks can slow down autonomous AI hackers, but stronger models can already get around some of these decoys. The article Video game traps can delay autonomous AI hackers, though newer models are already finding ways around them appeared first on The Decoder .
- [Black Hat Europe 2026 Sees Record Attendance with Focus on AI Security and Cybercrime](https://www.01net.it/black-hat-europe-2026-sees-record-attendance-with-focus-on-ai-security-and-cybercrime/) — *01net*, 14/12 12:00
  > Over 5,800 attendees were welcomed at the international cybersecurity conference, which covered AI security vs. AI safety, cybercrime, and cyber war threatsLONDON--(BUSINESS WIRE)--Black Hat Europe returned to Excel London last week with four days of p... L'articolo Black Hat Europe 2026 Sees Record
- [Differences between Ethics and Regulation in AI Development](https://www.infoq.com/news/2026/12/ethics-regulation-AI-software/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=AI%2C+ML+%26+Data+Engineering) — *InfoQ*, 14/12 11:40
  > AI failures affect real people. In her QCon London talk Ethical AI is an Engineering Problem, Clara Higuera recommended treating ethics as a tool that should be engineered across the AI lifecycle. She suggested asking questions about fairness, explainability and transparency, privacy, security, sust
- [What happened when Shanghai's AI industry grew too fast for the party to keep up](https://the-decoder.com/what-happened-when-shanghais-ai-industry-grew-too-fast-for-the-party-to-keep-up/) — *The Decoder*, 14/12 11:25
  > China's leaders are putting political control first, unsettling the country's AI companies by making it clear that they're not free to grow unchecked. The article What happened when Shanghai's AI industry grew too fast for the party to keep up appeared first on The Decoder .
- [Don’t Let Your LLM Decide Who Can Read a Document](https://hackernoon.com/dont-let-your-llm-decide-who-can-read-a-document?source=rss) — *HackerNoon*, 14/12 11:17
  > Design a secure enterprise AI assistant with authorization boundaries, a Java gateway, and observability patterns.
- [OpenAI Codex Lead’s 2 Pro Giveaways Drew 6.8M Views on X](https://news.google.com/rss/articles/CBMiiwFBVV95cUxPOWFKNFMxbFc5aENHc1lKMUR4d2xaMGFJeGZsaVJlVmpvWWZaVWdvWENhZVNlVXFCTkx0cUJ3WW81SWZaOVRDU1BqVDRVX1dtVjN2amFCVGdQQTlQRmt3Q2c3aktab0Q0VXZiOHctTVc3c3JNa3ZpX3g0Slk4WG0yclZBMkFQMTZDRGln?oc=5) — *FourWeekMBA*, 14/12 11:01
- [@eliebakouch offers a decimal-point check on @beffjezos’s 8T Grok 4.8 speculation](https://news.google.com/rss/articles/CBMiQkFVX3lxTFAtdHEtWXAwa3k3azNMTnl5RFozM3pPSkpicFM3T2tiYjNJSk9oLTA1aEVERlRlNTZkeFBHMDdjQ0tFZw?oc=5) — *Digg*, 14/12 10:22
- [Open source weekly, week 50: RSCode and 7 more](https://news.lavx.hu/article/open-source-weekly-week-50-rscode-and-7-more) — *news.lavx.hu*, 14/12 09:38
  > RSCode ships its first stable Windows build as a native Rust rebuild of VS Code, alongside an Xbox Series compatibility layer, a sub-500 KB Tailscale remote desktop host, browser-hosted Android, and a local game-playing AI agent.
- [AI threats widen OT breach costs, SANS report warns](https://itbrief.com.au/story/ai-threats-widen-ot-breach-costs-sans-report-warns) — *IT Brief Australia*, 14/12 09:30
  > Indirect losses now make up 70% of OT breach costs, as most organisations say they are ill-equipped to spot AI-enabled attacks.
- [Inside the rise and crash of vibe-coding startup Rocket](https://news.google.com/rss/articles/CBMiigFBVV95cUxPMi1iN3d0dS1GMk4weWpvNS1pWW96T1YyeEk3QWlZeE40YjMxck5ab3FNdXJDOXNQUHZaczBONGdYa19rZ01SM05fUEFBMWd1ekpUaENBWnl0MEUzN3Y0VjdqWl9tTS0xWmNIZV95RzJ0dzBYdGlzdEJhc0NUZTllY3ZRWXZfS3owQXc?oc=5) — *The Ken*, 14/12 09:21
- [Réseau, transmission, IA : comment « Générations EFAP » prépare ses étudiants au marché de l’emploi](https://www.blogdumoderateur.com/reseau-transmission-ia-comment-generations-efap-prepare-etudiants-marche-emploi/) — *Blog du Modérateur*, 14/12 09:17
  > Sylvie Chenivesse et Sarah Laurent, respectivement directrices de l'EFAP Lyon et de l'EFAP Paris, nous présentent cette nouvelle approche, qui aide les élèves pendant leur cursus et facilite leur insertion professionnelle dans les métiers de la communication.
- [AI Coding Tip 045 - Don't Let the AI Repeat Our Billion Dollar Mistake](https://hackernoon.com/ai-coding-tip-045-dont-let-the-ai-repeat-our-billion-dollar-mistake?source=rss) — *HackerNoon*, 14/12 09:07
  > Ban the old design mistakes in your harness, because the AI can't plead ignorance.
- [5 formations pour devenir social media manager](https://www.blogdumoderateur.com/selection-formation-social-media-manager-330/) — *Blog du Modérateur*, 14/12 08:00
  > Une sélection de formations pour apprendre les techniques du social media management et maîtriser les réseaux sociaux à l'ère de l'IA.
- [Korben Remote Desktop - Mon bureau à distance passe sur iPhone](https://korben.info/korben-remote-desktop-nouveautes.html?utm_source=rss&utm_medium=feed&utm_campaign=flux-principal) — *Korben*, 14/12 07:47
  > Présentée en octobre, mon app de prise de contrôle à distance est arrivée gratuitement sur iPhone et iPad le 29 novembre, et sa version Mac encaisse mieux les coupures, la veille et les plantages. À condition de mettre à jour le client et l'agent.
- [The Heart of a Teacher: Steve Wiideman on Decades of Search and AI Strategy](https://hackernoon.com/the-heart-of-a-teacher-steve-wiideman-on-decades-of-search-and-ai-strategy?source=rss) — *HackerNoon*, 14/12 07:22
  > An interview with Steve Wiideman of Wiideman Consulting Group.
- [AI tripled our hardware bills in a year, wails Wikimedia Foundation](https://www.theregister.com/on-prem/2026/12/14/ai-tripled-our-hardware-bills-in-a-year-wails-wikimedia-foundation/5316307) — *The Register*, 14/12 07:12
  > Warns we’re now in ‘a world where even large, for-profit companies are struggling to compete with tech giants for hardware’
- [FPT and GitHub launch a Resource Development Center to promote the development of AI application software.](https://news.google.com/rss/articles/CBMiugFBVV95cUxNNzVYQjQxRU5LQTBzcE5HbjlMSEN6YnBZSHoxVHN1T29sTW0yNTdfcWN6X1VZM2k3d2dBWEZBMVUtOEwxZnhaVFBfTUd1aU9XLUNkS1k2NkJ6MUw5VVpQVzNuUUlNbk1JOTVGR1lYN19KQTdCTzdfVzVSbzdSdjFxOEszdk9jS3JaRGtmVkVCQUpDX015WmY5T25UOWFfdUlHdXEyaXJTVFlzcVE2QU9Ib05VbHBNN0RVM1E?oc=5) — *Vietnam.vn*, 14/12 06:39
- [S’porean man builds and releases free 22-game S’pore party game site in 5 days using AI vibe c ...](https://news.google.com/rss/articles/CBMic0FVX3lxTE5RMVdUak5RdUFFZlZ4ZnBqQ2tkeUJGc3U2ZVIyZWozZkQxelQ1VW5aZy1oV1hZa19KUGlsU0sycHBmZ1N3SlN0cFctb1U4MzJmVGM2NkM2YmhiUk1sb3UtcERHbkZaSjA5YmlKaExjNGRYMnfSAXNBVV95cUxOUTFXVGpOUXVBRWZWeGZwakNrZHlCRnN1NmVSMmVqM2ZEMXpUNVVuWmctaFdYWWtfSlBpbFNLMnBwZmdTd0pTdHBXLW9VODMyZlRjNjZDNmJoYlJNbG91LXBER25GWkowOWJpSmhMYzRkWDJ3?oc=5) — *Must Share News*, 14/12 06:19
- [Australian supermarket Woolworths using ‘manual procedures’ to get food into stores after cyberattacks](https://www.theregister.com/security/2026/12/14/australian-supermarket-woolworths-using-manual-procedures-to-get-food-into-stores-after-cyberattacks/5316291) — *The Register*, 14/12 02:08
  > PLUS: MH 370 search resumes; Chinese and Korean AI chips challenge; and more
- [Nobody is ready for this](https://news.google.com/rss/articles/CBMiZ0FVX3lxTE9xYllBSFVsWWMxdFBMb2o0eldOcW1jaXl3ZGdOM2tiREJvR3YwNGNIamRyd1ZnWm81R1hSMzdLdWNONFFrYnl2S29KenF5UkktM3NnOWxTX0trd1hyc0NzTTM3VUx6cEE?oc=5) — *coywolf.com*, 13/12 22:52
- [People worry they'll forget how to think for themselves, Anthropic survey finds](https://the-decoder.com/people-worry-theyll-forget-how-to-think-for-themselves-anthropic-survey-finds/) — *The Decoder*, 13/12 20:15
  > Anthropic surveyed nearly 500,000 Claude users in 180 countries. About 215,000 brought up AI dependence unprompted. Of those, 62 percent said they'd already noticed that they or others relied too heavily on AI. For many, the biggest worry is losing the ability to think for themselves. The article Pe
- [I Simulated a 1% AI Detector. 97.8% of Repeat False Flags Hit 12% of Writers](https://towardsdatascience.com/i-simulated-a-1-ai-detector-978-of-repeat-false-flags-hit-12-of-writers/) — *Towards Data Science*, 13/12 16:00
  > Using Turnitin's claimed 1% rate as a given, the simulation gave predictable writers a 69.5% chance of a false flag across 20 essays, versus 3.4% for others. The post I Simulated a 1% AI Detector. 97.8% of Repeat False Flags Hit 12% of Writers appeared first on Towards Data Science .
- [“Supply will always trail demand”: 11 leaders on AI’s pressure on cloud infrastructure](https://thenewstack.io/ai-straining-cloud-infrastructure/) — *The New Stack*, 12/12 18:00
  > Over the past month, The New Stack recorded podcast interviews at two conferences: AGNTCon + MCPCon in San Jose, California, The post “Supply will always trail demand”: 11 leaders on AI’s pressure on cloud infrastructure appeared first on The New Stack .
