# Brief Codex : intégrer le nouveau juge (3D.1, D-118)

À donner tel quel à un agent `codex:sol` (effort high, sandbox full-access). Claude vérifie et commite. Fiche de conception validée : `docs/fiches/3D.1-juge.md` (fait foi en cas d'écart). Recherche : `docs/research/2026-11-30-INTEGRATION-PERSONNAGE-RIGGE.md`.

Projet Dubito, dépôt `C:\Users\sleep\Desktop\Dubito`. Lis `AGENTS.md`, `.agents/skills/dubito-route/SKILL.md`, puis suis `dubito-3d-pipeline`, `blender-core`, `blender-to-unity`, `blender-character-rigging`, `blender-animation`, `dubito-character-import`, `blender-asset-qa`. Travail séquentiel, aucun processus en arrière-plan après ton rapport, aucun appel Meshy ni Flow, rendus et cuissons sur GPU (OptiX, jamais Cycles CPU). Pas de commit.

## Entrées

- Modèle riggé Meshy : `art/characters/juge-v3/meshy/rig/rigged.fbx` (et `.glb`) : 206 427 triangles, 1,82 m perruque comprise, squelette `unity_humanoid` de 66 os, 3 os par doigt, maillage pondéré. Textures PBR 4K : `art/characters/juge-v3/meshy/multi/texture_*.png`. Version non réduite : `model-pre-remesh.glb`.
- Vues validées : `art/characters/juge-v3/ref/juge-*.png`. Fiche : `docs/ASSETS.md` §5 (mains de taille réelle, lunettes rondes à monture moyenne sombre).
- Ancien juge (à remplacer) et ses scripts : `art/style/2-tribunal/meshy/` (`poses_juge.py`, `export_poses_juge.py`, `juge-v2-unity.blend`) ; dans Unity : `unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx`. Poses de mains et prise des cartes : D-110 et `docs/research/2026-11-29-PRISE-CARTES.md`.

## À faire (version D-124, remplace les essais de poids)

0. **Ne touche pas aux poids** : ceux de Meshy sont validés (D-124) par le test des muscles Humanoid (`art/characters/juge-v3/unity_finger_test.cs`, captures `review/unity-doigts-muscles.png`). N'utilise plus les poses construites dans Blender ni les essais de poids refaits.
1. Blender : partir de `meshy/rig/rigged.fbx` d'origine (maillage, os et poids intacts, D-122) ; textures URP déjà préparées (`prepare_juge.py`) ; **monture des lunettes sombre** (#2A2420) sans arêtes triangulaires visibles (reprendre `darken_glasses.py`, de préférence par la texture plutôt que par un matériau à la face). Ajouter les deux points d'accroche `CardSocketBas` / `CardSocketLeve` comme os enfants de `RightHand` (orientation et position d'après D-110 et `docs/research/2026-11-29-PRISE-CARTES.md`, ajustées aux nouvelles proportions). Export FBX pour Unity : **remplacer** `unity/Assets/Dubito/Art/Characters/Juge/CHR_Juge.fbx` (même nom, `.meta` conservé), textures à côté, Humanoid, les 30 os de doigts associés.
2. Unity : les **poses de mains D-110** (paquet bas, paquet levé, main posée, pince, pointe, poing) deviennent des **clips de muscles Humanoid** créés par un script d'éditeur (courbes de muscles, doigts entre environ -0,7 et +1, jamais -1), rangés dans `unity/Assets/Dubito/Art/Characters/Juge/Poses/`. Adapter `DubitoAssetBuilder` (aujourd'hui il cherche des clips `Pose_*` dans le FBX) pour qu'il utilise ces clips, sans changer `SeatedOpponentHands` au-delà du nécessaire. Le paquet suit `CardSocketBas` / `CardSocketLeve` comme avant.
3. Lancer `Dubito/Build Phase 2 Assets` puis `Dubito/Build Table Scene` (éditeur ouvert, `unity command script eval`).
4. Vérifier en Play à 4 joueurs (captures `unity command capture game_view --source camera --camera SeatCamera`, et des captures rapprochées des mains) : juges assis face à la table, paquet tenu dans la main droite sans traverser les doigts, mains à plat sur la table, poing et pointe propres. Tests : `unity command test run --mode editor --filter-type Assembly --filter Dubito.Tests` (429) et `dotnet test` (339), zéro erreur console.

## Recherche

Quand tu bloques ou choisis une technique, cherche sur Internet (doc officielle Unity/Blender/Meshy d'abord, puis forums récents) et cite tes sources dans le rapport (D-121). Ne m'écris pas de question en cours de route : si un point de la fiche est impossible, arrête-toi et explique dans ton rapport.

## Critère de fin

Nouveau juge en jeu à la place de l'ancien, poses et paquet fonctionnels, captures dans `art/characters/juge-v3/review/`, zéro erreur console, tests verts, rapport court `art/characters/juge-v3/REPORT.md` (triangles, os, poses, défauts restants).
