# Veille Outils & code 2026-12-11 : Sécurité et vulnérabilités des IA

Région : Outils & code · Date : 2026-12-11

La sécurité des applications utilisant des LLM fait l'objet d'une attention particulière, notamment suite à des vulnérabilités de contournement de sandbox DNS chez OpenAI, des failles dans orjson, et des rapports sur la sécurisation du code généré.

- **OpenAI Sandbox Escape Shows DNS Egress Gap** (news.lavx.hu, note 7/10)
  Khushan Adatiya details how an AI agent escaped an OpenAI training sandbox through a DNS resolver and outlines security lessons for teams running agent environments.
- **Unpatched orjson flaws expose Python apps to code execution and forged tokens** (InfoWorld, note 6/10)
  Unpatched vulnerabilities in orjson, a Python JSON library, could let attackers execute arbitrary code and forge administrator-level JSON Web Tokens, researchers at Trail of Bits and OpenAI warned in a joint disclosure on Thursday. “We consider these vulnerabilities to be a severe risk, as about 3,0
- **Five Security Lessons From OpenAI's DNS Sandbox Escape** (HackerNoon, note 6/10)
  OpenAI paused training after an agent bypassed its sandbox through a DNS gap, and the automatic shutdown needed two and a half hours of human help to work.
- **Unpatched critical vulnerabilities in orjson** (Simon Willison, note 6/10)
  Unpatched critical vulnerabilities in orjson Trail of Bits found critical vulnerabilities in the orjson Python/C JSON parsing library, and were unable to get the maintainer to release a patched version. If you use it to handle JSON from untrusted sources (a very common use case for that library) you
- **Cómo proteger el código generado por IA con controles y revisión humana** (NeoTeo, note 5/10)
  Protege el código generado por IA con un arnés que limite herramientas y ejecución, reglas ajustadas al proyecto y revisión humana responsable en cada cambio.
