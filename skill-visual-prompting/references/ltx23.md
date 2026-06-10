# Prompting LTX-2.3

Guide spécifique pour notre workflow `video-ltx`.

## Principe clé : durée d'abord

Adapter la complexité du mouvement à la durée :
- **≤ 6s** : 1 action + 1 mouvement caméra simple
- **~10s** : 2-3 beats d'action + 1 mouvement caméra
- **> 10s** : jusqu'à 4 beats, en séquence claire

Ne pas empiler trop de mouvements simultanés (sujet + caméra + environnement) dans un clip court.

## 8 principes

### 1. Être spécifique (le détail est récompensé)

LTX-2.3 gère bien : sujets multiples, relations spatiales, contraintes stylistiques, étapes d'action détaillées.

### 2. Bloquer la scène comme un réalisateur

Décrire explicitement les positions : gauche/droite, premier plan/arrière-plan, face/dos, distance entre sujets.

### 3. Décrire textures et matériaux

Tissu, finition de surface, texture cheveux, usure environnementale, reflets.

### 4. Conduire le mouvement par des verbes

Spécifier : qui bouge, quoi bouge, comment, quel mouvement caméra. Verbes explicites > phrases abstraites.

### 5. Éviter le langage de photo fixe

Un prompt statique donne un résultat statique. Toujours au moins un élément en mouvement.

### 6. Portrait natif

LTX-2.3 supporte le portrait natif. Pour du vertical, écrire le cadrage intentionnellement en portrait.

### 7. Audio explicite

Décrire l'ambiance sonore, l'intensité, les dialogues si pertinent. LTX-2.3 génère l'audio automatiquement — un bon prompt audio améliore le résultat.

### 8. Complexité adaptée à la durée

Combiner actions + environnement + style + caméra est possible, mais doit rester cohérent et adapté à la durée du clip.

## Structure recommandée

Un seul clip cohérent :

1. Sujet + décor (détails concrets)
2. Disposition spatiale (qui est où)
3. Ancres de texture/matériaux
4. Progression d'action (début → milieu → fin)
5. Mouvement caméra
6. Indices audio (optionnel)

## Spécifique I2V

L'image ancre le visuel. Le prompt décrit ce qui change :
- Verbes d'action et de caméra
- Instructions séquentielles, explicites
- Adaptées à la durée du clip
- Ne pas re-décrire les détails statiques de l'image

## Exemples

### Faible → Fort

- `A woman in a cafe` → `A woman in her 30s sits by the window of a small Parisian cafe. Rain runs down the glass. Warm tungsten interior lighting. She slowly stirs her coffee while glancing at her phone. Background softly out of focus.`

- `Two people talking outside` → `Two people stand facing each other on a quiet suburban sidewalk. The taller man on the left, hands in pockets. The woman on the right, holding a bicycle. Houses blurred in the background.`

- `A dramatic portrait` → `A man stands on a windy rooftop. His coat flaps in the wind. He adjusts his collar and steps forward as the camera tracks right.`
