# Prompting Wan 2.2

Guide spécifique pour nos workflows `video-wan-t2v` et `video-wan-i2v`.

## Formule de base

`Sujet + Scène + Mouvement`

## Formule avancée

`Sujet (détails) + Scène (détails) + Mouvement (détails) + Esthétique + Style`

- **Sujet** : apparence concrète (vêtements, matériaux, traits distinctifs)
- **Scène** : environnement, objets, heure
- **Mouvement** : vitesse, amplitude, direction
- **Esthétique** : éclairage, caméra, objectif
- **Style** : direction artistique (cyberpunk, aquarelle, documentaire...)

## Spécifique Image-to-Video (I2V)

L'image ancre le sujet et le style. Le prompt doit se concentrer sur :

`Mouvement + Mouvement caméra`

Ne pas re-décrire ce que l'image montre déjà. Décrire ce qui CHANGE.

## Structure du plan

`Plan d'ouverture → Mouvement caméra → Conclusion`

Un seul clip cohérent, sauf si le brief demande plusieurs plans.

## Langage caméra

Verbes explicites : `pan`, `tilt`, `dolly`, `orbit`, `crane`, `pull back`, `track`.

Préciser direction et vitesse : `slow dolly-in`, `orbit 360°`, `steady tracking right`.

## Stabilité du mouvement

Ancrer le mouvement avec des repères :
- `foreground reeds sway; background mountains remain fixed`
- `slow-motion`, `whip-pan`

## Tags esthétiques (2-6 max)

Garder un set compact et cohérent :
- Cadrage : `wide shot`, `medium close-up`, `extreme close-up`
- Objectif : `shallow depth of field`, `anamorphic bokeh`, `macro lens`
- Lumière : `volumetric dusk`, `neon rim light`
- Couleur : `teal-and-orange`, `Kodak Portra`
- Grain : `16mm grain`, `soft focus`

## Prompt négatif

Court et ciblé sur les artefacts réels :

`bright colors, overexposed, static, blurred details, low quality, extra fingers, malformed limbs, cluttered background`

## Exemples

### Tracking cyberpunk

`A rainy night in a dense cyberpunk market, neon signs flicker overhead. Camera tracks behind a hooded courier weaving through crowds. Volumetric pink-blue backlight cuts through steam vents, puddles reflect the glow.`

### Reveal en pull-back

`Extreme close-up of a mountaineer's ice axe biting into frozen rock. Camera pulls back to reveal the climber and a vast sunrise-lit alpine ridge.`

### Orbit slow-motion

`An orca breaches in crystal-clear Arctic waters. Slow 360° orbital shot around the whale, droplets hang suspended. Pastel polar sunset lighting.`
