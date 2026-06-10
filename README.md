<p align="center">
  <img src="docs/banner.svg" alt="ComfyUI Bridge" width="700"/>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/python-3.10+-blue?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/ComfyUI-API_bridge-purple?style=flat-square" alt="ComfyUI"/>
  <img src="https://img.shields.io/badge/deps-zero-brightgreen?style=flat-square" alt="Zero dependencies"/>
</p>

CLI bridge to control ComfyUI via its API. Generate images, video, music, and sound effects from the command line or any AI agent.

## Prérequis

- **Python 3.10+** (aucune dépendance externe — stdlib uniquement)
- **ComfyUI** en cours d'exécution (par défaut sur `http://127.0.0.1:8188`)
- Les modèles nécessaires installés dans ComfyUI

## Configuration

Créer un fichier `.env` ou exporter ces variables avant utilisation :

```bash
# Obligatoire si ComfyUI n'est pas sur localhost:8188
export COMFYUI_URL="http://127.0.0.1:8188"

# Chemin vers le dossier output/ de votre installation ComfyUI
# (utilisé pour supprimer les doublons après téléchargement)
export COMFYUI_OUTPUT_DIR="/chemin/vers/comfyui/output"

# Chemin vers le dossier input/ de ComfyUI (nécessaire pour image-to-video)
export COMFYUI_INPUT_DIR="/chemin/vers/comfyui/input"
```

Sans ces variables, le bridge utilise `http://127.0.0.1:8188` et un chemin relatif `../comfyui/output`.

## Modèles installés

### Images
- **Flux 1 Dev** (`diffusion_models/flux1-dev.safetensors`) — meilleure qualité, 20 steps, lent
- **Z-Image-Turbo** (`diffusion_models/z_image_turbo_fp8.safetensors`) — réalisme photo, 8 steps, rapide
- **Flux 2 Klein 4B** (`diffusion_models/flux-2-klein-4b.safetensors`) — rapide, 4 steps, tous styles
- **SDXL 1.0** (`checkpoints/sd_xl_base_1.0.safetensors`) — fallback

### Vidéo
- **Wan 2.2 T2V 14B** — texte vers vidéo, qualité cinématique, ~5 min pour 5s de vidéo
- **Wan 2.2 I2V 14B** — image vers vidéo (animer une image), même qualité

### Musique
- **ACEStep 1.5 XL Turbo** (`diffusion_models/acestep_v1.5_xl_turbo_bf16.safetensors`)

### Effets sonores
- **MMAudio** (`models/mmaudio/`) — génération d'effets sonores depuis un texte ou une vidéo

### Pas encore dans le bridge (GUI uniquement)
- **Qwen Image Edit** — édition d'image guidée par texte (nécessite image source)

### Modèle non installé (workflow prêt)
- **Qwen-Image 2512** (`image-qwen`) — workflow prêt mais nécessite `qwen_image_2512_fp8_e4m3fn.safetensors`

## Usage

```bash
cd comfyui-bridge

# Lister les workflows
python3 bridge.py --list

# === IMAGES ===

# Haute qualité (Flux 1 Dev) — le meilleur résultat, ~30s
python3 bridge.py -w image-flux1 -p "portrait d'une femme, studio lighting, 8k, detailed"

# Photo-réalisme rapide (Z-Image-Turbo) — ~5s
python3 bridge.py -w image-zturbo -p "portrait d'une femme, studio lighting, 8k"

# Polyvalent rapide (Flux 2 Klein) — ~2s
python3 bridge.py -w image-flux2 -p "un chat sur la lune, digital art"

# Avec prompt négatif (SDXL)
python3 bridge.py -w image-sdxl -p "portrait réaliste" -n "flou, moche"

# Changer la résolution
python3 bridge.py -w image-flux1 -p "paysage" --param width=1280 --param height=720

# === VIDÉO ===

# Texte vers vidéo — Wan 2.2 (qualité cinématique, ~5 min pour 5s)
python3 bridge.py -w video-wan-t2v -p "A cat walking on a beach at sunset, cinematic"

# Texte vers vidéo — LTX-2.3 (plus rapide, avec audio, 1280x720)
python3 bridge.py -w video-ltx -p "A drone shot over a mountain range at golden hour"

# Changer la résolution et la durée (Wan)
python3 bridge.py -w video-wan-t2v -p "Un bateau sur la mer" --param width=848 --param height=480 --param length=49

# Changer la durée (LTX, en secondes)
python3 bridge.py -w video-ltx -p "Waves crashing" --param duration=8 --param fps=25

# Image vers vidéo (Wan 2.2) — animer une image existante
# D'abord copier l'image dans le dossier input/ de ComfyUI, puis :
python3 bridge.py -w video-wan-i2v -p "The character starts walking" --param image=mon_image.png

# === MUSIQUE ===

# Générer de la musique (30 secondes, jazz)
python3 bridge.py -w music-acestep -p "jazz, piano, saxophone, relaxing" --param duration=30

# Musique avec paroles
python3 bridge.py -w music-acestep -p "pop, catchy, vocals" --param duration=60 --param "lyrics=[Verse]\nHello world\n[Chorus]\nLa la la"

# Paramètres musique avancés
python3 bridge.py -w music-acestep -p "trap, 808, dark" --param duration=30 --param bpm=140 --param "keyscale=E minor" --param language=fr

# === EFFETS SONORES ===

# Générer des effets sonores (5 secondes)
python3 bridge.py -w sfx-mmaudio -p "heavy rain on window, thunder" --param duration=5

# === DIVERS ===

# Dry-run (affiche le workflow sans l'envoyer)
python3 bridge.py -w image-flux1 -p "test" --dry-run

# Sortie dans un dossier custom
python3 bridge.py -w image-flux1 -p "test" --output-dir /tmp/mes-images
```

## Quel workflow choisir ?

### Images

| Workflow | Meilleur pour | Vitesse | Steps |
|----------|---------------|---------|-------|
| `image-flux1` | Qualité max, détails fins, texte dans l'image | ~30s | 20 |
| `image-zturbo` | Photo-réalisme, portraits, produits | ~5s | 8 |
| `image-flux2` | Polyvalent, cartoon, fantaisie, digital art | ~2s | 4 |
| `image-sdxl` | Fallback si les autres posent problème | ~15s | 20 |

### Vidéo

| Workflow | Meilleur pour | Vitesse | Résolution par défaut |
|----------|---------------|---------|----------------------|
| `video-wan-t2v` | Qualité cinématique, mouvements complexes | ~5 min | 640x640, 81 frames (~5s) |
| `video-wan-i2v` | Animer une image existante | ~5 min | 640x640, 81 frames (~5s) |
| `video-ltx` | Rapide, avec audio intégré, HD | ~5 min | 1280x720, ~5s, 25fps |

### Audio

| Workflow | Type | Vitesse |
|----------|------|---------|
| `music-acestep` | Musique (tous genres) | ~30s pour 30s |
| `sfx-mmaudio` | Effets sonores | ~10s pour 5s |

## Styles d'image

Le style est piloté par le prompt — pas besoin de changer de modèle :

- Réaliste : `"photo réaliste de ..., 8k, detailed"`
- Cartoon : `"... in cartoon style, Pixar animation"`
- Peinture : `"... oil painting, impressionist"`
- Fantaisie : `"... fantasy digital art, ethereal"`

## Paramètres vidéo (LTX-2.3)

| Paramètre | Défaut | Description |
|-----------|--------|-------------|
| `duration` | 5 | Durée en secondes |
| `width` | 1280 | Largeur |
| `height` | 704 | Hauteur |
| `fps` | 25 | Images par seconde |
| `seed` | aléatoire | Seed pour reproductibilité |
| `negative` | (vide) | Prompt négatif |

LTX-2.3 génère de l'audio automatiquement (ambiance sonore). Sortie avec 2x upscale spatial intégré + LoRA distillée.

## Paramètres vidéo (Wan 2.2)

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

## Image vers vidéo (I2V) — préparation

L'image source doit être dans le dossier `input/` de ComfyUI :

```bash
# Copier l'image
cp /chemin/vers/mon_image.png $COMFYUI_INPUT_DIR/

# Lancer la génération
python3 bridge.py -w video-wan-i2v -p "The scene comes to life" --param image=mon_image.png
```

L'image sera automatiquement redimensionnée à la résolution cible.

## Structure des sorties

Les fichiers sont automatiquement classés par type de workflow :

```
output/
├── image/    ← image-flux1, image-zturbo, image-flux2, image-sdxl
├── video/    ← video-wan-t2v, video-wan-i2v
├── music/    ← music-acestep
└── sfx/      ← sfx-mmaudio
```

Les fichiers ne sont stockés qu'une seule fois (le doublon côté ComfyUI est supprimé automatiquement).

## Ajouter un workflow

1. Exporter un workflow depuis l'interface ComfyUI au format **API** (menu → Save API Format)
2. Sauvegarder le `.json` dans `workflows/`
3. Optionnel : créer un `_nom.config.json` pour mapper les paramètres (voir `workflows/README.md`)

Le nom du workflow détermine le sous-dossier de sortie : `image-xxx` → `output/image/`, `video-xxx` → `output/video/`, etc.

## Variables d'environnement

| Variable | Défaut | Description |
|----------|--------|-------------|
| `COMFYUI_URL` | `http://127.0.0.1:8188` | URL du serveur ComfyUI |
| `COMFYUI_OUTPUT_DIR` | `../comfyui/output` (relatif) | Dossier output de ComfyUI (pour supprimer les doublons) |
| `COMFYUI_INPUT_DIR` | — | Dossier input de ComfyUI (pour I2V, copier l'image source ici) |
