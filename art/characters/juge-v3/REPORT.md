# Juge v3 — rapport Codex, 2026-11-30

**Intégration non livrée : arrêt au contrôle des mains.** Les essais ne satisfont pas le critère « poing et index pointé propres ». Le brief propose de corriger les poids en cas de déformation, mais la [fiche validée](../../../docs/fiches/3D.1-juge.md) impose « maillage et poids Meshy gardés tels quels ». Cette dernière fait foi. Conformément au [brief](BRIEF-CODEX.md), aucun compromis n'a été substitué et aucune question n'a été envoyée en cours de tâche.

## Préparation conservée

- Source FBX : **206 427 triangles**, **165 092 sommets** après séparation des coutures FBX, **66 os**, dont **30 os de doigts**. Hauteur **1,820 m**. Aucun Decimate, remesh, fusion, suppression ou changement de poids.
- Poids inchangés : empreinte avant/après `71b6d3be26ee817223a20667f2c890a9bd86660f1defa38a6349d6856d4a865b` ; quatre influences maximum, aucun sommet sans poids. Mesures : [preservation.json](review/preservation.json).
- Source de travail : [juge-v3-unity.blend](juge-v3-unity.blend). Coordonnées FBX appliquées, échelles unitaires, personnage face à −Y dans Blender. Orientation finale Unity non vérifiée faute d'export.
- [prepare_juge.py](prepare_juge.py) prépare les textures URP dans `textures/` : couleur et normales Meshy natives **4096²** ; métallique/rugosité natives **2048²**, conditionnées en MetallicSmoothness **4096²** par duplication des texels (R = métallique, A = 1 − rugosité). Ce conditionnement n'ajoute pas de détail.
- [darken_glasses.py](darken_glasses.py) affecte un matériau **#2A2420** aux faces de la monture. Résultat préparatoire : frontières triangulaires visibles en très gros plan, donc à reprendre avant livraison.
- [poses_juge.py](poses_juge.py) adapte les six poses D-110 : paquet bas, paquet levé, main posée, pince, pointe, poing. Flexion par quaternion dans la base propre de chaque phalange, normale de paume dérivée des os ; opposition du pouce distincte. **Poses de travail, pas des clips exportés.**

## Défauts et preuves

**24 PNG Blender**, tous rendus sur **RTX 3070 / Cycles GPU OptiX** (32 échantillons), dans [review/](review/).

Images prioritaires : [poing sans normal map](review/poses/poing_sans_normal.png), [index pointé](review/poses/pointe_proche.png), [paquet levé](review/poses/paquet_leve_proche.png). Le [filaire du poing](review/poses/poing_wire.png) complète le diagnostic.

Les flexions présentent des pincements et des plis marqués, persistants sans normal map. Le poing modéré testé utilise 60°/65°/40° : **87 arêtes de la main gauche s'étirent à plus de 2×**, maximum **4,32×** (arêtes au repos >0,5 mm). Le poing reste trop ouvert ; la prise levée masque trop les cartes et comporte des intersections. Les mains à plat demandent aussi un réglage de contact avec la table. Mesures et poids des sommets concernés : [deformation.json](review/deformation.json), reproductibles avec [check_deformation.py](check_deformation.py).

Ces observations établissent l'échec des poses produites, **pas l'impossibilité définitive du modèle**. Une correction de skinning est une piste à vérifier ; elle n'a pas été tentée sous D-122. Le v3 n'a pas été testé comme Avatar Humanoid dans Unity.

## Vérifications et état final

- [QA Blender](review/qa.json) : aucun défaut bloquant détecté au repos ; zéro face dégénérée, zéro normale incohérente, zéro sommet sans poids. Avertissements : 49 139 sommets coïncidents conservés (coutures FBX), comparaisons z-fighting/îles flottantes **non exécutées** au-delà du seuil de 200 000 triangles. Ce QA au repos ne valide pas les déformations.
- `dotnet test .\tests\Dubito.Core.Tests --logger "trx;LogFileName=juge-v3-core.trx" --results-directory art/characters/juge-v3/review/tests` : **339/339**, zéro échec, sortie 0. [TRX](review/tests/juge-v3-core.trx).
- Depuis `unity/`, `unity command test run --mode editor --filter-type Assembly --filter Dubito.Tests --format json` : **429/429**, zéro échec/ignoré, sortie 0. [XML frais du lancement](review/tests/juge-v3-unity.xml), début 19:17:05 UTC, fin 19:17:16 UTC.
- Console Unity finale : **0 erreur, 0 avertissement**, compilation réussie. CLI 1.1.0, Unity 6000.3.29f1.
- **Aucun fichier Unity modifié à la fin** : les copies préparatoires ont été retirées et l'ancienne couleur restaurée. `CHR_Juge.fbx` et son `.meta` sont intacts. Le dossier `_Recovery` déjà présent au début n'a pas été touché.
- Non exécutés après l'arrêt : export FBX, clips `Pose_*`, ajout des deux sockets, reconstruction des assets/scène, contrôle v3 en Play, captures Unity. Les tests verts portent donc sur **l'ancien juge**, pas sur l'intégration v3.
- Tous les processus Blender lancés sont terminés ; aucun travail en arrière-plan ne subsiste. Unity reste ouvert en Edit Mode ; auto-tick remis à `false`. Aucun appel Meshy/Flow, aucun crédit dépensé, aucun commit. ROADMAP et fiche non modifiées.

## Sources

[Note de recherche et limites](../../../docs/research/2026-11-30-JUGE-V3-DEFORMATION.md). Sources principales : [API Blender PoseBone](https://docs.blender.org/api/current/bpy.types.PoseBone.html?highlight=bpy+bone), [Avatar Humanoid Unity 6000.3](https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/configuringthe-avatar), [canaux Metallic/Smoothness Unity](https://docs.unity.com/en-us/engine/6000.3/manual/materials-and-shaders/built-in/shader-built-in-configure-properties/standard-shader-material-parameter-metallic). Guides locaux lus : `unity-cli/references/playmode-verification-loop.md` et documentation Pipeline `commands/scripts.md`, `capture.md`, `build-and-compilation.md`.
