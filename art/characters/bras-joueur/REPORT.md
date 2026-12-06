# Bras du joueur — Dubito

Deux avant-bras à la première personne, avec les maillages, les UV et les os des doigts des mains greffées du juge v3. Les mains et les manchettes du juge sont reprises à **0,64×** pour obtenir des mains d’environ 19 cm du poignet au bout du majeur. Les poids des doigts ont été lissés sur le maillage greffé. Le dégradé de poids au poignet de la manchette est conservé. Les manches rouge sombre sont prolongées jusqu’au coude.

| Par bras | Triangles |
|---|---:|
| Main et poignet | 10 792 |
| Manchette | 6 528 |
| Manche en velours | 5 120 |
| **Total** | **22 440** |

**44 880 triangles, 34 os, six maillages.** Chaque rig possède un avant-bras, un poignet et 15 os de doigts. Les quatre actions sont des poses tenues sur deux images à 30 i/s. Les noms Blender sont `Gauche_TenirEventail`, `Droite_Repos`, `Droite_Pincer` et `Droite_Pointer`. Le FBX ajoute le préfixe du rig aux noms de prises.

## Montage

- `CardSocket` est un Empty enfant de `LeftHand`, placé à la base de l’éventail. **+Z local** pointe vers le haut des cartes et **+Y local** sort de la face vers les yeux. Dans le repère Blender, son origine dans la pose de tenue est **(0,030 ; −0,400 ; 0,823) m**. La caméra de revue est à **(0 ; 0 ; 1,15) m**, inclinée de **25°** avec **60°** de champ vertical. La table culmine à **0,75 m** et son centre est à **1,05 m** devant le joueur.
- Le [FBX](export/bras-joueur.fbx) est à l’échelle 1, axe vertical Y, les deux rigs à importer en **Generic**. Les trois PNG dans [export/](export/) fournissent les couleurs de peau et de dentelle. Le velours utilise une couleur rouge sombre et un reflet de tissu dans Blender. Le rendu de ce reflet dépendra du matériau Unity. La caméra, le plateau et les 13 cartes de **63 × 88 mm** servent à la revue Blender.

## Vérification

- [Vue joueur](renders/vue-joueur.png) et [planche des quatre poses](renders/qa-poses.png) rendues en Cycles **OptiX sur RTX 3070**. La manche gauche et la peau de la main droite au repos passent à **0,61 mm** et **0,59 mm** du plateau dans les zones d’appui. Les surfaces du pouce et de l’index droits sont à **0,93 mm** et **1,12 mm** du point de pince prévu sur la carte de revue.
- [Mesures](renders/qa.json) au repos de liaison et dans les quatre poses. Zéro erreur de normales, z-fighting ou pièce détachée détectée, aucun sommet sans poids, au plus quatre influences normalisées. Les UV de dentelle répètent le motif. Les ouvertures côté coude et sous les manches sont volontaires. Les flexions conservent des étirements localisés, jusqu’à **3,78×** sur une arête et **1,63×** au 99e percentile dans le geste de pointage.
- Réimport du FBX dans Blender contrôlé sur les quatre poses, les deux rigs, le CardSocket et ses axes. Écart maximal des positions d’articulation inférieur à **0,002 mm**. Le contrôle visuel en Play reste à faire lors de l’intégration Unity.

## Reproduction et provenance

Depuis la racine du dépôt, sous PowerShell avec Blender 5.3 et Pillow pour assembler la planche.

```powershell
$blender = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'
$bras = 'art/characters/bras-joueur'
& $blender -b --factory-startup --python-exit-code 1 -P "$bras/build.py"
& $blender -b "$bras/bras-joueur.blend" --python-exit-code 1 -P "$bras/verify.py"
& $blender -b "$bras/bras-joueur.blend" --python-exit-code 1 -P "$bras/review.py"
python "$bras/compose_qa.py"
```

Sources de travail. [Cible validée](../../style/ui/main-concepts/cible-main-tenue-v2.jpg), [D-200 et D-201](../../../docs/DECISIONS.md), [greffe exportée du juge v3](../juge-v3/greffe/juge-v3-greffe-export.blend), [transfert des poses Snow](../juge-v3/greffe/graft_hand.py), [implantation du juge à table](../juge-v3/poses_juge.py).

Mains adaptées de **Snow Rig**, Blender Foundation / Blender Studio, **CC BY 4.0**. Géométrie greffée du juge reprise avec une nouvelle échelle, des poids lissés et des poses adaptées au joueur. [Source et licence du donneur](../donneurs/snow/SOURCE.md).
