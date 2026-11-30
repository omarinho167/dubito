# Juge v3 — reprise D-123, 2026-11-30

**Échec du critère de déformation ; arrêt avant Unity.** Les poids automatiques Blender et Surface Heat Diffuse Skinning, dans deux réglages, ont été calculés mais aucun essai ne respecte la limite de 1,5× sur les six poses. Aucun remplacement n'a été effectué. Autorité : [fiche 3D.1 validée](../../../docs/fiches/3D.1-juge.md), D-123 et consigne de cette reprise.

## Géométrie des mains avant les poids

[audit_hands.py](audit_hands.py), [mesures complètes](review/hand_geometry.json), rendus `rest_Left/Right.png` dans [baseline/renders](review/baseline/renders/).

- Segmentation géométrique par proximité aux chaînes d'os, indépendante des poids. Au-delà de la moitié de la phalange proximale : minimum index/majeur **0,823 mm à gauche**, **0,840 mm à droite** ; annulaire/auriculaire droit **0,994 mm**. Des arêtes relient encore certaines régions à ce niveau (31 index/majeur gauche ; 36 index/majeur, 10 majeur/annulaire, 7 annulaire/auriculaire droits).
- Ces rapprochements sont proches des commissures. Ils ne prouvent pas une membrane anormale : la segmentation par os est approximative et les rendus au repos montrent les doigts séparés. En limitant la mesure aux parties situées après la première articulation (projection >1,05 longueur de phalange proximale), les écarts index/majeur, majeur/annulaire, annulaire/auriculaire sont **12,41 / 14,76 / 16,52 mm à gauche** et **13,15 / 13,79 / 16,00 mm à droite**. **Aucune arête de liaison ni paire de sommets coïncidents** entre ces régions distales ; aucune paire à moins de 1 mm.
- Les **49 139 sommets coïncidents** du modèle entier sont conservés (coutures FBX). Aucun sommet, face ou os source n'a été déplacé, fusionné ou supprimé.

## Méthodes exécutées, dans l'ordre

Blender **5.3.0**, build `02f0899d78e3`, échelle en mètres. Script : [reweight_hands.py](reweight_hands.py).

1. **Armature Deform / Automatic Weights (Bone Heat)** : copies temporaires des mains avec 11 cm d'avant-bras pour le calcul ; seuls les os main, doigts et avant-bras du côté concerné déforment ces copies. Les coutures de position strictement identique sont réunies à 0,1 µm **dans la copie de calcul seulement**. Calcul terminé, aucun sommet non pondéré. Smooth des groupes : facteur **0,5**, **5 passes**, normalisation et maximum **4 influences**.
2. **Surface Heat Diffuse Skinning 3.4.2**, archive officielle annoncée au **2 avril 2022** : même représentation de calcul et même transfert aux indices source. Premier essai : résolution **128**, diffusion **5**, rayons **64**, influences **4**, falloff **0,2**, courbure **3 (Sharp)**, solidify désactivé ; **5 lissages**, facteur 0,5. Deuxième essai : résolution **256**, **20 lissages**, autres paramètres identiques. Les quatre calculs gauche/droite sortent avec le code **0**, aucun sommet non pondéré.

Pour chaque essai, seuls les poids des mains et du raccord poignet/avant-bras sont recopiés. Fondu `smoothstep` entre 60 et 15 mm en amont du poignet, poids entièrement nouveaux au-delà. Poids du reste du personnage préservés exactement. Les lissages concernent la représentation de calcul ; les sommets de couture reçoivent les mêmes poids calculés. Le maillage livré n'est jamais reconstruit.

Surface a été chargé et enregistré uniquement dans les processus Blender de ce travail, sans sauvegarde des préférences. Son interface utilise un opérateur modal ; les mêmes fonctions d'export/import et le même `shd.exe` ont été appelés **synchroniquement**, sans modifier l'add-on. Installation temporaire retirée après les essais.

Licence : le [dépôt officiel](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning) et son [LICENSE](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning/blob/master/LICENSE) annoncent **MIT** ; le Python de l'archive précompilée porte **GPL-2.0-or-later**. Cette différence est signalée, aucun code ou binaire tiers n'est livré au dépôt. SHA-256 de l'archive : `b1b3c42bfdb297eb30117343627b5482f183462ef641f3defed1fdf3fdc9a333`.

**Robust Weight Transfer non exécuté** : il nécessite une source de poids fiable ; aucune n'est fournie ici. Transférer les poids Meshy ou un essai refusé n'apporterait pas cette source. Surface est l'alternative gratuite essayée à l'étape 3 (« Surface … ou Robust »). Aucun asset externe utilisé ; aucun repli CC0 entrepris.

## Résultats mesurés

[check_deformation.py](check_deformation.py) est corrigé : **deux mains**, **six poses**, seuil **>1,5×**, arêtes au repos **>0,5 mm**. Les masques géométriques fixes incluent les poignets ; une arête est retenue si au moins une extrémité est dans la zone. **18 923 arêtes à gauche + 15 087 à droite** par pose. L'ancien contrôle ne couvrait que la gauche et comptait >2× avec une sélection dépendante des poids : les nouveaux chiffres ne sont pas directement comparables à l'ancien rapport.

Chaque cellule = **maximum G/D confondus ; nombre total d'arêtes >1,5× sur les deux mains**. Limite attendue : maximum ≤1,50× et zéro arête.

| Pose | Meshy source | Chaleur + 5 lissages | Surface 128 + 5 | Surface 256 + 20 |
|---|---:|---:|---:|---:|
| Paquet bas | 3,49× ; 146 | 7,65× ; 1 286 | 5,64× ; 169 | 3,97× ; 143 |
| Paquet levé | 5,09× ; 290 | 6,43× ; 1 213 | 6,50× ; 455 | 4,41× ; 578 |
| Pince | 5,42× ; 564 | 8,29× ; 1 583 | 5,64× ; 612 | 4,06× ; 639 |
| Index pointé | 6,45× ; 702 | 9,23× ; 1 826 | 5,64× ; 838 | 5,12× ; 877 |
| Poing | 6,73× ; 822 | 12,36× ; 1 662 | 7,18× ; 865 | 5,71× ; 979 |
| Mains posées | 3,52× ; 105 | 7,55× ; 1 236 | 2,97× ; 73 | 2,97× ; 71 |

Exemple Surface 256, poing gauche : arête 179880 au repos **0,952 mm**, déformée **5,437 mm**, ratio **5,710×** (indices et poids détaillés dans le JSON). Les plis/pincements restent visibles sur les doigts et aux poignets. Aucun essai n'est retenu comme résultat acceptable. Ces essais n'établissent pas l'impossibilité absolue de corriger le personnage ; ils établissent leur propre échec au critère fixé.

Preuves complètes, avec les mesures par main et les exemples d'arêtes :

- [Synthèse JSON](review/hand-method-summary.json).
- [Source](review/baseline/deformation.json), [chaleur](review/heat_smooth5/deformation.json), [Surface 128](review/surface_smooth5/deformation.json), [Surface 256](review/surface_r256_smooth20/deformation.json).
- [Planche des quatre essais](review/hands-method-comparison.png) ; [six poses, deux mains, Surface 256](review/hands-six-poses-surface256.png).

**56 nouveaux PNG** (repos et six poses, deux mains, quatre séries), **Cycles GPU OptiX / RTX 3070**, 48 échantillons, débruitage OptiX. Shader neutre sans normal map pour rendre les plis lisibles. Ces planches documentent l'échec, elles ne valent pas validation visuelle du propriétaire. [Preuve du périphérique](review/surface_r256_smooth20/render_device.json). Les moteurs de skinning fournis par Blender et l'add-on sont des calculs CPU sans backend GPU exposé ; aucun rendu/bake CPU n'a été employé.

## Préservation, fichiers et état final

- **206 427 triangles**, **165 092 sommets**, **66 os**, dont **30 os de doigts** ; hauteur **1,820 m**. Géométrie, indices des faces/arêtes, affectations de matériaux et UV identiques avant/après les trois essais : SHA-256 `2cfc8bee062f553f1913970b03b1362075033d704aa74b344ec339053f663c7c`.
- Sommets dont les poids ont changé : chaleur **16 268**, Surface 128 **16 637**, Surface 256 **16 637**. **Zéro changement hors région autorisée**, **zéro sommet sans poids**, **4 influences maximum**, écart de normalisation maximal sur le personnage **1,38×10⁻⁷**. [Chaleur](review/heat_smooth5/weights.json), [Surface 128](review/surface_smooth5/weights.json), [Surface 256](review/surface_r256_smooth20/weights.json).
- [QA frais Surface 256](review/surface_r256_smooth20/qa.json) : zéro erreur au repos, zéro face dégénérée/normale incohérente, aucune influence excédentaire. Avertissements hérités : 49 139 copies de sommets ; contrôles croisés z-fighting/îles flottantes omis au-delà de 200 000 triangles. Ce QA au repos ne valide pas les déformations.
- Source préparée intacte : [juge-v3-unity.blend](juge-v3-unity.blend), textures et monture sombre de la tâche précédente conservées. Essais **non livrables** : [chaleur](juge-v3-heat-smooth5.blend), [Surface 128](juge-v3-surface-smooth5.blend), [Surface 256](juge-v3-surface_r256-smooth20.blend). Ils permettent d'inspecter les poids ; aucun ne remplace la source ni le modèle en jeu.
- **Étapes 3–5 non exécutées après l'échec** : aucun clip `Pose_*` exporté, aucun socket ajouté, aucun remplacement FBX/textures, aucune reconstruction des assets/scène, aucun essai v3 en Play. `CHR_Juge.fbx` et son `.meta` sont intacts ; aucun fichier Unity modifié par cette reprise. `_Recovery` déjà présent est conservé.
- Tests **non relancés** après cet arrêt avant intégration. Les anciens résultats conservés (**429 Unity + 339 .NET**) concernent l'ancien juge ; ils ne valident pas ces nouveaux poids. La console Unity n'a pas été réévaluée dans cette reprise. L'éditeur ouvert n'a pas été piloté ni fermé.
- Aucun processus Blender ou `shd` lancé par la tâche ne subsiste ; aucune installation d'add-on persistante. Aucun appel Meshy/Flow, aucun crédit, aucun asset externe, aucun commit. ROADMAP et fiche non modifiées. Relecture finale par Claude requise avant toute suite.

## Reproduction et sources

Dans PowerShell, avec Blender 5.3 :

```powershell
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' -b art/characters/juge-v3/juge-v3-unity.blend --python-exit-code 1 -P art/characters/juge-v3/reweight_hands.py -- heat 5
$env:JUGE_BLEND = (Resolve-Path art/characters/juge-v3/juge-v3-heat-smooth5.blend).Path
$env:JUGE_METHOD = 'heat_smooth5'
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' -b --python-exit-code 1 -P art/characters/juge-v3/check_deformation.py
```

Pour Surface : extraire l'[archive officielle](https://www.mesh-online.net/shd-blender-addon.zip), puis son `addon/latest/shd.zip` dans un dossier temporaire ; `JUGE_SHD_ADDON` doit désigner `surface_heat_diffuse_skinning`. Exécuter `reweight_hands.py -- surface 5`, ou `JUGE_SHD_RESOLUTION=256` puis `-- surface 20`. Chaque essai repart de `juge-v3-unity.blend`. `review_hands.py` utilise les mêmes variables `JUGE_BLEND` / `JUGE_METHOD` ; [compose_hand_reviews.py](compose_hand_reviews.py) assemble les rendus et les mesures.

[Recherche méthodologique complétée et sources officielles](../../../docs/research/2026-11-30-POIDS-DOIGTS.md) : [Blender Armature Deform](https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html), [outils de poids](https://docs.blender.org/manual/en/latest/sculpt_paint/weight_paint/editing.html), [Mesh Online](https://www.mesh-online.net/voxel.html), [code et issues Surface](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning), [Robust Skin Weights Transfer](https://github.com/rin-23/RobustSkinWeightsTransferCode). Plusieurs pages Blender directes ont renvoyé HTTP 402 ; les extraits indexés et les opérateurs Blender 5.3 installés ont été vérifiés.
