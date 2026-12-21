# Veille Outils & code 2026-12-21 : Sécurité et malwares

Région : Outils & code · Date : 2026-12-21

Des campagnes de logiciels malveillants ciblant les développeurs se propagent via de fausses corrections GitHub pour Claude Code et Codex, tandis que d'autres rapports examinent les risques liés aux agents, l'exposition d'outils de piratage et les failles de sécurité.

- **AI coding agents miss bulk-delete and PATCH mass-assignment IDOR bugs** (news.lavx.hu, note 8/10)
  Tank's DEV Community post identifies two authorization gaps that can let one user delete or take over another user's records: bulk endpoints that filter only IDs and PATCH handlers that accept owner_id or workspace_id in the request body. It includes Playwright probes and a security checklist.
- **Hunt.io maps thousands of exposed AI hacking-tool records in a new field guide** (Superpower Daily, note 7/10)
  Certificates, dashboards and exposed files give defenders a way to spot the tools. They do not reveal whether an operator is conducting an attack.
- **Fake GitHub Fixes On Claude Code, Codex Turn Out to be Malware** (TechJuice, note 4/10)
- **Fake GitHub Fixes Push PowerShell Malware** (TechnoSports Media Group, note 4/10)
- **Fake Fixes in Codex and Claude Code GitHub Issues Push Malware to Developers** (Arageek, note 4/10)
  Attackers post tailored fake fixes on GitHub issues for Codex, Claude Code and other projects, tricking developers into running malware.
