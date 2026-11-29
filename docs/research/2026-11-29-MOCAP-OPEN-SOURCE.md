# Vidéo iPhone → animations assises locales — recherche du 29 novembre 2026

1. Un pipeline local sans abonnement ni crédits est possible ; sa qualité sur le juge reste à tester.
2. Premier candidat : **RGB MoCap avec FlowHMR**, caméra fixe, mode mémoire réduite, puis Blender.
3. Il estime corps et doigts et fournit une CLI ainsi que des exports FBX/BVH ; c'est une avancée depuis la recherche du 27 novembre.
4. La RTX 3070 de 8 Go semble suffisante avec des réglages prudents ; aucun essai sur ce PC n'a été réalisé.
5. Repli : **FreeMoCap avec deux caméras calibrées**, pour mieux observer les bras et leur profondeur.
6. Une table qui masque les jambes reste difficile : conserver une pose assise de référence et corriger le bassin dans Blender.
7. Les doigts autour du paquet ou du marteau seront plus fiables avec des poses préparées et des contacts imposés.
8. Aucun outil étudié ne garantit automatiquement des mains stables sur notre table et nos personnages.
9. Les logiciels retenus coûtent 0 € à exécuter localement ; les licences du code, des poids et des corps restent distinctes.
10. Filmer d'abord trois prises de dix secondes et comparer qualité, mémoire et temps de correction avant toute production.

## 1. Périmètre et niveau de preuve

Complément de [la recherche du 27 novembre, §4–5](2026-11-27-PIPELINE-3D-ANIMATION.md), pour ROADMAP DA.4/DA.5. Les tarifs cloud et le pipeline de fabrication du personnage n'y sont pas repris. Cette note propose un choix technique ; elle ne change aucune décision du projet. Recherche documentaire seulement : aucune installation, aucun poids ou modèle téléchargé, aucun code modifié, aucun test de capture exécuté.

**« Gratuit » signifie ici : fichiers disponibles sans paiement annoncé, calcul sur le PC, pas de compteur de clips.** Cela ne signifie pas licence commerciale gratuite. Conformément au brief, les restrictions figurent à titre d'information et n'éliminent aucun candidat. Plusieurs dépôts sont à code publié avec restrictions d'usage, plutôt qu'open source au sens strict.

**Mesuré** = chiffre publié par les auteurs, avec matériel et périmètre précisés. **Estimé** = budget de temps proposé pour notre essai, pas un benchmark. **NV** = non vérifié ou donnée inaccessible. Les appréciations « assis » sont notre analyse des fonctions documentées : aucun comparatif trouvé ne reproduit exactement un juge assis, table opaque, cartes et marteau.

Trois sorties très différentes : des **points** donnent les positions des articulations ; **SMPL/SMPL-H/SMPL-X** donnent un corps paramétrique et ses rotations ; **FBX/BVH** transportent une armature animée. Des points 3D ou un maillage OBJ ne sont pas encore une animation Unity. SMPL décrit surtout le corps ; SMPL-H ajoute les doigts ; SMPL-X ajoute aussi mâchoire, yeux et paramètres d'expression, seulement si l'outil les estime réellement.

## 2. Comparatif pour Dubito

Tous les outils de capture ci-dessous proposent un fonctionnement local sans crédits ; « 0 » porte sur l'exécution, sous les conditions de la colonne licence. Les commandes Python sont automatisables même sans application graphique. **W** = Windows natif documenté ; **L** = installation surtout Linux, passage par WSL2 à envisager et à valider, pas un support Windows acquis. **b1** = traiter une image/personne à la fois ; ne pas charger plusieurs gros modèles simultanément.

Budgets **estimés pour 10 s / 300 images, une personne, vidéo 1080p**, après préparation des modèles, hors correction artistique : **T1 = 10–90 s** pour points légers ; **T2 = 1–8 min** pour reconstruction par image ; **T3 = 3–20 min** pour chaîne vidéo lourde ; **T4 = 1–10 min** pour deux vues légères et reconstruction. Ces fourchettes de planification sur 3070 ont une faible confiance ; elles ne promettent ni débit minimum ni réussite mémoire. Échec mémoire possible = temps non borné jusqu'au changement de réglage. Un détecteur seul n'inclut pas le solveur/export encore à écrire.

| Outil / coût | Assis, table et bras | Mains, doigts, tête / visage | Vers Blender puis Unity | Windows, 8 Go ; temps estimé | CLI / Python | Licences : code ; poids / corps |
|---|---|---|---|---|---|---|
| **RGB MoCap + FlowHMR / 0** | Candidat principal : cohérence vidéo ; occultations toujours ambiguës | Corps + doigts ; visage séparé ; pas de prise d'objet garantie | FBX, BVH, .blend ; transfert humanoïde intégré ou dans Blender | **W**, 8 Go plausibles en Low Memory + caméra fixe ; **T3** | **Oui**, reconstruct/correct/contacts/export, suivi facial | Enveloppe MIT ; FlowHMR Apache-2.0, **poids non commerciaux** ; SMPL-H, SAM/MHR et autres conditions séparées |
| **ExMR / 0** | Raffinement temporel des extrémités ; à comparer sur bras près du corps | Doigts et pieds raffinés ; mâchoire/yeux non estimés | AMASS SMPL-X, BVH ; FBX via Blender ; intégré à RGB MoCap | L ; **W via RGB MoCap** ; auteur annonce environ 8 Go, marge serrée ; T3 | Oui, CLI et API `run_video` | Dérivé GVHMR, recherche/enseignement/non lucratif ; SAM, MANO, SMPL-X, YOLO séparés |
| **GVHMR / 0** | Bon candidat temporel pour torse/bras ; sol appris ≠ chaise | Pas de doigts estimés seul ; tête oui, expression non | Paramètres SMPL-X ; conversion Blender ; RGB MoCap ajoute HandFlow et FBX/BVH | L ; W via RGB MoCap ; 8 Go plausibles en statique ; T3 | Oui, `demo.py -s`, traitement de dossier | Recherche/enseignement/non lucratif ; SMPL-X et modèles de préparation séparés |
| **WHAM / 0** | Mouvement global et contacts pieds ; intérêt réduit si bassin fixé | Corps SMPL, pas de doigts/visage | Paramètres sauvegardés ; conversion requise | L, WSL2 à valider ; 8 Go NV ; T3 | Oui | MIT pour code ; checkpoints/dépendances et SMPL à distinguer |
| **TRAM / 0** | Estime caméra et trajectoire ; complexité peu utile pour notre caméra fixe | Corps, pas de doigts/expressions | SMPL et résultats Python ; conversion | L, DROID-SLAM à compiler ; 8 Go chaîne complète NV ; T3 | Oui | MIT ; SMPL et modèles tiers séparés |
| **FreeMoCap / 0** | **Deux vues minimum pour 3D fiable**, profondeur observée ; aucune vue ne voit à travers la table | RTMPose/MediaPipe ; doigts si backend et export les conservent ; visage à vérifier jusqu'au rig | Chaîne Blender, FBX/BVH documentés ; vérifier les os de doigts dans le résultat | **W CUDA/TensorRT** ; 8 Go plausibles, modèles légers et vues séquentielles ; T4 | Backend Python, API ; version 2 alpha à figer | AGPL-3.0 ; backends/poids distincts, pas besoin de SMPL dans la chaîne à points |
| **Pose2Sim / 0** | Multivue calibrée solide ; autoscaling délicat si toutes les poses sont fléchies | Points Whole_body possibles ; le modèle OpenSim standard ne fournit pas un rig complet de doigts/visage | TRC/C3D + OSIM/MOT → Pose2Sim_Blender ; rig/GLB puis FBX dans Blender | **W CUDA via RTMLib** ; 8 Go plausibles ; T4, modèle OpenSim à préparer | Oui, API Python et lots ; pas supposer une CLI complète | BSD-3-Clause ; OpenSim, détecteurs et poids séparés |
| **Sports2D / 0** | Analyse surtout dans le plan de l'image ; mauvaise base unique pour tendre la main vers la table | Détection possible selon modèle ; pas de reconstruction expressive complète | TRC/C3D/MOT ; ne fournit pas seul un FBX 3D fidèle | W CUDA via backend ; 8 Go plausibles ; T1, export rig non inclus | Oui | BSD-3-Clause ; modèles tiers |
| **RTMLib : RTMPose / RTMW / RTMW3D / 0** | Bonne brique légère ; RTMW3D estime une profondeur monoculaire, non mesurée | RTMW : 133 points corps/mains/visage ; RTMW3D : points 3D ; rotations des doigts à résoudre | Points → solveur d'os/IK à construire → FBX | **W ONNX Runtime CUDA**, 8 Go plausibles b1 ; T1 | **Oui** | Apache-2.0 ; vérifier les conditions de chaque checkpoint |
| **MMPose / 0** | Boîte à outils, pas pipeline assis fini ; RTMPose/RTMW constituent les modèles utiles | Corps/mains/visage selon modèle ; RTMW3D existe | JSON/points ; ajustement et export à ajouter | Windows documenté, versions CUDA/MMCV sensibles ; 8 Go selon modèle ; T1–T2 | Oui | Apache-2.0 ; conditions des modèles/données distinctes |
| **MediaPipe Pose/Holistic/Hands / 0** | Rapide ; profondeur fragile et bassin qui dérive derrière une table | Pose 33 points, mains 21 chacune ; Face Landmarker fournit aussi des coefficients d'expression | Points → rotations et rig à construire ; aucun FBX natif | **W**, léger ; ne pas promettre CUDA dans Python Windows ; T1 sur voie CPU courante | Oui, mode vidéo horodaté | Apache-2.0 pour bibliothèque ; notices des modèles à conserver |
| **BlendArMocap / 0** | Liaison MediaPipe→Rigify pratique mais ancienne | Corps, mains et visage ; tremblement/occultations hérités | Rigify puis cuisson FBX/BVH | W selon Python embarqué ; Blender 5.x **non démontré** ; T1 + transfert | bpy possible ; outils surtout UI | GPL-3.0 ; MediaPipe séparé |
| **4D-Humans / HMR2.0 / 0** | Détection et suivi des personnes ; ne garantit pas contacts ni stabilité temporelle des poses | SMPL corps ; pas de doigts/visage | Paramètres SMPL, conversion | L ; portage Windows à valider ; 8 Go plausibles b1, NV mesuré ; T2 | Oui | MIT code ; vérifier poids/dépendances + SMPL |
| **SMPLer-X / 0** | Modèle expressif par image ; entraînement incluant haut du corps, mais table non résolue | Corps/doigts/visage, pas de stabilité vidéo garantie | SMPL-X → conversion ; pas export jeu complet | L ; petits modèles à considérer, 8 Go NV ; T2–T3 | Oui | S-Lab non commercial ; poids et SMPL-X |
| **SMPLest-X / 0** | Successeur puissant par image, pas solveur de contacts | Corps/doigts/visage ; la FAQ renvoie encore le transfert aux travaux futurs | SMPL-X, visualisation ; conversion à réaliser | L ; Huge : checkpoint **8,2 Go sur disque**, viabilité 8 Go NV ; ne pas confondre disque et VRAM ; temps NV si ne tient pas | Oui | S-Lab non commercial ; SMPL-X |
| **Multi-HMR / 0** | Plusieurs personnes par image ; pas d'avantage particulier pour un acteur assis | SMPL-X expressif ; doigts fins à vérifier ; extensions Anny distinctes | Paramètres/maillages → conversion ; ajouter cohérence vidéo | L ; b1/petite résolution, 8 Go NV ; T2 | Oui | **Licence NAVER non commerciale actuelle** ; corps/poids séparés, ne pas recopier « MIT » d'un wrapper |
| **PromptHMR / 0** | Prompts et interactions humaines ; voie vidéo utile mais installation plus lourde | Sortie SMPL-X ne signifie pas doigts suivis : RGB MoCap indique doigts non générés | Résultats SMPL-X ; FBX via conversion/enveloppe | L ; W via RGB MoCap avec compilation supplémentaire ; 8 Go NV ; T3 | Oui | Recherche scientifique non commerciale ; SMPL-X et modèles tiers |
| **CameraHMR / 0** | Améliore perspective et focale ; ne résout pas seul les occultations assises | Corps SMPL, pas de doigts/visage | Paramètres → conversion | L ; 8 Go NV, b1 ; T2 | Oui | Conditions de code/poids à relire dans la révision choisie ; SMPL séparé |
| **NLF / 0** | Localisation 3D flexible, squelette paramétrable ; profondeur reste estimée | Peut fournir des points détaillés selon requêtes ; pas une capture complète d'expressions | Points et ajustement possible SMPL/SMPL-X ; solveur/export requis | PyTorch/TensorFlow ; W à valider ; 8 Go NV selon taille ; T2 | Oui, exemples Python | **MIT code ; poids recherche non commerciale**, corps si ajustement |
| **Meta Sapiens / Sapiens2 / 0** | Bons détecteurs haute résolution ; ne sont pas seuls des solveurs 3D animés | Points corps/mains/visage ; pas directement de rotations ni de rig facial | Points 2D, segmentation/profondeur selon modèle → autre solveur | L ; petits modèles/basse résolution à tester ; gros modèles 1K risqués sur 8 Go ; T2 | Oui, Lite et scripts | Sapiens : CC BY-NC 4.0 ; Sapiens2 : licence propre ; dérivés Apache pour certaines parties |
| **HaMeR / 0** | **Mains seulement** ; ne suit ni bassin ni bras entiers | Doigts 3D MANO ; objets et paumes cachées difficiles | Rotations MANO à raccorder au poignet ; pas FBX corporel natif | L ; W via intégrations ; b1 plausible sur 8 Go, NV seul ; T2 pour deux mains | Oui | MIT code ; poids et **MANO** séparés |
| **WiLoR / 0** | Détection et reconstruction de mains ; complément, pas corps | Doigts détaillés ; mode rapide 2026 ; raccord temporel et poignet à traiter | MANO → mains SMPL-X/rig Blender, pas fusion automatique | CUDA, Windows à valider hors intégration ; 8 Go NV b1 ; T2 | Oui | Modèles **CC BY-NC-ND**, MANO ; Ultralytics sous conditions propres |
| **HandFlow / 0** | Complément temporel des mains, intégré à GVHMR dans RGB MoCap | Mains 4D ; ne garantit pas contact avec le paquet | Rotations des doigts intégrées dans l'enveloppe, puis FBX/BVH | W via RGB MoCap ; mémoire à mesurer avec toute la chaîne ; T2 ajouté | Oui | MIT code ; HaMeR/détecteur/poids/MANO séparés |
| **OSX / 0** | Ancien modèle expressif par image ; aucun avantage assis démontré | Corps/doigts/visage SMPL-X ; filtrage temporel à ajouter | Paramètres → conversion | L, pile OpenMMLab ancienne ; 8 Go NV ; T2–T3 | Oui | MIT code ; poids et SMPL-X séparés |
| **PyMAF-X / 0** | Ajustement expressif par image ; installation plus ancienne | Corps/doigts/visage ; pas de contacts garantis | SMPL-X → conversion | L, anciennes dépendances ; 8 Go NV ; T2–T3 | Oui | Licence Tsinghua non commerciale ; corps et dépendances |
| **EasyMocap / 0** | Multivue et ajustements configurables ; puissant mais technique | SMPL-H/X et mains selon configuration ; choisir détecteurs et termes d'ajustement | Résultats paramétriques → Blender/convertisseur | L surtout ; W à valider ; 8 Go dépend des détecteurs/solveurs ; T4 à T3 | Oui, nombreux scripts | **PRL v1.0 actuelle : usage de projet gratuit avec enregistrement** ; modèles/détecteurs séparés |
| **MotionBERT / 0** | Relève une séquence de points 2D en 3D ; ambiguïtés table/profondeur demeurent | Squelette corporel usuel, pas de doigts/expressions | Points → résolution des rotations et export | L, CUDA ; 8 Go plausibles petits lots, NV ; T1–T2 hors détecteur | Oui | Apache-2.0 code ; conditions checkpoints et jeux de données |
| **AlphaPose / 0** | Détecteur/suivi surtout 2D ; utile en amont, pas animation assise finie | Selon modèle, corps ou WholeBody ; aucune préhension garantie | Points → triangulation/solveur externe | Windows plus délicat, extensions ; 8 Go NV selon modèle ; T1–T2 | Oui | Licence recherche non commerciale SJTU ; modèles tiers |
| **SAM 3D Body / 0** | Reconstruction par image récente, utilisée par FlowHMR/ExMR | Corps + mains ; rig **MHR**, pas SMPL-X directement | MHR → adaptation/ajustement ou enveloppe ; pas supposer un NPZ interchangeable | L ; W via enveloppes ; 8 Go selon réglage ; T2 | Oui | **SAM License**, accès Hugging Face soumis à acceptation ; MHR distinct |
| **MAMMA / 0** | Nouvelle voie multivue et multipersonne ; surdimensionnée pour notre premier test | SMPL-X, corps/mains ; occultations multivues encore possibles | Paramètres → export par RGB MoCap | W via enveloppe avec outils C++/CUDA ; 8 Go chaîne entière NV ; T3–T4 | Oui | Recherche non commerciale ; corps/poids distincts |
| **VideoToMoCap / 0** | Enveloppe multi-backends récente ; aucune validation Dubito | Dépend du backend ; annonces à vérifier auprès des projets originaux | Conversion/export à vérifier pour chaque backend | Documentation orientée environnements de recherche ; 8 Go et temps NV | Python annoncé | Conditions de l'enveloppe NV ; ne remplace pas les licences des backends |

**Pourquoi ne pas tout essayer :** WHAM/TRAM optimisent surtout la trajectoire globale ; Sports2D/AlphaPose/Sapiens sont des briques ; les méthodes par image nécessitent une stabilisation vidéo supplémentaire. Ce sont des raisons techniques de priorité, indépendantes des licences. Les solutions HaMeR/WiLoR sont intéressantes si le corps est déjà satisfaisant, mais fusionner leurs mains demande un vrai traitement de repères et de rotations.

## 3. Ce qui a réellement évolué en 2025–2026

**FlowHMR (prépublication octobre 2026)** produit une séquence SMPL-H et les doigts. Le classement favorable publié par l'auteur de RGB MoCap est subjectif, sans test assis contrôlé. Sa métrique de suivi physique dans un simulateur ne mesure ni le sourire ni l'adhérence de doigts sur des cartes. Pour l'inférence, prendre l'environnement V2M : le simulateur Isaac Gym d'entraînement n'est pas nécessaire. [Papier](https://arxiv.org/abs/2610.03691), [installation officielle](https://github.com/flowhmr/flowhmr/blob/main/docs/install.md).

**ExMR (octobre 2026)** ajoute des raffinements temporels corps/mains/pieds et fournit maintenant BVH et une voie FBX via Blender. L'API Python, les exports et l'intégration Windows sont documentés : c'est une alternative concrète à GVHMR seul, mais très jeune. **HandFlow (2026)** apporte une option temporelle aux mains de GVHMR. **SAM 3D Body et Sapiens2** fournissent des composants plus récents que HMR2/MediaPipe ; ils ne dispensent pas de la conversion ni des corrections. [ExMR](https://github.com/twehrbein/ExMR), [papier](https://arxiv.org/abs/2610.26213), [HandFlow](https://github.com/mxxu00/HandFlow).

**SMPLest-X n'est pas un bouton « vidéo → personnage de jeu »** : sa FAQ dit que l'animation de personnages reste à venir dans ce dépôt. **RTMLib propose désormais RTMW3D**, donc une voie légère vers 133 points 3D, au-delà de simples points 2D ; il manque encore un solveur d'armature et de contacts. **Multi-HMR 2/Anny, GEM-X/SOMA-X et les enveloppes ComfyUI** sont d'autres pistes récentes ; elles introduisent des formats et modèles corporels supplémentaires. Leur compatibilité assise/3070 n'est pas établie ici : pas une dépendance du test proposé. [RTMLib](https://github.com/Tau-J/rtmlib), [RTMW, papier 2024](https://arxiv.org/abs/2407.08634), [GEM-X et limites dans RGB MoCap](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/docs/models/GEMX.md).

Une piste nommée **MocapOS** annonce Windows, GVHMR + HaMeR et FBX/BVH. La présentation retrouvée ne suffit pas à établir dépôt officiel, CLI, licence exacte et maintenance : **NV**, pas une recommandation. Les forks et les wrappers peuvent annoncer des licences erronées pour leurs composants ; l'original prime.

### Mémoire et temps : preuves exploitables

| Mesure publiée | Ce qu'elle permet de conclure pour notre PC |
|---|---|
| RGB MoCap, RTX 5090 32 Go, Windows, 60 images : FlowHMR **6,10 → 2,77 Gio** de VRAM PyTorch allouée, Automatic → Low Memory ; environ 95 → 96 s | Mode réduit crédible ; deux secondes de vidéo ne prouvent pas dix secondes sur 3070. Ce compteur exclut une partie de la mémoire réservée et de l'affichage Windows. |
| Même essai : ExMR **5,68 → 3,87 Gio**, environ 89 → 95 s ; GVHMR + add-ons **4,204 → 4,203 Gio**, environ 128 → 113 s | Réduction utile pour ExMR, pratiquement aucune pour ce petit essai GVHMR ; ne pas généraliser le nom « Low Memory ». |
| FlowHMR officiel, A100 80 Go, **300 images** : caméra fixe, chemin original **166,9 s / 6,16 Gio** ; chemin compilé rapide **27,22 s / 10,82 Gio** | Le réglage le plus rapide dépasse notre capacité. En SAM eager : chunk 4 ≈ 5,02 Gio pour cette étape ; chunk 16 ≈ 8,01 Gio avant toute marge. |
| ExMR officiel, RTX 4090 : **37 s de vidéo**, chargement et rendu inclus, 63 s fast, 77 s balanced, 178 s accurate | Référence concrète ; conversion linéaire en « secondes sur 3070 » injustifiée : démarrage, résolution et mémoire changent le résultat. |

Sources des mesures : [RGB MoCap, performance et périmètre](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/docs/PERFORMANCE.md), [FlowHMR officiel](https://github.com/flowhmr/flowhmr/blob/main/docs/performance.md), [ExMR et modes](https://github.com/twehrbein/ExMR#readme). Les budgets T1–T4 du tableau restent des estimations distinctes. Le test doit relever la VRAM **totale**, la RAM système et le temps depuis lancement jusqu'au FBX, avec et sans cache.

Pour 8 Go : caméra fixe, une personne, clips courts, petites tailles de lot, étapes séquentielles et marge pour Windows. Dans RGB MoCap, commencer en Low Memory ; éviter SAM 3.1 de sélection de personne et l'estimation de caméra mobile inutiles. La chaîne de base ExMR + FlowHMR + GVHMR et add-ons occupe environ **41,23 Gio sur disque** dans l'inventaire publié ; les six workflows atteignent 72,46 Gio, hors projets/caches. Le besoin de RAM système est distinct : environ 8–12 Gio de working set dans ces petits essais, donc relever la RAM disponible avant une future installation.

## 4. État réel des dépôts

Relevé consulté le **2026-11-29** : API GitHub lorsque disponible, puis pages publiques Code/Commits/Releases/Issues. **I = issues ouvertes hors pull requests** ; les compteurs en « k » sont arrondis par GitHub. « Aucune » signifie page Releases explicitement vide ; « NV » signifie vérification inaboutie, notamment quota API atteint et historiques/pages non servis. Les caches web ne sont pas tous datés du jour : une date est le **dernier commit visible consulté sur la branche par défaut**, pas une garantie d'instantané en temps réel. Les étoiles mesurent l'intérêt, pas la qualité assise.

| Dépôt et source | Dernier commit visible | Dernière release visible | Étoiles ; I | Lecture de maturité |
|---|---|---|---|---|
| [FreeMoCap](https://github.com/freemocap/freemocap) | 2026-11-11 | 2.0.0-alpha.26, 11/11/2026 | 10 930 ; 170 | Communauté établie ; refonte 2.x encore alpha |
| [Pose2Sim](https://github.com/perfanalytics/pose2sim) | 2026-11-27 | 0.10.50, 25/11/2026 | 897 ; 5 | Actif, études biomécaniques ; ancien lien davidpagnon à éviter |
| [Sports2D](https://github.com/davidpagnon/Sports2D) | 2026-11-29 | 0.8.35, 25/11/2026 | 359 ; 0 | Actif, vocation mesure 2D |
| [RTMLib](https://github.com/Tau-J/rtmlib) | 2026-11-07 | 0.0.16, 03/08/2026 | 705 ; 21 | Brique légère active |
| [GVHMR](https://github.com/zju3dv/GVHMR) | 2026-09-15 | Aucune | 2 332 ; 35 | Recherche reconnue, installation à assembler |
| [WHAM](https://github.com/yohanshin/WHAM) | 2024-04-18 | Aucune | 1 184 ; 80 | Code public ancien, nombreuses demandes non closes |
| [TRAM](https://github.com/yufu-wang/tram) | 2025-06-08 | Aucune | 650 ; 21 | Recherche ; README oriente vers PromptHMR |
| [4D-Humans](https://github.com/shubham-goel/4D-Humans) | 2026-02-07 | Aucune | 1 746 ; 39 | Base répandue, pas outil de production complet |
| [SMPLer-X](https://github.com/MotrixLab/SMPLer-X) | 2026-02-12 | NV | ≈1,2k ; 52 | Ancienne pile ; dépôt déplacé depuis caizhongang |
| [SMPLest-X](https://github.com/MotrixLab/SMPLest-X) | 2026-02-12 | NV | 330 ; 15 | Successeur, transfert jeu incomplet |
| [Multi-HMR](https://github.com/naver/multi-hmr) | 2026-03-03 | Aucune | 432 ; 5 | Démo de recherche, extensions Anny |
| [PromptHMR](https://github.com/yufu-wang/PromptHMR) | 2026-01-28 | NV | 525 ; 23 | Recherche active par intégrations, dépendances lourdes |
| [CameraHMR](https://github.com/pixelite1201/CameraHMR) | 2025-11-21 | Aucune | 265 ; 11 | Composant caméra/corps |
| [NLF](https://github.com/isarandi/nlf) | NV | 0.3.2 | 470 ; 24 | Modèles PyTorch/TensorFlow, documentation courte |
| [Sapiens](https://github.com/facebookresearch/sapiens) | 2026-05-26 | Aucune | ≈5,4k ; 17 | Oriente désormais vers Sapiens2 |
| [Sapiens2](https://github.com/facebookresearch/sapiens2) | 2026-05-24 | Aucune | ≈1,1k ; 4 | Successeur récent |
| [HaMeR](https://github.com/geopavlakos/hamer) | 2026-02-07 | Aucune | ≈1,2k ; 26 | Référence mains, nécessite intégration |
| [WiLoR](https://github.com/rolpotamias/WiLoR) | 2026-04-07 | NV | 755 ; 6 | Optimisation rapide ajoutée en mars 2026 |
| [OSX](https://github.com/IDEA-Research/OSX) | NV | Aucune | 802 ; 33 | Dépendances de recherche anciennes |
| [PyMAF-X](https://github.com/HongwenZhang/PyMAF-X) | NV | Aucune | 286 ; 28 | Ancienne génération expressive |
| [EasyMocap](https://github.com/zju3dv/EasyMocap) | 2026-09-15 | Release visible, intitulé/version NV | ≈5k ; 132 | Large boîte à outils ; licence mise à jour |
| [MotionBERT](https://github.com/Walter0807/MotionBERT) | 2026-03-14 | NV | ≈1,5k ; 43 | Modèle temporel, pas chaîne de capture complète |
| [AlphaPose](https://github.com/MVIG-SJTU/AlphaPose) | 2023-01-12 | Aucune | ≈8,6k ; 281 | Historique consulté ancien ; stars ≠ entretien récent |
| [MMPose](https://github.com/open-mmlab/mmpose) | 2025-08-04 | 1.3.2, 12/07/2024 | ≈8,1k ; 310 | Très large catalogue, releases anciennes |
| [MediaPipe](https://github.com/google-ai-edge/mediapipe) | 2026-11-25 | 1.2.3, 11/11/2026 | ≈37,9k ; 168 | Projet majeur actif ; APIs legacy et Tasks distinctes |
| [BlendArMocap](https://github.com/cgtinker/BlendArMocap) | 2024-04-19 | 1.6.1 | ≈1,1k ; 54 | Risque de compatibilité Blender/Python actuel |
| [RGB MoCap](https://github.com/toyxyz/toyxyz_RGBMocap) | 2026-11-29 | Live Link Win64 0.6.1, 28/11/2026 | ≈4,1k ; 49 | Très actif ; release citée = plugin Unreal, application à figer par commit |
| [FlowHMR](https://github.com/flowhmr/flowhmr) | 2026-11-25 | Aucune | 933 ; 1 | Code/poids récents, faible recul |
| [ExMR](https://github.com/twehrbein/ExMR) | 2026-10-30 | 0.1.5, 29/10/2026 | 160 ; NV | Exports documentés ; faible recul |
| [HandFlow](https://github.com/mxxu00/HandFlow) | 2026-10-21 | Aucune | 58 ; NV | Petit projet récent |
| [SAM 3D Body](https://github.com/facebookresearch/sam-3d-body) | 2026-02-19 | Aucune | ≈3,8k ; 69 | Modèle de base, accès aux poids contrôlé |
| [MAMMA](https://github.com/cuevhv/mamma) | 2026-06-21 | Aucune | 918 ; 2 | Recherche multivue récente |
| [VideoToMoCap](https://github.com/calebhk98/VideoToMoCap) | NV | NV | 0 ; NV | Très faible adoption observée ; annonces non certifiées |
| [Pose2Sim_Blender](https://github.com/davidpagnon/Pose2Sim_Blender) | 2026-10-20 | 0.8.3, 27/11/2026 | 58 ; NV | Release ajoute rig et GLB ; date du commit issue d'un historique en cache |
| [SMPL-to-FBX](https://github.com/softcat477/SMPL-to-FBX) | NV | add-on 1.0.0 | 383 ; 18 | Petit convertisseur, formats d'entrée stricts |
| [smplx2fbx_bpy](https://github.com/JuncFang-git/smplx2fbx_bpy) | NV | NV | 6 ; NV | Deux commits visibles, script de base plutôt que produit |
| [SMPL Blender add-on](https://github.com/Meshcapade/SMPL_blender_addon) | 2026-03-18 | Aucune | 289 ; 13 | Outil officiel, données corporelles à obtenir séparément |
| [Expy Kit](https://github.com/pKrime/Expy-Kit) | 2025-12-17 | 0.5.2 | 443 ; 22 | Nombreux presets ; compatibilité 5.x à tester |
| [Rokoko Blender](https://github.com/Rokoko/rokoko-studio-live-blender) | 2026-11-12 | 1.4.4 | 529 ; 38 | Add-on entretenu ; transfert local gratuit distinct du service vidéo |
| [Retarget, fork Expy Kit/Animaide](https://github.com/KBSBAUDRICE/Retarget) | 2026-05-22 | 6.0.0, 28/11/2026 | 61 ; NV | Annonce Blender 5+ ; historique en cache, migration presets nécessaire |

Points de vigilance concrets : RGB MoCap documente les blocages Windows Smart App Control, chemins trop longs et téléchargements de poids interrompus ; ce sont des risques d'installation, pas une preuve de qualité visuelle. FreeMoCap 2 change d'architecture ; épingler ensemble application et sous-modules. Pour les lignes NV, ne pas inventer une date ou conclure que le projet est abandonné.

## 5. Un iPhone ou plusieurs caméras ?

**Un iPhone fixe** est le meilleur premier essai : pas de synchronisation/calibration multivue, gestes répétables, traitement FlowHMR automatisable. Filmer le corps entier, même assis, avec les mains assez grandes à l'image ; une vue strictement coupée à la taille force le modèle à inventer le bas du corps. Une bonne lumière et des poignets visibles comptent plus qu'une caméra qui bouge.

**Deux caméras** apportent une vraie mesure de profondeur par triangulation et une deuxième chance de voir un poignet derrière le paquet. Gain probablement utile pour poser une carte, pointer en profondeur et saisir un marteau ; moindre pour une inclinaison de tête ou un rire. Ce gain est une hypothèse à mesurer sur nos prises. Une table opaque reste opaque dans les deux vues ; les doigts serrés autour d'un objet restent largement invisibles.

Deux iPhones ont généralement une qualité d'image plus homogène qu'iPhone + webcam ; une webcam nette reste utilisable. Proposer une vue face/trois-quarts et une vue décalée d'environ 45–90°, toutes deux voyant mains et coudes. Ce placement est à tester, pas une règle scientifique universelle. Préférer des caméras au-dessus du bord du plateau, sans vue presque identique ni directement opposée.

FreeMoCap/Pose2Sim exigent une calibration commune avec mire ChArUco/échiquier, puis une synchronisation. Importer des vidéos d'iPhones peut nécessiter une préparation externe : ne pas supposer qu'ils sont des webcams synchronisées. Enregistrer un clap visible/audible et un mouvement de bras distinct ; aligner le temps, pas seulement le numéro d'image. Harmoniser cadence constante, résolution et orientation ; traiter une dérive de synchronisation si la prise est longue. Ne plus déplacer/zoomer les caméras après calibration. Les outils de synchronisation automatiques ne corrigent pas toute dérive ni tout décalage d'exposition.

**Verdict proposé : ne pas acheter de seconde caméra avant le test monoculaire.** Si deux appareils existent déjà, faire une capture simultanée et garder la deuxième vue comme contrôle, même sans trianguler. Deux caméras valent l'effort si elles réduisent réellement le temps de correction ; trois améliorent la redondance mais augmentent installation et traitement. [FreeMoCap, exigences](https://docs.freemocap.org/reference/system-requirements/), [Pose2Sim, calibration et triangulation](https://github.com/perfanalytics/pose2sim#readme).

**Piège Pose2Sim assis :** le code d'autoscaling écarte des images à forte flexion hanche/genou, avec avertissement si aucune ne reste. Cela concerne le calcul des proportions, pas une interdiction générale de capturer assis. Prévoir un court relevé de proportions debout séparé ou un modèle calibré à l'avance, puis les gestes assis ; examiner les réglages d'échelle, sans désactiver aveuglément les contrôles. Pour les doigts, distinguer les 133 points triangulés du modèle OpenSim réellement animé. [Code concerné](https://github.com/perfanalytics/pose2sim/blob/main/Pose2Sim/kinematics.py).

## 6. Conversion, retargeting et correction dans Blender

| Outil / méthode | Coût et automatisation | Limite utile pour Dubito |
|---|---|---|
| **Export RGB MoCap / ExMR** | 0 €, CLI ; FBX/BVH ou AMASS→Blender | Voie la plus directe ; conserver aussi les paramètres bruts et la pose de référence |
| **SMPL Blender add-on officiel** | 0 € pour code GPL-3.0 ; import de mouvements NPZ et export FBX, bpy possible | Modèles SMPL-H/X à obtenir séparément ; adapter les clés du fichier source au format attendu |
| **SMPL-to-FBX** | Code MIT, script et add-on selon version | L'ancien chemin utilise Python FBX SDK et un FBX modèle ; un fichier SMPL-X n'est pas automatiquement accepté par un convertisseur SMPL |
| **smplx2fbx / variante bpy** | Scripts automatisables ; licence du petit dépôt bpy NV | Schéma NPZ, modèle FBX, ordre des 55 os, axes et pose des mains à contrôler ; pas un retargeter universel |
| **Expy Kit / Retarget / Rokoko** | 0 €, GPL-3.0 / GPL-3.0 / LGPL-3.0 ; opérateurs appelables par bpy, contexte à préparer | Presets puis corrections ; aucune garantie qu'un vieux add-on fonctionne en Blender 5.x. Rokoko retarget gratuit ≠ Rokoko Video gratuit illimité |
| **Blender natif + Rigify + script** | 0 €, contraintes et cuisson pilotables en bpy | Pas de bouton universel garantissant SMPL-X→Humanoid : il faut une table de correspondance et une correction des poses de repos |
| **Auto-Rig Pro Remap** | **Payant**, achat de l'outil, sans nécessité pour ce pipeline ; prix non chiffré ici | Transfert et retouches utiles, mais n'améliore pas les doigts invisibles ; option facultative hors budget 0 € |

### Convertir sans perdre les doigts

Un résultat `results.pkl/.pt/.npz` n'est pas un format unique. Adapter explicitement `global_orient`, rotations corporelles, translation, cadence, paramètres de forme et rotations des mains. Certaines mains sont codées en composantes PCA ; les développer en rotations complètes avant transfert. Respecter la convention « main plate » ou « main moyenne » : une mauvaise convention recourbe tous les doigts. La rotation du poignet et les doigts MANO ne sont pas exprimés dans le même repère que le monde de la vidéo.

Construire l'armature source à la **forme constante** de l'acteur, puis transférer les variations de rotation à partir de la pose neutre vers le juge. Corriger A-pose/T-pose, orientations locales des os, mètres/centimètres et axes. Associer bassin, colonne, tête, clavicules, bras, jambes et **trois phalanges par doigt**. Ne pas transférer les proportions SMPL au maillage du juge. BVH peut contenir les doigts si le squelette les exporte ; il ne contient pas les expressions par déformation du maillage.

### Correction assise et contacts : méthode scriptable proposée

1. **Repères fixes :** créer des objets de contrôle pour l'assise, le sol, le plateau, la paume tenant le paquet et la prise du marteau, aux dimensions d'[ASSETS §2](../ASSETS.md). Mesurer la surface de la main, pas seulement son os de poignet : celui-ci se trouve au-dessus du point de contact.
2. **Nettoyage :** éliminer les inversions gauche/droite et sauts avant de lisser ; interpoler seulement les courtes pertes de suivi. Filtre One Euro/Butterworth pour positions, continuité des quaternions puis interpolation des rotations. Un lissage aveugle des angles Euler crée des tours complets ; trop lisser efface l'impact du marteau.
3. **Bassin/chaise :** garder une base assise fixe et un root immobile ; supprimer la dérive lente, conserver les petits mouvements du torse et du bassin. Verrouiller les pieds avec deux cibles IK au sol. Ne pas clouer tout le haut du corps, sinon rire et colère disparaissent.
4. **Bras :** poser une IK à deux segments, cible au poignet et cible de coude ; limiter l'étirement. Retoucher l'épaule si le juge n'atteint pas le centre de la table. Aucune rotation recopiée ne garantit le même point d'arrivée sur un personnage aux bras plus courts.
5. **Main sur table :** pendant un intervalle de contact annoté, fixer position **et orientation** de la paume avec une cible dans le repère de la table ; fondre progressivement l'influence IK à l'entrée/sortie. La projection de la paume sur un plan ne gère ni les coudes ni les collisions des doigts.
6. **Paquet tenu :** garder le paquet attaché à la main pendant le geste, avec une pose de prise préparée. Si le paquet repose sur la table, inverser la relation : objet fixé au plateau et cible de main attachée à sa prise. Éviter que la main et le paquet se contraignent mutuellement en boucle.
7. **Poser une carte :** annoter prise, trajet, contact puis lâcher ; la carte suit d'abord la main, puis reste au plateau. Changer parent/contrainte avec compensation de transformation pour éviter un saut. Les images de contact peuvent être détectées par proximité et faible vitesse, puis confirmées sur la vidéo.
8. **Marteau :** prise rigide dans la paume ; trajectoire et orientation corrigées pour que la tête du marteau atteigne le plateau à l'image d'impact. Le contact à imposer est celui de la tête du marteau, pas du poignet ; conserver l'accélération et le rebond. La reconnaissance du corps ne suit pas automatiquement cet accessoire.
9. **Doigts :** bibliothèque de poses « paquet », « carte pincée », « index pointé », « manche », « main à plat », mélangées avec quelques clés. Remplacer la capture pendant une prise stable, conserver les gestes libres si lisibles. Une bonne pose de prise réduit davantage le glissement qu'un modèle de mains supplémentaire.
10. **Visage :** Face Landmarker peut fournir 52 coefficients et une transformation faciale ; les raccorder aux déformations préparées du juge, ou animer quelques expressions à la main. Humanoid ne transfère pas automatiquement un sourire SMPL-X ; tête, yeux et expression sont des besoins distincts.
11. **Cuisson :** enregistrer le résultat évalué des contraintes sur les os d'export, image par image, puis vérifier sans contraintes. `bpy` permet création des cibles/contraintes, clés d'influence, mesures et cuisson ; pas besoin d'un abonnement ni d'un moteur physique. Les intervalles de contact et poses de prise demandent une préparation artistique réutilisable.

Blender fournit IK, Copy Transforms, Child Of, limites articulaires et cuisson ; **aucun add-on gratuit étudié n'automatise de façon démontrée tous nos contacts assis**. Les correcteurs de pieds de mocap visent surtout le sol ; ne pas les confondre avec main-table ou main-marteau. Dans RGB MoCap, les intervalles pieds/mains peuvent être édités et retraités en CLI, mais ce n'est pas une preuve de prise d'objet stable. Une optimisation plus ambitieuse pourrait minimiser erreur aux points filmés + variation temporelle + distance aux cibles + longueurs d'os ; c'est du développement futur, pas une fonction livrée.

Pour Blender 5.x, les scripts anciens de courbes/actions peuvent nécessiter une adaptation aux actions à slots ; un add-on « compatible Blender 2.9 » ne suffit pas. RGB MoCap utilise son propre Blender 4.5 LTS pour certains exports : cela n'oblige pas à remplacer le Blender du projet. [IK officiel](https://docs.blender.org/manual/en/5.1/animation/constraints/tracking/ik_solver.html), [Copy Transforms](https://docs.blender.org/manual/en/5.2/animation/constraints/transform/copy_transforms.html), [SMPL Blender officiel](https://github.com/Meshcapade/SMPL_blender_addon), [Auto-Rig Pro Remap](https://www.lucky3d.fr/auto-rig-pro/doc/remap_doc.html).

## 7. Recommandation et pipeline concret proposé

**Principal : RGB MoCap + FlowHMR, caméra fixe, puis correction Blender sur notre armature.** Motifs : Windows natif, doigts natifs, CLI documentée, FBX/BVH et gestion mémoire déjà intégrés. Choisir ce candidat pour le test, sans affirmer qu'il est validé pour Dubito. ExMR est le comparatif secondaire disponible dans la même application ; GVHMR + HandFlow permet aussi de comparer sans reconstruire toute la chaîne. Ce ne sont pas trois installations à lancer dans cette recherche.

**Repli : FreeMoCap à deux caméras, backend RTMPose/RTMW CUDA puis Blender.** À privilégier si les profondeurs des bras et les pertes derrière le paquet imposent trop de retouches. Pose2Sim est une alternative multivue très documentée, mais OpenSim et la préparation de l'échelle assise ajoutent des étapes peu utiles à un premier clip stylisé. Si aucune capture ne donne des bras utilisables rapidement, conserver la vidéo comme référence et animer les poses clés dans Blender : toujours 0 € de logiciel.

1. **Préparer plus tard l'environnement** dans un dossier séparé, version figée par commit, poids officiels et paramètres journalisés. Compte/acceptation peuvent être requis pour SMPL-H/MANO et SAM 3D Body ; ce premier accès utilise Internet, les calculs ensuite sont locaux. Pas d'envoi des prises au Space Hugging Face. Ne pas utiliser un miroir de corps soumis à inscription comme substitut à la source officielle.
2. **Filmer** iPhone fixe, 1080p/30, exposition stable, mains nettes, chaise sans accoudoirs ; mesurer hauteur table/assise et prise des accessoires. Garder original et copie à cadence constante. Prévoir une seconde vue de contrôle si disponible.
3. **Extraire** FlowHMR avec caméra statique, Low Memory, une personne ; conserver les résultats bruts. Comparer d'abord les mains natives ; n'ajouter HaMeR que si cela améliore notre geste. La réduction du suivi des mains à une image sur quatre est une option de vitesse, à comparer au suivi chaque image pour les gestes fins.
4. **Exporter** FBX ou BVH avec référence neutre, puis importer dans Blender ; garder également NPZ pour refaire la conversion. Si l'export direct échoue, utiliser le chemin paramétrique décrit en §6, sans changer de modèle corporel au hasard.
5. **Transférer et corriger** sur l'armature commune du juge : bassin, pieds, bras, poses de doigts, contacts et visage selon §6. Une action par clip, animation sur place ; seule l'attente doit nécessairement boucler.
6. **Cuire puis exporter FBX** : os de déformation et doigts, contraintes cuites, cadence explicite, pas d'os terminaux supplémentaires ; réimporter le FBX pour vérifier échelle, durée et rotations.
7. **Unity 6000.3** : Avatar Humanoid valide, correspondance des doigts et pose neutre contrôlées ; Avatar partagé seulement entre squelettes identiques. Vérifier déplacements racine et hauteur assise, ne pas plaquer automatiquement les hanches au sol. Les coefficients faciaux/objets suivent leur propre animation ; URP ne change pas le transfert squelettique. Contrôler les contacts sur chaque variante du personnage. [Retargeting Unity 6.3](https://docs.unity3d.com/6000.3/Documentation/Manual/Retargeting.html).

Exemples **documentaires, non exécutés**, tirés de la CLI actuelle ; vérifier son `--help` à la version retenue :

```powershell
.\RGBMoCapCLI.cmd reconstruct "D:\prises\juge.mp4" --model flowhmr --camera static --compute low_memory --project "D:\mocap\juge"
.\RGBMoCapCLI.cmd export "D:\mocap\juge" --model flowhmr --output "D:\exports\juge.fbx"
```

Les commandes `contacts set`, `correct`, `face track` et `face inspect` existent aussi ; les corrections de contact sur le personnage final restent dans Blender. [CLI source](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/docs/CLI.md).

## 8. Petit test proposé : décision en une courte séance

**Trois prises de 10 s**, même chaise et même cadrage : A, sans plateau devant le corps, tenir un paquet imaginaire puis pointer ; B, vraie table, garder le paquet d'une main et poser une carte de l'autre ; C, méfiance puis rire/colère et un coup de marteau mimé avec un objet léger de dimensions connues. Environ une seconde immobile au début et à la fin ; séparer davantage les gestes si le jeu devient illisible. La prise A sert de contrôle d'occultation, pas de remplacement des vrais gestes.

Si deux caméras sont déjà disponibles, filmer les trois prises simultanément avec clap et calibration ; traiter d'abord uniquement la première vue avec FlowHMR. Essayer FreeMoCap sur la même prise B si le résultat monoculaire est insuffisant. Comparer mouvement brut et mouvement corrigé sur **la même armature**, puis sur une seconde variante, depuis le siège joueur et de profil. Les seuils ci-dessous sont proposés pour le test, pas des critères déjà approuvés du projet.

| Mesure | Critère proposé / raison |
|---|---|
| Faisabilité PC | Trois clips terminés, aucun arrêt mémoire ; relever pic VRAM totale et RAM, versions et paramètres |
| Temps machine | Noter premier lancement et suivant, extraction et export séparés ; budget indicatif ≤20 min par prise de 10 s |
| Bras et tête | Aucun retournement gauche/droite ; geste et direction du doigt reconnaissables, pas d'inversion d'avant-bras |
| Contacts après correction | Paume/carte/marteau à moins de 1 cm de leur cible pendant contact ; contrôle de surface, pas seulement des os |
| Paquet tenu | Écart de prise main-objet ≤5 mm pendant le maintien ; aucun doigt traversant visiblement l'objet |
| Bassin et pieds | Dérive non intentionnelle ≤1 cm ; torse expressif conservé ; pas de genoux qui se redressent seuls |
| Rythme | Pose de carte et impact à ±1 image de la référence à 30 fps ; lissage sans suppression de l'impact |
| Coût humain réel | Chronométrer correction d'une prise ; cible ≤20 min après préparation du rig et des poses, comparée à une animation manuelle |
| Résultat visible | Acceptation explicite du propriétaire en vue jeu ; les mesures seules ne valident pas le style |

**Risques majeurs :** hallucination du bas du corps, doigts cachés par les accessoires, inversion du poignet, modèle énorme ou pile CUDA incompatible, correction physique attirant le corps vers le sol, variations de proportions entre personnages. Prévoir des prises courtes, conserver les bruts et corriger sur le rig final. Une absence de crash n'est pas une preuve de qualité assise.

**Coût proposé : 0 € de logiciel, 0 abonnement, 0 crédit par clip**, avec PC/iPhone/Blender existants et accès aux fichiers nécessaires. Hors électricité, temps de préparation, stockage, impression de mire et éventuel second appareil/support. Une autorisation commerciale négociée peut coûter plus de 0 € : montant non établi, signalé sans exclure les solutions. Auto-Rig Pro et les abonnements vidéo ne sont pas nécessaires au test. L'illimité signifie prises locales répétables ; chaque prise doit tenir dans les ressources, et certains outils limitent la longueur d'un seul clip.

## 9. Sources complémentaires et consultation

**Toutes les sources de cette note ont été consultées le 2026-11-29.** Les liens des tableaux renvoient aux dépôts primaires ; pour chaque dépôt, les onglets Commits/Releases/Issues ont été interrogés, avec les limites explicites du §4. Les pages de modèles ci-dessous ont été lues sans télécharger leurs poids. Les dates de papiers et chiffres matériels ne sont pas des dates d'essai du projet.

- **RGB MoCap** : [guide et problèmes Windows](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/docs/USER_GUIDE.md), [FlowHMR : fichiers exacts, réglages et limites](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/docs/models/FLOWHMR.md), [GVHMR : absence de doigts natifs et HandFlow](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/docs/models/GVHMR.md), [licences détaillées](https://github.com/toyxyz/toyxyz_RGBMocap/blob/main/THIRD_PARTY_NOTICES.md).
- **Poids officiels / Hugging Face** : [FlowHMR : carte et licence spécifique des poids](https://huggingface.co/fafsaf1/flowhmr-0.46B), [SAM 3D Body : accès et modèle MHR](https://huggingface.co/facebook/sam-3d-body-dinov3), [WiLoR](https://huggingface.co/rolpotamias/WiLoR), [Sapiens : CC BY-NC et famille de modèles](https://huggingface.co/facebook/sapiens). Le [Space FlowHMR](https://huggingface.co/spaces/fafsaf1/FlowHMR) est une démonstration distante, pas la voie locale recommandée.
- **FreeMoCap** : [GPU Windows et alternatives](https://docs.freemocap.org/1.x/guides/gpu-setup/), [architecture SkellyTracker](https://docs.freemocap.org/skellytracker/), [exports Blender/FBX/BVH](https://docs.freemocap.org/skellyblender/exports/), [releases](https://github.com/freemocap/freemocap/releases). Ne pas mélanger procédure 1.x, alpha 2.x et vieux paquet PyPI de SkellyTracker.
- **Pose2Sim et Sports2D** : [papier JOSS Pose2Sim](https://www.theoj.org/joss-papers/joss.04362/10.21105.joss.04362.pdf), [papier Sports2D](https://joss.theoj.org/papers/10.21105/joss.06849.pdf), [licence EasyMocap actuelle](https://github.com/zju3dv/EasyMocap/blob/master/LICENSE), [licence Multi-HMR actuelle](https://github.com/naver/multi-hmr/blob/master/LICENSE.txt).
- **Papiers et limites** : [GVHMR, projet et article](https://zju3dv.github.io/gvhmr/), [WHAM, CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/papers/Shin_WHAM_Reconstructing_World-grounded_Humans_with_Accurate_3D_Motion_CVPR_2024_paper.pdf), [PromptHMR, CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Wang_PromptHMR_Promptable_Human_Mesh_Recovery_CVPR_2025_paper.pdf), [Contact4D, interactions et mains](https://jyuntins.github.io/data/Contact4D.pdf). Les benchmarks généraux/contacts ne prouvent pas la qualité sur notre juge assis.
- **MediaPipe** : [Pose Python](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker/python), [Hands Python](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker/python), [Face Python](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker/python), [suivi du support GPU Windows](https://github.com/google-ai-edge/mediapipe/issues/5385). La capacité GPU web/mobile ne démontre pas CUDA Python sur Windows.
- **Conversion / animation** : [FAQ officielle SMPL et FBX via bpy](https://github.com/Meshcapade/wiki/blob/main/wiki/FAQs.md), [script smplx2fbx bpy](https://github.com/JuncFang-git/smplx2fbx_bpy/blob/main/smplx2fbx.py), [SMPL-to-FBX](https://github.com/softcat477/SMPL-to-FBX), [Rokoko, transfert local](https://github.com/Rokoko/rokoko-studio-live-blender#-retargeting). Les conditions SMPL/SMPL-X/MANO restent attachées aux modèles corporels utilisés, indépendamment du convertisseur.

**Choix proposé : tester RGB MoCap + FlowHMR sur les trois prises ; passer à FreeMoCap deux vues seulement si la correction des bras est trop coûteuse. Garder les contacts et les prises de doigts sous contrôle dans Blender.**
