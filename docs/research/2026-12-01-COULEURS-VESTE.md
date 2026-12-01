# Changer la couleur de la veste du juge par siège (Unity URP)

## Question

Donner à chaque juge une veste de couleur différente (D-103 : rouge, bleu nuit, vert, prune, ocre, gris ardoise), le reste identique, sans alourdir le jeu.

## Ce qu'on a trouvé

1. **Une teinte multipliée ne colore pas le noir.** Notre veste est presque noire (`#1E1B22`, ASSETS §6) : multiplier par une couleur la laisse noire. Les guides de recoloration conseillent une base en gris moyen ou clair, dont on garde l'ombrage, puis la teinte.
2. **Un matériau par variante, pas de MaterialPropertyBlock.** En URP, la doc Unity déconseille les MaterialPropertyBlock (ils cassent le SRP Batcher) et recommande des matériaux différents. Fortnite (UEFN) procède pareil : texture × couleur, puis une instance de matériau par variante.
3. **Autres pistes** : un masque dans un shader sur mesure (un seul matériau, couleur passée par « Renderer Shader User Value », Unity 6) ; ou six copies de la texture 4K (environ 21 Mo de plus chacune).

## Ce que ça donne pour Dubito

Séparer la veste du juge dans son propre matériau à l'export Blender (faces sombres du buste, des bras et des revers, sans chaussures, lunettes ni pantalon), et passer ses pixels en gris clair en gardant l'ombrage. Dans Unity, six matériaux URP/Lit standard, avec la couleur dans `_BaseColor`, plus un matériau noir. Aucun shader sur mesure, une seule texture, un appel de dessin de plus par juge.

## Sources

- [Unity 6.3 : SRP Batcher et MaterialPropertyBlock](https://docs.unity3d.com/Manual/SRPBatcher-Incompatible.html)
- [Unity : propriétés de matériau et batching](https://docs.unity3d.com/Manual/DrawCallBatching-Properties.html)
- [Unity : Renderer Shader User Value](https://docs.unity3d.com/Manual/renderer-shader-user-value-intro.html)
- [Unity Discussions : propriétés uniques par renderer (masque RGBA)](https://discussions.unity.com/t/unique-material-properties-per-renderer/945183)
- [Epic : modifier un vêtement dans UEFN (texture × couleur, instances)](https://dev.epicgames.com/documentation/en-us/fortnite/modify-a-clothing-asset-in-unreal-editor-for-fortnite)
- [Foundry Colorway : recoloration de textures](https://learn.foundry.com/colorway/content/user_guide/texture_recoloring.html)
