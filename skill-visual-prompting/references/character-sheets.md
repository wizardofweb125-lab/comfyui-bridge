# Character Sheets — Cohérence de personnage

Workflow pour créer un personnage réutilisable et cohérent entre images et vidéos.

## Quand utiliser

Quand le brief demande un personnage qui apparaît dans plusieurs scènes. Le character sheet ancre l'identité visuelle AVANT de générer les plans.

## Ordre de production

1. **Character sheet** (image) → ancrer visage, corps, tenue, silhouette
2. **Scene still** (image) → premier plan avec le personnage en décor
3. **Video I2V** → animer le scene still

## Clarifier le brief

Avant de prompter, vérifier :
- Style : photoréaliste, cinématique, anime, 3D, comic ?
- Personnage : âge, genre, morphologie, ethnie si pertinent
- Visage : coiffure, couleur cheveux, structure faciale, yeux, traits distinctifs
- Tenue : vêtements, chaussures, accessoires, props
- Scope : turnaround seul, turnaround + expressions, sheet de production complète

## Structure du prompt

1. Déclarer que c'est un character sheet / turnaround
2. Décrire l'identité du personnage en termes visuels concrets
3. Verrouiller la tenue et la silhouette
4. Spécifier les vues requises
5. Contraintes de cohérence entre panels
6. Background et présentation

## Vues par défaut

- Full-body face
- Full-body 3/4
- Profil
- Dos

**Optionnel** : rangée d'expressions (neutre, joie, colère, surprise — varier clairement), poses de mains, close-ups d'accessoires.

## Langage de cohérence

- `the exact same character in every panel`
- `consistent facial proportions across all views`
- `same hairstyle, same outfit, same colors, same body proportions`
- `clean model sheet presentation`

## Background

Toujours neutre pour un sheet de référence : `white`, `light gray`, `pale beige studio backdrop`. Éclairage uniforme, pas d'ombres dramatiques.

## Template turnaround basique

`Create a clean character turnaround sheet for a single [style] character. The character is [identity]. They wear [outfit]. Show the exact same character in full body from front view, 3/4 view, side profile, and back view. Keep facial proportions, hairstyle, outfit, colors, and body proportions completely consistent across every panel. Clean model sheet presentation, evenly lit, neutral plain background, high detail.`

## Template turnaround + expressions

`Create a professional character sheet for a single [style] character. The character is [identity]. They wear [outfit]. Include full-body front, 3/4, side, and back views, plus a top row of clearly distinct expression studies showing neutral, joy, skepticism, frustration, and surprise. The same exact character must appear in every panel. Clean layout, neutral background, studio lighting.`

## Après le sheet

Pour le scene still : garder identité et tenue du sheet, ajouter décor + cadrage + éclairage. Ne pas changer le costume ou la coiffure.

Pour le video I2V : se concentrer sur le mouvement et la caméra, pas sur la re-description du personnage.
