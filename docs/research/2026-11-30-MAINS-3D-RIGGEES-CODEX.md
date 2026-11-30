# Mains 3D riggées à greffer au juge — recherche Codex

**Recherche effectuée le 30 novembre 2026.** Objet : remplacer les mains du juge Meshy par des mains d'artiste, à cinq doigts, adaptées aux gros plans dans Unity URP. Recherche uniquement : aucun achat, installation, téléchargement d'archive, essai de modèle, modification d'asset ou commit. Seul ce rapport est écrit.

## 1. Résultat utile pour décider

1. **Premier achat à examiner : Stylized Rigged Hands V4 d'Arzvel**, sur Superhive : mains masculines et féminines, quads, bibliothèque de poses, source Blender ; **13 USD en promotion observée, 20 USD au tarif barré**. C'est l'offre la mieux documentée pour une greffe cartoon simple. [B01]
2. **Premier donneur gratuit de niveau studio : Snow v4**, Blender Studio, **CC BY 4.0**. Il faut conserver ses poids, puis simplifier son rig pour le jeu ; son système de commandes a des bugs récents signalés. [B03][B04][B06]
3. **Troisième choix : Stylized Male Hands de Konstantin Andreev**, ArtStation : **1 156 quads / 2 312 triangles par main**, Blender et FBX riggé ; **4,92 USD à l'ouverture directe**, contre 4 USD dans l'index. Licence Standard Use limitée à un projet et 2 000 ventes ou 20 000 vues. [B08]
4. **Alternative gratuite récente à tester : Free Pack – VR Hands de PolyOne**, Sketchfab, publié le **17 août 2026**, CC Attribution, FBX, doigts riggés, **3,3 k triangles pour le modèle affiché**. Les quads et le nombre d'os ne sont pas publiés. [B09]
5. Pour du **CC0 sans attribution**, MPFB/MakeHuman et les bases officielles Blender sont solides : le premier fournit un système de rigging ; les secondes fournissent surtout la géométrie, **pas une paire de mains déjà prête à animer**. [B11][B13][B14][B15]
6. Les mains VR constituent une bonne famille de donneurs, mais **« 26 joints OpenXR » ne signifie pas « 26 os déformants »** ; paume et bouts de doigts sont aussi comptés. [E03]
7. **Conserver les poids du donneur est préférable à les recalculer.** Robust Weight Transfer sert surtout si l'on modifie la surface ou doit transférer vers une autre géométrie ; il ne corrige ni une mauvaise forme ni un mauvais axe de pose. [M01][M02][M03]
8. **MetaHuman n'est plus systématiquement limité à Unreal** : le site officiel autorise désormais tous les moteurs. Cela ne transforme pas les assets des SDK Meta/Oculus en assets libres. [E07][E11]
9. Aucun vendeur consulté ne publie à la fois un audit complet des quads, les poids, les noms de tous les os et une démonstration de **nos quatre gestes dans Unity**. Le classement propose des candidats, pas une certification de déformation.
10. Le meilleur premier essai est **une seule main masculine sous la manchette, aux dimensions actuelles, tenant nos cartes réelles**, avec comparaison Blender/Unity et validation du propriétaire avant la seconde main.

### Contexte local et limites de la recherche

Lus : `AGENTS.md`, `dubito-route`, `dubito-conception`, ROADMAP 3D.1, ASSETS §5, D-105/D-110/D-118/D-122 à D-124, ainsi que [la recherche du 29 novembre](2026-11-29-MAINS-PERSONNAGES-IA.md) et [celle sur les poids](2026-11-30-POIDS-DOIGTS.md). **D-124 attribue les échecs de certains tests à des poses Blender mal construites et conserve les poids Meshy** : ce rapport ne rétablit pas le diagnostic antérieur. Le nouveau brief porte également sur l'insatisfaction visuelle du propriétaire, qui justifie de rechercher des donneurs.

La demande autorise la recherche et exige de signaler toutes les licences, y compris non commerciales ou propriétaires, conformément à D-105. Elles ne servent donc pas à exclure des familles de la recherche. Le plan de greffe ci-dessous est une proposition pour la future fiche validée, pas une modification de D-122/D-124 ni un lancement de production.

Les prix sont des instantanés en devise de la page, **sans conversion EUR/USD ni garantie de TVA incluse**. Les promotions et tarifs selon compte/pays peuvent changer. **N/D** signifie « non documenté dans les sources consultées » : aucune donnée de maillage ou de squelette n'a été inventée pour remplir le tableau. La qualité annoncée reste celle du fournisseur ; aucun fichier n'a été déformé ou exporté pendant cette mission.

**Contrôle des liens :** pages primaires recherchées et, lorsque possible, ouvertes directement. Plusieurs sites refusent le lecteur automatique alors que leurs fiches sont encore indexées : Blender Studio HTTP 402, Sketchfab/OpenGameArt HTTP 403. Ces cas sont identifiés en §7 ; un extrait indexé confirme une fiche existante, mais ne prouve pas qu'un téléchargement connecté aboutit. Aucun miroir non officiel n'est utilisé pour attribuer une licence aux fichiers Blender Studio.

## 2. Comparatif des 20 pistes prioritaires

**Temps estimé par Codex**, pour deux mains, raccord sous manche, matériaux simples et vérification Unity, après obtention des fichiers. Ce sont des estimations de travail artistique/technique, pas des mesures ni des devis. Les noms d'os ne sont indiqués que lorsqu'une source les permet ; une paire de mains isolée n'est pas à elle seule un Avatar Humanoid complet.

| # / piste et date connue | Prix et licence constatés | Formats | Topologie / budget publié | Squelette, doigts et Humanoid | Style, déformations et limites | Effort estimé |
|---|---|---|---|---|---|---|
| **1. Arzvel – Stylized Rigged Hands V4** [B01][B02] ; page annoncée compatible Blender 5, date d'update N/D | **13 USD promo / 20 USD barré** ; **Superhive Royalty Free** : usage commercial, pas de redistribution/revente du produit | `.blend` V4 et V3 ; FBX fourni non annoncé | **Quads uniquement** ; vendeur : « 1 000 faces » féminin, « 922 » masculin. Périmètre du comptage à confirmer avant d'en déduire un coût par main ; Subdivision niveau 1 pour les poses montrées | Armature par modèle, commandes et drivers de flexion, 26 poses V4. **Nombre/noms des os et métacarpiens N/D**. Humanoid après adaptation des os déformants | Stylisé lisse, version masculine pertinente ; pas de shape keys selon la fiche. Déformations montrées par le vendeur, export Unity à vérifier | **4–8 h**, davantage si le rig déformant est incompatible avec le retargeting |
| **2. Blender Studio – Snow v4** [B03][B04][B05][B06] ; **08/05/2025**, issues en **2026** | **0** ; **CC BY 4.0**, crédit Blender Foundation, mention des adaptations | `.blend`, Blender 4.1+ annoncé | Personnage conçu pour animation ; nombre de faces des seules mains et garantie 100 % quads N/D | CloudRig, contrôles de doigts IK/FK attestés par les issues ; os déformants et aides à inventorier. **3 os/doigt et métacarpiens non certifiés par la fiche**. Bake/mapping Humanoid nécessaires | Homme stylisé ; preuve de pipeline studio et démonstrations animées. **Bug FK/IK doigts signalé mai et octobre 2026**, donc ne pas supposer le rig de commande intact dans Blender 5.x | **6–12 h**, **1–2 jours** si export/correctifs demandent une reconstruction |
| **3. Konstantin Andreev – Stylized Male Hands** [B08] ; avis v1.1 ancien, date de mise à jour N/D | **4,92 USD** en page directe ; index **4 USD**. **ArtStation Standard Use License**, un projet commercial, **2 000 ventes ou 20 000 vues maximum** ; pas de revente | `.blend`, **FBX riggé**, OBJ et FBX de 12 poses statiques ; archive annoncée **61 Mo** | **1 156 faces / 2 312 triangles par main**, topologie en quads annoncée | Rig + animation de test ; **noms, compte d'os, métacarpiens N/D**. Mapping au corps Humanoid à réaliser | Homme stylisé, proportions et densité intéressantes. Bien distinguer le FBX riggé des FBX de poses statiques | **3–7 h**, sous réserve du contrôle des 15 articulations |
| **4. PolyOne – Free Pack VR Hands** [B09][B10] ; **17/08/2026** sur Sketchfab | **0 sur Sketchfab**, **CC Attribution** ; variante/version exacte CC à relever au téléchargement. **1 USD sur Superhive**, libellé générique « Creative Commons » insuffisant pour identifier sa variante | FBX annoncé, deux mains ; source `.blend` N/D | **3,3 k triangles / 1,7 k sommets**, pour le modèle Sketchfab, **pas par main** ; « clean topology », quads non garantis | Doigts entièrement riggés annoncés ; os/noms/métacarpiens N/D. Compatible Unity annoncé, **Humanoid non démontré** | Main neutre stylisée/jeu ; bon candidat gratuit récent. Pas de preuve de poing serré dans Unity | **3–6 h** + reprise éventuelle des poids |
| **5. MakeHuman / MPFB2** [B11][B12][B13][B30] ; MPFB **2.0.18 : 10/10/2026** | **0** ; assets du cœur **CC0**, code MPFB **GPL-3.0-or-later** [B31] ; assets communautaires à vérifier individuellement | `.blend` généré ; export FBX via Blender | Documentation historique Homunculus08 : **14 766 faces, quads uniquement, corps complet** ; ne pas assimiler ce chiffre à toutes les variantes/proxies MPFB. **Budget main seule N/D** | Rigs Default, GameEngine, Mixamo, Rigify. Exemple officiel : `thumb_01_l` à `thumb_03_l`. **GameEngine documenté comme mappé à 100 % dans Mecanim** ; métacarpiens selon rig à contrôler | Humain paramétrique plutôt réaliste ; ajuster largeur de paume, épaisseur et peau au juge. Très bon donneur réutilisable CC0 ; aucun test gros plan ici | **5–10 h**, installation/préparation comprises |
| **6. SparrowHawk – Hands Rigged / BlendSwap** [B16] ; Blender **2.7x**, publication ancienne | **0 ; CC0** | `.blend`, **8,83 Mo** annoncés | Budget et quads N/D ; aucune texture fournie | Armature, contrôle par doigt sauf pouce ; rotations individuelles décrites. **Compte des os déformants N/D** ; conversion vers rig de jeu | Réaliste simplifié ; **gauche féminine, droite masculine** : ne pas les associer sans harmonisation ; ancien rig à migrer | **5–10 h** ; miroir propre d'une seule main possible |
| **7. Blender – Human Base Meshes v1.4.1** [B14][B15] ; archive datée **20/01/2026** | **0 ; CC0** | Bibliothèque `.blend`, ZIP **50 643 039 octets**, sous la limite 200 Mo | **Topologie en quads**, UV, variantes stylisées/réalistes, multirésolution selon asset. Budget d'une main N/D | **Base de géométrie, pas promesse d'un rig livré.** Ajouter 15 os de doigts/main et métacarpiens si nécessaire ; poids à produire | Excellent repli pour une main sculptée sur une base d'artiste. Plus de travail que récupérer une main déjà pondérée | **1–2 jours** avec rigging et poids |
| **8. Quaternius – Universal Base Characters** [B17][B18] ; **août 2025** | Standard **0 ; CC0 1.0**. Source **19,99 USD**, également CC0 annoncé ; **600 Mo, donc à ne pas télécharger dans cette mission** | Standard FBX/glTF ; `.blend` riggé annoncé dans Source. Standard **122 Mo** | **13 k triangles en moyenne par personnage complet**, pas par main ; quads des mains N/D | Rig Humanoid et retargeting annoncés ; **présence des 15 os de doigts à vérifier**, le mot Humanoid ne le garantit pas | Stylisé, six bases dont homme Regular ; intéressant visuellement, mais une main trop simplifiée peut échouer au gros plan | **4–8 h** si doigts complets, **1 jour+** s'il faut les refaire |
| **9. ithappy – cartoon hand / CGTrader** [B19] ; **2020**, encore en vente | **29 USD**, **CGTrader Royalty Free License** | `.blend`, FBX, Maya, Max, OBJ annoncés aussi sur la fiche TurboSquid correspondante [B20] | **3 845 faces / 3 845 sommets** annoncés ; quads exclusivement N/D | Rig **IK/FK** ; noms/segments/métacarpiens N/D. Export déformant à vérifier | Cartoon, ongles recolorables, textures 2K ; commandes souples annoncées, pas de preuve Unity | **4–8 h** |
| **10. NosorogUA – Stylized Cartoon Hands Animated Base / TurboSquid 2391687** [B21] ; **13/04/2025** | **8 USD**, **TurboSquid Standard 3D Model License**, pas d'étiquette Editorial sur cette fiche | **FBX**, source **3ds Max 2023** ; `.blend` non livré | **1 273 polygones / 1 233 sommets**, **quads uniquement** annoncés ; périmètre exact de la scène à vérifier | Rig + animation ; six exemples de poses, dont pointer et tenir un téléphone. Compte/noms d'os N/D | Cartoon simple ; export FBX peut perdre commandes Max. Vérifier que les doigts sont encore animables, pas seulement les six poses | **4–8 h**, plus si le FBX doit être reriggué |
| **11. Male Left Hand Rigged / CGTrader** [B22] ; date N/D | **54 USD** pour cette main gauche ; **CGTrader Royalty Free**. Ne pas prendre le prix d'un produit voisin pour celui-ci | **Blend, FBX, glTF**, OBJ statique | **2 433 quads / 2 435 sommets** ; UV sans chevauchement, textures 4K | Os déformants dans FBX/glTF ; contraintes dans Blender ; noms et nombre N/D | Réaliste, géométrie plus dense pour gros plan ; doit être stylisée. Le coût d'une paire ou d'un miroir n'est pas le prix publié de cette fiche | **5–10 h** |
| **12. Ultraleap – Generic / Low Poly Hands** [E01][E02] ; dépôt et docs actuels consultés | **0 pour le dépôt UnityPlugin**, **Apache-2.0** au niveau du dépôt ; conserver notices/exceptions par fichier. **Le service de tracking a une licence distincte** | Mains FBX de référence, assets Unity et prefabs ; `.blend` N/D | Trois familles : low poly, generic, skeleton. **Comptes et quads N/D** | Rigs de doigts fournis, HandBinder et personnalisation documentés ; noms/segments exacts du modèle sélectionné à relever. **Pas un Avatar Humanoid autonome** | Generic : donneur neutre pertinent. Skeleton : main osseuse, hors cible. Aucune caméra nécessaire pour animer manuellement un mesh récupéré ; le tracking serait un autre usage | **4–8 h** pour greffe et conversion |
| **13. Unity XR Hands – HandVisualizer** [E03][E04] ; docs **1.9.0, août 2026** | **0**, **Unity Package Distribution License**, pas CC0 ni automatiquement Asset Store EULA | Package UPM, prefabs et meshes de démonstration ; format source à relever | Budget/quads N/D ; rendu maillé documenté | Structure OpenXR : **26 points**, métacarpiens, phalanges, tips. `IndexMetacarpal`, `IndexProximal`, `IndexIntermediate`, `IndexDistal`, etc. Mapping et rig complet du juge nécessaires | Main de visualisation, bonne base technique ; pas de garantie de topologie cinéma. Peut servir hors tracking après retrait de ses pilotes | **4–8 h** |
| **14. Adobe Mixamo – Y Bot / X Bot, personnages humains** [E05] ; FAQ ancienne, consultée aujourd'hui | **0**, compte Adobe gratuit ; **licence Adobe propriétaire, royalty free pour jeux**, redistribution des fichiers comme assets interdite | **FBX** notamment ; `.blend` par import | Topologie et budgets des mains non publiés dans la FAQ | Conventions habituelles `mixamorig:LeftHandIndex1/2/3` ; relever le FBX effectivement obtenu. **15 os/main à vérifier sur chaque personnage**, métacarpiens séparés non garantis | Bots : référence neutre, doigts parfois mécaniques ; choisir un humain si la peau est utile. Service gratuit ne signifie pas mains de qualité uniforme | **3–7 h**, plus stylisation |
| **15. pixiv VRoid Studio – modèle créé soi-même** [E06] | **0**, **VRoid Studio Terms of Use / Guidelines**, **pas CC0** ; modèles exportés utilisables commercialement, sous clauses particulières éventuelles | **VRM**, puis UniVRM/Blender pour conversion ; FBX natif non annoncé | Anime, export triangulé ; **compte et quads source N/D** | Spécification VRM : trois segments par doigt, thumb metacarpal/proximal/distal ; sémantique Humanoid. Les os optionnels de la spec ne prouvent pas à eux seuls leur présence dans un modèle précis | Mains fines/anime ; gonfler paume et articulations sans perdre les poids. Utiliser une base locale, pas un avatar tiers dont la licence différerait | **5–10 h** |
| **16. Reallusion Character Creator 5** [E08][E09] ; offre CC5.2 se terminant **30/11/2026** | Standard **299 USD** ; **149,50 USD promo/membre affiché**, abonnement **29 USD/mois**. Logiciel EULA Reallusion + contenu **Standard exportable** ; ancienne Extended supprimée | FBX, OBJ, USD, Alembic ; source propriétaire CC, passage Blender possible | CC5 HD annoncé **70 k poly SubD1**, CC3+ **20 k**, Game Base **10 k**, **personnage entier** ; mains et quads exacts N/D | Rig de personnage et doigts, export Unity prévu ; noms/compte de la variante exportée N/D. Éviter les options de réduction d'os sans audit | Réaliste ou morphé stylisé ; acheter tout CC5 pour deux mains est coûteux, intéressant si le futur casting utilise aussi ce pipeline | **1–2 jours** de mise en place et adaptation |
| **17. ActorCore – Toon Goon / Party-M-0001 / Party-F-0001** [E09][E10] ; catalogue actuel | Ces **trois acteurs : 0 USD** affiché ; autres acteurs selon fiche. **Reallusion Standard** exportable, pas CC0 | FBX exportable pour Unity/Blender ; sources CC selon offre | Personnages optimisés de foule ; **mains, quads, compte des os N/D** | Personnages riggés ; retargeting prévu. **Audit individuel des doigts obligatoire** | Toon Goon plus pertinent que les personnages de foule réalistes pour le juge ; les détails des mains ne sont pas garantis par le catalogue gratuit | **4–10 h** |
| **18. Daz Genesis 9 Starter Essentials** [E12][E13] ; catalogue actuel | Base **0 USD** ; **Interactive License +50 USD** affichée sur la fiche alternative officielle. EULA Daz + addendum interactif pour embarquer la 3D dans un jeu ; les morphs/textures ajoutés ont leurs propres droits | **DUF**, export FBX via Daz ; Blender par bridge/import | Base subdivisible, doigts détaillés ; **quads et compte des seules mains N/D dans la fiche** | Chaînes digitales + métacarpiens attestées par les retours Unity ; mapping manuel essentiel. **Ne pas mapper un métacarpien à la place de la première phalange** [F02] | Réaliste, possibilité Genesis 9 Toon incluse. Correctifs Daz et rendu subdivisé ne se transportent pas automatiquement dans Unity | **1–2 jours**, plus si correctifs nécessaires |
| **19. CC SAN – Stylized Hands VR and FPS / Fab** [B23][E14] ; Blender **4.4**, date N/D | Payant, **prix masqué dans la page accessible**. Sélecteur de licence masqué : **ne pas certifier sa licence individuelle** ; Fab Standard permet Unity si c'est bien celle livrée | **Blender + FBX + Unreal** | Textures peintes 4K ; budget/quads N/D | Squelette **UE5 Manny**, IK/FK Blender. Métacarpiens/chaînes du FBX à inventorier ; Humanoid après mapping | Très proche du besoin stylisé. Toon shader non fourni ; démonstration vendeur liée. Pas prioritaire tant que prix et contenu du rig ne sont pas vérifiés | **4–8 h** |
| **20. Blender Studio – Rain v4** [B04][B07] ; fiche **12 novembre**, année non affichée, compatible **5.2 LTS** | **0 ; CC BY 4.0**, crédit Blender Foundation et adaptations | `.blend` | Géométrie d'animation ; quads/compte des mains N/D | CloudRig, commandes/contraintes, bake vers os déformants ; compte exact et métacarpiens N/D | Femme stylisée ; mains à masculiniser pour le vieux juge. La v3 est datée 08/05/2025 ; utiliser la version adaptée au Blender retenu | **6–12 h** |

**Lecture du classement :** les premières places privilégient la combinaison style + géométrie éditable + poids existants + simplicité d'une greffe. Les nombres de triangles affichés par Sketchfab sont ceux du modèle visualisé, et ceux des personnages complets ne renseignent pas la densité de leurs doigts. **Quads propres, boucles bien placées, os corrects et poids propres sont quatre critères distincts.**

## 3. Top 3 et manière de les greffer

### 1 — Arzvel V4 : premier essai recommandé si l'on accepte un petit achat

L'intérêt est la main masculine déjà construite pour la pose, avec un budget de base modéré. La FAQ annonce des drivers de flexion ; **ce sont des commandes Blender, pas des fonctions que l'on peut présumer présentes dans le FBX Unity**. [B02]

**Essai concret :** récupérer une main masculine et son petit avant-bras, conserver les groupes de poids, relever les os qui déforment effectivement les trois segments de chaque doigt. Poser les quatre gestes avec les contrôles d'origine pour connaître le résultat de référence. Ensuite seulement préparer une chaîne de jeu, raccorder son poignet au juge et vérifier les mêmes gestes dans Unity. Si le mesh a été redimensionné, déplacer également ses articulations ; modifier uniquement la surface autour d'un rig immobile dégrade les flexions.

**Point éliminatoire de l'essai :** absence de trois segments indépendants par doigt, ou poing impossible sans correctifs lourds dans le moteur. La fiche ne permet pas de trancher ces deux points. Coût prévisionnel : prix affiché + **4–8 h** ; premier contrôle en **1–2 h** avant de continuer. Ce délai est une estimation.

### 2 — Snow v4 : meilleur donneur gratuit issu d'une équipe de personnages

Snow offre un homme stylisé et une provenance de production vérifiable. Les démonstrations studio sont une preuve de savoir-faire en animation, **pas un test de mains transférées à notre squelette**. [B05]

**Essai concret :** extraire la main et une courte portion d'avant-bras en conservant poids et os déformants. Tester d'abord la **flexion FK**, sans dépendre de la commutation IK/FK : les issues du **20 mai 2026** et du **6 octobre 2026** concernent précisément les doigts. Conserver les rotations de référence, puis construire une armature d'export débarrassée des commandes de studio. Un changement de nom d'os ne remplace pas un contrôle des axes et de la pose de repos. [B06]

Ne pas télécharger la scène complète de parkour pour obtenir les mains : demander le rig seul. Prévoir **6–12 h**, éventuellement **1–2 jours** si le rendu des articulations repose sur des fonctions Blender absentes d'Unity. Crédit proposé, à compléter avec les liens et la modification : « Mains adaptées de Snow Rig — Blender Foundation / Blender Studio, CC BY 4.0 ».

### 3 — Stylized Male Hands : petit asset déjà disponible en FBX riggé

C'est le troisième choix pour sa topologie explicitement chiffrée et son format d'échange. **Le prix minime ne dispense pas de vérifier la limite commerciale de sa licence**, que D-105 permet de signaler sans arrêter la recherche. Aucune Extended n'était affichée sur la fiche ouverte. [B08]

**Essai concret :** ouvrir la source Blender et le **FBX principal riggé**, comparer leurs os et déformations, puis greffer cette version au juge. Garder les 12 poses statiques comme références seulement. Le premier contrôle doit vérifier opposition du pouce, poing et séparation des doigts avant de consacrer du temps aux matériaux. Estimation **3–7 h**, dont **1–2 h** pour décider de poursuivre.

**Si l'on veut d'abord essayer sans achat et sans rig de studio complexe : PolyOne est le prochain candidat**, plutôt que d'adopter immédiatement une nouvelle suite complète comme CC5/Daz. Son avantage est la fraîcheur de la fiche et le FBX ; son incertitude principale est le détail des boucles et du squelette. [B09]

## 4. Plan commun de greffe sous la manchette

Les étapes suivantes décrivent une méthode future, sans l'exécuter. Elles s'appuient sur les formats documentés, le transfert de poids et les retours sur les raccords au poignet. Les durées et tolérances sont des propositions d'essai à inscrire dans une fiche si cette direction est retenue.

### A. Mesurer et accepter le donneur avant de toucher au juge

1. Relever les dimensions actuelles et la pose de repos des deux poignets. **ASSETS §5 donne déjà la taille réelle, la longueur du visage et environ deux hauteurs de carte**, avec une carte de 63 × 88 mm en §1. Utiliser ce rapport existant ; ne pas décider de mains géantes ni d'une longueur humaine arbitraire. Deux hauteurs de carte donnent un ordre de grandeur de **176 mm**, pas une nouvelle règle de dimension.
2. Contrôler une main du donneur : cinq doigts séparés, pouce opposable, boucles autour MCP/PIP/DIP pour les quatre doigts longs, volume de la paume et du coussinet du pouce, pas de faces internes ni de doigts soudés. Relever le budget **main seule**, avec et sans subdivision.
3. Inventorier **os de commande / os déformants / os terminaux** séparément. Exiger les **15 segments de doigts par main** ; garder les métacarpiens utiles à la courbure de la paume. Un os terminal, un contrôleur de curl et un métacarpien ne comptent pas chacun comme une phalange supplémentaire.
4. Poser d'abord le donneur intact. Si son poing est déjà mauvais, ne pas lancer le transfert de poids ou la greffe.

### B. Raccord géométrique : profiter de ce que cache la manchette

**Méthode recommandée : main et courte portion d'avant-bras séparées, sur le même squelette que le corps**, avec une jonction cachée dans la manchette. Pas besoin de souder deux boucles incompatibles pour un raccord qui ne doit pas se voir.

Couper l'ancienne main dans une copie de travail, à l'intérieur de la manchette, et faire remonter le segment du donneur assez loin sous le tissu pour qu'aucun bord libre ne puisse apparaître en flexion. Départ d'essai proposé : **15–25 mm de recouvrement**, puis ajustement selon l'épaisseur réelle de la manchette et les mouvements du poignet. Éviter deux surfaces de peau coplanaires dans la zone visible.

Tester flexion/extension, déviation latérale et rotation de l'avant-bras en plus du seul poing. Le fil Blender Artists d'**avril 2026** montre qu'une main et un bras séparés, même sur une armature commune, peuvent sortir l'un de l'autre au poignet : le raccord nécessite des poids cohérents et des tests en poses extrêmes. [F01]

Si le poignet doit finalement être découvert, il faudra alors une vraie continuité : boucles alignées, soudure raisonnée, normales, UV et interpolation des poids. Ce cas coûte davantage et n'est pas nécessaire au brief actuel.

### C. Squelette et poids : garder le travail du donneur

**Si l'armature du donneur est simple**, préserver ses os déformants et ses poids, les intégrer sous le poignet du juge, puis créer une nouvelle configuration Humanoid cohérente. Faire correspondre les chaînes au modèle de jeu et contrôler les bind poses. Les anciens clips de mains doivent être réévalués sur ce nouvel Avatar ; les chemins d'os et les orientations peuvent avoir changé.

**Si le rig du donneur est complexe**, utiliser ses commandes pour poser une référence dans Blender puis recopier/baker les transformations vers une armature d'export simple, avec les mêmes centres de rotation et une hiérarchie correcte. Les contraintes Blender ne sont pas livrées comme des contraintes Unity ; leur résultat peut être échantillonné dans les animations. [M04]

Une autre possibilité est de conserver la main dans son propre SkinnedMeshRenderer et son propre rig, attaché au poignet. C'est utile pour un prototype de pose, mais **cela ne rend pas les doigts du donneur contrôlables par les muscles Humanoid du juge**. Il faudrait un pilote dédié, un retargeting explicite ou un rig commun. Pour rester proche de D-124, préférer le rig commun avec mapping des doigts.

Les os supplémentaires de paume peuvent rester dans l'armature. **Humanoid n'offre pas un muscle dédié à chacun de ces métacarpiens** : leur animation exige un traitement explicite, tandis que les trois segments mappés de chaque doigt restent contrôlables par les muscles. Un Avatar vert peut parfaitement avoir zéro doigt défini ; contrôler toutes les affectations. [M05]

**Robust Weight Transfer : repli ciblé, pas première étape.** L'implémentation de recherche fait correspondre les zones fiables puis propage les poids dans les zones incertaines. Elle a été conçue notamment pour le passage corps → vêtement. Pour des doigts rapprochés, isoler les correspondances par doigt et travailler dans une pose ouverte commune ; un transfert spatial global peut choisir le doigt voisin. Les seuils de distance/normale doivent être ajustés à la taille mesurée de la main. Le cas d'une greffe de nos mains n'est pas validé dans la publication. [M01][M02]

Si la géométrie du donneur ne change pas, **aucun transfert n'est nécessaire** : conserver les groupes est plus fidèle. En cas de léger remodelage, retoucher localement les poids et la zone du poignet, puis normaliser ; ne pas lancer des poids automatiques sur le corps entier.

### D. Unity URP et validation de la vraie déformation

Préparer un matériau simple cohérent avec **ASSETS §6**, puis vérifier sous le même éclairage que le visage. Les shaders peau/toon propres à Blender, Daz ou Unreal ne constituent pas des matériaux URP prêts à l'emploi. Les différences de subdivision, de préservation de volume, de correctifs et de skinning doivent être contrôlées **dans le moteur**, même si la source Blender paraît parfaite. En particulier, Blender propose **Preserve Volume**, fondé sur les quaternions ; une main dont le beau résultat dépend de ce mode doit être comparée au skinning obtenu dans Unity, sans supposer que le FBX transmet ce réglage. [M15]

Conserver d'abord le budget de la main retenue, sans décimation à travers les articulations. Proposition de mesure : poids normalisés, **quatre influences maximum par sommet** pour un premier export cohérent, budget triangles relevé par main, puis comparaison avant/après toute simplification. Ce sont des paramètres à tester, pas une garantie qu'ils conviennent à tous les donneurs.

**Batterie de poses pour les deux mains :**

- Repos, paume ouverte vue dessus/dessous, doigts écartés.
- Main à plat, doigts sur la table, sans coussinets traversant le plateau.
- Poing fermé avec pouce correctement positionné, puis index pointé.
- Pince pouce/index sur une carte ; paquet serré à différentes épaisseurs, lié au CardSocket conformément à D-110.
- Mouvement entre ces états : des poses fixes réussies peuvent cacher une collision à mi-chemin.
- Poignet tourné, bras levé et baissé : manchette toujours couvrante, absence de trou et d'écrasement.

Proposition de seuils de comparaison pour la future fiche : captures rapprochées dans la caméra de jeu, test avec une main occupant environ **500 pixels de hauteur**, pas de doigts visiblement croisés hors geste, pas de trou au raccord, pas de changement brutal de volume. Pour la prise, viser des contacts lisibles avec une carte de 1 mm d'épaisseur visuelle, en relevant les pénétrations plutôt qu'en cachant les problèmes hors caméra. **Le propriétaire décide si le résultat est convaincant.**

L'ancien indicateur d'étirement des arêtes peut rester un signal de diagnostic, à comparer dans une pose valide ; il ne suffit pas à valider une main, et D-124 interdit d'en tirer le même faux diagnostic qu'avec les mauvais axes de test précédents.

## 5. Couverture des autres catalogues, studios et écosystèmes demandés

### Gratuits, CC0 et petites bibliothèques

| Piste examinée | Résultat précis et intérêt pour le juge |
|---|---|
| **Kenney – Animated Characters / Mini Characters** [C01] | **0, CC0** ; packs de personnages animés existants, dont Protagonists (2020), Retro (2022), Mini (2024). Les pages ne certifient pas de doigts à trois segments, ni une topologie de main pour gros plan. Formats des mains, nombre de polygones et squelette détaillé N/D dans les fiches. **Faible priorité**, estimation 1–2 jours s'il faut reconstruire les mains. Ne pas confondre une main en bloc avec une main déformable. |
| **Poly Haven** [C02] | Catalogue et standards de modèles examinés : **aucune paire de mains humaines riggées identifiée**. Les résultats « hand plane », « hand drill », « hand truck » sont des outils/chariots. Les assets du site sont CC0, mais cela ne crée pas une offre de mains. Pas de prix/format/rig à attribuer à un asset inexistant. |
| **OpenGameArt – fps arms (rigged only), para** [C03] | **18/03/2015**, **0, CC0** ; `.blend` et `.fbx`, ~**4 000 sommets / 8 000 triangles** pour les bras, texture 1K, IK et contraintes de doigts. Dérivé MakeHuman déclaré. L'auteur qualifie lui-même l'animation d'essai rudimentaire ; quads et nombre exact d'os N/D dans la source primaire. **Alternative CC0 concrète**, 5–10 h estimées. |
| **OpenGameArt – Low Poly Arms, DevMops** [C04] | **26/08/2023**, **0, CC0** ; Blender/Rigify + FBX + PNG, ZIP annoncé **307,6 Ko**. Topologie et nombre de doigts/segments N/D. Base simple, 5–10 h si les doigts conviennent ; insuffisant pour certifier la qualité professionnelle. |
| **itch.io – WRAD ARMS, wriks** [C05] | **0 / prix libre, CC0 1.0**, GLB/FBX/OBJ, **1 200 triangles**, texture 512², rig IK ; ZIP **1,9 Mo**. Style Half-Life/PS1 : trop anguleux pour être le premier choix de gros plan, mais inspectable rapidement ; 4–8 h hors retopologie. |
| **itch.io – PSX FPS Hands, NiKo_Gillsky** [C06] | **0 / prix libre, CC0**, FBX **75 Ko**, texture 256² ; mise à jour avec os/rig annoncée. Compte des os et quads N/D. Priorité basse pour ce juge, 4–8 h si simplement réutilisé. |
| **itch.io – FPS HANDS PSX, Codyanka** [C07] | Fiche **2026** : **1,34 EUR promotion / 2 EUR barré**, **CC0**. FBX + Blender Rigify, **1 760 triangles / 902 sommets**, **56 os déformants** exportés pour l'ensemble, quatre influences, six animations. Compte par doigt non donné. Intéressant comme référence de pipeline, densité PSX peu adaptée au gros plan lisse ; 5–10 h pour adaptation. |
| **Sketchfab — Hands model rigged, SomeOne34321** [C08] | **16/01/2026**, **0, CC Attribution**, bouton Download attesté dans l'index ; **6,6 k triangles / 3,3 k sommets**. Rig selon titre, formats source, quads, compte des os N/D. Candidat secondaire récent, 4–8 h après audit. |
| **Sketchfab — First Person hands rigged, David Fischer** [C09] | **24/11/2014**, **0, CC Attribution** ; **Blender + FBX**, **8,2 k triangles / 4,2 k sommets** dans la vue. Usage FPS/VR annoncé. Détail des chaînes et quads N/D ; plus ancien, 4–8 h après vérification. |
| **BlendSwap — Rigged Hand, 3DHaupt** [C10] | **0, CC BY-NC affiché**, version de la licence à relever dans le fichier ; **pas CC0**. `.blend` ancien, subdivision, textures 2K ; **512 faces dans la description mais 518 dans les spécifications**, 528 sommets. Un contrôleur par doigt et un contrôleur de poing **ne renseignent pas le nombre d'os déformants**. Main de démonstration utile ; greffe commerciale soumise à la clause NC signalée, 5–10 h techniques estimées. |

Pour Sketchfab, les résultats retenus portent explicitement **Download 3D Model** et décrivent un rig ; cela est plus précis qu'un simple résultat de recherche « hand ». Le filtre « animated » peut ne trouver que des poses ou des animations de caméra ; **le bouton de téléchargement et la présence de vraies chaînes digitales restent à contrôler sur le fichier**. Aucun accès de compte ni archive n'a été demandé.

### Blender Studio et personnages des open movies

**Licence générale studio : CC BY 4.0 sauf indication contraire**, confirmée par ses conditions officielles. Cela autorise adaptation et usage commercial avec attribution, lien de licence et indication des changements ; les logos/marques sont exclus. Les scripts et le logiciel ont leurs licences distinctes. [B04]

| Donneur supplémentaire | Ce qui est établi / pourquoi il passe après Snow |
|---|---|
| **Phil / Rex / Ellie — Sprite Fright** [C11] | `.blend`, rigs complets d'un film, pages **2021**, **gratuits, CC-BY** ; les fiches avertissent que les rigs demandent **Blender 3.3–3.6** et peuvent casser ailleurs. Styles cartoons intéressants, doigts/poids à inventorier, budgets et quads de mains N/D. Prévoir **1–2 jours** pour migration et export. **Phil mérite une inspection de silhouette** pour une main masculine plus charnue ; le film ne remplace pas le test de notre poing. |
| **Ellie, évolution récente** [C12] | Un commit Blender du **09/10/2026** prépare Ellie dans un template d'animation et conserve provenance/CC BY 4.0. Cela donne une piste de maintenance récente, **pas la preuve que tous les anciens .blend du site sont devenus compatibles 5.3**. |
| **Spring** [C13] | `.blend`, **0, CC BY 4.0**, fiche **24/05/2023**, Blender 2.8–3.6, **BlenRig** recommandé. Main enfant plus fine ; adaptation masculine adulte et migration du rig, **1–2 jours**. Nombre/quads des mains N/D. |
| **Vincent v2** [C14] | `.blend`, fiche **02/01/2023**, **CC-BY**, Blender 3.4/BlenRig ; accès au téléchargement potentiellement membre, **prix d'accès actuel non confirmé**. Homme cartoon intéressant mais ancien système de déformation. Budget mains/chaînes N/D ; **1–2 jours**. |
| **Einar — Charge** [C15] | `.blend`, **gratuit, CC-BY**, **14/12/2022**, Blender 3.5 minimum ; réalisme d'un homme âgé mais **bras gauche robotique**. Pas une paire symétrique de mains de chair prête à greffer. Budget mains N/D ; **1–2 jours** si l'on adapte/miroire la bonne main. |
| **Proog / Emo — Elephants Dream ; Victor — Cosmos Laundromat ; Sintel** [C16] | Le catalogue officiel confirme ces personnages. Proog possède une version Blender 2.8 datée **30/07/2019**, CC-BY. Autres versions, prix d'accès, budgets, quads, noms et comptes des os de mains non confirmés ici. Sources d'étude et donneurs possibles, mais plus de travail de migration (**1–3 jours estimés**) que les premiers choix ; aucune promesse de téléchargement gratuit de tous les rigs. |

### Meta, Epic et modèles de recherche

| Écosystème | Prix / licence exacts ou limites de vérification | Technique et effort estimé |
|---|---|---|
| **Meta/Oculus Interaction SDK hands** [E07][E15] | SDK **gratuit**, mais **Meta Platform Technologies SDK License Agreement**, anciennement Oculus SDK, date effective consultée **25/10/2022** ; **Restricted Asset** sur les anciennes fiches Unity. Le texte restreint la création de dérivés de composants SDK hors exceptions/autorisations. **L'extraction, modification et greffe dans Dubito ne sont pas explicitement autorisées par les pages consultées** ; D-105 permet d'en rendre compte, pas de les qualifier CC0 | Assets de mains et FBX dans les SDK, noms `Hand_WristRoot`, `Hand_Thumb0..3`, `Hand_Index1..3`, etc. Core v71+ ajoute OpenXR ; **ancien OVR : 24 joints ; OpenXR : 26**. Ce sont deux squelettes différents, avec des tips non skinnables. Polys/quads N/D. **4–10 h techniques** si source utilisable. Ne pas ajouter tout le SDK de tracking uniquement pour animer une greffe |
| **Unreal Manny / Quinn** [E16] | **0 pour les personnages de templates**, **Unreal Engine EULA**, pas CC0. L'EULA distingue **Examples** (Samples/Templates), Starter Content et contenus acquis séparément, éventuellement **UE-Only**. **Ne pas déclarer tous les Manny/Quinn interdits dans Unity**, ni tous libres : relever précisément le fichier, le canal d'obtention et la clause applicable | Assets Unreal, export FBX via l'éditeur ; humanoïdes mécaniques avec doigts, métacarpiens selon version, chaînes typiquement `index_01_l..03_l`, `hand_l`. Compte/quads du fichier non mesurés. **1–2 jours**, style métallique moins pertinent ; installer un moteur entier dépasse largement le besoin d'obtenir deux mains |
| **MetaHuman actuel** [E11] | Licence officielle : **tous moteurs/logiciels**, gratuit sous **1 million USD de chiffre d'affaires**, conditions Unreal au-delà. Changement annoncé avec **UE 5.6 le 03/06/2025**. Les anciens contenus/pipelines ne doivent pas être amalgamés avec les créations actuelles | Rigs réalistes avec articulations de doigts et système de correctifs ; fichiers Unreal, conversion/export FBX à préparer. Budget et topologie des seules mains variables selon LOD, N/D ici. **2–4 jours** pour extraction, stylisation et conservation des déformations ; très lourd pour deux mains. Un fil Unity commercial du **24/11/2026** demande encore des précisions : la demande d'un utilisateur ne constitue pas une confirmation juridique d'Epic [F03] |
| **MANO** [E17] | Modèle sous **Software Copyright License for non-commercial scientific research purposes** ; gratuit dans ce cadre, **tarif commercial sur demande**, contact officiel dans la licence. Pas CC0, pas un asset gratuit de jeu | **778 sommets / 1 538 triangles**, **15 articulations digitales + poignet** ; modèle paramétrique avec correctifs de pose. Données `.pkl` et code, pas un FBX cartoon prêt. Pas de métacarpiens indépendants additionnels documentés ici. **2–4 jours+** de conversion/rig/correctifs/style ; intéressant pour la recherche de gestes, peu rationnel comme premier donneur |
| **SMPL-X** [E18] | **Licence de recherche non commerciale**, commercial via Max-Planck/Meshcapade **sur devis**. Nouvel add-on Blender annoncé **05/05/2026**, intégration Unreal **30/06/2026** | Modèle de corps, **10 475 sommets**, **54 articulations selon le code**, 15 par main, skinning linéaire et correctifs appris ; données NPZ/PKL, extensions Blender/Unity. **Pas une topologie de mains en quads garantie par ces chiffres**. **2–4 jours+** pour extraction et rendu équivalent |

### Marketplaces : autres résultats et faux bons candidats

- **Superhive HANDZ 2.0 / ThreeDee** [C17] : **21 mains riggées**, 76 poses, variantes homme, vieux, chubby/chibi notamment. Le pack pourrait couvrir plusieurs personnages ; **prix final et licence exacte de cette offre non confirmés dans la page accessible**. Source Blender annoncée par la famille, chaîne digitale et budgets N/D : candidature intéressante à auditer avant achat, **1–2 jours** d'intégration estimés. Les mots « extensive » ou « gaming » ne constituent pas une mesure de déformation.
- **Superhive Nevermore Graphics — Rigged Hand with PBR Materials and Multiple Skins** [C18] : **35 USD**, **Royalty Free**, FBX/OBJ/DAE, deux mains jusqu'au coude, textures 4K et variantes tatouées. Style réaliste, budget et chaînes N/D ; **5–10 h** avec simplification de peau. Plus cher et moins proche du cartoon que les premiers choix.
- **TurboSquid 2491603 — Rigged Hands High Quality with 10 Ready Poses** [C19] : **35 USD**, **Standard License**, **17/11/2025** ; Blend 4.0, FBX, OBJ, **54 298 polygones / 58 128 sommets**, mélange quads/triangles. Contrôles de paume/poignet et dix poses annoncés. Budget élevé et comptage des os N/D ; **1–2 jours** pour adaptation, pas de preuve de meilleur résultat en jeu qu'une main de 2 k quads.
- **TurboSquid Cartoon Hands in Gloves Rigged 1982309** [C20] : **39 USD**, **Editorial Uses Only** malgré le bouton Standard License ; Max 2014 natif, **1 983 polygones**, quads/tris. Mains gantées et contrainte éditoriale : information conservée, mais mauvais premier choix technique/visuel pour la peau du juge ; conversion/greffe **1 jour+**.
- **Fab STYLIZED FIRST-PERSON HANDS / NathoSteveo** [C21] : la description dit explicitement **RIG-LESS**. FBX disponible, prix/licence non visibles ; rigging entier à ajouter. **Hors cible mains déjà riggées**, même si le titre paraît adéquat.
- **Fab Hands / Berkan** [C22] : **gratuit**, FBX, cartoon ; la fiche ne décrit aucun rig ni compte de phalanges, licence individuelle masquée. Ne pas le promouvoir comme une paire riggée vérifiée.
- **CGTrader et ArtStation** : les fiches individuelles du comparatif sont préférables aux pages de résultats, dont les prix peuvent être ceux de produits voisins ou d'abonnements. Une variante OBJ d'un asset « rigged » est généralement statique : choisir explicitement Blender ou FBX riggé.

## 6. Outils de pose, transfert et retours récents

| Outil / source | Licence, prix, date | Ce qu'il apporte réellement |
|---|---|---|
| **HumanoidHandPoseHelper — umiyuki** [M06] | **0, MIT**, copyright **2018** ; dépôt toujours accessible, compatibilité Unity 6.3 non certifiée | Sliders de doigts sur un Humanoid, export en AnimationClip Humanoid gauche/droite/deux mains. **Pas de maillage ni de réparation des poids.** Bon point de comparaison avec l'approche muscles déjà décidée par D-124 ; adaptation estimée **1–3 h**, sans installation pendant cette recherche |
| **Hand Pose Library / bibliothèque Blender** [M07] | Fonction de bibliothèque Blender ; coût **0** pour ses propres poses. Les **poses fournies par un tiers gardent leur licence** | Sauvegarder nos gestes sur le rig choisi, les mélanger, les rappeler. Une bibliothèque Rigify n'est pas automatiquement compatible CloudRig ou Humanoid : noms et conventions diffèrent. **1–3 h** pour une première petite bibliothèque après rig validé |
| **Medhue Bento Hand Pose Library** [M08] | Produit commercial, **prix USD non confirmé**, alternative **750 L$** indiquée sur le site ; conditions personnelles/commerciales, pas de redistribution ; date N/D | **18 poses dans un .blend**, conçues pour le squelette **Second Life Bento** ; pas un donneur de mains ni une solution directe Unity. Conversion estimée **3–6 h**, peu prioritaire |
| **Rigify Hand Pose Asset Library — vidéo CG Artist** [M09] | **31/10/2023** ; lien de téléchargement annoncé, **licence de la bibliothèque non établie** | Exemple concret de poses sur Rigify après conversion d'un rig Reallusion ; utile comme démonstration de méthode, pas comme bibliothèque libre certifiée |
| **Robust Skin Weights Transfer, code de la publication** [M01] | Publication **SIGGRAPH Asia 2023**, dépôt **MIT**, copyright **2024** | Correspondances fiables + inpainting. Dépendances libigl/Polyscope. Le README distingue le code de recherche de l'add-on tiers. Les exemples publiés ne démontrent pas notre cas de doigts |
| **Robust Weight Transfer — SentFromSpaceVR** [M02][M03] | **0**, add-on ; **LICENSE du dépôt GPL v3**, en-tête de `__init__.py` **GPL-2.0-or-later** : divergence explicitement constatée ; version annoncée **1.1.9** | Implémentation Blender avec dépendances scientifiques ; compatibilité complète Blender 5.3 non établie. Ne pas appeler tout le paquet MIT parce que l'algorithme d'origine l'est. Prévoir **2–5 h** d'essai ciblé si transfert nécessaire |
| **Surface Heat Diffuse / Mesh Online** [M10] | Source/paquet et limites déjà étudiés dans [le rapport poids](2026-11-30-POIDS-DOIGTS.md) ; gratuit, licences du code et du paquet distinctes | Recalcul de poids sur une surface, **pas un asset de mains**. Peu d'intérêt à refaire de zéro les poids d'un donneur professionnel intact. Pas de nouveau test ni téléchargement ici |

**Retours vérifiables, datés :**

- **Blender Studio, 20/05/2026**, issue #104632 : commutation des doigts FK → IK de Snow dans Blender 5.1, commandes qui disparaissent et exception au snap/bake. **6/10/2026**, issue #594 : nouvelle description du problème de remplacement de chaîne `Finger_`, encore listée « Needs Triage » lors de la consultation. Cela concerne le rig de commande ; on ne peut pas en déduire que le mesh ou ses poids sont mauvais. [B06]
- **Blender Artists, 4–6/04/2026** : une main séparée du bras sort de l'autre surface lorsque le poignet tourne. Réponse : poids ajustés en poses extrêmes, éventuellement correctifs de manche ; **pas de solution automatique confirmée dans le fil**. Conséquence : tester le raccord, même caché. [F01]
- **Daz → Unity**, fil ouvert en 2023, solutions discutées en 2024–2025 et commentaire du **31 janvier, année non visible dans l'extrait** : les affectations de doigts commencent parfois au métacarpien au lieu de la première phalange. Un utilisateur confirme en **octobre 2025** le remapping manuel. Ce témoignage historique illustre exactement le risque d'import ; il ne prouve ni un bug encore universel en 2026 ni sa correction globale. [F02]
- **Reallusion, 1–4/08/2025**, réponse du représentant Pete_RL : suppression de l'Extended, fonctions regroupées dans la Standard. Le **site officiel actuel confirme** cette évolution ; ne pas appliquer sans examen des fils de 2022–2023 qui disent encore l'inverse. [F04][E09]
- **Epic Forums, 24/11/2026** : studio utilisant Unity 6/Steam et demandant confirmation de sa lecture des droits MetaHuman. **C'est une question publiée, pas une autorisation reçue.** La page officielle de licence reste la source de l'autorisation tous moteurs. [F03][E11]

**Ancienneté assumée :** une fiche de main de 2020 peut rester une meilleure géométrie qu'une fiche récente. La fraîcheur recherchée porte surtout sur les licences, formats, versions et bugs. Les dates relatives de certains index sont contradictoires ; ce rapport privilégie les dates absolues affichées, sans réinterpréter un ancien asset comme une publication 2026.

## 7. Sources et état des vérifications

Toutes les sources ci-dessous ont été consultées/recherchées le **30/11/2026**. **O** = contenu ouvert directement ; **I** = contenu de la source primaire accessible par index, ouverture automatique refusée ou incomplète. Les caractéristiques « fournisseur » ne sont pas des mesures réalisées sur fichier. Les intitulés de licence qui restent incomplets sont explicitement signalés dans le texte.

### Candidats principaux

- **B01 — O** : [Arzvel, Stylized Rigged Hands][B01], fiche, prix direct 13/20 USD, quads, rig et poses ; page sans date absolue de mise à jour.
- **B02 — I** : [FAQ Arzvel V3/V4][B02], différences des modèles et drivers ; [licence Royalty Free — O][B24].
- **B03 — I** : [Snow v4][B03], 08/05/2025 ; ouverture 402.
- **B04 — I** : [conditions Blender Studio][B04], CC BY 4.0 ; ouverture 402, texte primaire indexé.
- **B05 — I** : [présentation officielle Snow][B05], 10/03/2022 ; démonstrations, rig de production.
- **B06 — I** : [issue Snow #104632][B06], 20/05/2026 ; [issue #594][B25], 06/10/2026 ; [liste officielle des issues][B26] encore consultable par index. Pas de correction installée/testée.
- **B07 — I** : [Rain v4][B07], « 12 November », Blender 5.2 ; [Rain v3][B27], 08/05/2025. Ouvertures 402.
- **B08 — O** : [Stylized Male Hands, Konstantin Andreev][B08], prix direct 4,92 USD, 61 Mo, quads/FBX et licence limitée. L'index affichait encore 4 USD.
- **B09 — I** : [PolyOne, Free Pack VR Hands sur Sketchfab][B09], 17/08/2026 ; ouverture 403, description/Download/licence/compteurs indexés.
- **B10 — I** : [même famille PolyOne sur Superhive][B10], 1 USD, libellé Creative Commons non détaillé. Ne pas substituer cette fiche à la licence d'une archive Sketchfab.
- **B11 — I/O** : [MPFB : vendre les modèles][B11], CC0 pour les assets du cœur ; [exporter vers applications externes — O][B28], GameEngine/Mecanim, préparation de l'export.
- **B12 — I** : [releases MPFB][B12], 2.0.18 du 10/10/2026 ; documents sans date de publication non redatés.
- **B13 — I** : [documentation du rig MPFB GameEngine][B13], exemple de noms de doigts, dépôt officiel.
- **B14 — I** : [Human Base Meshes, documentation développeur Blender][B14], quads et variantes ; [page officielle de téléchargement][B29]. La carte de cette dernière indique encore 20/01/2025.
- **B15 — I** : [index officiel des archives][B15], v1.4.1 datée 20/01/2026, 50 643 039 octets : divergence de date avec la carte signalée, pas de téléchargement.
- **B30 — I** : [MakeHuman Professional mesh topology][B30], historique Homunculus08 : 14 766 faces en quads ; pas un comptage des mains MPFB 2026. **B31 — I** : [licence MPFB officielle][B31], séparation code GPL et assets CC0.
- **B16 — I** : [Hands Rigged, SparrowHawk][B16], CC0, Blender 2.7x, 8,83 Mo.
- **B17 — O** : [Quaternius Universal Base Characters][B17], août 2025, formats, 13 k tris moyens, CC0.
- **B18 — O** : [offre itch officielle Quaternius][B18], Standard 122 Mo gratuit, Source 600 Mo à partir de 19,99 USD.
- **B19 — O** : [ithappy cartoon hand, CGTrader][B19], 29 USD, Royalty Free, données du modèle.
- **B20 — I** : [fiche TurboSquid ithappy 1653495][B20], 22/11/2020, 29 USD, formats et IK/FK.
- **B21 — O** : [TurboSquid NosorogUA 2391687][B21], 13/04/2025, 8 USD, FBX, quads et poses.
- **B22 — O** : [CGTrader Male Left Hand Rigged][B22], 54 USD, 2 433 quads, formats et armature.
- **B23 — O** : [Fab CC SAN Stylized Hands VR and FPS][B23], rig Manny, Blender 4.4/FBX, prix et licence masqués.

### Écosystèmes et licences

- **E01 — O/I** : [Ultraleap UnityPlugin][E01], [LICENSE Apache-2.0 — O][E19], [releases officielles][E20] ; maintenance et compatibilité Unity/URP documentées. Le plugin libre ne définit pas la licence du service de tracking.
- **E02 — I** : [Ultraleap Custom Hand Visuals][E02], familles de mains, FBX de référence et rig personnalisé. L'ouverture retourne beaucoup de navigation ; description utile disponible dans l'index.
- **E03 — O/I** : [Unity XR Hands 1.9.0][E03], documentation générée le 12/08/2026 ; [modèle de données des 26 points][E21].
- **E04 — O** : [LICENSE XR Hands, copie du paquet UPM][E04], copyright Unity 2026, Unity Package Distribution License ; miroir explicitement non affilié à Unity, **pas une nouvelle licence du miroir**.
- **E05 — I** : [FAQ officielle Adobe Mixamo][E05], 14/09/2021 ; [FAQ licences publiée sur Adobe Community][E22], 29/09/2022, redistribution des assets interdite. Sources anciennes toujours accessibles, pas de nouvelle tarification inventée.
- **E06 — I** : [VRoid Guidelines][E06], [FAQ commerciale des modèles][E23], [spécification officielle VRM des doigts][E24]. Ne pas confondre droits du logiciel et droits des modèles exportés.
- **E07 — I** : [Meta SDK License Agreement][E07], effectif 25/10/2022 ; une ouverture directe a expiré, clauses retrouvées dans l'index primaire.
- **E08 — I** : [CC5, offre actuelle][E08], lancement CC5.2 se terminant le 30/11/2026 ; [comparatif des bases et formats][E25].
- **E09 — I** : [Content License Policy actuelle Reallusion][E09], [annonce officielle anniversaire de la fin de l'Extended][E26]. Des variantes CDN anciennes encore indexées décrivent l'ancienne règle ; le rapport retient la page actuelle et l'annonce.
- **E10 — I** : [ActorCore gratuit][E10], trois acteurs nommés à 0 USD ; prix des autres acteurs non extrapolés.
- **E11 — I** : [licence officielle MetaHuman][E11], tous moteurs et seuil 1 M USD ; [annonce officielle UE5.6][E27], 03/06/2025.
- **E12 — I** : [Genesis 9 Starter Essentials][E12], 0 USD ; [fiche officielle alternative avec option Interactive 50 USD][E28]. Option absente de certains rendus dynamiques de la page principale, à vérifier au panier.
- **E13 — I/O** : [Daz EULA et addendum interactif][E13], [explication officielle Interactive — O][E29] ; achat requis également pour la 3D modifiée.
- **E14 — I** : [Fab EULA][E14], [types de licences et tarification][E30]. Permet de comprendre la Standard ; ne prouve pas que chaque fiche masquée l'applique.
- **E15 — I** : [Unity Asset Store, Meta XR SDK][E15], gratuit ; [ancienne fiche Restricted Asset et dépréciation des OVR Samples][E31] ; [Meta squelettes][E32] et [noms d'os][E33], documentation actuelle.
- **E16 — I** : [Unreal Engine EULA][E16], définitions Examples/Starter Content et §4–5 ; vérifier la provenance précise du mannequin.
- **E17 — I** : [MANO officiel][E17], SIGGRAPH Asia 2017 ; [licence MANO][E34] ; [article de recherche WACV 2024][E35], nombres de sommets/faces/articulations. Aucun prix commercial public.
- **E18 — I** : [SMPL-X officiel et nouveautés 2026][E18], [licence du modèle][E36], [code officiel documentant les comptes][E37].

### Catalogues complémentaires

- **C01 — I** : [Kenney Retro][C01], [Protagonists][C23], [Mini Characters][C24], CC0 et dates de packs.
- **C02 — I** : [Poly Haven, catalogue modèles][C02], [standards techniques][C25]. Absence de donneur identifié, pas affirmation qu'aucun asset futur ne pourra être publié.
- **C03 — I** : [OpenGameArt para][C03], 18/03/2015 ; ouverture 403, fiche primaire indexée.
- **C04 — I** : [OpenGameArt DevMops][C04], 26/08/2023.
- **C05 — I** : [WRAD ARMS][C05], auteur wriks, prix libre et CC0.
- **C06 — I** : [PSX FPS Hands NiKo_Gillsky][C06], FBX et CC0.
- **C07 — I** : [Codyanka FPS HANDS PSX][C07], promotion Halloween 2026 encore affichée dans l'index ; validité du prix au paiement non garantie.
- **C08 — I** : [SomeOne34321 Hands model rigged][C08], 16/01/2026.
- **C09 — I** : [David Fischer First Person hands][C09], 24/11/2014.
- **C10 — I** : [3DHaupt Rigged Hand / BlendSwap 7894][C10], CC-BY-NC ; incohérence 512/518 faces conservée.
- **C11 — I** : [Phil][C11], [Rex][C26], [Ellie][C27], Blender Studio, novembre 2021, contraintes de versions explicites.
- **C12 — I** : [commit officiel Ellie][C12], 09/10/2026, provenance et CC BY 4.0.
- **C13 — I** : [Spring rig][C13], 24/05/2023, [licence du projet][C28].
- **C14 — I** : [Vincent v2][C14], 02/01/2023.
- **C15 — I** : [Einar][C15], 14/12/2022.
- **C16 — I** : [catalogue officiel Blender Studio][C16], [Proog v1][C29], 30/07/2019.
- **C17 — I** : [HANDZ 2.0][C17], 21 mains et 76 poses annoncées ; prix/licence non établis.
- **C18 — I** : [Nevermore Graphics][C18], 35 USD Royalty Free.
- **C19 — I** : [TurboSquid 2491603][C19], 17/11/2025, 35 USD et géométrie annoncée.
- **C20 — I** : [TurboSquid 1982309][C20], 03/11/2022, 39 USD, Editorial Uses Only.
- **C21 — I** : [Fab NathoSteveo][C21], mention rig-less.
- **C22 — I** : [Fab Berkan Hands][C22], gratuit, absence de données sur le rig.

### Méthodes, poses et retours

- **M01 — O/I** : [code Robust Skin Weights Transfer][M01], [LICENSE MIT — O][M11], [publication originale][M12], SIGGRAPH Asia 2023.
- **M02 — I** : [add-on Blender SentFromSpaceVR][M02], [version/en-tête de licence][M03] ; [LICENSE GPL v3 — O][M13].
- **M04 — I** : [manuel Blender FBX][M04], bake des contraintes ; page de manuel versionnée, pas une promesse pour tous les exporteurs.
- **M05 — I** : [Unity, modèle Humanoid et doigts][M05], documentation de conception ancienne : doigts optionnels et 0–3 segments.
- **M06 — I/O** : [HumanoidHandPoseHelper][M06], [MIT vérifiée dans LICENSE][M14], copyright 2018.
- **M07 — I** : [documentation Blender Pose Library][M07], fonctionnement de la bibliothèque.
- **M08 — I** : [Medhue Bento Hand Pose Library][M08], 18 poses, prix alternatif L$, conditions d'usage.
- **M09 — I** : [vidéo de l'auteur CG Artist][M09], 31/10/2023 ; description consultée, vidéo non visionnée intégralement.
- **M10 — O** : [Mesh Online][M10], complément du rapport local du 30/11 sur les poids.
- **M15 — I** : [manuel Blender 5.1, Armature / Preserve Volume][M15], mode de déformation à ne pas supposer transféré à l'identique.
- **F01 — I** : [raccord au poignet, Blender Artists][F01], 04–06/04/2026.
- **F02 — I** : [Genesis 9 DazToUnity, fil et confirmations][F02], 2023–2025 et commentaire du 31 janvier ; [explication du remapping][F05], juin 2024.
- **F03 — I** : [question MetaHuman dans un jeu Unity commercial][F03], 24/11/2026.
- **F04 — I** : [Reallusion, discussion et réponse officielle][F04], août 2025 ; corroborée par la politique primaire actuelle.

## 8. Proposition de suite à transmettre à Claude

Préparer la fiche d'un **essai d'une seule main**, avec **Arzvel V4 en premier**, Snow en alternative gratuite, ou le FBX ArtStation si son style convient mieux au propriétaire. Y inclure le contrôle préalable des 15 segments, la conservation des poids, le raccord caché et les quatre gestes dans Unity. **Aucune de ces intégrations n'est réalisée ni déclarée validée par ce rapport.**

[B01]: https://superhivemarket.com/products/rigged-hand
[B02]: https://superhivemarket.com/products/rigged-hand/faq
[B03]: https://studio.blender.org/characters/snow/v4/
[B04]: https://studio.blender.org/terms-and-conditions/
[B05]: https://studio.blender.org/blog/introducing-snow/
[B06]: https://projects.blender.org/studio/blender-studio/issues/104632
[B07]: https://studio.blender.org/characters/rain/v4/
[B08]: https://www.artstation.com/marketplace/p/xK6Yj/stylized-male-hands
[B09]: https://sketchfab.com/3d-models/free-pack-vr-hands-rigged-b3b8309e59c748e3956531c8f57dd233
[B10]: https://superhivemarket.com/products/free-pack---vr-hands-rigged/faq
[B11]: https://static.makehumancommunity.org/mpfb/faq/can_i_sell_models.html
[B12]: https://static.makehumancommunity.org/mpfb/releases/index.html
[B13]: https://github.com/makehumancommunity/mpfb2/blob/master/docs/entities/rigging/rigifyhelpers.md
[B14]: https://projects.blender.org/nathanvegdahl/blender-developer-docs/src/branch/wiki-conversion/docs/release_notes/3.6/asset_bundles.md
[B15]: https://download.blender.org/demo/asset-bundles/human-base-meshes/
[B16]: https://blendswap.com/blend/22269
[B17]: https://quaternius.com/packs/universalbasecharacters.html
[B18]: https://quaternius.itch.io/universal-base-characters
[B19]: https://www.cgtrader.com/3d-models/character/human-anatomy/cartoon-hand-6bb6d156-1bb2-43e8-b97c-9ef8e8cb8f3c
[B20]: https://www.turbosquid.com/3d-models/3d-model-cartoon-hand/1653495
[B21]: https://www.turbosquid.com/3d-models/3d-stylized-cartoon-hands-animated-base-2391687
[B22]: https://www.cgtrader.com/3d-models/character/man/male-left-hand-rigged
[B23]: https://www.fab.com/listings/ba532903-d345-4c0e-9dd7-f1b6eb2a1904
[B24]: https://superhivemarket.com/page/royalty-free-license
[B25]: https://projects.blender.org/studio/blender-studio-tools/issues/594
[B26]: https://projects.blender.org/studio/blender-studio-tools/issues?labels=2232
[B27]: https://studio.blender.org/characters/rain/v3/
[B28]: https://static.makehumancommunity.org/mpfb/docs/exporting.html
[B29]: https://www.blender.org/download/demo-files/
[B30]: https://www.makehumancommunity.org/makehuman/docs/professional_mesh_topology.html
[B31]: https://github.com/makehumancommunity/mpfb2/blob/master/LICENSE.md
[E01]: https://github.com/ultraleap/UnityPlugin
[E02]: https://docs.ultraleap.com/xr-and-tabletop/xr/unity/plugin/features/rigged-hand-support.html
[E03]: https://docs.unity3d.com/Packages/com.unity.xr.hands@1.9/manual/index.html
[E04]: https://raw.githubusercontent.com/needle-mirror/com.unity.xr.hands/master/LICENSE.md
[E05]: https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
[E06]: https://vroid.com/en/studio/guidelines
[E07]: https://developers.meta.com/vr/licenses/oculussdk/
[E08]: https://www.reallusion.com/character-creator/get-cc-section.html
[E09]: https://www.reallusion.com/license/content.html
[E10]: https://actorcore.reallusion.com/3d-character/free
[E11]: https://www.metahuman.com/license?lang=en-US
[E12]: https://www.daz3d.com/genesis-9-starter-essentials
[E13]: https://www.daz3d.com/eula
[E14]: https://www.fab.com/eula
[E15]: https://assetstore.unity.com/packages/sdk/meta-xr-sdk-9022845
[E16]: https://www.unrealengine.com/eula/unreal
[E17]: https://mano.is.tue.mpg.de/index.html
[E18]: https://smpl-x.is.tue.mpg.de/
[E19]: https://raw.githubusercontent.com/ultraleap/UnityPlugin/develop/LICENSE.md
[E20]: https://github.com/ultraleap/UnityPlugin/releases
[E21]: https://docs.unity.cn/Packages/com.unity.xr.hands%401.5/manual/hand-data/xr-hand-data-model.html
[E22]: https://community.adobe.com/questions-696/mixamo-faq-licensing-royalties-ownership-eula-and-tos-589400?lang=en
[E23]: https://vroid.pixiv.help/hc/en-us/articles/4405813333657-Can-I-use-the-models-created-with-VRoid-Studio-Stable-Ver-for-commercial-purposes
[E24]: https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/humanoid.md?plain=1
[E25]: https://www.reallusion.com/character-creator/production.html
[E26]: https://www.reallusion.com/25-anniversary/default.html
[E27]: https://forums.unrealengine.com/t/metahuman-5-6-release/2539165
[E28]: https://delorean.daz3d.com/genesis-9-starter-essentials
[E29]: https://www.daz3d.com/interactive-license-info
[E30]: https://dev.epicgames.com/documentation/fab/licenses-and-pricing-in-fab
[E31]: https://assetstore.unity.com/packages/tools/integration/deprecated-meta-xr-interaction-sdk-ovr-samples-268521
[E32]: https://developers.meta.com/vr/documentation/unity/unity-handtracking-hands-setup/
[E33]: https://developers.meta.com/vr/documentation/unity/unity-handtracking-interactions/
[E34]: https://mano.is.tue.mpg.de/license.html
[E35]: https://openaccess.thecvf.com/content/WACV2024/papers/Kalshetti_Intrinsic_Hand_Avatar_Illumination-Aware_Hand_Appearance_and_Shape_Reconstruction_From_WACV_2024_paper.pdf
[E36]: https://smpl-x.is.tue.mpg.de/modellicense.html
[E37]: https://github.com/vchoutas/smplx/blob/main/smplx/body_models.py
[C01]: https://kenney.nl/assets/animated-characters-retro
[C02]: https://polyhaven.com/models
[C03]: https://opengameart.org/content/fps-arms-rigged-only
[C04]: https://opengameart.org/content/low-poly-arms-rigged
[C05]: https://wriks.itch.io/wrad-arms
[C06]: https://niko-gillsky.itch.io/psx-fps-hands
[C07]: https://codyanka.itch.io/fps-hands-psx-rigged-animated
[C08]: https://sketchfab.com/3d-models/hands-model-rigged-cbefd9fe847541dd8192e3281adf1bce
[C09]: https://sketchfab.com/3d-models/first-person-hands-rigged-547a45535f0c4fe787948f7a7a6a88db
[C10]: https://blendswap.com/blend/7894
[C11]: https://studio.blender.org/characters/phil/v1/
[C12]: https://projects.blender.org/blender/blender/commit/e1f4b6c7bb69ca093b9f3c8d812c52eb24dcffed
[C13]: https://studio.blender.org/characters/spring/v1/
[C14]: https://studio.blender.org/characters/vincent/v2/
[C15]: https://studio.blender.org/characters/einar/v1/
[C16]: https://studio.blender.org/characters/
[C17]: https://superhivemarket.com/products/handz-2
[C18]: https://superhivemarket.com/products/rigged-hand-with-pbr-materials-and-multiple-skins
[C19]: https://www.turbosquid.com/3d-models/rigged-hands-high-quality-with-10-ready-poses-2491603
[C20]: https://www.turbosquid.com/3d-models/cartoon-hands-in-gloves-rigged-3d-model-1982309
[C21]: https://www.fab.com/listings/89de65e2-ba0a-4268-812f-34fd15556ae2
[C22]: https://www.fab.com/listings/2f9c0d75-b5ab-4e30-a5d7-9e44d51bb7f8
[C23]: https://kenney.nl/assets/animated-characters-protagonists
[C24]: https://kenney.nl/assets/mini-characters
[C25]: https://docs.polyhaven.com/en/technical-standards/models
[C26]: https://studio.blender.org/characters/rex/v1/
[C27]: https://studio.blender.org/characters/ellie/v1/
[C28]: https://studio.blender.org/projects/spring/pages/about/
[C29]: https://studio.blender.org/characters/5d4057926368df033f853f4b/v1/
[M01]: https://github.com/rin-23/RobustSkinWeightsTransferCode
[M02]: https://github.com/sentfromspacevr/robust-weight-transfer
[M03]: https://github.com/sentfromspacevr/robust-weight-transfer/blob/main/__init__.py
[M04]: https://docs.blender.org/manual/en/3.6/addons/import_export/scene_fbx.html
[M05]: https://unity.com/blog/engine-platform/mecanim-humanoids
[M06]: https://github.com/umiyuki/HumanoidHandPoseHelper
[M07]: https://docs.blender.org/manual/en/latest/animation/armatures/posing/editing/pose_library.html
[M08]: https://www.medhueanimations.com/products/medhue-bento-hand-pose-library/
[M09]: https://www.youtube.com/watch?v=xuwR9raxWqM
[M10]: https://www.mesh-online.net/voxel.html
[M11]: https://raw.githubusercontent.com/rin-23/RobustSkinWeightsTransferCode/main/LICENSE
[M12]: https://www.dgp.toronto.edu/~rinat/projects/RobustSkinWeightsTransfer
[M13]: https://raw.githubusercontent.com/sentfromspacevr/robust-weight-transfer/main/LICENSE
[M14]: https://raw.githubusercontent.com/umiyuki/HumanoidHandPoseHelper/master/LICENSE
[M15]: https://docs.blender.org/manual/en/5.1/modeling/modifiers/deform/armature.html
[F01]: https://blenderartists.org/t/how-can-i-make-separate-objects-stick-together-in-an-armature-blender-5-0/1636541
[F02]: https://www.daz3d.com/forums/discussion/comment/8416906/
[F03]: https://forums.unrealengine.com/t/shipping-metahuman-characters-incl-grooms-and-outfits-in-a-commercial-unity-game-our-reading-of-the-ue-eula/2872722
[F04]: https://discussions.reallusion.com/t/question-about-licensing/14642
[F05]: https://www.daz3d.com/forums/discussion/689471/genesis-9-missaligned-fingers-fix
