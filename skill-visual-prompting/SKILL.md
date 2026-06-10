---
name: visual-prompting
description: Techniques de prompting pour générer des images et vidéos IA de qualité pro. Guides spécifiques Wan 2.2, LTX-2.3, Flux, et workflow character-sheets pour la cohérence visuelle.
---

# Visual Prompting — Guide de création visuelle IA

Transforme un brief en prompt efficace pour les modèles image et vidéo locaux.

## Routing

Selon le besoin, charge la bonne référence :

| Besoin | Référence |
|--------|-----------|
| Vidéo Wan 2.2 (T2V ou I2V) | `references/wan22.md` |
| Vidéo LTX-2.3 (T2V HD + audio) | `references/ltx23.md` |
| Image (Flux, Z-Turbo, SDXL) | `references/image-prompting.md` |
| Personnage cohérent entre scènes | `references/character-sheets.md` |

## Principes universels

### Structure d'un prompt fort

1. **Sujet** — description concrète (pas "une femme" → "a woman in her 30s, dark hair, red coat")
2. **Scène** — environnement, éclairage, heure
3. **Action / mouvement** — verbes explicites (vidéo) ou pose (image)
4. **Style** — esthétique, palette, grain, rendu

### Faible vs fort

| Faible | Fort |
|--------|------|
| "Un chien" | "A golden retriever running through a sunlit meadow, grass swaying, shallow depth of field" |
| "Ville la nuit" | "Tokyo street at night, neon signs, light rain on pavement, camera slowly tracking forward" |
| "Une femme dans un café" | "A woman in her 30s sits by the window of a Parisian cafe, rain on glass, warm tungsten light, she stirs her coffee" |

### Vocabulaire esthétique

- **Cadrage** : `wide shot`, `medium close-up`, `close-up`, `extreme close-up`
- **Angle** : `eye level`, `low angle`, `high angle`, `POV`, `over-the-shoulder`
- **Éclairage** : `volumetric dusk`, `neon rim light`, `soft natural light`, `Rembrandt lighting`
- **Couleur** : `teal-and-orange`, `Kodak Portra`, `warm tone`, `low saturation`, `high contrast`
- **Texture** : `anamorphic bokeh`, `16mm grain`, `shallow depth of field`, `soft focus`
- **Atmosphère** : `overcast`, `rainy`, `fog`, `steam`, `dust motes`

### Ordre pour un projet vidéo complet

Si le brief demande cohérence de personnage :
1. Character sheet (image) → ancrer l'identité
2. Scene still (image) → premier plan de référence
3. Video prompt (I2V) → animer le plan
