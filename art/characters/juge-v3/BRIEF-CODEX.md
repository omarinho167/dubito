# Brief Codex : intégrer le nouveau juge (3D.1, D-118)

À donner tel quel à un agent `codex:sol` (effort high, sandbox full-access). Claude vérifie et commite.

Projet Dubito, dépôt `C:\Users\sleep\Desktop\Dubito`. Lis `AGENTS.md`, `.agents/skills/dubito-route/SKILL.md`, puis suis `dubito-3d-pipeline`, `blender-core`, `blender-to-unity`, `blender-character-rigging`, `blender-animation`, `dubito-character-import`, `blender-asset-qa`. Travail séquentiel, aucun processus en arrière-plan après ton rapport, aucun appel Meshy ni Flow, rendus et cuissons sur GPU (OptiX, jamais Cycles CPU). Pas de commit.

## Entrées

- Modèle riggé Meshy : `art/characters/juge-v3/meshy/rig/rigged.fbx` (et `.glb`) : 206 427 triangles, 1,82 m perruque comprise, squelette `unity_humanoid` de 66 os, 3 os par doigt, maillage pondéré. Textures PBR 4K : `art/characters/juge-v3/meshy/multi/texture_*.png`. Version non réduite : `model-pre-remesh.glb`.
- Vues validées : `art/characters/juge-v3/ref/juge-*.png`. Fiche : `docs/ASSETS.md` §5 (mains de taille réelle, lunettes rondes à monture moyenne sombre).
- Ancien juge (à remplacer) et ses scripts : `art/style/2-tribunal/meshy/` (`poses_juge.py`, `export_poses_juge.py`, `juge-v2-unity.blend`) ; dans Unity : `unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx`. Poses de mains et prise des cartes : D-110 et `docs/research/2026-11-29-PRISE-CARTES.md`.

## À faire

1. Blender : version jeu d'environ 40 000 triangles **sans perdre les poids** (Decimate conserve les groupes de sommets ; vérifier mains et visage), UV et textures (base color, normal, metallic/smoothness pour URP), **monture des lunettes sombre** (#2A2420) au lieu de beige. Échelle et orientation comme l'ancien `CHR_Juge.fbx` (Humanoid, face vers +Z dans Unity).
2. Test des doigts : poing, index pointé, main à plat, prise du paquet ; rendus de contrôle dans `art/characters/juge-v3/review/`. Corriger les poids des doigts s'il y a des déchirures.
3. Refaire pour ce squelette les **poses de mains** D-110 (clips d'une image `Pose_<nom>` : paquet bas, paquet levé, main posée, pince, pointe, poing) et les deux os d'accroche `CardSocketBas` / `CardSocketLeve` sous `RightHand`, en adaptant `poses_juge.py` / `export_poses_juge.py` (nouveau script dans `art/characters/juge-v3/`).
4. Exporter et **remplacer** `unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx` (même nom, `.meta` conservé), textures à côté ; Avatar Humanoid valide (doigts mappés). Lancer `Dubito/Build Phase 2 Assets` puis `Dubito/Build Table Scene` (éditeur ouvert, `unity command script eval`).
5. Vérifier en Play (capture `unity command capture game_view --source camera --camera SeatCamera`) : juges assis, paquet dans la main droite, mains à plat sur la table, aucune déformation. Tests : `unity command test run --mode editor --filter-type Assembly --filter Dubito.Tests` (429 attendus) et `dotnet test`.

## Critère de fin

Nouveau juge en jeu à la place de l'ancien, poses et paquet fonctionnels, captures dans `art/characters/juge-v3/review/`, zéro erreur console, tests verts, rapport court `art/characters/juge-v3/REPORT.md` (triangles, os, poses, défauts restants).
