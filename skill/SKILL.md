---
name: comfyui-bridge
description: Générer des médias (musique, effets sonores, images, vidéo) en local via ComfyUI. Appelle bridge.py avec un workflow et un prompt.
---

# ComfyUI Bridge — Génération média locale

Génère musique, effets sonores, images et vidéo via ComfyUI sur GPU local. Zéro API externe, zéro coût.

## Commande

```bash
python3 bridge.py \
  -w <workflow> -p "<prompt>" [--param clé=valeur ...] [-n "<prompt négatif>"]
```

Le fichier généré est affiché en sortie. Les fichiers sont classés dans `output/<type>/` automatiquement.

## Workflows disponibles

### Musique

| Workflow | Modèle | Vitesse |
|----------|--------|---------|
| `music-acestep` | ACEStep 1.5 XL Turbo | ~30s pour 30s de musique |

Paramètres : `duration` (secondes), `lyrics` (avec marqueurs `[Verse]`, `[Chorus]`), `bpm`, `keyscale` (ex: `E minor`), `language` (ex: `fr`).

```bash
python3 bridge.py \
  -w music-acestep -p "jazz, piano, saxophone, relaxing" --param duration=30
```

### Effets sonores

| Workflow | Modèle | Vitesse |
|----------|--------|---------|
| `sfx-mmaudio` | MMAudio Large 44k v2 | ~10s pour 5s |

Paramètres : `duration` (secondes), `steps`, `cfg`, `negative` (prompt négatif via --param).

```bash
python3 bridge.py \
  -w sfx-mmaudio -p "heavy rain on window, thunder" --param duration=5
```

### Images

| Workflow | Modèle | Meilleur pour | Vitesse |
|----------|--------|---------------|---------|
| `image-flux1` | Flux 1 Dev | Qualité max, texte dans l'image | ~30s |
| `image-flux2` | Flux 2 Klein 4B | Polyvalent, cartoon, digital art | ~2s |
| `image-zturbo` | Z-Image-Turbo fp8 | Photo-réalisme, portraits | ~5s |
| `image-sdxl` | SDXL 1.0 | Fallback | ~15s |

Paramètres communs : `width`, `height`, `seed`, `steps`. Prompt négatif via `-n "..."`.

```bash
python3 bridge.py \
  -w image-flux1 -p "portrait studio lighting, 8k, detailed"
```

### Vidéo

| Workflow | Modèle | Meilleur pour | Vitesse |
|----------|--------|---------------|---------|
| `video-wan-t2v` | Wan 2.2 14B | Qualité cinématique | ~5 min |
| `video-wan-i2v` | Wan 2.2 14B | Animer une image | ~5 min |
| `video-ltx` | LTX-2.3 22B | HD + audio intégré | ~5 min |

Wan : paramètres `width`, `height`, `length` (frames, 4n+1), `fps`. Défaut 640x640, 81 frames (~5s).
LTX : paramètres `duration` (secondes), `width`, `height`, `fps`. Défaut 1280x720, 5s.
I2V : ajouter `--param image=nom_fichier.png` (doit être dans le dossier `input/` de ComfyUI).

```bash
python3 bridge.py \
  -w video-wan-t2v -p "A cat walking on a beach at sunset, cinematic"
```

## Sorties

```
output/
├── image/    ← image-*
├── video/    ← video-*
├── music/    ← music-*
└── sfx/      ← sfx-*
```

## Dry-run

Ajouter `--dry-run` pour afficher le workflow sans l'envoyer.

## Détails par type

Voir `references/audio.md`, `references/image.md`, `references/video.md` pour les paramètres avancés et exemples détaillés.
