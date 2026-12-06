---
name: dubito-visual-review
description: Prépare des preuves visuelles (captures Unity depuis un siège, rendus Blender, comparaison avec une photo de référence) et les présente au propriétaire de Dubito pour validation, avec une question à choix multiples. À utiliser avant de déclarer fini tout ce qui se voit à l'écran (scène, modèle 3D, cartes, animation, interface).
---

# Faire valider le visuel par le propriétaire

Le propriétaire valide ce qui se voit (`AGENTS.md` règle 7). Indiquer ce que la revue établit pour la maquette, le rendu ou la session en Play.

## 1. Contrôler d'abord soi-même

- Dans Unity, vérifier la console et capturer la Game View depuis la caméra du siège, en Play si l'état montré en dépend. Vérifier les points de vue concernés et les groupes à 2, 4 et 6 joueurs si la disposition change.
- Pour les maquettes et l'interface DA.7, appliquer D-174 et les [contrôles communs du catalogue](../../../docs/fiches/DA.7-inventaire-maquettes.md#conventions-de-lecture-et-contrôles-communs). Mesurer les textes, les indices et les contrastes sur le fichier final. Vérifier les comptes, les libellés, les informations visibles par siège et les repères D-175.
- Blender : `render_viewport_to_path` ou capture de la zone 3D, depuis les mêmes caméras que les références (`blender-model-from-reference`).
- Lister ce qu'on voit et ce qui cloche (objet absent, hors cadre, traversée, illisible, trop sombre). Corriger ce qui est objectivement faux avant de montrer.

## 2. Préparer ce qu'on montre

- Légender chaque image par le siège, l'état ou l'ID du catalogue. Pour un choix ponctuel, montrer les vues nécessaires à la comparaison. Pour DA.7, montrer le lot prescrit en entier selon la [fiche et son catalogue](../../../docs/fiches/DA.7-inventaire-maquettes.md#ordre-de-production).
- Pour un modèle d'après photo : image côte à côte **référence | rendu**, même angle.
- Ranger les images dans `docs/review/<date>-<sujet>/` seulement si elles servent plus tard ; sinon dans un dossier temporaire.
- Les envoyer au propriétaire (outil d'envoi de fichiers ou chemin cliquable). Dire honnêtement ce qui n'a pas été vérifié (mouvement, ressenti, autre résolution).

## 3. Demander

- Poser une question à choix multiples (`dubito-ask-owner`) sur les points présentés, recommandation en premier.
- Pour le mouvement, les changements d'état et le ressenti, préparer l'essai en Play et indiquer précisément ce que le propriétaire doit observer.

## 4. Après

- Validé : cocher l'étape dans la ROADMAP si c'est son critère de fin.
- Refusé ou « Autre » : appliquer, puis recommencer ce skill. Une préférence durable (style, taille, couleur) devient une ligne de DECISIONS ou d'ASSETS.
