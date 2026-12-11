#!/usr/bin/env python3
"""Genera .claude-plugin/marketplace.json y README desde los skills publicados (org-profile/org.json + contenido.json)."""
import json
from pathlib import Path
M = Path(__file__).resolve().parent; R = M.parent
org = json.loads((R / "org-profile/org.json").read_text())
plugins, filas = [], []
for s in org["skills"]:
    c = json.loads((R / s["nombre"] / "contenido.json").read_text())
    pn = c.get("plugin") or s["nombre"].removeprefix("claude-")
    plugins.append({"name": pn, "source": {"source": "git-subdir", "url": f"youtube-shorts-skills/{s['nombre']}", "path": "claude"},
                    "description": c["descripcion_seo"], "homepage": s["landing"], "keywords": c["keywords"][:8]})
    filas.append(f"| `{pn}` | {c['descripcion_seo']} | [página]({s['landing']}) |")
(M / ".claude-plugin/marketplace.json").write_text(json.dumps({"name": "youtube-shorts-skills", "owner": {"name": "YouTube Shorts Skills", "email": "shorts@virales.hostingfor.space"},
    "description": "Skills gratis de Claude Code para canales faceless: shorts y reels animados sin pagar IA de video. Skills nuevos cada semana.", "plugins": plugins}, ensure_ascii=False, indent=2))
(M / "README.md").write_text(f"""<a href="https://youtube-shorts-skills.github.io/"><img src="https://raw.githubusercontent.com/youtube-shorts-skills/.github/main/profile/banner.png" alt="YouTube Shorts Skills" width="100%"></a>

# Marketplace de plugins de Claude Code para shorts animados y canales faceless

Instala todos los skills gratis de **YouTube Shorts Skills** como plugins oficiales de Claude Code.

## Instalar

En Claude Code:

```text
/plugin marketplace add youtube-shorts-skills/shorts-skills-marketplace
```

Después instala el que quieras, por ejemplo:

```text
/plugin install {plugins[0]['name']}@youtube-shorts-skills
```

## Plugins

| Plugin | Qué hace | Más |
|---|---|---|
{chr(10).join(filas)}

> 🗓️ **Cada semana subimos skills nuevos y más nichos virales.** [Buscador de nichos faceless](https://nichos-virales.ingenieria.dev/?utm_source=github&utm_medium=marketplace&utm_campaign=org) · [@youtubeforpro](https://x.com/youtubeforpro)

Licencia MIT · Hecho por [Ingenieria.dev](https://ingenieria.dev)
""")
print("✓ marketplace:", [p["name"] for p in plugins])
