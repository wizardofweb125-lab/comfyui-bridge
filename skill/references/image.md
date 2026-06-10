# Image — Détails workflows génération d'images

## Quel workflow choisir

| Workflow | Meilleur pour | Steps | Vitesse |
|----------|---------------|-------|---------|
| `image-flux1` | Qualité max, détails fins, texte dans l'image | 20 | ~30s |
| `image-flux2` | Polyvalent, cartoon, fantaisie, digital art | 4 | ~2s |
| `image-zturbo` | Photo-réalisme, portraits, produits | 8 | ~5s |
| `image-sdxl` | Fallback si les autres posent problème | 20 | ~15s |

## Paramètres communs

| Paramètre | Défaut | Description |
|-----------|--------|-------------|
| `width` | 1024 | Largeur en pixels |
| `height` | 1024 | Hauteur en pixels |
| `seed` | aléatoire | Seed pour reproductibilité |
| `steps` | variable | Steps de débruitage (dépend du workflow) |

## Résolutions recommandées

- 1024x1024 — carré (par défaut)
- 1280x720 — paysage 16:9
- 720x1280 — portrait 9:16 (Stories/Reels)
- 1024x576 — cinématique

## Exemples par style

```bash
# Photo-réalisme
python3 bridge.py -w image-zturbo -p "portrait of a woman, studio lighting, 8k, detailed, professional photo"

# Illustration/Cartoon
python3 bridge.py -w image-flux2 -p "a cat on the moon, cartoon style, Pixar animation, vibrant colors"

# Art digital haute qualité
python3 bridge.py -w image-flux1 -p "cyberpunk cityscape, neon lights, rain, cinematic, 8k ultra detailed"

# Peinture
python3 bridge.py -w image-flux1 -p "sunset over mountains, oil painting, impressionist style, warm colors"

# Avec prompt négatif (SDXL)
python3 bridge.py -w image-sdxl -p "portrait réaliste d'un homme, 8k" -n "flou, déformé, mauvaise anatomie"

# Miniature YouTube (16:9)
python3 bridge.py -w image-flux2 -p "bold text 'TOP 10', shocked face, bright background" \
  --param width=1280 --param height=720
```

## Tips prompt

- Le style est piloté par le prompt — pas besoin de changer de modèle
- Ajouter `8k, detailed, professional` pour plus de qualité
- Flux 1 gère le texte dans l'image (titres, logos)
- Pour du réalisme rapide → `image-zturbo`
- Pour du volume (batch) → `image-flux2` (2s par image)
