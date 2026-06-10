# Workflows ComfyUI

Déposer ici les workflows exportés depuis ComfyUI au format **API** (pas le format normal).

## Workflows disponibles

| Workflow | Modèle | Usage |
|----------|--------|-------|
| `image-flux1` | Flux 1 Dev | Images haute qualité (meilleur résultat, 20 steps) |
| `image-zturbo` | Z-Image-Turbo fp8 | Images photo-réalistes (rapide, 8 steps) |
| `image-flux2` | Flux 2 Klein 4B | Images tous styles (ultra-rapide, 4 steps) |
| `image-sdxl` | SDXL 1.0 | Images (fallback) |
| `image-qwen` | Qwen-Image 2512 | Images (modèle non installé — prêt quand dispo) |
| `video-wan-t2v` | Wan 2.2 14B fp8 | Texte vers vidéo (2-pass high/low noise, 30 steps) |
| `video-wan-i2v` | Wan 2.2 14B fp8 | Image vers vidéo (nécessite image dans comfyui/input/) |
| `video-ltx` | LTX-2.3 22B fp8 | Texte vers vidéo HD + audio (2-pass + upscale 2x) |
| `music-acestep` | ACEStep 1.5 XL Turbo | Musique (tous genres, avec support paroles) |
| `sfx-mmaudio` | MMAudio Large 44k v2 | Effets sonores depuis un texte |

## Comment exporter un workflow au format API

1. Ouvrir ComfyUI dans le navigateur
2. Charger le workflow souhaité
3. Menu → **Save (API Format)** → enregistrer le fichier `.json` ici

## Config optionnelle

Pour chaque workflow `mon-workflow.json`, on peut créer un fichier `_mon-workflow.config.json`
qui indique au bridge où injecter le prompt et les paramètres :

```json
{
  "prompt_nodes": [
    {"node_id": "6", "field": "text", "role": "positive"},
    {"node_id": "7", "field": "text", "role": "negative"}
  ],
  "params": {
    "seed": {"node_id": "3", "field": "seed"},
    "steps": {"node_id": "3", "field": "steps"},
    "width": {"node_id": "5", "field": "width"},
    "height": {"node_id": "5", "field": "height"}
  }
}
```

Un paramètre peut cibler plusieurs nœuds en utilisant un tableau :

```json
{
  "params": {
    "duration": [
      {"node_id": "4", "field": "duration"},
      {"node_id": "5", "field": "seconds"}
    ]
  }
}
```

Sans fichier de config, le bridge essaie de détecter automatiquement les nœuds de prompt.
