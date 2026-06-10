# Vidéo — Détails workflows génération vidéo

## Quel workflow choisir

| Workflow | Type | Résolution défaut | Audio | Vitesse |
|----------|------|-------------------|-------|---------|
| `video-wan-t2v` | Texte → vidéo | 640x640, 81 frames (~5s) | Non | ~5 min |
| `video-wan-i2v` | Image → vidéo | 640x640, 81 frames (~5s) | Non | ~5 min |
| `video-ltx` | Texte → vidéo | 1280x720, 5s | Oui (ambiance auto) | ~5 min |

## video-wan-t2v — Texte vers vidéo (Wan 2.2)

Qualité cinématique, mouvements complexes. Deux passes (high/low noise).

| Paramètre | Défaut | Description |
|-----------|--------|-------------|
| `width` | 640 | Largeur (multiples de 16) |
| `height` | 640 | Hauteur (multiples de 16) |
| `length` | 81 | Nombre de frames (4n+1 : 17, 33, 49, 65, 81) |
| `fps` | 16 | Images par seconde |
| `seed` | aléatoire | Seed pour reproductibilité |

Durée = `length / fps`. Avec les défauts : 81/16 ≈ 5 secondes.

Résolutions recommandées (GPU 24 Go VRAM) :
- 640x640 — carré, le plus rapide
- 848x480 — 16:9 paysage
- 480x848 — 9:16 portrait (Stories/Reels)

```bash
# Cinématique carré
python3 bridge.py -w video-wan-t2v -p "A cat walking on a beach at sunset, cinematic, slow motion"

# Paysage 16:9
python3 bridge.py -w video-wan-t2v -p "Drone shot over a mountain range at golden hour" \
  --param width=848 --param height=480

# Portrait (Reels)
python3 bridge.py -w video-wan-t2v -p "A person dancing in the rain, slow motion" \
  --param width=480 --param height=848
```

## video-wan-i2v — Image vers vidéo (Wan 2.2)

Anime une image existante. Mêmes paramètres que `video-wan-t2v` + le paramètre `image`.

**Prérequis** : l'image source doit être dans le dossier `input/` de ComfyUI.

```bash
# Copier l'image
cp /chemin/vers/image.png $COMFYUI_INPUT_DIR/

# Animer
python3 bridge.py -w video-wan-i2v -p "The character starts walking forward" --param image=image.png
```

L'image est automatiquement redimensionnée à la résolution cible.

## video-ltx — Texte vers vidéo HD + audio (LTX-2.3)

Génère vidéo HD avec audio ambiant automatique. Upscale 2x intégré + LoRA distillée.

| Paramètre | Défaut | Description |
|-----------|--------|-------------|
| `duration` | 5 | Durée en secondes |
| `width` | 1280 | Largeur |
| `height` | 704 | Hauteur |
| `fps` | 25 | Images par seconde |
| `seed` | aléatoire | Seed pour reproductibilité |
| `negative` | (vide) | Prompt négatif |

```bash
# HD avec audio
python3 bridge.py -w video-ltx -p "Waves crashing on rocky shore, cinematic, 4k"

# Durée longue
python3 bridge.py -w video-ltx -p "Timelapse of clouds over a city skyline" --param duration=8
```

## Guide de prompt vidéo

### Structure d'un bon prompt

1. **Sujet** — ce qui est dans le plan (personne, objet, scène)
2. **Action / mouvement** — ce qui bouge et comment (marche, zoom caméra, vent dans les arbres)
3. **Style & qualité** — rendu visuel (cinématique, 4K, éclairage doux)

### Exemples faible vs fort

| Faible | Fort |
|--------|------|
| "Un chien" | "A golden retriever running through a sunlit meadow, grass swaying, shallow depth of field" |
| "Quelqu'un boit un café" | "Close-up of hands holding a white cup, steam rising, morning light from the left, cozy café background" |
| "Ville la nuit" | "Tokyo street at night, neon signs, light rain on pavement, camera slowly tracking forward" |

### Vocabulaire caméra

- **Mouvement** : `"slow zoom in"`, `"pan left to right"`, `"dolly forward"`, `"static shot"`, `"handheld"`
- **Rythme** : `"gentle movement"`, `"slow motion"`, `"smooth transition"`, `"subtle motion"`
- **Qualité** : `"4K"`, `"cinematic"`, `"film grain"`, `"professional"`, `"high detail"`

### Spécifique image-to-video (I2V)

L'image définit déjà la scène. Le prompt doit décrire **ce qui bouge**, pas re-décrire la scène.

| Type de contenu | Prompt mouvement |
|-----------------|------------------|
| Portrait | `"Subtle breathing, soft blink, slight head turn"` |
| Paysage | `"Clouds moving, water ripple, grass sway"` |
| Produit | `"Soft rotation on stand, reflection shift"` |
| Logo / graphique | `"Clean fade-in, gentle scale or float"` |

À éviter en I2V :
- Re-décrire toute la scène (l'image le fait déjà)
- Mouvements contradictoires (`"zoom in"` + `"zoom out"`)
- Trop d'éléments en mouvement dans un clip court

### Choix du workflow

- Wan = meilleure qualité de mouvement et cohérence
- LTX = meilleure résolution (HD) + audio ambiant automatique
