---
name: dubito-character-import
description: Importe et contrôle les personnages Humanoid de Dubito dans Unity. À utiliser pour le juge et le mannequin, les clips assis, les poses de mains, la prise du paquet et le placement à table.
---

# Personnages dans Unity

Lire [ASSETS §5](../../../docs/ASSETS.md#5-personnage-jouable-fiche-da6) et [UX §2](../../../docs/UX.md#2-la-scène). Pour le juge, partir de la fiche 3D.1 liée à la ROADMAP et passer par `dubito-3d-pipeline` et `blender-to-unity`. Le mannequin Y Bot reste la référence de la phase 2 (D-43).

## Fichiers

- Les sources et scripts du juge v3 se trouvent dans `art/characters/juge-v3/`. Vérifier le FBX effectivement référencé par le prefab et l'état d'intégration indiqué en 3D.1. Pour le mannequin, garder les bruts dans `art/mixamo/` et les FBX importés dans `unity/Assets/Dubito/Art/Characters/Mannequin/`.
- Un FBX « personnage » (avec maillage, T-pose) et un FBX par animation (« Without Skin »).

## Import

1. Personnage : Rig → **Animation Type Humanoid**, Avatar Definition **Create From This Model** ; Configure → tous les os obligatoires verts, T-pose correcte. Échelle : vérifier la hauteur (≈ 1,8 m debout) ; ne jamais corriger en mettant le prefab à l'échelle 100.
2. Animations : Rig Humanoid. **Copy From Other Avatar** (celui du personnage) seulement si le squelette est identique (animations Mixamo téléchargées appliquées au même Y Bot) ; sinon **Create From This Model** et laisser Unity recibler (retargeting Humanoid). Onglet Animation : **Loop Time** pour les boucles (assis au repos) ; **Root Transform Rotation / Position (Y et XZ) : Bake Into Pose**, basé sur l'original, pour que le personnage reste sur place.
3. Matériaux : extraire et passer en **URP/Lit** ; un matériau de base + une teinte par siège (propriété de couleur ou `MaterialPropertyBlock`), sans dupliquer les textures.

## Animator

- Un Animator Controller `AC_SeatedOpponent` : état par défaut « Sitting Idle » en boucle ; réactions courtes (penser, rire, désapprouver) déclenchées par un paramètre puis retour au repos.
- Décaler le début de la boucle par siège (offset aléatoire) pour éviter six mannequins synchrones.
- L'Animator ne lit que la présentation (événements « a posé », « a perdu un doute »), jamais l'état de jeu caché.

## Assis à la table

- Vérifier le prefab d'adversaire et son ancrage. Régler la position de l'assise pour que le bassin repose sur la chaise et que les pieds touchent le sol (`ASSETS §2`).
- Mains près du bord de table : si les mains traversent la table, corriger par la position du siège d'abord ; IK seulement si nécessaire.
- Pour le paquet adverse de UX §2, calibrer le point d'attache sur la main et vérifier le suivi via `SeatedOpponentHands`. `HandFan` reste le nom de l'ancrage historique. Pour les doigts du juge, reprendre `JudgeHandPoseBuilder` et le test Humanoid référencé dans `dubito-3d-pipeline`.

## Pour aller plus loin

La documentation Scenario Labs (MIT) dans `references/scenario-animation/` couvre l'Animator, les clips et les signaux. Utiliser Unity CLI pour les manipuler dans Dubito.

## Vérification

- Vérifier en Play le paquet tenu et de dos, le poignet et la manchette au repos et en mouvement. À six places, contrôler les traversées de chaise ou de table, le décalage des boucles et la lecture des identités de siège.
- Captures depuis un siège et vue de côté, puis présentation au propriétaire : `dubito-visual-review`.
