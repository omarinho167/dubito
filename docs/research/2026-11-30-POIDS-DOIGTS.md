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
