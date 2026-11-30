# Chaise et lampe — livraison technique du 30 novembre 2026

Références validées : D-112, `ref/chaise.png` et `ref/lampe.png`.

| Objet | Triangles | Dimensions L × P × H, mètres | Repère |
|---|---:|---|---|
| Chaise | 6 216 | 0,5232 × 0,5501 × 1,2026 | Assise centrale à 0,4500 m ; pivot au sol, centré |
| Lampe | 3 184 | 0,4500 × 0,4500 × 0,4081 | Abat-jour Ø 0,4500 m ; pivot au sommet de la tige conservée |

**Meshy : coût prévu 30 crédits, coût effectif 30 crédits** (15 par objet : géométrie `meshy-t2` 5 + texture `meshy-n1` 10). Solde 1 015 → 985. Aucune relance ni génération d'image Meshy. Cibles demandées : 6 000 / 3 000 triangles ; sorties smart topology : 6 216 / 3 184.

## Fichiers livrés

- FBX, textures 2K et matériaux URP/Lit associés : `unity/Assets/Dubito/Art/Props/Chaise/` et `Lampe/`, depuis la racine du dépôt.
- Sources Blender : [chaise/chaise.blend](chaise/chaise.blend), [lampe/lampe.blend](lampe/lampe.blend). Sources Meshy intactes dans leurs sous-dossiers `meshy/` : GLB + FBX et texture extraite. Collection `HIGH` masquée dans chaque blend.
- Comparaisons référence/rendu : [chaise](chaise/review/comparison.png), [lampe](lampe/review/comparison.png).
- Planches multi-angles et filaire EEVEE : [chaise](chaise/review/technical-sheet.png), [lampe](lampe/review/technical-sheet.png).
- Rapports détaillés : `review/qa.json`, `summary.json`, `mesh-stats.json`, `export.json` et `fbx-roundtrip.json` pour chaque objet. Contrôle de l'import réel : `unity-import.json`, `unity-console.json`.

## Vérifications et corrections

Sommets dupliqués soudés en préservant les UV, transformations appliquées, palette harmonisée vers bois #8B5A3C, velours #9E2A2B et laiton #C9A24A. Sur la chaise : normales du fronton remises vers l'extérieur, triangle UV du pied réparé, traverse supérieure existante élargie en hauteur pour fermer l'ajour erroné, contacts du fronton séparés pour éviter le scintillement. Sur la lampe : normales lissées suivant le profil de révolution, sans changer la géométrie.

QA `game` passée pour les deux objets avec les tolérances par défaut (coplanarité 1 mm, contact 2 mm) : aucune erreur, aucun z-fighting, morceau flottant, doublon de sommet, face dégénérée, normale inversée ou UV écrasé détecté. Réimport FBX dans Blender : dimensions conservées et zéro animation. Import Unity 6000.3.29f1 : échelle racine (1,1,1), rotation (0,0,0), deux matériaux URP/Lit par objet, dimensions confirmées, zéro erreur console. Les `.meta` proviennent de Unity.

## Défauts et limites restant à examiner

- La lampe conserve de petites irrégularités et facettes Meshy dans le bord de l'abat-jour et les reflets du laiton. L'ampoule Meshy est simplifiée. La lumière Unity sera placée à l'étape 3D.5.
- La texture Meshy sous l'assise de la chaise présente des étirements, visibles sur la vue de dessous ; l'arrière extrapolé comporte également du velours. Ces zones n'étaient pas décrites par la référence unique.
- Maillages statiques non étanches : 100 arêtes de bord sur la chaise, 142 sur la lampe. Pas de collision fournie. Leur utilisation comme volumes fermés ou maillages physiques demanderait un traitement dédié.
- Avertissements QA conservés : 6 paires de faces opposées proches sur la chaise et 5 sur la lampe, aux assemblages et parois fines. Aucun chevauchement de faces dans le même sens détecté. Le point bas négatif de la lampe est attendu pour un pivot en haut de tige.

Validation visuelle du propriétaire encore requise. Aucun placement dans la salle, aucune scène ni prefab modifié, aucun commit. Scripts de préparation confinés à `art/props/`. Références consultées pour l'import : `unity-cli/references/integration-advanced.md`, documentation locale Pipeline `commands/scripts.md`, `blender-export-pipelines/references/unity.md`.
