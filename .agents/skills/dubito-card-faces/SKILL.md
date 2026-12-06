---
name: dubito-card-faces
description: Génère et vérifie les faces et le dos des cartes du tribunal, avec les figures J, Q, K illustrées et le dos au sceau. À utiliser pour régénérer les PNG, modifier les références et contrôler leur import Unity.
---

# Faces des cartes

Contenu attendu dans [ASSETS §1](../../../docs/ASSETS.md#1-phase-2--table-jouable-greybox). Pour les valeurs et leur affichage, suivre [RULES §1](../../../docs/RULES.md#1-résumé), D-102 et D-112. Les textes en jeu passent par `Presentation/CardNames.cs`.

## Générateur

- Un seul script, `tools/cards/generate_cards.py` (Python 3 + Pillow), **déterministe** : même script = mêmes images. Paramètres en tête du fichier (taille, couleurs, police, marges).
- Sortie : `unity/Assets/Dubito/Art/Cards/Faces/<Rank>_<Suit>.png` (ex. `Queen_Hearts.png`, noms alignés sur les enums `CardRank`/`CardSuit` de Core) et `Back.png`. PNG en Git LFS.
- Taille : rapport 63 × 88 (ex. 504 × 704 px, multiples de 4), image pleine et opaque : les coins arrondis viennent du **modèle 3D** (ASSETS §1), pas de transparence.
- Police : libre (OFL), fichier versionné avec sa licence dans `tools/cards/fonts/`. Jamais une police système Windows.

## Lisibilité

Le contenu (valeurs, placements, symboles, dos) est défini dans ASSETS §1. Méthode :

- Contraste fort, fond clair uni, aucun détail fin qui disparaît à distance.
- Tester chaque face réduite à 64 px de large : la valeur doit rester lisible.
- Dos : cadre symétrique, sceau à l'endroit (D-97). Toutes les cartes utilisent la même texture dans le même sens, donc aucune ne se distingue par son orientation.
- Figures J, Q, K et sceau : images validées dans `art/cards/ref/`, recalées sur la couleur de fond `FACE_BG` par le script. Une image 2K de Flow peut avoir une bande parasite en bas : la vérifier avant usage.

## Import dans Unity

- Texture Type Default, sRGB activé, mipmaps activés, compression normale ; Wrap Mode Clamp.
- Un matériau URP/Lit partagé pour le dos ; les faces par matériaux partagés ou un atlas, **pas** de matériau créé à l'exécution par carte.
- Régénérer = relancer le script puis rafraîchir Unity ; les `.meta` existants doivent rester (mêmes noms de fichiers).

## Vérification

- 53 fichiers, noms exacts, aucune face en double.
- Planche-contact et vue en jeu depuis un siège avec un groupe et une révélation. Appliquer les seuils pour les indices et badges du [catalogue DA.7](../../../docs/fiches/DA.7-inventaire-maquettes.md#conventions-de-lecture-et-contrôles-communs) via `dubito-visual-review`.
