---
name: dubito-route
description: Point d'entrée de toute tâche Dubito (règles, docs, code Unity, scène 3D, cartes, personnages, réseau, Blender, validation visuelle). Indique quel skill spécialisé charger selon la tâche, et dans quel ordre. À lire en premier dès qu'on commence une tâche dans ce dépôt ou qu'on hésite entre plusieurs skills.
---

# Choisir le bon skill Dubito

Ce skill ne fait qu'orienter. Il ne remplace ni `AGENTS.md` ni les docs.

1. Lire l'étape en cours dans `docs/ROADMAP.md`.
2. Ouvrir la fiche liée depuis la ROADMAP, puis les décisions récentes et les recherches qu'elle cite. Pour DA.7, utiliser la [reprise](../../../docs/reprise-DA.7.md) pour l’ordre des étapes, le [catalogue](../../../docs/fiches/DA.7-inventaire-maquettes.md) pour les états et les [maquettes retenues](../../../art/style/ui/da7/NOTES.md#maquettes-de-linterface-en-partie-validées) pour la cible visuelle. Les captures du prototype documentent l'existant.
3. Charger **seulement** les skills qui correspondent à la tâche (invocation native, sinon lire leur `SKILL.md`). Si aucune ligne ne correspond, continuer directement.

| # | La tâche… | Skill |
|---|---|---|
| 0 | commence une étape de production, ou choisit un outil, une technique ou une méthode | `dubito-conception` (recherche Internet + fiche validée) |
| 1 | demande une décision du propriétaire, ou docs et code se contredisent | `dubito-ask-owner` |
| 2 | ajoute, change ou clarifie une règle du jeu | `dubito-rule-change` |
| 3 | crée ou modifie la structure Unity : asmdefs, dossiers, `.meta`, packages, `.gitignore`, LFS | `dubito-unity-foundation` |
| 4 | écrit ou corrige du code de Core ou des tests, ou s'apprête à déclarer une étape de code finie | `dubito-core-tests` |
| 5 | pilote l'éditeur Unity (Unity CLI, scènes, prefabs, console, captures) | `dubito-unity-editor` |
| 6 | construit la scène 3D : pièce, table, sièges, lumière, matériaux, prefabs | `dubito-unity-scene` |
| 7 | touche au pupitre, à la main, à la caméra, aux entrées, aux messages, aux menus, au résultat ou aux options | `dubito-table-interaction` |
| 8 | crée ou modifie l'apparence des cartes (faces, dos) | `dubito-card-faces` |
| 9 | importe un personnage ou des animations (Mixamo, Humanoid, assis) | `dubito-character-import` |
| 10 | touche à Mirror, au protocole, aux vues privées, à la connexion, au salon, aux départs ou à la revanche Steam | `dubito-mirror-steam` |
| 11 | crée un modèle 3D (objet, décor, personnage) : image → Meshy → Blender → Unity | `dubito-3d-pipeline` (méthode et réglages), puis `blender-model-from-reference` pour un modèle fait à la main d'après photos |
| 12 | nettoie, rigge ou exporte un modèle de Blender vers Unity | `blender-to-unity` |
| 13 | prépare un lot de maquettes DA.7, des composants d'interface, des storyboards ou des références de style, d'objet ou de personnage avec Flow | `dubito-art-direction` |
| 15 | prépare la validation d'une maquette, d'une capture en Play, d'une animation ou d'un modèle | `dubito-visual-review` |
| 14 | un changement important est fini (règles, étape de ROADMAP, réseau, confidentialité) | `dubito-cross-review` |

Quand plusieurs lignes s'appliquent, commencer par la conception et les décisions nécessaires (0–1). Pour une règle, suivre l'ordre de `dubito-rule-change` (2), avec le test écrit avant le changement de code (4). Après le travail, appliquer les tests (4), la validation visuelle (15) et la relecture (14) selon le critère de fin de la fiche.
## Skills d'outil (en complément des lignes ci-dessus)

Charger en plus, seulement si la tâche le demande. Les notes « Dans Dubito » de ces skills et les skills `dubito-*` priment.

| Domaine | Skills |
|---|---|
| Blender (toute tâche) | commencer par `blender-core`, qui oriente vers le `blender-*` spécialisé (modélisation, UV, rig, matériaux, éclairage, export…) ; `blender-asset-qa` avant de livrer un modèle |
| Modèle d'après photos | `blender-model-from-reference` (méthode Dubito) + `blender-image-to-3d` (comparaison mesurée aux photos) |
| Export Blender → Unity | `blender-to-unity` + `blender-export-pipelines`, `blender-game-optimization` |
| Gestes, prises de tournage et capture de mouvement | Catalogue DA.7 pour les storyboards. Quand DA.4 démarre, partir de [D-106 et de sa recherche](../../../docs/research/2026-11-29-MOCAP-OPEN-SOURCE.md), puis `blender-animation` et `dubito-character-import` |
| Unity CLI officiel | `unity-cli`, `unity-pipeline` (et l'index `using-unity` du plugin Unity) |
| Effets, sensations (poses, révélation) | `game-feel` |
| Images Nano Banana Pro (MCP `google-flow`, skill du PC) | `google-flow-image` ; pour Dubito, `dubito-art-direction` prime |
| Bug ou test qui échoue sans cause évidente | `systematic-debugging` |
| Conception, playtests (phase 5) | `game-designer` |

**Rangés à part** (dans `.agents/skills-library/`, non chargés automatiquement pour garder la liste des skills courte) : `blender-addon-development`, `blender-clothing`, `blender-facial-shapekeys`, `blender-geometry-nodes`, `blender-hair-grooming`, `blender-sculpting`, `blender-simulation`, `blender-time-of-day`, `blender-video-editing`, `blender-weather-fx`, `blender-environment-kits` (terrain, biomes) ; et, pour plus tard, `audio-design` (sons, phase 5), `create-game-assets` (assets 2D, licences ; les cartes restent `dubito-card-faces`), `steam-publish` (publication Steam). Si une tâche en a vraiment besoin, lire directement `.agents/skills-library/<nom>/SKILL.md`.

Une validation déjà donnée par le propriétaire dans la conversation vaut pour l'étape 1.

Répartition Claude / Codex : voir `AGENTS.md`, section « Claude et Codex ».
