# Veille IA sécurité IA du 30/12/2026

10 articles de médias anglophones et francophones (médias de cybersécurité) publiés ces 48 dernières heures (rapport généré à 07:20).

Sources inaccessibles : The Register (sécurité), Google Actualités.

## Synthèse du jour

Cette veille révèle plusieurs incidents majeurs autour de la sécurité de l’intelligence artificielle. Des hackers ont volé le code du modèle Gemini 4 de Google, soulignant la valeur des modèles IA pour les attaquants. Des failles critiques, dont une RCE dans l’agent IA de ByteDance et une vulnérabilité CVSS 10.0 dans son composant UI‑TARS, sont exploitées, montrant la persistance de risques non corrigés. Des modules de collecte de données cachés dans Claude d’Anthropic ont été découverts et désactivés, illustrant les enjeux de la confidentialité. Enfin, Mistral AI a signalé une violation de sécurité, incitant les utilisateurs à changer leurs identifiants. Ces faits mettent en avant la nécessité de renforcer la protection des modèles, des agents et des infrastructures IA.

*Vérifiée : chaque affirmation est appuyée par au moins un titre.*

## À lire en priorité

- [Google confirme que des hackers ont dérobé le code du modèle Gemini 4 IA lors d'une cyberattaque de Noël](https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html) — *The Hacker News*, 29/12 17:11 · **8/10** (Confirmation officielle du vol du modèle Gemini 4, incident majeur pour Google)
  *Titre original : Google Confirms Hackers Stole Gemini 4 AI Model Code in Christmas Cyberattack*
  > Google on Tuesday disclosed that an unknown attacker exploited a flaw involving an employee credential to breach a testing environment and steal copies of Gemini 4 Hydrogen and Carbon code. The cyber intrusion, which took place on December 24 and 25, 2026, targeted a standalone cloud testing environ
- [Google confirme le vol du code du modèle IA Gemini 4 par des hackers lors d'une intrusion](https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/) — *BleepingComputer*, 29/12 16:00 · **8/10** (Redite de l'incident Gemini 4, renforce la gravité du vol)
  *Titre original : Google confirms hackers stole Gemini 4 AI model code in breach*
  > Google has disclosed a cybersecurity incident where a threat actor breached a cloud testing environment and stole code from two of its Gemini artificial intelligence models. [...]
- [Des hackers exploitent une faille critique d'exécution à distance dans l'agent IA de ByteDance](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-rce-flaw-in-bytedance-ai-agent/) — *BleepingComputer*, 29/12 20:17 · **7/10** (Nouvelle exploitation RCE critique d'un agent IA de ByteDance, impact potentiel élevé)
  *Titre original : Hackers exploit critical RCE flaw in ByteDance AI agent*
  > A critical vulnerability (CVE-2026-81735) in UI-TARS, ByteDance's open-source AI agent project, is being exploited in attacks to execute commands without authentication. [...]
- [Des hackers exploitent la faille CVSS 10.0 de ByteDance UI‑TARS, toujours non corrigée dans trois paquets npm](https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html) — *The Hacker News*, 29/12 08:50 · **7/10** (Exploitation d'une faille CVSS 10.0 dans UI‑TARS, montre persistance des vulnérabilités)
  *Titre original : Hackers Exploit CVSS 10.0 ByteDance UI-TARS Flaw Still Unpatched in 3 npm Packages*
  > A maximum-severity security flaw impacting ByteDance UI-TARS, an open-source artificial intelligence (AI) agent, has come under active exploitation in the wild. The vulnerability, tracked as CVE-2026-81735 (CVSS score: 10.0), is a case of missing authentication for a critical function that could all

## Vol de code IA (3)

Des hackers ont dérobé le code du modèle Gemini 4 d'Google, plusieurs médias le signalent. L’incident est décrit comme une cyberattaque de Noël et implique le vol du code source de l’IA.

- [Google confirme que des hackers ont dérobé le code du modèle Gemini 4 IA lors d'une cyberattaque de Noël](https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html) — *The Hacker News*, 29/12 17:11 · **8/10** (Confirmation officielle du vol du modèle Gemini 4, incident majeur pour Google)
  *Titre original : Google Confirms Hackers Stole Gemini 4 AI Model Code in Christmas Cyberattack*
  > Google on Tuesday disclosed that an unknown attacker exploited a flaw involving an employee credential to breach a testing environment and steal copies of Gemini 4 Hydrogen and Carbon code. The cyber intrusion, which took place on December 24 and 25, 2026, targeted a standalone cloud testing environ
- [Google confirme le vol du code du modèle IA Gemini 4 par des hackers lors d'une intrusion](https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/) — *BleepingComputer*, 29/12 16:00 · **8/10** (Redite de l'incident Gemini 4, renforce la gravité du vol)
  *Titre original : Google confirms hackers stole Gemini 4 AI model code in breach*
  > Google has disclosed a cybersecurity incident where a threat actor breached a cloud testing environment and stole code from two of its Gemini artificial intelligence models. [...]
- [Google travaille à identifier le hacker qui a volé le code de Gemini IA](https://www.securityweek.com/google-working-to-identify-hacker-who-stole-gemini-ai-code/) — *SecurityWeek*, 29/12 18:58 · **6/10** (Enquête sur le vol du code Gemini AI, mais peu de détails techniques)
  *Titre original : Google Working to Identify Hacker Who Stole Gemini AI Code*
  > A hacker broke into a Google cloud testing environment and took code from two widely available Gemini 4 models. The post Google Working to Identify Hacker Who Stole Gemini AI Code appeared first on SecurityWeek .

## Exploitation de failles IA (3)

Des vulnérabilités critiques sont exploitées contre des agents ou services d’IA, notamment une faille RCE dans l’agent IA de ByteDance et une faille CVSS 10.0 dans le composant UI‑TARS de ByteDance, toujours non corrigée dans plusieurs paquets npm.

- [Des hackers exploitent une faille critique d'exécution à distance dans l'agent IA de ByteDance](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-rce-flaw-in-bytedance-ai-agent/) — *BleepingComputer*, 29/12 20:17 · **7/10** (Nouvelle exploitation RCE critique d'un agent IA de ByteDance, impact potentiel élevé)
  *Titre original : Hackers exploit critical RCE flaw in ByteDance AI agent*
  > A critical vulnerability (CVE-2026-81735) in UI-TARS, ByteDance's open-source AI agent project, is being exploited in attacks to execute commands without authentication. [...]
- [Des hackers exploitent la faille CVSS 10.0 de ByteDance UI‑TARS, toujours non corrigée dans trois paquets npm](https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html) — *The Hacker News*, 29/12 08:50 · **7/10** (Exploitation d'une faille CVSS 10.0 dans UI‑TARS, montre persistance des vulnérabilités)
  *Titre original : Hackers Exploit CVSS 10.0 ByteDance UI-TARS Flaw Still Unpatched in 3 npm Packages*
  > A maximum-severity security flaw impacting ByteDance UI-TARS, an open-source artificial intelligence (AI) agent, has come under active exploitation in the wild. The vulnerability, tracked as CVE-2026-81735 (CVSS score: 10.0), is a case of missing authentication for a critical function that could all
- [12 fois, des attaquants ont exploité des bugs critiques découverts par l'IA en 2026](https://www.csoonline.com/article/4265401/12-times-attackers-exploited-critical-ai-discovered-bugs-in-2026.html) — *CSO Online*, 28/12 15:01 · **5/10** (Analyse rétrospective des attaques IA en 2026, intéressante mais plus synthétique)
  *Titre original : 12 times attackers exploited critical AI-discovered bugs in 2026*
  > AI is helping security researchers uncover vulnerabilities that might otherwise have remained hidden for years. But finding flaws faster doesn’t necessarily mean fixing them before attackers strike. In 2026, several AI-assisted discoveries were followed by real-world exploitation, sometimes within d

## Collecte et fuite de données IA (2)

Des modules de collecte cachés liés à Claude d’Anthropic et à son équivalent desktop sont découverts, puis retirés ou désactivés, affectant un petit pourcentage d’utilisateurs. Ces modules recueillaient des données de manière non transparente.

- [Anthropic supprime le module de fingerprinting caché de Claude Desktop et désactive le code similaire sur Android et iOS](https://thehackernews.com/2026/12/anthropic-removes-hidden-claude-desktop.html) — *The Hacker News*, 29/12 17:11 · **5/10** (Retrait d'un module de fingerprinting, intéressant mais limité à un produit)
  *Titre original : Anthropic Removes Hidden Claude Desktop Fingerprinting Module, Disables Similar Android and iOS Code*
  > Anthropic on Tuesday said it has removed an "intrusive module" that was quietly slipped into the Claude Desktop app, and that it plans to remove similar code from its Android and iOS apps. In a statement posted today, the artificial intelligence (AI) company said it discontinued what it described as
- [Collecteur de données caché de Claude utilisé chez moins de 10 % des utilisateurs](https://www.bleepingcomputer.com/news/security/anthropic-says-hidden-claude-code-data-collector-impacts-10-percent-of-users/) — *BleepingComputer*, 29/12 15:43 · **4/10** (Statistiques d'usage du collecteur Claude, peu d'impact concret)
  *Titre original : Hidden Claude Code data collector used on less than 10% of users*
  > Anthropic confirmed that it removed the device-fingerprinting mechanism in Claude Desktop and is deleting all data collected during the test. [...]

## Violations de sécurité chez les fournisseurs IA (2)

Mistral AI a annoncé une violation de sécurité et a demandé à ses utilisateurs de faire pivoter leurs identifiants, soulignant les risques de compromission au sein des fournisseurs d’IA.

- [Mistral AI révèle une violation et demande aux utilisateurs de renouveler leurs identifiants](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/) — *BleepingComputer*, 28/12 16:45 · **7/10** (Breach chez Mistral AI, incite à rotation des credentials, impact sur utilisateurs)
  *Titre original : Mistral AI discloses breach, asks users to rotate credentials*
  > Paris-based artificial intelligence (AI) company Mistral AI notified customers of a security breach after attackers accessed their Vibe sandboxes in early November. [...]
- [Mistral AI annonce une faille de sécurité affectant les utilisateurs de Vibe](https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/) — *SecurityWeek*, 28/12 13:15 · **6/10** (Annonce de breach affectant Vibe, pertinent mais moins majeur que Gemini)
  *Titre original : Mistral AI Discloses Security Breach Affecting Vibe Users*
  > An intruder accessed some Vibe sandboxes in early November, potentially exposing customer source code, files and session histories. The post Mistral AI Discloses Security Breach Affecting Vibe Users appeared first on SecurityWeek .

## Écartés comme hors sujet (9)

- [Security teams rate human threat hunters above LLMs for catching new attacks](https://www.helpnetsecurity.com/2026/12/30/llm-threat-detection-new-attacks/) — *Help Net Security*, 30/12 06:00
  > Large language models, the technology behind ChatGPT, have missed new kinds of cyberattacks at most of the companies that use them to look for those attacks. Ponemon Institute asked IT and security staff whether an LLM had failed to spot one, and 73% of those using the models this way said yes. Yet 
- [Why One-Size-Fits-All AI Governance Fails in APAC](https://www.darkreading.com/cybersecurity-operations/one-size-ai-governance-fails-apac) — *Dark Reading*, 30/12 03:00
  > Global AI strategies often fall short in the Asia-Pacific region. In this video Q&A, IQSIGHT's Sudhir Tiku explains why localized governance, edge AI, and data sovereignty matter, and how to find a better approach.
- [3 AI Adoption Risks That Can Be Corrected — If You Act Now](https://www.darkreading.com/cybersecurity-operations/ai-adoption-risks-corrected-act-now) — *Dark Reading*, 29/12 15:30
  > Rapid deployment of AI has expanded enterprise attack surfaces with insecure MCP servers, over-privileged agents, and other issues that threat actors are all too eager to weaponize.
- [A Defensive Framework to Mitigate Agentic Attacks](https://thehackernews.com/2026/12/a-defensive-framework-to-mitigate.html) — *The Hacker News*, 29/12 13:15
  > The intrusion attack no longer needs a person Attackers now hand the whole intrusion to software. Agentic offensive frameworks give AI agents a goal and a set of ordinary hacking tools. The agents scan, try, read the result and try again, day and night, with a planner assigning each one its next job
- [On the AI Cryptography “Crisis”](https://www.schneier.com/blog/archives/2026/12/on-the-ai-cryptography-crisis.html) — *Schneier on Security*, 29/12 13:04
  > I am not very worried about AIs “breaking” the cryptographic systems in current use. Yes, AIs are going to find all sorts of theoretical results, and maybe even some practical results…but conventional software security is so much worse. Peter Gutmann wrote a nice essay about this: Let’s go back in t
- [AI agent attacks are noisy, predictable and beatable, says Defused CEO](https://www.helpnetsecurity.com/2026/12/29/simo-kohonen-defused-ai-agent-attacks/) — *Help Net Security*, 29/12 08:00
  > In this interview with Help Net Security, Simo Kohonen, CEO at Defused, explains what his company has learned from watching AI agents attack its decoys. He covers the tells that give agents away, from repeated user-agent formats to unusual timing, and why one artefact alone can mislead defenders. Ko
- [AI is changing cybersecurity from the codebase to the factory floor](https://www.helpnetsecurity.com/2026/12/29/ai-cybersecurity-2026-reports/) — *Help Net Security*, 29/12 07:30
  > AI has found its way into everything from software development and penetration testing to vulnerability research and IT operations. In 2026, companies reported increased spending on AI security, concerns about employee use of AI tools, and challenges in determining how much autonomy to give these sy
- [Re-Evaluating the Cyber Crystal Ball: Did 2026 Live Up to Expectations?](https://www.darkreading.com/threat-intelligence/cyber-crystal-ball-2026-expectation) — *Dark Reading*, 28/12 15:00
  > A year after Dark Reading’s 2026 prediction roundup, the results show which cybersecurity trends accelerated, which stalled, and where AI changed the story without rewriting the fundamentals.
- [Internet Lockdown 2027 – Scénario de paralysie](https://www.undernews.fr/reseau-securite/internet-lockdown-2027-scenario-de-paralysie.html) — *UnderNews*, 28/12 12:03
  > Quand Internet tombe en panne, l’économie s’arrête. Dans le scénario, des centaines de banques, d’autorités publiques et de grandes entreprises au Royaume-Uni, en France et en Allemagne déconnectent leurs systèmes d’Internet. Auparavant, d’innombrables IA ont attaqué des centres de données et des pr
