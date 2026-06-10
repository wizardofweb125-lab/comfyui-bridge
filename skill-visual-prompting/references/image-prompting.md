# Prompting Images

Guide pour nos workflows `image-flux1`, `image-flux2`, `image-zturbo`, `image-sdxl`.

## Choix du workflow par besoin

| Besoin | Workflow | Pourquoi |
|--------|----------|----------|
| Qualité max, texte dans l'image | `image-flux1` | 20 steps, meilleur rendu, gère le texte |
| Volume (batch de scènes) | `image-flux2` | 2s par image, bon pour 10+ images |
| Photo-réalisme rapide | `image-zturbo` | Portraits, produits, réalisme |
| Fallback + prompt négatif | `image-sdxl` | Seul à supporter `-n` efficacement |

## Structure du prompt

1. **Sujet principal** — description concrète avec détails visuels
2. **Décor / environnement** — lieu, heure, ambiance
3. **Éclairage** — type, direction, température
4. **Style / rendu** — art direction, palette, grain
5. **Qualité** — `8k`, `detailed`, `professional`, `high resolution`

## Par style

### Photo-réalisme
`portrait of a man, 40s, salt-and-pepper beard, navy suit, Rembrandt lighting, dark studio background, 8k, photorealistic, detailed skin texture`

### Illustration / Cartoon
`a fox reading a book under a tree, Pixar animation style, vibrant colors, soft shadows, whimsical atmosphere`

### Cinématique
`cyberpunk cityscape at night, neon lights reflecting in wet streets, volumetric fog, anamorphic lens flare, teal-and-orange color grade, 8k ultra detailed`

### Miniature YouTube (1280x720)
`bold yellow text "TOP 10 SECRETS", shocked person face on right side, bright gradient background, high contrast, YouTube thumbnail style, clean readable text`

Miniature = toujours `image-flux1` (gère le texte) + `--param width=1280 --param height=720`.

## Résolutions par usage

| Usage | Résolution | Ratio |
|-------|-----------|-------|
| Carré (défaut) | 1024x1024 | 1:1 |
| Miniature YouTube | 1280x720 | 16:9 |
| Story/Reel | 720x1280 | 9:16 |
| Cinématique | 1024x576 | ~16:9 |

## Prompt négatif (SDXL)

Court et ciblé : `blurry, deformed, bad anatomy, extra fingers, low quality, watermark, text artifacts`

## Pièges courants

- Prompt trop court = résultat générique. Ajouter des détails concrets.
- Style non spécifié = le modèle choisit aléatoirement. Toujours ancrer le style.
- Texte dans l'image = uniquement `image-flux1` (les autres le déforment).
- Mains = point faible IA. Éviter les poses complexes de mains ou les cacher.
