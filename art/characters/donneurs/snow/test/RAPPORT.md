# Snow v4.2 — évaluation du donneur intact

30 novembre 2026 · étape A uniquement · Blender 5.3.0.

**Snow est un donneur prometteur pour un prototype de greffe : les cinq gestes sont lisibles avec le rig natif. Sa qualité ne peut cependant pas être promise par simple renommage des groupes vers les trois os rigides par doigt du juge.** Les B-Bones, les correctifs de flexion et les modificateurs participent au résultat présenté. La décision artistique reste au propriétaire ; cette évaluation ne valide aucune intégration Unity.

Voir la [planche comparative](planche-snow-mains.png), les [60 images de 800 × 800 px](rendus/) et les planches agrandies : [repos](planche-repos.png), [poing](planche-poing.png), [index](planche-index.png), [pince](planche-pince.png), [main plate](planche-plat.png).

## Périmètre et méthode

Le brief autorise explicitement cet essai de l'étape A du [plan de recherche §4.A](../../../../../docs/research/2026-11-30-MAINS-3D-RIGGEES-CODEX.md). Les règles 11–12 d'AGENTS, ROADMAP 3D.1 et les skills de conception, Blender, animation, rig, rendu et QA ont été lus. Les recherches complémentaires sont consignées ici, conformément à la restriction d'écriture dans `snow/test/`.

`snow_v4.2.blend` a été copié avant ouverture. Le corps entier, sa topologie, ses UV, ses groupes, ses shape keys et son armature restent présents dans les copies. Aucun découpage, transfert de poids, changement de parenté ou greffe. Seuls changent les commandes de pose, la visibilité de rendu des autres objets, les chemins des textures de la copie et la présentation. Le modèle du juge a été importé dans une session séparée pour inventaire en lecture seule, sans sauvegarde ni export.

Rendu **EEVEE sur NVIDIA RTX 3070**, 128 échantillons, AgX, subdivision native de rendu **2**, caméra orthographique, cadre physique constant de 26,5 cm. Trois angles par geste, côté et matériau : dos, paume, profil côté pouce. Même éclairage pour les deux matériaux. Les zones vides au-dessus du poing proviennent volontairement du cadre constant. Le neutre gris sert à lire les volumes ; le matériau d'origine conserve le shader `snow.skin` et ses textures UDIM. Les textures ne sont ni repeintes ni corrigées.

## Inventaire mesuré

Le donneur possède **1 494 os** dans `RIG-Snow`. `GEO-snow-body` contient **5 771 faces** (5 767 quads, 2 triangles et 2 pentagones) et **5 828 sommets**. Ces nombres concernent le corps, pas seulement les mains ; les mains mesurées sont entièrement en quads.

La main seule est définie par les **faces entières dont tous les sommets sont du côté distal du plan passant par la tête de `DEF-Wrist.L/R`, de normale l'axe Y local de cet os**. La sélection est limitée au voisinage du poignet pour exclure le reste du corps. Aucun sommet n'est déplacé ou coupé pour la mesure. La frontière suit donc les arêtes existantes, légèrement en escalier, plutôt qu'une coupe interpolée.

| Mesure par main | Gauche | Droite |
|---|---:|---:|
| Faces de base | 1 300 | 1 300 |
| Quads | 1 300 (100 %) | 1 300 (100 %) |
| Triangles équivalents de base | 2 600 | 2 600 |
| Sommets de la région | 1 313 | 1 313 |
| Équivalent subdivision 1 | 5 200 quads / 10 400 triangles | identique |
| Équivalent subdivision 2 | 20 800 quads / 41 600 triangles | identique |
| Influences déformantes maximales | 6 | 6 |
| Sommets avec plus de 4 influences | 10 | 10 |
| Somme des poids déformants, min–max | 0,999430–1,0000001 | identique |
| Composantes connexes | 1 | 1 |
| Faces dégénérées / arêtes incidentes à >2 faces | 0 / 0 | 0 / 0 |

Les budgets subdivisés sont les équivalents de la région en quads ; ils ne sont pas un comptage d'un export de main découpée. Les 24 arêtes de frontière de la sélection correspondent au périmètre de mesure au poignet, pas à un trou créé dans le donneur. Les dimensions de la boîte de la région en pose de base sont **22,65 × 14,97 × 8,29 cm**, dans les axes du fichier, doigts et pouce compris. Ce ne sont pas les dimensions définitives pour le juge.

Une revue supplémentaire du maillage de base figure dans `qa-base-{L,R}-{dessus,dessous}.png`, sans sauvegarder de changement de géométrie. Le shader filaire montre aussi les **diagonales de triangulation d'affichage** ; elles ne transforment pas les quads du fichier source en triangles.

Les influences sont comptées au-dessus de `1e-6`, uniquement sur les groupes liés à des os `use_deform`. Par main : 836 sommets à 1 influence, 305 à 2, 127 à 3, 35 à 4, 8 à 5 et 2 à 6. Les groupes de masque/lissage/commande sont exclus ; les compter tous donnerait à tort un maximum de 12 « influences ». Aucun sommet de cette région n'est sans poids déformant. Les groupes du bord incluent `DEF-Wrist` et `DEF-Forearm_2` : la future jonction doit en tenir compte.

### Os déformants et commandes

Les noms suivants existent **pour chacun des suffixes `.L` et `.R`** :

| Doigt | Trois os digitaux déformants | Métacarpien séparé |
|---|---|---|
| Pouce | `DEF-Finger_Thumb1`, `DEF-Finger_Thumb2`, `DEF-Finger_Thumb3` | **aucun `Thumb_Carpal`** |
| Index | `DEF-Finger_Index1`, `DEF-Finger_Index2`, `DEF-Finger_Index3` | `DEF-Finger_Index_Carpal` |
| Majeur | `DEF-Finger_Middle1`, `DEF-Finger_Middle2`, `DEF-Finger_Middle3` | `DEF-Finger_Middle_Carpal` |
| Annulaire | `DEF-Finger_Ring1`, `DEF-Finger_Ring2`, `DEF-Finger_Ring3` | `DEF-Finger_Ring_Carpal` |
| Auriculaire | `DEF-Finger_Pinky1`, `DEF-Finger_Pinky2`, `DEF-Finger_Pinky3` | `DEF-Finger_Pinky_Carpal` |

Soit **15 os digitaux + 4 métacarpiens + `DEF-Wrist` par main**. Le premier os du pouce est situé à sa base ; ses trois os ne représentent pas trois phalanges anatomiques. Les commandes FK sont `FK-Finger_<doigt>1..3.L/R`, `FK-Finger_<doigt>_Carpal.L/R` pour les quatre doigts longs et `PalmCurl.L/R`. Les familles `STR`, `IK`, `ROOT`, `TIP` et `POLE` sont des mécanismes/commandes, pas des phalanges supplémentaires.

**Chaque os digital déformant est un B-Bone de 7 à 14 segments internes.** Les quatre métacarpiens en ont 10 chacun. Ces segments internes ne sont pas des os indépendants présents dans la hiérarchie. Les noms, parents, longueurs, axes locaux et nombres de segments sont fournis dans [l'inventaire brut](inventaire-brut.json), [l'inventaire des mains](inventaire-mains.json) et [l'audit](audit.json).

Le corps possède **24 shape keys `FingerBend_*`**, soit MCP/PIP/DIP pour les quatre doigts longs de chaque main. Il possède aussi des correctifs du coude et des épaules. L'Armature emploie **Preserve Volume** ; `CorrectiveSmooth`, les masques natifs et la subdivision restent actifs. Aucun de ces dispositifs n'a été remplacé par des poids automatiques.

## Construction et lecture des gestes

Les poses d'artiste intégrées `Hand Relaxed`, `Hand Fist`, `Hand Point` et `Hand Flat` ont été appliquées aux commandes FK/PalmCurl de la gauche. Leurs translations et le `scale.y` de `PalmCurl` sont des paramètres voulus par le rig, conservés dans le poing. La droite est posée par réflexion des transformations dans ses propres bases locales, pas en recopiant naïvement les angles Euler. Les deux maillages sont rendus séparément ; aucune image de gauche n'est simplement retournée pour faire la droite.

Pour la pince, les phalanges de l'index sont fléchies sur leur **+X local**, puis seules les rotations FK du pouce sont ajustées vers l'index. Il n'y a ni déplacement d'articulation, ni étirement ajouté, ni mouvement du poignet. Les axes ont été vérifiés par un essai à +65° de la commande FK de l'index, puis par les silhouettes dos/paume/profil. Les valeurs reproductibles, l'activité des correctifs et les positions terminales sont dans [poses-mesures.json](poses-mesures.json).

| Geste | Observation des deux mains | Réserve |
|---|---|---|
| Repos | Doigts séparés et légèrement courbés, paume et éminence du pouce bien définies ; silhouette cohérente dessus/dessous/profil. | Style lisse et fin, ongles marqués : le propriétaire doit juger l'accord avec le juge. |
| Poing fermé | Les quatre doigts se replient de façon lisible ; les jointures gardent un volume arrondi. Le pouce reste **à l'extérieur**, devant les doigts repliés. | Plis de contact serrés et ombres entre doigts ; vérifier les transitions et la version simplifiée avant toute validation moteur. |
| Index pointé | Index dégagé, trois autres doigts pliés et pouce ouvert, sans croisement visible. | L'index de la pose d'artiste est légèrement cambré en profil. Ce test n'impose pas une pose de pointage particulière au jeu. |
| Pince pouce/index | Opposition du pouce et anneau lisible en profil ; les autres doigts restent libres. Aucun effondrement majeur visible de la base du pouce. | La cible d'optimisation est osseuse, avec un décalage de 10 mm ; **ce nombre n'est pas une mesure de l'écart de peau**. Pas de carte ni de paquet réel dans cet essai. Le contact précis dépendra de leur épaisseur. |
| Main plate | Doigts rapprochés, silhouette latérale allongée, paume conservée ; pas de torsion du poignet. | La paume anatomique n'est pas un plan mathématique. Aucun plateau/contact table n'a été testé. |

Les cinq états sont des poses fixes. Les transitions, les intersections cachées de toutes les surfaces et la tenue d'une carte ne sont pas certifiées. Aucun verdict n'est déduit d'un seuil d'étirement des arêtes ; ce diagnostic facultatif n'a pas été utilisé.

Le contrôle final retrouve une différence **nulle** entre les matrices de poignet des cinq poses et celles du départ. Les contrôles d'intégrité des six copies retrouvent des empreintes identiques pour les coordonnées et faces du corps, ses poids, les matrices de repos de l'armature et les coordonnées des shape keys. Les empreintes SHA-256 des fichiers donneur et juge restent inchangées. Les 60 PNG et les six copies `.blend` passent les contrôles de complétude. Tous les processus Blender lancés pour cet essai sont terminés à la remise.

### Blender 5.3 et alertes conservées

La bascule interactive FK/IK publiée comme défectueuse dans les issues de mai et octobre 2026 n'a **pas** été utilisée. Les propriétés `ik_left/right_finger_*` sont déjà à zéro dans le donneur. La réponse FK est constatée dans ce mode : le bout de l'index se déplace pendant le test. Le script UI `cloudrig.py` n'est pas exécuté automatiquement dans ces sessions ; les commandes existantes, contraintes et drivers évaluables fonctionnent sans cette interface. Cela ne démontre ni une réparation de la bascule, ni une compatibilité complète de toutes les commandes CloudRig.

Le QA générique du **corps entier** renvoie `pass: false`, à conserver comme constat du donneur intact : une île de 252 sommets hors des mains, 792 sommets sans poids sur le corps, 20 sommets à plus de quatre influences, et une texture `skin_roughness.1001.png` signalée en sRGB. Les mains sont contrôlées séparément dans le tableau ci-dessus ; les 20 sommets à >4 influences correspondent aux 10 de chaque main. La position du corps par rapport au sol est également signalée, sans pertinence pour le gros plan de main. **Aucune de ces alertes n'a été corrigée en silence.** Voir [qa-corps-intact.json](qa-corps-intact.json). Toutes les textures référencées sont disponibles après reliaison des chemins de la copie.

## Faisabilité de la greffe sur le juge v3

L'inventaire en lecture seule de `art/characters/juge-v3/meshy/rig/rigged.fbx` retrouve `SmartRigArmature`, **66 os**, les chaînes digitales à trois segments et leurs os terminaux. Les parents, noms et longueurs sont dans [audit.json](audit.json). Les os `*DistalEnd` sont des terminaisons, pas une quatrième phalange ; il n'y a pas de métacarpiens séparés comparables à ceux de Snow.

**La géométrie est exploitable sous une manchette, mais l'adaptation du système de déformation est le travail principal.** Pour un futur prototype, conserver les centres et poids natifs autant que possible, une courte portion d'avant-bras cachée sous le tissu, puis comparer au même geste de référence. Le budget de base permet d'abord un essai sans décimation. Une évaluation à subdivision 1 pourrait viser 10 400 triangles/main, sans préjuger du choix final.

Les points à résoudre lors d'une étape distincte :

1. **Métacarpiens :** conserver quatre os auxiliaires sous le poignet, avec une commande explicite si nécessaire, ou redistribuer leurs poids avec une comparaison visuelle. Les fusionner directement dans `Hand` supprime une partie du creusement de paume.
2. **B-Bones :** les 15 noms digitaux ne suffisent pas à reproduire leurs courbures internes. Une simple animation de leurs matrices ne transporte pas la déformation segmentée. Comparer un squelette rigide simplifié aux références ; si la perte est visible, prévoir os auxiliaires ou correctifs adaptés au jeu.
3. **Correctifs et skinning :** vérifier les `FingerBend_*`, Preserve Volume et CorrectiveSmooth face au résultat du moteur. Les drivers et le lissage Blender ne deviennent pas automatiquement des fonctions Humanoid.
4. **Poids :** 6 influences au maximum. Si la future cible impose 4, nettoyer seulement les 10 sommets concernés par main, normaliser puis comparer. Aucun nettoyage global du corps n'est justifié par cet essai.
5. **Raccord et apparence :** position, échelle, normales, recouvrement sous manchette et couleur de peau à régler sur une copie du juge. Cette étape A ne mesure ni le jeu de la manchette, ni une pénétration en mouvement. Le shader peau UDIM d'origine n'est pas un matériau URP livré.

**Effort estimé, à confirmer après ce test :** 6–10 h pour un premier prototype d'une seule main avec comparaison rig natif / squelette simplifié ; 12–24 h pour les deux mains, raccords, matériau et vérification moteur si la simplification est suffisante. Prévoir plutôt 2–3 jours de travail si une adaptation substantielle des correctifs ou des segments B-Bone est nécessaire. Ce sont des estimations, pas du travail réalisé. Aucune dépense de crédits, aucun appel Meshy/Flow.

## Livrables et reproductibilité

- `snow-intact-travail.blend` : copie de départ, chemins de textures reliés au dossier voisin.
- `snow-pose-{repos,poing,index,pince,plat}.blend` : cinq copies avec les **deux mains réellement posées**, rig et corps conservés, caméra et éclairage de revue. Les textures restent dans `../textures/` ; conserver cette structure.
- `rendus/*.png` : 60 rendus finaux, 800 × 800 px ; la planche générale et cinq planches de geste les résument.
- `inventaire-brut.json`, `inventaire-mains.json`, `audit.json`, `poses-mesures.json`, `qa-corps-intact.json`, `gpu-rendu.json` : mesures et contrôles.
- Scripts d'inspection, de pose/rendu, d'audit et de composition dans ce dossier. Les essais préliminaires restent dans `apercus/` et ne sont pas les rendus finaux.
- `source-sha256.txt` et `verification-finale.json` : contrôle d'intégrité et de complétude.

Reproduction depuis la racine du dépôt, **une commande Blender à la fois** :

```powershell
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/inspect_snow.py
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/probe_rig.py
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/probe_actions.py
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/evaluate_snow.py -- --full
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/audit_snow.py
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/qa_wire.py
& 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe' --background --factory-startup --python-exit-code 1 --python art/characters/donneurs/snow/test/verify_blends.py
python art/characters/donneurs/snow/test/compose_planches.py
python art/characters/donneurs/snow/test/verify_outputs.py
```

## Sources consultées

Consultation le 30 novembre 2026. Mesures et observations : fichiers locaux du donneur et du juge, sans extrapolation des nombres publiés d'un corps entier vers une main.

- [Snow v4 — Blender Studio](https://studio.blender.org/characters/snow/v4/) : provenance, bibliothèque de poses, scripts inclus et attribution. La page est indexée ; son ouverture directe renvoie HTTP 402 dans l'outil web. Le `ReadMe.txt` inclus dans le `.blend` confirme explicitement **CC BY 4.0**, dont une copie figure dans `source-ReadMe.txt`.
- [CloudRig — Component Types, Chain: FK et Chain: Finger](https://studio.blender.org/tools/addons/cloudrig/cloudrig-types) : commandes FK hiérarchiques, curl et convention de flexion **+X local**. Confrontées aux axes et au mouvement réellement mesurés dans le fichier.
- [Issue Blender Studio #104632](https://projects.blender.org/studio/blender-studio/issues/104632), ouverte le **20 mai 2026**, et [liste officielle qui l'indexe](https://projects.blender.org/studio/blender-studio/issues?project=-1&state=open&type=all) : problème de bascule IK/FK des doigts Snow.
- [Issue Blender Studio Tools #594](https://projects.blender.org/studio/blender-studio-tools/issues/594), ouverte le **6 octobre 2026**, et [liste officielle qui l'indexe](https://projects.blender.org/studio/blender-studio-tools/issues?state=open&type=all) : bascule des doigts Snow v4 liée au remplacement de la chaîne `Finger_`. Le contenu détaillé des tickets n'est pas accessible directement à l'outil ; les intitulés, dates et statuts sont vérifiés dans les listes indexées. Aucun correctif de ticket n'est prétendu appliqué.
- [Recherche Codex du 30 novembre, §4.A–D](../../../../../docs/research/2026-11-30-MAINS-3D-RIGGEES-CODEX.md) : évaluer d'abord le donneur intact, conserver ses poids, distinguer os digitaux/métacarpiens et résultat Blender/moteur.
- [Licence CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) indiquée dans le fichier source. Crédit à conserver : **Snow Rig (CC) Blender Foundation | studio.blender.org**, avec lien de licence et mention des adaptations lors d'une future greffe.

Essai remis à Claude pour relecture et au propriétaire pour décision visuelle. Aucune greffe lancée, aucune validation artistique présumée, aucun commit.
