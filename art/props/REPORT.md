# Objets — livraison technique du 30 novembre 2026

3D.2, D-112 à D-114. Cinq FBX à jour dans `unity/Assets/Dubito/Art/Props/<Nom>/<Nom>.fbx`. Validation visuelle du propriétaire encore nécessaire.

| Objet / planche | Méthode, triangles | Dimensions L × P × H (m) | Textures ; défauts restants |
|---|---|---|---|
| [Chaise](chaise/review/comparison.png) | Meshy 7 : 258 362 → **8 000** ; nettoyage voxel 2 mm, décimation, nouveaux UV, cuisson HIGH → jeu OptiX | **0,478 × 0,530 × 1,209** ; assise calibrée à 0,45 ; pivot sol, face +Z Unity | PBR 2K. Pieds tournés ronds conservés. Reflets irréguliers hérités du modèle dense au dos et sur certains montants ; tissu plus lisse et moins rouge que la référence. |
| [Banc du juge](banc-juge/review/comparison.png) | Meshy 7 : 333 950 → **14 998** ; voxel 4 mm, décimation, nouveaux UV, cuisson HIGH → jeu OptiX | Ensemble **3,462 × 1,579 × 1,500** ; bureau 2,60 de large, haut de 1,20 au-dessus de l’estrade de 0,30 ; pivot sol, face sculptée +Z | PBR 2K. Reflets triangulaires sur les frises latérales, également présents sur la source dense ; intérieur simplifié par Meshy. |
| [Marteau](marteau/review/comparison.png) | Manuel rainuré rétabli : **4 256** ; tête 48 segments, manche 32 ; veinage procédural cuit sur OptiX | **0,134 × 0,110 × 0,280** ; pivot centre du manche | Deux jeux PBR 2K ; brun chaud dominé par **#6B3F22–#8B5A3C**, variations plus sombres, fini verni. Veinage synthétique ; deux bagues de laiton conservées, contre une bande large sur la référence. |
| [Horloge](horloge/review/comparison.png) | Manuel conservé : **2 792** ; cadran crème réappliqué, réexporté | **0,450 × 0,070 × 0,450** ; pivot central ; `HourHand` et `MinuteHand` séparées, centrées | Cadran original 2K **#E8DCC0**, autres matériaux unis. Dos simple, aiguilles anguleuses ; sans mécanisme ni animation. |
| [Lampe](lampe/review/comparison.png) | Manuel : **2 896** ; concordance source/FBX vérifiée, source et export conservés | **0,450 × 0,450 × 0,357** ; pivot sommet de la tige | Trois matériaux unis, sans texture. Tige tronquée selon la référence ; ampoule opaque émissive simplifiée ; facettes possibles en gros plan (40 segments). |

PBR 2K : base color sRGB, normales tangentes OpenGL, roughness et metallic linéaires conservées dans les sources ; Unity utilise base color, normal et R=metallic/A=1−roughness. Matériaux **URP/Lit**. Cuissons **OptiX**, rendus EEVEE GPU ; aucun Cycles CPU.

**QA : cinq passes, zéro erreur** sur les maillages du jeu, notamment aucun z-fighting, morceau flottant ou chevauchement UV détecté. Avertissements acceptés : points bas négatifs dus aux pivots du marteau, de l’horloge et de la lampe ; 15 paires de faces opposées au raccord aiguille/axe, nécessaires au recouvrement des pièces indépendantes. Sources denses : contrôles pair à pair limités à 100 000 triangles ; trois sommets très proches sur le HIGH de chaise, absents du modèle de jeu.

Réimports des cinq FBX dans un Blender vide et **Unity 6000.3.29f1** : triangles/dimensions concordants, échelles 1, rotations racines nulles, normales/UV présents ; rotation indépendante des aiguilles autour de Z vérifiée. **Zéro erreur console**, aucune compilation en échec ; un avertissement préexistant inchangé. GUID existants conservés, dont Chaise : `5c4fc9bbb8504ab489a835eef3f1b164`. Attributs **Git LFS vérifiés pour 156 binaires**. Ni scène ni prefab modifié ; aucun commit ni staging, aucun processus Blender restant.

Preuves par objet dans `review/` : QA, mesures, cuisson si applicable, réimport FBX/Unity, `comparison.png` et filaire `technical-sheet.png`. Synthèse/SHA-256 : [delivery-manifest.json](delivery-manifest.json) ; console : [unity-console.json](unity-console.json). Scripts courants : [scripts/](scripts/). Chaise t2 déplacée dans `chaise/meshy-t2-ancien/` ; banc t2 conservé dans `banc-juge/meshy-t2-abandon/`. Anciens matériaux/textures Unity inutiles et leurs `.meta` supprimés ; scripts concurrents, doublons et journaux obsolètes retirés.

Crédits journée : chaise t2 + lampe t2 **30** ; banc t2 ×2 **30** (`01a22ccf-cb75-7169-ad01-c9dc6d68ddaf`, `01a22cd0-8cf9-72f4-bc3e-e3d892ffe430`) ; chaise/banc Meshy 7 multivues **60** (`01a22cdf-584c-700b-8440-caf85f75abc5`, `01a22cdf-75ff-7777-8004-442013a2cb51`). **Total 120 ; solde fourni 895. Cette reprise : aucun appel Meshy, 0 crédit.**

## Décor : table, rideaux, banc du public (3D.3, méthode D-114)

Meshy 7 multi-vues PBR (90 crédits : `01a22d11-0f71-77a3-be16-44370435e93a`, `01a22d11-1475-7595-8b9e-50bd29cbfefb`, `01a22d11-19c7-7682-8d45-22f9f7f77a49`), puis `scripts/decor_props.py` (prepare → finish, cuisson OptiX) et `scripts/import_unity_decor.cs`. Commencé par Codex, terminé par Claude (limite Codex atteinte).

| Objet | Triangles | Dimensions L × P × H (m) | Défauts restants |
|---|---:|---|---|
| [Table](table/review/comparison.png) | 7 740 | 1,60 × 1,60 × 0,75 ; plateau refait en révolution, parfaitement plat | Bois du plateau délavé et plus clair que la référence. Fichier `Props/Table/Table.fbx` (le greybox `SM_Table.fbx` reste à côté). |
| [Rideaux](rideaux/review/comparison.png) | 5 998 | 2,54 × 0,37 × 3,67 ; pivot au centre de la tringle | Mise à l'échelle uniforme (tringle → sol fini = 3,67 m) : plus larges que les tringles de 1,32 m du panneau du juge, à ajuster à l'assemblage (3D.5). Frange pâle. |
| [Banc du public](banc-public/review/comparison.png) | 4 982 | 2,40 × 0,82 × 1,00 ; assise 0,45, face +Z Unity | Taches triangulaires de cuisson sur le bois (vu de loin). Petits îlots isolés supprimés au `prepare`. |

Import Unity 6000.3.29f1 : URP/Lit, dimensions conformes, zéro erreur console.

### Retouche D-116 (texture Nano Banana Pro)

Texture de noyer verni tuilable générée avec Flow (Nano Banana Pro, 1 variante), raccords fondus par script : `textures/T_Noyer_BC.png`. `scripts/retexture_wood.py` la recuit (OptiX, script du skill `bake_maps`) : plateau de la table seulement (le pied garde son bois Meshy), banc du public entier en projection boîte avec occlusion ; normal map du banc aplanie (elle portait les taches triangulaires). Sauvegardes `*.before-D116.png`. Rendus refaits avec `decor_props.py -- <objet> render`. Restent sur le banc quelques ondulations de la forme simplifiée, en haut du dossier.
