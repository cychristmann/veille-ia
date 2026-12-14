# Veille Outils & code 2026-12-14 : Optimisation d’infrastructure et hardware

Région : Outils & code · Date : 2026-12-14

Des solutions techniques visent à réduire les coûts d’entraînement et à améliorer la scalabilité : VRAMShare permet le partage de mémoire entre GPU Nvidia et AMD (37), les puces AI custom de Broadcom (56), et l’extension distribuée de DuckDB (94).

- **VRAMShare cuts AI training 20% by letting Nvidia and AMD GPUs share VRAM directly** (news.lavx.hu, note 8/10)
  Kamil Skowron's open-source VRAMShare lets separate Nvidia and AMD GPUs share VRAM directly inside one Linux PC, skipping system RAM. An RTX 3080 and Radeon RX 6800 XT trained a PyTorch model about 20% faster than routing both directions through RAM.
- **Custom AI chips could teach Broadcom's customers to cut it out** (The Register, note 4/10)
  AI does Apple better than Apple does AI
