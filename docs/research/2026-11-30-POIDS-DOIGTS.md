# Refaire les poids des doigts d'un personnage IA (juge v3)

Question : les poids des doigts du rig Meshy plissent et étirent les doigts (87 arêtes à plus de 2 fois, jusqu'à 4,32 fois ; `art/characters/juge-v3/REPORT.md`). Comment corriger sans toucher au maillage (D-122) ?

## Ce qu'on retient

1. **Vérifier d'abord la géométrie** : sur un modèle IA, des doigts qui se touchent ou des sommets en double entre deux doigts suffisent à faire plisser. Mesurer l'écart entre doigts avant de repeindre.
2. **Outil intégré de Blender** (Armature Deform, poids automatiques par diffusion de chaleur), appliqué seulement aux sommets des mains, puis plusieurs lissages des groupes de sommets. Peut échouer sur un maillage très dense.
3. **Surface Heat Diffuse Skinning** (Mesh Online, gratuit et open source) : calcul sur la surface, recommandé pour les doigts (les méthodes voxel font bouger le doigt voisin quand les doigts sont proches). Pratique courante : surface pour les mains et le visage, voxel pour le corps.
4. **Robust Weight Transfer** (add-on Blender gratuit, d'après la publication d'Epic Games au SIGGRAPH Asia 2023) : recopie des poids d'un modèle source fiable avec « inpainting » des zones douteuses. Prévu pour les vêtements, pas testé sur des doigts : à essayer.
5. **Repli** : mains riggées sous licence CC0 comme source de poids (ex. « Hands Rigged » sur BlendSwap ; base MakeHuman/MPFB à confirmer). Asset externe : accord du propriétaire requis (AGENTS règle 8).

Critère de réussite proposé : poing et index pointé sans arête étirée au-delà de 1,5 fois sa longueur au repos (script `art/characters/juge-v3/check_deformation.py`), plus revue visuelle.

## Sources

- [Surface / Voxel Heat Diffuse Skinning (Mesh Online)](https://www.mesh-online.net/voxel.html)
- [Voxel Heat Diffuse Skinning, fiche et retours (Superhive)](https://superhivemarket.com/products/voxel-heat-diffuse-skinning)
- [Fil Blender Artists sur l'add-on](https://blenderartists.org/t/addon-voxel-heat-diffuse-skinning/696066)
- [Robust Skin Weights Transfer, code et add-on](https://github.com/rin-23/RobustSkinWeightsTransferCode)
- [Publication Robust Skin Weights Transfer (SIGGRAPH Asia 2023)](https://www.dgp.toronto.edu/~rinat/projects/RobustSkinWeightsTransfer)
- [Article Digital Production sur Robust Weight Transfer (2025)](https://digitalproduction.com/2025/04/04/weight-no-more-streamlining-blenders-weight-painting-with-robust-weight-transfer/)
- [80.lv sur l'add-on de transfert de poids](https://80.lv/articles/grab-this-one-click-blender-tool-for-effortless-weight-transfers)
- [Hands Rigged, CC0 (BlendSwap)](https://blendswap.com/blend/22269)
- [Déformation des doigts d'un modèle riggé (Blender StackExchange)](https://blender.stackexchange.com/questions/347593/why-is-my-rigged-models-finger-deforming-when-moving-the-fingers)

## Précisions d'exécution vérifiées pour D-123

- Blender décrit les poids automatiques comme un calcul de chaleur ; l'absence d'erreur du calcul ne garantit pas la qualité de la déformation. Le contrôle doit porter sur les deux mains, avec une sélection au repos indépendante des poids produits : [Armature Deform Parent](https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html), [outils de poids](https://docs.blender.org/manual/en/latest/sculpt_paint/weight_paint/editing.html). Les ouvertures directes de plusieurs pages du manuel ont renvoyé HTTP 402 ; les extraits indexés et les opérateurs installés dans Blender 5.3 restent consultables.
- Pour garder le maillage livré intact, le calcul peut employer des copies temporaires des mains et d'un segment d'avant-bras. Les copies de sommets identiques des coutures FBX sont réunies **uniquement dans la représentation de calcul** ; les poids sont recopiés aux indices d'origine, avec fondu sur le poignet, lissage, normalisation et quatre influences. Aucun remesh, décimateur ni nouvelle surface n'est nécessaire.
- Le [dépôt officiel Surface Heat Diffuse](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning) publie le code sous [MIT](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning/blob/master/LICENSE). L'[archive officielle précompilée](https://www.mesh-online.net/shd-blender-addon.zip), annoncée au 2 avril 2022, contient un add-on **3.4.2**, dont le fichier Python porte un en-tête **GPL-2.0-or-later**. Cette différence est à conserver dans le rapport, sans qualifier tout le paquet de MIT.
- L'add-on écrit un maillage et les os, appelle son exécutable `shd`, puis relit les poids. Son opérateur utilise une minuterie modale d'interface ; en Blender sans interface, ses mêmes fonctions d'entrée/sortie et son même exécutable peuvent être appelés de manière synchrone. Paramètres officiels : résolution 128, diffusion 5, rayons 64, influences 8 par défaut (limitées à 4 ici), falloff 0,2, courbure « Sharp » 3, détection de solidification désactivée. Le moteur de skinning fourni fonctionne sur CPU ; il n'expose aucun backend GPU, contrairement aux rendus Cycles OptiX.
- Les [issues officielles](https://github.com/meshonline/Surface-Heat-Diffuse-Skinning/issues) comprennent un problème de compatibilité Blender 4.5.3 daté du 28 septembre 2025 ; aucune preuve récente de compatibilité générale avec 5.3 n'y est établie. Vérifier l'exécution réelle plutôt que la supposer.
- [Robust Skin Weights Transfer](https://github.com/rin-23/RobustSkinWeightsTransferCode) est un **transfert depuis des poids source**, avec inpainting. Sans source fiable autorisée, transférer les poids Meshy ou un essai déjà refusé ne constitue pas un repli indépendant. Surface et Robust restent les alternatives de D-123 ; aucune main externe n'est autorisée par cette décision.

Mesures et preuves des essais : [rapport du juge v3](../../art/characters/juge-v3/REPORT.md).

## Conclusion (D-124)

Le test par les muscles Humanoid d'Unity, avec les poids Meshy d'origine, donne un poing (-0,7) et un index pointé propres (`art/characters/juge-v3/review/unity-doigts-muscles.png`). Les échecs mesurés plus haut venaient des poses de test construites dans Blender, pas des poids. Les add-ons n'ont pas été retenus.
