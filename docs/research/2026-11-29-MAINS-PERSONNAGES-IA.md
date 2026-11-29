# Mains des personnages générés par IA — Dubito
Recherche documentaire du **29 novembre 2026** ; aucun outil installé, asset téléchargé, modèle généré, code modifié ou commit effectué.

## Résumé en 10 lignes

1. Notre problème cumule une mauvaise forme des mains, des doigts sans os et une prise mal préparée.
2. Un rig avec doigts ne sépare pas une moufle et ne dessine pas une belle main.
3. **Meshy sait désormais ajouter des doigts via son API**, option apparue le 10 novembre ; elle est désactivée par défaut. [Changelog][S10]
4. Le MCP local public inspecté ne transmet pas encore ces nouveaux paramètres ; vérifier le connecteur réellement utilisé. [Code][S13]
5. T2.5 accepte une image, des triangles et jusqu’à 30 000 faces ; multi-vues et Ultra demandent une autre génération. [API][S11]
6. AccuRIG et Mixamo peuvent rigguer cinq doigts gratuitement, avec des résultats dépendant du modèle. [AccuRIG][S15], [Adobe][S17]
7. Le chemin le plus prévisible pour la forme est une vraie base de mains de qualité, adaptée au juge dans Blender. [Bases Blender][S21]
8. Des poses préparées autour des cartes et du marteau restent nécessaires, quel que soit le générateur.
9. Recommandation : corps Meshy conservé, mains de base adaptées si nécessaire, squelette commun et prises vérifiées.
10. Faire un essai borné sur une seule main et un petit paquet avant de refaire tout le personnage.

## 1. Périmètre et niveau de preuve

Contexte lu : [AGENTS](../../AGENTS.md), [ROADMAP, 3D.1](../ROADMAP.md), [ASSETS §5](../ASSETS.md#5-personnage-jouable-fiche-da6), [étude Liar’s Bar](2026-11-28-ETUDE-LIARS-BAR.md), [pipeline 3D/animation](2026-11-27-PIPELINE-3D-ANIMATION.md).
ASSETS §5 demande **cinq doigts et trois os par doigt** ; la proposition plus ancienne de quatre doigts dans l’étude Liar’s Bar n’est pas l’exigence retenue.
Le brief décrit les deux essais refusés ; leurs fichiers n’ont pas été inspectés ici. Les coûts et capacités viennent des éditeurs ; les résultats de forums restent des témoignages, pas un taux de réussite.
Recherche croisée : Reddit, Adobe Community, Blender Artists, Unity Discussions, YouTube, GitHub, docs Meshy/Tripo/Reallusion/Blender/Unity.
Le [Discord public Meshy][S34] est repérable, mais aucun échange précis sur les mains n’a été accessible et vérifiable sans rejoindre le serveur : **aucune citation Discord inventée**.
Les vidéos citées ont été consultées via leur page, description et chapitrage ; ce n’est pas un visionnage intégral ni un essai des fichiers.

Trois contrôles indépendants : **forme** (cinq volumes séparés et un vrai pouce), **déformation** (les os plient le bon doigt), **contact** (le paquet est pincé et suit la main).
L’IK du bras place le poignet ; il ne fait pas automatiquement ces trois travaux. Augmenter la texture ne répare pas la géométrie.

## 2. Ce que rapportent les créateurs, et leurs solutions

| Source et contexte | Citation courte originale | Ce qui a été fait ; limite de la preuve |
|---|---|---|
| [Reddit, « Help with 3D workflow »][S01], utilisateur Meshy + Codex/Blender ; commentaire de dilberry, consulté le 29/11/2026 | « sliders for each joint in the hands » | Claude lui a créé un éditeur de prises dans Unity ; il règle chaque articulation. Le témoignage décrit une correction assistée, pas une prise obtenue automatiquement. L’auteur du fil rapporte aussi des déformations mal détectées par Codex. |
| [Reddit, « Any success with animating in 3D? »][S02], 21/07/2026 | « getting hands to hold items just doesn’t work » | L’auteur vise ici les rigs sans doigts de Sorceress, après avoir également essayé Meshy ; ne pas attribuer toute la phrase à Meshy. Il envisage assets, Mixamo ou animation manuelle ; aucun succès final démontré. |
| [Dungeon Core, devlog][S03], projet solo dirigé avec Claude/Codex, essais du 13–15/11/2026 | « her hands are open » | Meshy en quads refuse les doigts ; la variante triangulée exporte 66 os avec doigts, Tripo 80 os. Les anciens clips sans clés de doigts laissent la main ouverte : fermeture préparée, axes et pouce corrigés. Puis l’animation rouvre une autre prise : variante de gant figée au poignet. Des essais Rodin ont 30 articulations de doigts ; certains contacts restent refusés. Un personnage, pas un comparatif universel. |
| [Arcnel, essai Tripo][S04], 03/09/2026, page traduite automatiquement | « There is no finger rig » | Constate l’absence de doigts et propose une reprise dans un logiciel 3D ; pas de correction finale prouvée. **Historique** : le tutoriel officiel P2.0 du 14/10 montre ensuite des rigs avec doigts. [Évolution][S18] |
| [Reddit/ComfyUI, Hunyuan3D][S05], 28/03/2026 | « blurry faces, extra fingers » | L’auteur a essayé un workflow et des réglages sans atteindre sa cible. Les réponses évoquent modèle, référence et résolution ; aucun remède validé ni preuve qu’acheter plus de VRAM règle les doigts. |
| [GitHub TRELLIS.2, issue #25][S06], 18/12/2025 et suites en 2026 | « even the fingers have interior faces » | Le mainteneur propose de désactiver le remesh à l’export ; d’autres gardent des coques internes ou obtiennent une surface sale. Correction à comparer, **pas une solution universelle confirmée**. |
| [Adobe Community, Mixamo][S07], août 2021 | « manually adjusting my fingers to be more farther apart » | L’auteur confirme qu’écarter les doigts avant import évite les chaînes manquantes. Un responsable Adobe explique également la détection variable selon l’espace entre doigts. [Explication][S08] |
| [Blender Artists, poids des doigts][S09], avril–juillet 2024, modèle non identifié comme IA | « The index-finger deforms the ring-finger » | Le fil recommande de vérifier les groupes de poids ; l’auteur obtient finalement un résultat après réassociation sans cause isolée. Un autre utilisateur identifie un décalage entre le maillage de base et le Multires. |
| [Unity Discussions][S30], 19–21/07/2026, prise d’arme Humanoid | « This did work for me » | Après placement des doigts, sauvegarde et réapplication des rotations après l’animation. L’auteur confirme le succès. C’est une solution de pose pour un rig existant, pas de réparation du maillage. |

**Enseignement commun :** les cas utilisables ajoutent un travail volontaire sur les références, les poids ou les prises. Les témoignages ne permettent pas de promettre qu’un autre générateur résoudra seul notre juge.

## 3. Ce que permettent réellement les outils

### Image et options Meshy

Une référence frontale entière, nette et sans décor aide la reconstruction ; mains vides, pouces dégagés et doigts visiblement séparés. Meshy recommande A/T-pose et plusieurs vues lorsque cette génération les accepte. [Aide officielle][S14]
Pour Dubito : paumes assez visibles pour lire les cinq doigts, aucune carte ni marteau dans l’image du corps ; manches arrêtées au poignet. Les grandes mains demandées par ASSETS doivent déjà être dessinées.
**A-pose contre T-pose :** pas de preuve qu’une gagne toujours pour les doigts. Garder une pose cohérente entre vues ; choisir celle qui expose les mains sans raccourci ni contact avec la veste. Une silhouette T avec mains vues sur la tranche peut rester ambiguë.

| Option vérifiée | Conséquence pour notre modèle |
|---|---|
| T2.5 / Smart Topology, 100–30 000 faces, triangles uniquement | Nous sommes déjà au plafond de ce modèle ; « encore plus de faces » n’est pas un réglage disponible. [API][S11] |
| Multi-Image : 1–4 vues ; T2.5 non pris en charge | Pour comparer plusieurs vues du même juge, passer par exemple à Meshy 7.1 ; ne pas envoyer une planche de quatre personnages comme une seule vue. [Multi-Image][S12], [tarifs][S20] |
| Ultra : résolution géométrique 2K/4K sur 7.1 ; pas T2.5 | Ce n’est ni la résolution de texture ni une garantie de doigts séparés ; le modèle dense nécessite ensuite une réduction. [API][S11] |
| Quads / remesh | Peut faciliter le travail manuel, sans assurer de bonnes articulations. Le rig API avec doigts refuse un `input_task_id` de topologie quad : garder une variante triangulée pour cet essai. [Rigging][S16] |
| Texture N1 | Produit la couleur ; ne change pas le nombre de doigts. Ne pas confondre changement de texture et réparation de forme. [API][S11] |
| Paramètre « hand » de génération | Aucun réglage spécifique de ce nom trouvé dans l’API Image-to-3D consultée. `include_fingers` concerne le rig, après génération. [API][S11], [rig][S16] |
| Meshy Edit, retouche locale | Le fournisseur annonce le remplacement d’une zone par texte/image ; candidat pour refaire une main sans tout régénérer. Continuité, poids et conservation du rig non démontrés pour notre cas : éditer avant rig. [Annonce][S35] |

**Nouveauté importante :** le changelog du 10/11/2026 ajoute les doigts et les modèles de squelette. Les anciens constats « Meshy = 24 os sans doigts » décrivent le défaut, pas toutes les possibilités actuelles. [Changelog][S10]
Demande API possible : `include_fingers: true`, `skeleton_template: "unity_humanoid"`. Les doigts doivent être séparés ; une moufle peut encore donner moins de chaînes ou faire échouer la tâche. Vérifier les 30 os de doigts utiles, pas seulement le total. [Rig][S16]
**Piège MCP :** dans le code public inspecté, `meshy_rig` n’envoie aucun de ces deux paramètres ; le schéma est strict. Contrôler la version installée ; à défaut, un appel REST ponctuel par l’agent évite de modifier le connecteur. Ce constat ne prouve pas la version présente chez Claude. [Implémentation][S13]

### Comparaison des solutions

Qualité = potentiel pour nos gros plans, non mesuré sur le juge. Efforts = estimations de production, hors installation et attente serveur ; ce ne sont pas des durées garanties.

| Solution | Qualité possible | Effort estimé | Coût supplémentaire | Agent | Risque principal |
|---|---|---|---|---|---|
| Meilleure image + nouvelle génération Meshy | Bonne si cinq doigts réussis | Faible ; 2 essais puis arrêt | Crédits ; voir §6 | Élevé pour les appels | Doigts encore soudés, autre silhouette |
| Meshy API avec doigts | Bonne base si main saine | Faible à moyen | 5 crédits/rig, doigts sans supplément | Élevé en REST ; MCP à vérifier | Chaînes manquantes, axes/poids médiocres [rig][S16], [tarifs][S20] |
| **AccuRIG ActorCore gratuit** | Bonne base, marqueurs de doigts réglables | Moyen, env. 1–3 h avec contrôle | Logiciel gratuit ; motions vendues séparément | Moyen, interface Windows ; pas de CLI publique identifiée | Ne sculpte pas les doigts ; édition avancée des poids distincte [outil][S15], [vidéo][S19] |
| **Mixamo** | Bonne sur humanoïde propre | Faible à moyen, env. 1–2 h | Gratuit avec Adobe ID | Moyen, interface web | Omet des doigts proches ; ne riggue pas une main seule [détection][S08], [FAQ][S17] |
| Tripo P2.0 | Bonne candidate, doigts documentés | Moyen, nouveau flux à vérifier | Offre/crédits distincts ; Free actuel non commercial | Moyen via interface/API selon fonction | Export/poids/prise non garantis ; ne justifie pas seul un abonnement [rig][S18], [prix][S36] |
| Auto-Rig Pro | Bonne, rig modifiable avec doigts | Moyen, env. 2–4 h | 50 $ ; usage perpétuel, mises à jour après 1 an facultatives à 12,50 $/an | Élevé via Blender/Python une fois maîtrisé | Détection échoue aussi sur mains atypiques ; géométrie inchangée [prix][S24], [doc][S25] |
| **Rigify / os Blender préparés** | Bonne et contrôlable | Moyen à élevé, env. 2–6 h | 0 $ | Élevé techniquement ; jugement visuel requis | Placement, axes, poids et export à régler [S26] |
| **Remplacer par une base de mains éprouvée** | La plus prévisible pour la forme | Moyen, env. 2–6 h adaptation/rig/poses | 0 $ avec CC0 ; achat unitaire possible | Élevé pour adaptation reproductible | Style, couture du poignet, pouce et poids à préserver [Blender][S21], [MakeHuman][S22] |
| Générer une main seule puis la greffer | Variable ; plus de pixels pour les doigts | Moyen à élevé | Crédits Meshy existants | Élevé pour génération, moyen pour raccord | Recrée le problème sur un autre fichier ; rig corps nécessaire |
| Modeler depuis zéro dans Blender | Excellente avec bon modeleur | Élevé, plusieurs heures à jours | 0 $ de logiciel | Moyen ; rendu artistique incertain | Anatomie/pouce/paume mal compris ; notre essai procédural a déjà échoué |
| Poses enregistrées | Améliore fortement le contact | Moyen une fois, réutilisable | 0 $ si créées pour notre rig | Élevé | Une pose universelle ne convient pas à tous les objets [manuel][S29], [retour][S30] |
| Gants à cinq doigts, manches, petit paquet | Améliore la lecture | Faible à moyen | 0 $ si adaptation interne | Élevé | Cache des détails, pas un contact absent ni des doigts soudés |

Autres pistes : Rodin possède désormais une API de rig et une hiérarchie personnalisable ; l’export Unity prédéfini impose notamment un asset Rodin, pas un modèle externe importé. Pas de gain établi justifiant un nouveau service. [Doc][S33]
UniRig est un projet de recherche automatisable ; installation, dépendances et validation sur la RTX 3070 ajouteraient un chantier sans réparer la forme de la main. À réserver à une étude ultérieure. [Dépôt][S37]
Hunyuan/TRELLIS peuvent servir de comparaison géométrique, mais les retours ci-dessus ne montrent pas de solution supérieure validée pour les prises. Les contraintes de licence et de mémoire déjà relevées dans le pipeline du 27/11 restent à examiner version par version.

### Bases et poses concrètes à examiner avant tout achat

| Candidat | Ce qui est documenté | Intérêt / réserve |
|---|---|---|
| **Blender Studio Human Base Meshes v1.4.1** | Bundle gratuit, CC0 ; bibliothèque incluant des bases humaines. [Blender][S21] | Premier choix : adapter une main existante, l’épaissir et simplifier les détails. Ce n’est pas la preuve d’un rig Humanoid déjà prêt. |
| **MakeHuman, assets de base** | Assets et sorties CC0, réutilisation de parties explicitement permise. [Licence][S22] | Autre donneur de mains ; prendre les assets de base, pas supposer que tout asset communautaire a la même licence. |
| **Handz Free / Premium** | Free : 2 mains riggées, 25 poses, sources Blender ; Premium : 29 $. [Produit][S23] | Formes stylisées utiles ; licence de produit fini, interdiction de redistribuer les sources. Ne pas mettre les mains brutes dans un dépôt public. [Licence][S38] |
| **arzvel, Stylized Rigged Hands** | V4 pour Blender 5 ; quatre modèles, 26 poses par armature, quads. [Fiche][S27], [vidéo auteur][S28] | Bon repli de qualité déjà riggée ; prix/licence au panier à vérifier. Export Humanoid et prises de cartes à adapter. |
| **QBX Pose Asset Pack** | Gratuit, poses mains/corps pour CharMorph ; compatibilité Rigify/Mixamo encore dans la liste des travaux. [Auteur][S31] | Référence de gestes, pas bibliothèque directement compatible avec notre juge ; licence des fichiers à vérifier avant réutilisation. |
| **HandPosing, GitHub** | MIT ; capture des poses avec Quest et Oculus Integration, versions testées anciennes. [Dépôt][S32] | Existe réellement, mais matériel/dépendances disproportionnés pour cinq poses de Dubito. |

Modeler à la main signifie construire paume, opposition du pouce et articulations, puis tester la fermeture : le [tutoriel Dikko][S39] montre ce travail avant le raccord au corps. Ses 33 minutes de démonstration ne sont pas une estimation pour un agent ; notre fourchette inclut reprises et contrôle visuel.
Aucune bibliothèque de poses **pour cartes, cinq doigts, directement compatible avec notre squelette Unity 6**, vérifiée comme prête à livrer, n’a été trouvée.
Une pose stockée reste liée aux noms, axes et proportions des os ; elle doit être ajustée autour de notre paquet. Créer notre petite bibliothèque évite ce transfert supplémentaire.

## 4. Simplifier le design sans perdre la prise

L’[étude locale Liar’s Bar](2026-11-28-ETUDE-LIARS-BAR.md) observe de grosses mains simples, quatre doigts visibles, pouce dessus/doigts dessous, peu de cartes et parfois les cartes appuyées sur la table.
C’est une observation d’images, **pas une preuve du nombre d’os, de la méthode de rig ou d’un usage de Meshy**. Aucun making-of technique fiable trouvé n’autorise ces déductions.
Les exemples Unity et Dungeon Core montrent aussi des prises préparées/fixées ; ils ne prouvent pas le fonctionnement interne de Liar’s Bar. [Unity][S30], [devlog][S03]

Pour Dubito, reprendre la clarté : petite pile contre la paume, pouce opposé aux doigts, autre main disponible ; appui sur table lorsque le geste le permet.
Gants simples **à cinq doigts** et manchette peuvent masquer ongles et raccord de peau ; le propriétaire doit encore accepter leur apparence.
Quatre doigts, moufles ou mains cachées en permanence changeraient ASSETS §5 : options de design seulement, pas repli silencieux.
Le cadrage peut atténuer les défauts adverses ; il ne règle pas nos propres mains visibles de près. Pas besoin de simuler physiquement chaque carte pour obtenir une bonne prise.

## 5. Pipeline recommandé et repli

**Recommandation principale : un pipeline hybride contrôlé.** Garder le corps Meshy et utiliser une main de qualité comme base si sa géométrie ne passe pas. L’agent adapte une forme existante plutôt que recréer des doigts par assemblage de primitives.
Le raccourci Meshy avec doigts mérite un essai court avant la greffe ; il n’est pas une dépendance de toute la production.

1. Claude conserve la référence validée et prépare une seule vue de génération avec grandes mains ouvertes ; Codex contrôle les cinq doigts de chaque côté en vue de face, paume et profil.
2. Sur une géométrie acceptable, essayer le nouveau rig Meshy avec doigts. Refuser immédiatement une chaîne absente ou une main qui ne ferme pas ; ne pas relancer à l’infini.
3. Si la forme échoue, remplacer les mains par une base Blender Studio CC0 : paume réelle, pouce opposable, doigts effilés et articulations conservées. Agrandir selon ASSETS, ajuster la couleur, masquer proprement le raccord sous la manchette.
4. Dans Blender, conserver un squelette d’export commun ; ajouter ou adapter **15 os de doigts par main**, parents des os de main existants. Rigify peut fournir les commandes de pose ; exporter les os de déformation et les mouvements cuits. Le rig de travail et le squelette du jeu sont distincts.
5. Garder les poids de la main donneuse lorsqu’ils existent ; corriger ceux du poignet et empêcher un doigt d’entraîner son voisin. Ne pas projeter les poids de la moufle Meshy sur les nouveaux doigts.
6. Préparer tenir-paquet, à-plat, pointer, poing, tapoter, plus prise-marteau. Le pouce exige une orientation propre, pas les mêmes rotations que les quatre autres doigts.
7. Le paquet et le marteau suivent un repère enfant de l’os de main ; régler la prise autour de leur taille réelle. Pour poser une carte, prévoir une phase de prise, déplacement, ouverture et libération sans saut de position. L’IK du bras règle ensuite l’appui sur table.
8. Export FBX puis import Humanoid : contrôler chaque emplacement de doigt et sa flexion. **Avatar valide ne signifie pas doigts mappés** : Unity accepte des os optionnels absents. [Manuel][S29]
9. Vérifier que les attentes et réactions ne rouvrent pas la prise : poses/animations de doigts cohérentes ou couche dédiée, puis contrôler le contact après transfert Humanoid. Réutiliser les mêmes mains sur les six couleurs et à la première personne.

Après validation des mains, ramener le personnage vers le budget d’ASSETS §5 (environ 25 000 triangles) en protégeant leurs articulations ; contrôler à nouveau les poses après réduction.
Ces opérations de données, poses, export et mesures sont scriptables en Blender en ligne de commande ; les choix de forme et de contact exigent des images et le jugement du propriétaire.
**Repli si l’adaptation CC0 reste laide :** partir d’une paire stylisée déjà riggée (arzvel ou Handz après choix/licence), adapter les proportions et raccorder au même squelette. AccuRIG gratuit peut remplacer le rig Meshy si la forme est bonne mais les poids mauvais ; il ne remplace pas une bonne main.
Ne pas reconstruire tout le juge ni acheter un générateur supplémentaire avant d’avoir validé une main en gros plan.

## 6. Test court proposé, non exécuté

**But :** prouver la forme, le mouvement et le contact, séparément ; une main droite, un paquet de cinq cartes puis un manche de marteau. Même test sur la gauche avant validation finale du personnage.
**Temps maximal proposé : deux heures de travail agent pour ce diagnostic**, sans promettre que l’asset final sera terminé ; arrêter si la correction dépasse ce budget.

- Étape A, 15–30 min hors attente serveur : vérifier le GLB Meshy d’origine. S’il possède cinq doigts géométriques, un seul essai de rig API avec doigts ; sinon comparer au maximum deux nouvelles générations depuis une référence corrigée.
- Étape B, 45–60 min : préparer sur la meilleure main les poses ouverte, paquet, index pointé, poing et marteau. Si aucune génération n’a cinq doigts sains, consacrer ce créneau à une main de base, sans greffer tout le corps.
- Étape C, 30 min : animer lentement ouverture/fermeture, tenir, déposer et lever le marteau ; faire un import Humanoid isolé et comparer au résultat Blender. Examiner également la pose à mi-transition.
- Preuves à produire lors du futur test : face/paume/profil, gros plan du paquet, vue depuis le siège, courte séquence avant/après export ; rendu EEVEE ou Cycles GPU conformément à AGENTS.
- Critères techniques : cinq doigts indépendants ; trois articulations utiles par doigt ; pas de doigt voisin tiré ; pouce face aux doigts ; pas d’écrasement de paume ; mêmes dimensions après import ; tous les emplacements de doigts mappés.
- Critères visuels : pouce touche le dessus du paquet, doigts soutiennent le dessous, absence de vide évident ou de traversée ; marteau entouré par la prise ; carte libérée au bon instant. Validation par le propriétaire, pas par le seul verdict de l’agent.

**Coût API publié :** rig 5 crédits ; une génération T2.5 + N1 texturée 15 ; deux générations et deux rigs = **40 crédits**, ou 45 en ajoutant le rig de l’ancien modèle. Calcul hors images Flow, erreurs/reprises et actions de bibliothèque. [Tarifs][S20]
Les appels avec doigts n’ajoutent pas de supplément ; les refus documentés 400/422 correspondants ne sont pas facturés. [Rig][S16]
Le MCP local à clé utilise les crédits API : vérifier le solde, ne pas supposer que tout est inclus dans les crédits web de Pro. Aucun euro supplémentaire certain n’est déduit de ce calcul. [API][S20]

Échecs probables : doigts encore soudés ; pouce trop plat ; axes inversés ; poids entre doigts ; couture de manche ; ancienne animation qui écrase la pose ; perte du contact après transfert ; modèle dense réduit trop tôt.
Décision à la fin du test : poursuivre seulement si le propriétaire croit à la prise depuis **les deux vues utiles**, adversaire et première personne. Sinon choisir le donneur de mains avant d’étendre les animations.

## Sources — toutes consultées le 2026-11-29

Liens ci-dessous et URL complètes dans les références Markdown ; pages officielles et témoignages directs. Les dates historiques dans le texte sont celles des publications, quand disponibles.
- S01 [Reddit : Meshy, Codex, Blender et éditeur de prises][S01].
- S02 [Reddit : essais d’animation IA et rigs sans doigts][S02].
- S03 [Dungeon Core : devlog et mesures Meshy/Tripo/Rodin][S03].
- S04 [Arcnel : essai Tripo du 3 septembre 2026][S04].
- S05 [Reddit : défauts Hunyuan3D][S05].
- S06 [TRELLIS.2 : faces internes, issue #25][S06].
- S07 [Adobe : doigts manquants, correction par écartement][S07].
- S08 [Adobe : explication de la détection des doigts][S08].
- S09 [Blender Artists : poids de doigts erronés][S09].
- S10–S14 [Meshy : nouveautés][S10], [Image-to-3D][S11], [multi-vues][S12], [MCP, code public][S13], [conseils mains][S14].
- S15–S20 [AccuRIG gratuit][S15], [Meshy rig API][S16], [Mixamo FAQ][S17], [Tripo P2.0][S18], [AccuRIG, tutoriel vidéo][S19], [Meshy tarifs API][S20].
- S21–S23 [Blender, bases CC0][S21], [MakeHuman, licence][S22], [Handz][S23].
- S24–S28 [Auto-Rig Pro, prix][S24], [détection des doigts][S25], [Rigify][S26], [arzvel, fiche][S27], [vidéo auteur][S28].
- S29–S32 [Unity 6.3, Avatar][S29], [Unity forum, prises][S30], [QBX][S31], [HandPosing][S32].
- S39 [Dikko : construire une main pour l’animation, vidéo du 24/06/2020][S39].
- S33–S38 [Rodin rig API][S33], [Discord Meshy, page publique uniquement][S34], [Meshy Edit][S35], [Tripo tarifs][S36], [UniRig][S37], [Handz/ThreeDee licence][S38].

[S01]: https://www.reddit.com/r/aigamedev/comments/1xn1rmd/help_with_3d_workflow/
[S02]: https://www.reddit.com/r/aigamedev/comments/1v2w60l/any_success_with_animating_in_3d/
[S03]: https://jomorg1724.itch.io/dungeon-core/devlog/1782375/dungeon-core-the-dev-log
[S04]: https://note.com/arcnel/n/n2fa666879005?hl=en
[S05]: https://www.reddit.com/r/comfyui/comments/1s5taqr/looking_for_advice_on_3d_mesh_generation_quality/
[S06]: https://github.com/microsoft/TRELLIS.2/issues/25
[S07]: https://community.adobe.com/questions-696/mixamo-auto-rig-messing-up-hands-not-including-all-fingers-589141
[S08]: https://community.adobe.com/questions-696/mixamo-standard-65-bone-skeleton-589638
[S09]: https://blenderartists.org/t/issues-rigging-a-hand/1527110
[S10]: https://docs.meshy.ai/en/api/changelog
[S11]: https://docs.meshy.ai/en/api/image-to-3d
[S12]: https://docs.meshy.ai/en/api/multi-image-to-3d
[S13]: https://github.com/meshy-dev/meshy-mcp-server/blob/main/src/tools/postprocessing.ts
[S14]: https://intercom.help/meshy/en/articles/16102152-fix-character-pose-face-and-hand-issues-in-meshy
[S15]: https://actorcore.reallusion.com/static-page/auto-rig/pre_page/accurig/accurig.html
[S16]: https://docs.meshy.ai/en/api/rigging
[S17]: https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
[S18]: https://www.tripo3d.ai/tutorials/mesh-game-character-p-2
[S19]: https://www.youtube.com/watch?v=d6HKRpTdppg
[S20]: https://docs.meshy.ai/en/api/pricing
[S21]: https://www.blender.org/download/demo-files/
[S22]: https://www.makehumancommunity.org/makehuman/faq/can_i_sell_models_created_with_makehuman.html
[S23]: https://www.handz.design/free/
[S24]: https://artell.gumroad.com/l/autorigpro
[S25]: https://www.lucky3d.fr/auto-rig-pro/doc/auto_rig.html
[S26]: https://docs.blender.org/manual/en/latest/addons/rigify/index.html
[S27]: https://superhivemarket.com/products/rigged-hand
[S28]: https://www.youtube.com/watch?v=IOIoTbhFQhI
[S29]: https://docs.unity3d.com/6000.3/Documentation/Manual/ConfiguringtheAvatar.html
[S30]: https://discussions.unity.com/t/seperate-fingers-from-the-humanoid-animation-animation-rigging/1731469
[S31]: https://qbx.gumroad.com/l/qbxpap
[S32]: https://github.com/MephestoKhaan/HandPosing
[S33]: https://docs.hyper3d.ai/en/api-specification/rigging
[S34]: https://discord.com/servers/1080050109062058044
[S35]: https://www.meshy.ai/blog/meshy-edit
[S36]: https://www.tripo3d.ai/fr/pricing
[S37]: https://github.com/VAST-AI-Research/UniRig
[S38]: https://www.threedee.design/license/
[S39]: https://www.youtube.com/watch?v=8R0e0qh5wiU

## Résumé final en 10 lignes

1. Le défaut initial est autant dans le maillage que dans le rig et la pose.
2. Un poignet bien placé ne suffit pas à tenir des cartes.
3. Meshy propose maintenant les os de doigts ; vérifier leur présence réelle.
4. Le connecteur MCP peut être en retard sur cette API.
5. T2.5 ne possède pas de réglage multi-vues ou Ultra à activer.
6. Une base de mains existante réduit l’incertitude de forme et de topologie.
7. Blender permet de l’adapter sans nouvel abonnement.
8. Les prises doivent être préparées autour du paquet et du marteau.
9. Limiter l’essai à une main et vérifier le résultat après import Humanoid.
10. Le propriétaire valide la prise en vue adverse et à la première personne.

**Ma recommandation : tenter une fois le rig Meshy avec doigts si la forme le permet, puis passer rapidement à des mains Blender Studio CC0 adaptées au juge ; conserver ce pipeline hybride et ses poses contrôlées pour la production.**
