# Audio — Détails workflows musique et effets sonores

## music-acestep — Musique (tous genres)

Modèle : ACEStep 1.5 XL Turbo. Génère musique instrumentale ou avec paroles.

### Tous les paramètres

| Paramètre | Défaut | Description |
|-----------|--------|-------------|
| `duration` | 30 | Durée en secondes |
| `lyrics` | (vide) | Paroles avec marqueurs `[Verse]`, `[Chorus]`, `[Bridge]`, `[Outro]` |
| `bpm` | auto | Tempo (ex: 120, 140) |
| `keyscale` | auto | Tonalité (ex: `C major`, `E minor`, `A# diminished`) |
| `language` | auto | Langue des paroles (`fr`, `en`, `es`, etc.) |
| `seed` | aléatoire | Seed pour reproductibilité |

### Exemples

```bash
# Instrumental ambient
python3 bridge.py -w music-acestep -p "ambient, ethereal pads, reverb, slow" --param duration=60

# Pop avec paroles
python3 bridge.py -w music-acestep -p "pop, catchy, female vocals, upbeat" \
  --param duration=45 --param bpm=120 --param "keyscale=C major" \
  --param "lyrics=[Verse]\nLes étoiles brillent ce soir\n[Chorus]\nOn danse jusqu'au matin"

# Trap
python3 bridge.py -w music-acestep -p "trap, 808, dark, hi-hats" \
  --param duration=30 --param bpm=140 --param "keyscale=E minor"

# Jingle court
python3 bridge.py -w music-acestep -p "jingle, corporate, positive, clean" --param duration=10
```

### Tips prompt

- Décrire le genre + instruments + ambiance : `"jazz, piano, saxophone, late night, smoky"`
- Ajouter des adjectifs de texture : `"warm"`, `"crisp"`, `"punchy"`, `"airy"`
- Pour du cinématique : `"orchestral, strings, building tension, epic"`

---

## sfx-mmaudio — Effets sonores

Modèle : MMAudio Large 44k v2. Génère bruitages et ambiances depuis un texte.

### Tous les paramètres

| Paramètre | Défaut | Description |
|-----------|--------|-------------|
| `duration` | 5 | Durée en secondes |
| `steps` | auto | Nombre de steps de débruitage |
| `cfg` | auto | Guidance scale |
| `seed` | aléatoire | Seed pour reproductibilité |
| `negative` | (vide) | Prompt négatif (via `--param negative=...`) |

### Exemples

```bash
# Ambiance
python3 bridge.py -w sfx-mmaudio -p "forest ambiance, birds chirping, gentle breeze" --param duration=10

# Impact
python3 bridge.py -w sfx-mmaudio -p "heavy metal door slam, reverb" --param duration=2

# Transition
python3 bridge.py -w sfx-mmaudio -p "whoosh, fast swoosh, cinematic" --param duration=1

# Ambiance urbaine
python3 bridge.py -w sfx-mmaudio -p "city traffic, distant sirens, car horns" --param duration=8
```

### Tips prompt

- Être spécifique : `"heavy rain on tin roof"` > `"rain"`
- Combiner des éléments : `"footsteps on gravel with distant traffic"`
- Préciser le style : `"cinematic braam, horror"` ou `"8-bit retro jump sound"`
