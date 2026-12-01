# Manche et poignet après la greffe des mains

## Question

Comment raccorder les manches larges du juge aux poignets plus fins de Snow, sans bord qui traverse la main ni trou visible quand elle se plie à 30–50° ?
La solution doit tenir dans Unity Humanoid, vue du siège à 1–1,5 m, avec les gestes de cartes actuels et leurs transitions.

## Solutions trouvées

Recherche du **1er décembre 2026** : manuels Blender 5.3, Unity 6.3 et retours de rigging de 2024–2025. Pourcentages, distances et temps : **propositions pour Dubito à tester**, pas des recettes garanties. Efforts estimés pour les deux poignets, export et contrôle compris.

1. **Réajuster l’ouverture intérieure.** Déplacer/sculpter les derniers anneaux du vêtement, ou utiliser **Shrinkwrap** pour les rapprocher de l’avant-bras Snow avec un écart réglable. Limiter l’action au bord et la cible à l’avant-bras, en pose de repos. Avantage : corrige le décalage de taille. Risque : écraser le revers noir ; préserver sa largeur, ajuster la chemise/l’intérieur et reculer localement le bord gênant. **Effort : 1–3 h.** [S1]

2. **Faire suivre partiellement le bord par la main.** Garder la manche surtout sur `LowerArm` (avant-bras), puis augmenter l’influence de `Hand` vers l’ouverture : essai 0 % → 15 % → 30 %, comparer 50 % au dernier anneau. **Pas de 50/50 universel trouvé.** La chemise peut suivre davantage que le revers. **Data Transfer**, en « Nearest Face Interpolated », copie les poids du poignet Snow comme départ ; limiter la copie à la zone et aux groupes avant-bras/main, corriger et normaliser. Avantage : aucun script. Risque : revers écrasé/retourné, illustré dans le cas de février 2025 ; aucune garantie anticollision. **Effort : 1–3 h.** [S2, S7]

3. **Ajouter une doublure et un retour intérieur.** Un court tube resserré vers la chemise, raccordé par une couronne trouée pour le poignet, cacherait la jonction sous le revers large. **Solidify** peut créer épaisseur et bords. Avantage : conserve la silhouette extérieure. Limite : ne résout pas une traversée de la main ; éviter une fermeture pleine. Le script prévoit déjà un petit retour intérieur : vérifier son efficacité avant d’en ajouter un. **Effort : 1–2 h.** [S5]

4. **Surface Deform ou Mesh Deform.** Le premier fait suivre les changements d’une surface après liaison ; il ne resserre pas automatiquement le vêtement et fonctionne moins bien entre surfaces éloignées. Le second utilise une cage fermée pour remodeler une zone dense en préservant ses plis. Avantage : contrôle global. Inconvénient : préparation excessive pour ce petit raccord ; les liaisons ne deviennent pas des déformeurs Unity via FBX. Appliquer la forme obtenue ou en tirer des correctives. **Effort : 2–4 h.** [S3, S4, S6]

5. **Un os de manche piloté dans Unity.** Placé au pivot du poignet, il peut faire tourner le revers en préservant sa forme. Un script lui donnerait une fraction de la rotation main/avant-bras depuis le repos ; **Multi-Rotation Constraint** peut aussi mélanger les orientations avec décalage initial conservé. Évaluer après Humanoid, sans modifier la main. **Twist Correction** répartit la torsion autour d’un axe : utile pour tourner la paume, insuffisant pour la flexion haut/bas. Avantage : contrôle d’un revers rigide. Coût : os, poids et réglages ; ne répare pas une ouverture trop grande. **Effort : ½–1 journée.** [S7, S8, S10, S11]

6. **Des formes correctives selon l’angle.** Sculpter le dégagement en flexion, exporter des *blend shapes* et régler leur intensité par script Unity selon la rotation relative main/avant-bras. Avantage : correction précise à 50°. Limites : formes pour les directions opposées, essais des mouvements combinés et données supplémentaires ; nécessite un raccord correct au repos. Unity importe ces formes, mais le pilotage par angle reste à construire. **Effort : ½–1 journée**, davantage pour plusieurs axes. [S12]

**Export.** Appliquer les outils de mise en forme au repos avant FBX, ou cuire des correctives ; conserver armature et poids. Appliquer une seule pose ne conserve pas les réactions futures. Les contraintes Blender se cuisent en clés ; leurs contraintes/pilotes ne deviennent pas de la logique Unity. L’export actuel a `use_mesh_modifiers=False` : appliquer réellement les nouvelles retouches avant export. [S6]

**Unity.** Standard autorise **quatre influences par sommet par défaut**, pas une limite absolue : Custom monte à 32, sous réserve des limites du rendu/de qualité. Deux ou trois devraient suffire ici. Des os supplémentaires sont permis hors du mapping Humanoid, mais les muscles ne les corrigent pas automatiquement : les piloter séparément et les exposer si `Optimize Game Object` est actif. [S9, S13]

## Diagnostic mesuré (Claude, 2026-12-01)

Coupes du poignet au repos, axe = os de la main du juge (`art/characters/juge-v3/greffe/coupes-poignet.png`) :

- **Dans la manche** (−3 à −1,5 cm) : l'avant-bras Snow (rayon 3,5 à 4,5 cm) est bien caché ; 1 à 2 cm de vide sous la manche noire (rayon 5,5 cm), invisible.
- **Au bord de la manchette** (0 à +2 cm) : la manchette blanche a un rayon de 3,5 à 4 cm, mais le dos de la main Snow monte à 5 à 6 cm. **L'ouverture est trop petite et décentrée de 1,5 à 3 cm** par rapport à la main : le bord de la manchette passe à l'intérieur de la main, et ressort là où la peau est plus fine.
- Le bord de la manchette est **incliné** (il s'étend de 0 à +2 cm selon le côté), là où la main commence à s'élargir vers la paume.
- Quand le poignet plie, la main (poids `Hand`) tourne alors que la manche reste fixe (poids `LowerArm`, correction du 2026-11-30) : l'écart s'aggrave.

Donc, à l'inverse de l'hypothèse « ouverture trop grande » ci-dessus, c'est surtout la **manchette blanche, trop étroite et décentrée au bout**, qui croise la main.

## Ce que ça donne pour Dubito

**Corriger d’abord forme et poids.** Le diagnostic probable combine ouverture trop grande et bord entièrement lié à l’avant-bras ; à vérifier sur le modèle animé.

1. **Choix principal : 1 + 2 + doublure si nécessaire.** Préserver le revers large, rapprocher la chemise du poignet et dégager la main. Essayer **2 mm** de jeu intérieur, **2–3 anneaux / 10–20 mm** de transition des poids. Garder la peau cachée en recouvrement, sans déplacer les os des doigts. **Budget : ½–1 journée.**
2. **Si des pincements subsistent : choix 1 + correctives (solution 6)** dans les directions qui échouent à 30–50°. **Supplément : ½–1 journée.**
3. **Si le revers doit rester rigide : choix 1 + os de manche (solution 5)** par côté ; traitement de torsion seulement si nécessaire. **Supplément : ½–1 journée.**

**Réussite proposée :** après réimport FBX dans Unity, deux mains à **0°, ±30°, ±50°**, plus inclinaisons latérales et torsions utilisées ; poing, index, pince, paquet tenu et transitions. Depuis le siège à **1 m et 1,5 m**, à la résolution de jeu : **aucune traversée visible**, aucun trou vers l’intérieur/fond de scène, aucun décollement indésirable **> 2 mm** entre chemise et poignet, mesuré en gros plan. L’espace voulu sous le revers reste permis avec doublure. Aucun bord retourné ni saut de correction. Validation du propriétaire sur la silhouette et la tenue des cartes.

## Sources

Pages ouvertes et lues le 01/12/2026 ; manuels Blender obtenus directement par HTTPS. Les forums apportent des exemples, pas des garanties.

- **S1 — Blender 5.3, Shrinkwrap :** [cible, écart et groupe de sommets](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/shrinkwrap.html).
- **S2 — Blender 5.3, Data Transfer :** [poids, correspondance des groupes et interpolation](https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/data_transfer.html).
- **S3 — Blender 5.3, Surface Deform :** [liaison de surfaces et limites](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/surface_deform.html).
- **S4 — Blender 5.3, Mesh Deform :** [cage fermée et coût de liaison](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/mesh_deform.html).
- **S5 — Blender 5.3, Solidify :** [épaisseur et fermeture des bords](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html).
- **S6 — Blender 5.3, FBX Legacy :** [modificateurs et contraintes](https://docs.blender.org/manual/en/latest/files/import_export/fbx_legacy.html). Retenu pour ces points uniquement ; vérifier les correctives par réimport.
- **S7 — Blender Artists, 16–21 février 2025 :** [manche qui heurte la main, poids partiels et os correcteur](https://blenderartists.org/t/making-wrist-cuffs-collars-move-with-hand-neck/1579759).
- **S8 — Blender Artists, 6–12 novembre 2024 :** [revers larges, torsion et export vers un moteur](https://blenderartists.org/t/rigging-loose-wrist-cuffs-inherit-direction-but-not-rotation/1556803).
- **S9 — Unity 6.3, Rig :** [Standard/Custom, Humanoid et transformations supplémentaires](https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/models/importing/fbximporter-rig).
- **S10 — Unity Animation Rigging 1.4.1 :** [Twist Correction](https://docs.unity3d.com/Packages/com.unity.animation.rigging@1.4/manual/constraints/TwistCorrection.html).
- **S11 — Unity Animation Rigging 1.4.1 :** [Multi-Rotation Constraint](https://docs.unity3d.com/Packages/com.unity.animation.rigging@1.4/manual/constraints/MultiRotationConstraint.html).
- **S12 — Unity 6.3 :** [import, animation et pilotage des blend shapes par script](https://docs.unity.com/en-us/engine/6000.3/manual/animation-section/animation-mecanim/animation-clips/animation-editor-guide/blend-shapes).
- **S13 — Unity 6.3 :** [limites de skinning du Skinned Mesh Renderer et des réglages de qualité](https://docs.unity.com/en-us/engine/6000.3/manual/assets-and-media/asset-types/mesh/components-reference/class-skinned-mesh-renderer).
