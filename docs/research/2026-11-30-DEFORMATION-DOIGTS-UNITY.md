# Garder dans Unity la qualité de déformation des doigts d'un rig Blender (Snow)

Question : les mains de Snow (Blender Studio) doivent leur qualité à des outils propres à Blender : os souples (B-Bones, 7 à 14 segments par phalange), Preserve Volume, Corrective Smooth et 24 shape keys correctives. Unity ne fait que du skinning linéaire sur des os rigides. Comment font les autres ?

## Solutions trouvées

1. **Convertir les os souples en vraies chaînes d'os** avant l'export : outils dédiés comme `bbone-to-bones` (open source, presets Unity) ou Game Rig Tools. Les os souples ne s'exportent pas tels quels vers un moteur. Unity reçoit alors plusieurs petits os par phalange, à animer.
2. **Formes correctives (blend shapes) pilotées par l'angle des os** : technique standard dans les jeux (« pose space deformation »). Les correctives sculptées ou cuites dans Blender s'exportent en blend shapes ; dans le moteur, un petit script lit l'angle de la phalange et règle le poids de la forme (`SetBlendShapeWeight`), ou bien les poids sont **cuits dans les animations**. Unity n'a pas de pilote natif.
3. **Préservation du volume** : Unity n'a pas de skinning en dual quaternion natif ; il existe des projets communautaires (KosRud, MIT), mais anciens et pas faits pour URP. À éviter : les correctives compensent.
4. **Os d'aide (helper joints)** aux articulations : plus naturel que les blend shapes pour les arcs, mais limité à 4 influences par sommet dans Unity.
5. **Topologie** : 2 à 3 boucles par articulation, quads uniquement, l'étirement placé sur le dessus des jointures (Snow le respecte déjà).

## Ce que ça donne pour Dubito (idée à valider)

Nos gestes de mains sont **un petit nombre de poses fixes** (D-110 : paquet bas, paquet levé, main posée, pince, pointe, poing). On peut donc **cuire la déformation exacte de Blender pour chaque pose** : pour chaque geste, la différence entre la main de Snow posée avec toute sa qualité (os souples, volume, correctives, lissage) et le résultat du skinning simple d'Unity devient une blend shape, activée avec le clip de la pose. Unity reproduit alors fidèlement la qualité de Blender dans ces poses, et mélange les formes pendant les transitions. Pas de script de pilotage complexe, pas de DQ skinning.

À tester : la greffe d'une main de Snow sur le juge, puis une pose cuite (le poing), comparée à Blender en gros plan.

## Sources

- [bbone-to-bones : convertir les os souples en chaînes d'os, presets Unity (GitHub)](https://github.com/PieroFra/bbone-to-bones)
- [Convertir les Bendy Bones en os standard (BlenderNation, 2021)](https://www.blendernation.com/2021/10/25/convert-bendy-bones-to-standard-bones/)
- [Game Rig Tools (CGDive)](https://cgdive.itch.io/game-rig-tools)
- [Check-list d'export Blender vers Unity (Cinevva, 2026)](https://app.cinevva.com/guides/blender-to-unity-export-checklist)
- [Correctives ou pose space deformation ? (forum mGear)](https://forum.mgear-framework.com/t/corrective-blendshapes-or-pose-space-deformation/970)
- [Blend shapes et animation squelettique dans Unity (Unity Discussions)](https://discussions.unity.com/t/blendshapes-morph-targets-on-whole-body-working-with-skeletal-animation/1603597)
- [Dual quaternion skinning pour Unity (KosRud, GitHub)](https://github.com/KosRud/DQ-skinning-for-Unity) et [fil Unity Discussions](https://discussions.unity.com/t/dual-quaternion-skinning-for-unity/680558)
- [Méthodes de déformation supplémentaires en jeu : helper joints, blend shapes (Sol Brennan)](https://sol-g-brennan.medium.com/rigging-tips-methods-for-extra-character-deformation-in-game-dev-e4c0e89e7b00)
- [Topologie des mains et jointures (Tripo, 2026)](https://www.tripo3d.ai/blog/explore/smart-mesh-topology-for-hands-fingers-low-poly)
- [Optimiser la topologie d'un personnage de jeu (DiVA, mémoire)](https://www.diva-portal.org/smash/get/diva2:1218697/FULLTEXT01.pdf)
