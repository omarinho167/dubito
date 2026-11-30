# Kit tribunal — 3D.3 — 2026-11-30

10 modules Blender 5.3 dans `unity/Assets/Dubito/Art/Decor/<Module>/<Module>.fbx`, 5 matériaux partagés **URP/Lit** dans `Shared/`. Sources : un `.blend` par module et `kit-source.blend`. Aucun asset externe ni générateur d’images.

| Module | Triangles | Dimensions Unity X × Y × Z (m) |
|---|---:|---|
| Sol | 892 | 2 × 0,08 × 2 |
| Mur | 726 | 2 × 6 × 0,40 |
| MurAngle | 264 | 0,36 × 6 × 0,37 |
| MurFenetre | 900 | 2 × 6 × 0,40 |
| Fenetre | 936 | 1,80 × 3,955 × 0,48 |
| Pilastre | 252 | 0,44 × 6 × 0,38 |
| Balustrade | 2 348 | 2 × 0,95 × 0,26 |
| BalustradePoteau | 220 | 0,20 × 0,95 × 0,26 |
| BalustradeOuverture | 440 | 2 × 0,95 × 0,26 |
| PanneauJuge | 3 256 | 5 × 5,25 × 0,5575 |

Textures partagées : bois/enduit, chacun BaseMap, Roughness et MetallicSmoothness **1024²**. Veinage doux périodique, lames variées par UV ; cuisson **Cycles GPU OptiX, RTX 3070**. URP : R=métal, A=1−rugosité. Verre bleu transparent, laiton.

`salle-layout.blend` + `salle-layout.json` : salle 14 × 12 × 6 m, **98 modules + 16 vides**, enceinte ≈6 × 6 m, passage 1,80 m, trois fenêtres, six bancs publics réservés. Table, banc du juge, horloge, lampe, rideaux et plafond restent des vides. Traits dorés : guides de revue.

**Intégration :** Blender `(x,y,z)` → Unity `(-x,z,-y)` ; lacet Z → lacet Y opposé. Fenêtres côté **+X Unity**, juge côté **−Z**. Appliquer directement les transforms JSON : racines identité, échelle 1, intérieur des murs vers **+Z local**. Sol fini Y=0,08 ; autres modules placés à Y=0,08. Fenêtre : pivot au sol, appui local Y=1,38. Les vides indiquent leur ancrage dans `role` ; `boundsMeters` est un gabarit, pas une échelle. Lampe à Y=1,83, un mètre au-dessus du plateau prévu.

Contrôles : QA des dix modules sans erreur ; zéro face dégénérée, normale inversée ou arête non-manifold. Réimports Blender et Unity **6000.3.29f1** : dimensions/triangles conformes, URP/Lit et racines vérifiés. Conversion d’axes prouvée sur **841 sommets asymétriques** ; 114 transforms JSON vérifiés. Console : **0 erreur**, aucune nouvelle entrée depuis le curseur 28 ; un avertissement antérieur. Preuves : `review/{qa,module-stats,roundtrip,unity-import,unity-axes}.json`.

Revues GPU : `review/kit.png` (humain 1,80 m), `review/salle.png` (nuit, ambre/bleu), `kit-solid.png`, `kit-wire.png`. Formes de D-salle reprises ; sculpture simplifiée, objets produits séparément absents du rendu.

Limites : UV0 superposés intentionnellement pour le tuilage ; UV2 générés dans Unity. Contacts internes invisibles conservés pour fermer les solides : 51 paires dans le parquet, 4 dans la fenêtre. Passage à deux poteaux distincts. Plafond non modélisé ; murs avant/droit masqués **seulement au rendu de coupe**. Éclairage/transparence à régler en 3D.5. Aucune scène, aucun prefab ni code du jeu modifié. **Validation visuelle propriétaire requise ; étape non cochée.**

LFS BLEND/FBX/PNG vérifié. `.meta` générés par Unity, dont le compagnon nécessaire `unity/Assets/Dubito/Art/Decor.meta`. Aucun commit ni processus Blender restant. Auto-tick Unity laissé activé. Outils reproductibles hors code du jeu : `build_decor.py`, `verify_decor.py`, `ImportDecor.cs`. Références CLI lues : `integration-advanced.md`, `common-workflows.md`, Pipeline `commands/scripts.md`.
