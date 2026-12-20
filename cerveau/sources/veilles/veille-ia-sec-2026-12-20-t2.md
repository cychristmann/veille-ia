# Veille Sécurité IA 2026-12-20 : Vulnérabilités et exploits des modèles IA

Région : Sécurité IA · Date : 2026-12-20

Des failles critiques sont signalées : des correctifs factices dans OpenAI Codex, des vulnérabilités du proxy LiteLLM permettant le vol de clés d’API, et une deuxième faille affectant un composant Drupal d’Anthropic, toutes exploitables par des attaquants.

- **Critical LiteLLM Proxy Flaws Enable Admin Takeover and AI Provider API Key Theft** (The Hacker News, note 8/10)
  Flaws in the LiteLLM proxy could let a caller with any valid key take full administrative control of the gateway and read the secrets it holds, including AI provider keys and its master key, the project's maintainers disclosed today in five security advisories. LiteLLM is an open-source AI gateway t
- **Fake fixes in OpenAI Codex, Claude Code GitHub Issues push malware** (BleepingComputer, note 7/10)
  Threat actors are replying to GitHub bug reports with tailored fake fixes that trick users into running a PowerShell command that installs malware. The comments have appeared on issues in OpenAI's Codex and Anthropic's Claude Code repositories, among dozens of other projects. [...]
- **Second Anthropic-Found Drupal Flaw Comes Under Attack** (SecurityWeek, note 7/10)
  CVE-2026-154269 lets unauthenticated attackers read restricted data through Drupal’s JSON:API module and is being exploited. The post Second Anthropic-Found Drupal Flaw Comes Under Attack appeared first on SecurityWeek .
