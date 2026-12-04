# Retours d’interaction : boutons et cartes de Dubito

## Question

« Il faut des effets de survol, même sur les cartes, d’appui ? Est-ce prévu et quoi faire ? »

**Oui : chaque geste doit recevoir une réponse lisible. La priorité est de réaliser la loupe déjà choisie, puis de rendre les boutons sensibles au survol et à l’appui, sans transformer la table en spectacle lumineux.** Les images actuelles suffisent pour une première version cohérente. Nano Banana Pro peut ensuite améliorer un reflet de matière ; il n’est pas nécessaire de générer une image pour chaque état.

Ce document est une **recherche et une proposition**, pas une décision du propriétaire ni une fiche de production approuvée. Le nom de fichier demandé porte le 2 décembre 2026 ; les consultations ont été effectuées le **1er décembre 2026**. Aucun code, son ou visuel n’est produit ici. Les durées et amplitudes proposées plus bas sont des points de départ pour Dubito, **pas des valeurs mesurées dans les jeux cités**.

Contexte : [UX §2–§4, §7–§8](../UX.md), [RULES §4–§5 et §8–§9](../RULES.md), [DECISIONS D-91, D-99 et D-130 à D-137](../DECISIONS.md), [recherche générale du 1er décembre](2026-12-01-UX-REGLES-GENERALES.md), [étude des zones](2026-12-01-UX-ZONES-ECRAN.md) et [planche actuelle, disposition A](../../art/style/_planches/_archive/2026-12-01-ecran-partie-disposition-a.png). La planche montre des états fixes à deux, quatre et six joueurs et une vue de référence annotée ; elle ne permet pas de juger un survol en mouvement. D-137 conserve une validation en Play à faire.

Lecture du code actuel :

- [TableCardsView.cs](../../unity/Assets/Dubito/Presentation/TableCardsView.cs) et [HandFanLayout.cs](../../unity/Assets/Dubito/Presentation/HandFanLayout.cs) : éventail 3D, carte sélectionnée remontée de **3 cm dans son plan**, aucun agrandissement ni écartement au survol. **La loupe D-91 a été décidée mais jamais réalisée** ; elle ne serait donc pas un nouvel effet décoratif ajouté au périmètre.
- [TableActionPanel.cs](../../unity/Assets/Dubito/Presentation/TableActionPanel.cs) : images de boutons découpées en neuf zones pour s’étirer sans déformer leurs bords, teintes de survol 1,08 et d’appui 0,85, gris pour l’indisponibilité. Une multiplication de couleur ne recrée pas un reflet de laiton ou un creux dans la cire. La couleur de Douter est aussi réécrite à chaque image par sa pulsation : ces écritures peuvent concurrencer la transition du bouton.
- [ActionButtonPointer.cs](../../unity/Assets/Dubito/Presentation/ActionButtonPointer.cs) : entrées/sorties du pointeur et appui/relâchement déjà détectés, y compris pour expliquer un bouton indisponible. Douter possède une jauge et des annulations ; l’envoi bloque déjà le panneau. Le retour visuel reste à renforcer.
- [TableMessages.cs](../../unity/Assets/Dubito/Presentation/TableMessages.cs) gère le rouleau unique. Les refus et « 4 cartes maximum » restent actuellement des messages locaux du panneau dans TableActionPanel : leur future présentation devra respecter D-134, sans ajouter une autre bannière.

Projet relevé : Unity **6000.3.29f1**, URP **17.3.0**, uGUI **2.0.0**, Input System **1.20.1**. La proposition conserve ces outils.

## Règles retenues

Ces principes guident la proposition de présentation ; les règles de partie restent exclusivement dans RULES.

1. **Prévoir les états utiles** : repos, survol, appui, sélection persistante, indisponibilité, focus et attente ; certains ne s’appliquent pas à un élément informatif. [S01]
2. **Répondre au geste immédiatement**, puis terminer une transition courte ; une animation d’habillage ne doit pas retarder la commande. [S02, S03]
3. **Séparer survol et sélection** : le premier suit le pointeur, la seconde reste visible quand il part. [S01, S10]
4. **Associer matière et mouvement modéré** : reflet de laiton, compression de cire, frottement de carte ; préserver l’usage avant l’immersion. [S03, S04]
5. **Ne pas donner une apparence cliquable à une information** : ni tas ni plaque ne grossissent au survol sans action prévue. [S01, UX §1]
6. **Ne jamais coder une sélection uniquement par sa couleur** : ajouter déplacement durable, contour et repère de forme. [S05]
7. **Rendre l’indisponibilité explicable et lisible**, sans pulsation ni appui qui promettrait une action possible. [S01, S06]
8. **Montrer la progression réelle d’un maintien et son annulation**, distinctes du résultat accepté par le jeu. [S07, S08]
9. **Proposer une alternative au maintien obligatoire**, et étudier séparément la navigation sans souris. [S08]
10. **Distinguer envoyé, accepté et refusé** : un clic reçu localement n’est pas une pose validée par l’hôte. [S02, UX §1]
11. **Préserver les cartes, le tas et les textes pendant les effets**, même avec une grosse main ou une caméra tournée. [S11, D-136/D-137]
12. **Permettre de réduire les mouvements** sans perdre la lecture de la carte, le repère de sélection ou la progression de Douter. [S09]
13. **Compléter l’image par des sons brefs, facultatifs**, sans dépendre de l’audition ni produire un bruit à chaque image de survol. [S05, S12]
14. **Ne pas prendre du temps au joueur pour embellir l’action** : chrono partagé inchangé, aucun ralenti global, aucune attente artificielle avant l’envoi. [S03, S13, RULES §5/§8]

## Ce que font les jeux de référence

Les sources permettent surtout de comparer des comportements. Aucun coefficient de zoom, déplacement en centimètres ou délai de ces jeux n’a été mesuré ici. Les témoignages de forum indiquent des difficultés possibles, pas leur fréquence dans toute la population.

- **Hearthstone** : la lecture agrandie au survol et les informations associées servent à inspecter. Blizzard a corrigé les textes de survol pour qu’ils se mettent à jour sans sortir puis rentrer le curseur [S14]. Des joueurs signalent encore en 2024–2026 que l’inspection reste trop petite sur mobile [S15]. À retenir : agrandir doit réellement rendre lisible ; l’effet seul ne suffit pas. Ne pas importer dans Dubito un halo « jouable » qui révélerait ou suggérerait la valeur à bluffer.
- **Marvel Snap** : Second Dinner documente des cartes ayant un état de survol, avec un problème de superposition d’icône dans Grand Arena [S16]. Le correctif du 12 mars 2024 distingue la préparation du tour et son engagement, et enrichit certaines cartes en effets et sons [S17]. À retenir : vérifier les couches au survol ; réserver les effets spectaculaires aux événements. Ces pages ne prouvent pas une loupe identique à D-91 dans sa main PC, ni un zoom universel à recopier.
- **Slay the Spire, premier jeu** : Mega Crit décrit des éléments qui grossissent au survol, des aperçus et des corrections pour éviter que les cartes inspectées masquent les ennemis après la fin du tour [S11]. À retenir : inspection locale et dégagement de la scène dès qu’elle gêne l’action. L’aperçu d’une carte n’est pas un engagement à la jouer.
- **Balatro** : les cartes sélectionnées restent plus hautes avant « Play Hand ». Un fil de novembre 2024 montre précisément la confusion entre carte mise en évidence à la manette et carte ajoutée à la sélection [S10]. À retenir : la carte sous le pointeur et les cartes choisies doivent porter des indices différents. Son bouton « Discard » concerne les cartes choisies ; il ne donne pas le sens de Défausser dans Dubito.
- **Inscryption** : la présence physique des cartes et du face-à-face est une référence de ton. Daniel Mullins décrit des sons émis par la manette et des retours tactiles sur PlayStation [S12] ; son postmortem traite notamment de la cohérence artistique [S18]. À retenir : papier, bois et gestes courts dans l’espace de jeu. Ces sources ne fournissent pas la courbe exacte de son éventail ; son mystère et sa caméra solo ne justifient pas de cacher une commande multijoueur.
- **Legends of Runeterra** : Riot documente l’inspection au survol d’une carte adverse déjà révélée [S19]. À retenir : inspecter est une action de lecture, distincte de sélectionner ou de jouer. Dans Dubito, cela ne donne aucun droit de consulter une face adverse ou celle d’un tas caché : RULES §9 reste l’autorité.
- **Poker en ligne, exemple PokerStars** : les réglages officiels proposent plusieurs styles de cartes, des cartes adverses plus grandes et la désactivation des animations [S20]. À retenir : lecture stable et options de confort. Une table plane avec peu de cartes personnelles n’éprouve pas notre éventail serré ; cette aide ne documente pas de loupe de main comparable à D-91.
- **Liar’s Bar** : la page officielle donne la référence d’un bluff partagé à quatre autour d’une table, en première personne [S21]. À retenir : conserver le lien main → pose → table et la présence des adversaires. La page ouverte ne démontre ni survol souris précis, ni sélection de quatre cartes, ni grandes mains de Dubito ; ne pas lui attribuer ces comportements.

Le postmortem UX de **Halo Wars 2** montre des refontes et assume les compromis entre plateforme, commandes et identité du jeu [S22]. Pour Dubito, cela motive de tester la loupe et le panneau ensemble, plutôt que de valider séparément un joli effet de carte et un joli bouton. La conférence de Steph Chow formule le même équilibre entre univers et utilisation [S04] ; seule sa notice a été consultée.

## Proposition pour Dubito

### Un vocabulaire commun d’états

Le **focus** est le repère de la commande visée au clavier ou à la manette ; ce n’est ni le survol souris ni une carte déjà choisie. Le **pending**, appelé ici « en attente », commence après l’envoi et dure jusqu’à une réponse pertinente de l’hôte. « Chargement » désigne un travail en cours, pas une action impossible. Une sélection ne concerne que les contrôles à choix durable : il n’y a pas de raison de laisser Jouer ou Défausser « sélectionné » après leur clic. [S01, S02]

Priorité proposée pour les boutons : **en attente → indisponible → appui/maintien → survol → repos**. Le focus ajoute son propre cadre visible. Pour les cartes, conserver séparément l’identité de la carte survolée et l’ensemble des cartes sélectionnées : une sélection reste reconnaissable sous la loupe. Un seul calcul d’apparence combine les états ; la pulsation de Douter ne doit pas écraser son appui ou son indisponibilité.

Les réglages ci-dessous décrivent l’option **sobre recommandée**. **100 % signifie la taille de repos**, pas « +100 % ». Les pixels sont ceux d’un écran 1920 × 1080 ; à 720p, ajuster pour garder un contour visible d’au moins **2 pixels réels** et respecter les textes de D-135. Les centimètres concernent la carte dans son plan, vers son bord supérieur, **pas un mouvement vers la caméra**. Les transitions ralentissent en arrivant et n’ont aucun rebond.

### Tableau des contrôles et de leurs états

**C** = code, formes simples et matériaux déjà présents ; **A** = nouvelle image artistique. La matrice sobre ne demande **aucune A**. Les sons sont inventoriés plus bas ; ils restent à produire.

| Contrôle | Repos | Survol | Appui | Sélection | Indisponible | En attente | Réalisation |
|---|---|---|---|---|---|---|---|
| **Jouer, plaque de laiton** | Image actuelle, 100 %, texte net. | Taille **102 %**, liseré ivoire de **2 px**, arrivée **90 ms**, sortie **120 ms**. | **98 %**, descente visuelle **1 px**, voile sombre **12 %**, arrivée **50 ms**, retour **90 ms** ; envoi sans attendre ce retour. | Sans objet : le clic engage les cartes déjà choisies. | 100 %, sans liseré ; image assombrie par voile noir **30 %**, texte distinct à pleine opacité ; raison au survol dans l’aide du panneau. | Bloqué immédiatement ; après **150 ms** si toujours en attente, libellé « Jouer… » et petit sablier fixe ; aucune progression inventée. | **C** : animer l’image et le texte dans un conteneur, liseré simple ; conserver la texture. |
| **Douter, cire rouge** | 100 %, « Douter · maintenir » toujours lisible. Si disponible, liseré fixe **2 px** ; en victoire en attente, repère fixe **3 px** et consigne existante du panneau. | **102 %** en **90 ms**, liseré ivoire ; pas de halo rouge sur toute la table. | **97 %** en **50 ms**, voile sombre **10 %** ; jauge de **0 à 100 % en 600 ms**, décrite ci-dessous. | Sans objet : une jauge pleine signifie « envoi », jamais « verdict favorable ». | Apparence éteinte commune, aucune pulsation, jauge à zéro ; raison accessible. | Maintien fini, jauge retirée ; « Douter… » après **150 ms**, sablier fixe ; plus de charge répétée. | **C** : cadre, transformation, jauge uGUI. La cire n’est pas réellement déformée. |
| **Défausser, bois sombre** | Image actuelle, 100 %, lettres ivoire. | **102 %**, liseré **2 px**, **90/120 ms**. | **98 %**, descente **1 px**, voile **12 %**, **50/90 ms** ; ouvre seulement la confirmation. | Sans objet ; tant que la confirmation est ouverte, les autres actions restent bloquées. | Éteint, sans mouvement ; raison, notamment victoire en attente. | Uniquement après confirmation : « Défausser… » et sablier après **150 ms**, commande bloquée dès l’envoi. | **C**, texture de bois conservée. |
| **Flèches de valeur** | 100 %, forme et zone de clic stables, seulement dans le contexte prévu par UX. | Trait ivoire **2 px**, taille **105 %**, **80 ms**. | **95 %** en **40 ms**, retour **80 ms** ; valeur remplacée sans roulement animé. | La valeur choisie reste lisible dans son emplacement actuel ; pas de flèche « cochée ». | Selon le contexte, absentes comme aujourd’hui ou éteintes pendant une confirmation ; aucune action. | Bloquées pendant l’envoi ; aucun sablier supplémentaire. | **C**, formes et caractères existants. |
| **Oui / Non de confirmation** | 100 %, texte de conséquence visible ; éviter de donner le focus initial à Oui. | **102 %**, liseré **2 px**, **90/120 ms**. | **98 %**, **50/90 ms** ; Oui envoie, Non ferme et rend la sélection précédente. | Sans objet ; Échap ferme avant envoi. | Si la situation a changé, fermer la confirmation devenue invalide ; pas de Oui encore actif. | Oui bloqué dès le premier envoi ; fermeture du panneau et attente portée par Défausser, sans deuxième indicateur. | **C** ; réutiliser laiton/bois. Un futur changement des libellés doit être validé séparément. |
| **Cartes de sa main** | Éventail serré actuel, 100 %, tri conservé. | **Loupe D-91** : carte visée **122 %**, montée **1,2 cm**, voisines écartées ; entrée **110 ms**, retour **140 ms**. Voir réglage détaillé. | Retour de contact par liseré plus net pendant **60 ms**, sans second grossissement. Le clic gauche sélectionne/désélectionne selon UX ; aucune pose directe. | Montée persistante **3 cm**, taille de repos **100 %**, contour ivoire **2 px** et petite coche ; transition **100 ms**. Sous la loupe : **122 %**, montée totale plafonnée à **4,2 cm** ; la coche reste. | Hors tour : inspection lisible proposée, sans sélection possible. Pendant confirmation/envoi : pas de changement de choix. À quatre cartes, les autres restent inspectables ; la cinquième n’est pas ajoutée. | Les cartes choisies restent à leur place, sélection figée ; elles ne quittent la main qu’après acceptation hôte. | **C** : poses, dimensions, cadre simple et coche ; **pas de nouvelles faces**. |
| **Tas, sceau et étiquette d’annonce** | Repères actuels, taille 100 %, nombres et annonce au même endroit. | **Aucun effet** : ce ne sont pas des boutons. | Sans objet. | Sans objet. | Le tas vide est décrit par le sceau existant ; pas de gris qui efface l’annonce utile. | Tas inchangé tant que l’hôte n’a pas accepté. Après acceptation, arrivée du paquet en **220 ms**, sans flash ni surbrillance permanente. | **C** pour le trajet ; conserver images et faces/dos. |
| **Plaques des joueurs** | Nom et compte stables ; actif marqué par contour ivoire **2 px** et un petit repère triangulaire de tour. | **Aucun effet** : une plaque n’est pas un bouton. | Sans objet. | « Joueur actif » est un état de partie, pas une sélection souris. Changement de contour en **100 ms**. | Un départ ou une exclusion suit l’état reçu et le message prévu ; ne pas ajouter de sens au simple gris. | Pas de sablier sur toutes les plaques ; le tour ne change qu’avec l’état hôte. | **C** pour le repère ; plaque actuelle conservée, toujours au-dessus de la tête selon D-99. |

Les zones qui reçoivent les clics restent stables pendant la petite déformation des boutons. Un décor agrandi ne doit pas recouvrir une autre commande ou modifier l’écartement entre Jouer et Douter. Les couches de liseré, coche ou sablier ne capturent pas elles-mêmes les clics. Pour les boutons ordinaires, montrer l’appui dès l’enfoncement mais déclencher au relâchement à l’intérieur ; sortir avant le relâchement annule. Douter suit son seuil de maintien particulier. [S08, S16]

### La loupe dans une vraie main 3D

Il faut reprendre **l’idée de lecture des jeux de cartes**, sans coller une grande copie 2D au milieu de l’écran. La carte demeure dans la main, avec son épaisseur, son orientation et les occultations normales. Une copie en surimpression serait plus facile à lire mais pourrait masquer le tas et donner l’impression que la carte est sortie du jeu ; ce serait une autre proposition, à faire choisir si la loupe échoue.

Réglage initial pour la carte visée : **122 %, +1,2 cm**. Ses voisines immédiates : **110 %, +0,5 cm** ; deuxièmes voisines : **104 %, +0,2 cm** ; les autres restent à 100 %. Écarter chaque côté de la carte visée d’au plus **0,8 cm**, avec un déplacement cumulé plafonné à **1,6 cm par côté** pour ne pas pousser les extrémités hors écran. Ne pas redéployer les 26 cartes d’une partie à deux à chaque passage. Ces valeurs sont proposées pour la carte actuelle de 6,3 × 8,8 cm ; vérifier la taille réellement lisible à l’écran, pas seulement la mesure en 3D.

Choisir la carte à partir de positions stables dans l’éventail, puis faire suivre l’apparence : si le déplacement visuel détermine sans précaution la prochaine cible, la carte peut sortir du curseur, redescendre, revenir et clignoter. Garder la cible tant que le curseur ne franchit pas franchement la limite voisine ; point de départ : **6 px de marge**, **30 ms de stabilité** lors d’un changement entre voisines. Pas de délai supplémentaire avant l’appui. À vitesse normale, on doit pouvoir parcourir toutes les valeurs sans oscillation ni carte inaccessible.

La montée de sélection **3 cm reste la base**, même après un survol ; le supplément de loupe est plafonné plutôt qu’ajouté indéfiniment. Le cadre et la coche n’effacent ni valeur ni enseigne. Ils restent occultés par les objets qui cacheraient réellement la carte : **pas de contour visible à travers une autre main ou une carte voisine**. Une sélection sombre ou rouge seule se confondrait trop facilement avec les enseignes et la cire. [S05, S06]

À la tentative de cinquième carte : conserver les quatre choix, afficher **« 4 cartes maximum »** dans le rouleau unique, et faire apparaître sur la carte refusée un petit repère barré pendant **180 ms**, sans secousse. Douter et Défausser continuent de dépendre de RULES, pas du nombre de cartes choisies. Ne jamais griser les cartes « de mauvaise valeur » : elles peuvent servir à bluffer.

Pendant le regard au clic droit, un panneau au-dessus de la main ou la perte de focus de la fenêtre, suspendre le survol ; ne pas sélectionner une carte derrière un bouton. Au retour, recalculer la cible sans déclencher de clic. La loupe doit rester utilisable au bord gauche et au bord droit de l’éventail. Si l’espace manque, réduire d’abord l’écartement des voisines ; ne pas rendre la valeur de la carte inspectée illisible pour sauver la composition.

### Focus et curseur

Le cadre de focus proposé est un **double repère clair/sombre de 2 px chacun**, fixe et indépendant de la couleur du matériau, visible en **≤80 ms**. Dans une future navigation des cartes, le focus désignerait la carte inspectée ; seule une confirmation l’ajouterait à la sélection. [S01, S05]

**Aujourd’hui, les boutons ont une navigation uGUI désactivée**, Entrée commande explicitement Jouer, D commande Douter, Tab est réservé au récapitulatif et la sélection des cartes est uniquement à la souris (D-57). Ne pas activer silencieusement le parcours Tab ou un Entrée qui déclencherait le bouton récemment survolé. Le style de focus est à prévoir dans le système ; un parcours complet sans souris et ses touches constituent une extension à faire valider. Sans cela, ne pas annoncer une interface entièrement accessible au clavier. [S08]

Un curseur en main est un complément possible sur un bouton actif ou une carte sélectionnable. Unity permet un curseur personnalisé [S24], mais il faut une petite image nette et lisible : **ne pas employer Nano Banana pour un pointeur minuscule**. L’option sobre garde le curseur actuel ; liseré et mouvement donnent déjà le signal. Aucun curseur d’action sur tas, plaques ou commandes impossibles. Un changement de curseur ne remplace jamais le focus ou la sélection.

### Douter : maintien, annulation et alternative

Garder les **600 ms** prévus par UX. Dès le début, montrer le fond de jauge et l’appui de cire. Faire progresser une barre de **6 px de haut à 1080p**, au moins **4 px à 720p**, dans un rail sombre contrasté ; utiliser la largeur disponible du bouton sans couvrir son texte. Remplissage continu lié au temps réellement maintenu, pas à une animation autonome. Liseré et jauge doivent être lisibles même avec le son coupé. [S07]

Avant le seuil, **relâcher, sortir du bouton, presser Échap, perdre le focus de la fenêtre ou perdre le droit de douter annule**. La jauge logique revient à zéro immédiatement ; un effacement visuel d’au plus **60 ms** est possible. Revenir sur le bouton sans nouvel appui ne reprend pas une charge abandonnée. La touche D montre exactement la même jauge ; souris et clavier ensemble ne chargent pas deux fois plus vite. Le changement de joueur exige un nouvel appui.

Au seuil, envoyer **une fois**, puis afficher l’attente : un petit son de déclenchement veut dire « geste confirmé », pas « tu avais raison ». Relâcher après l’envoi n’annule plus une commande envoyée à l’hôte. Si le chrono expire avant l’acceptation, le résultat reste celui de RULES §8, pas celui d’une jauge pleine locale.

**Alternative d’accessibilité à faire choisir** : option « Douter sans maintien » ouvrant une confirmation par un clic, puis « Douter / Annuler » par un second clic ou des touches distinctes ; aucun double clic rapide ni délai maximal imposé entre les deux. La confirmation reste soumise au tour et au chrono existants. Ne pas remplacer le maintien par un clic accidentel immédiat. C’est une proposition d’interface supplémentaire, pas une modification déjà décidée d’UX §4. [S08, S13]

Pour une future manette : vibration de début **20 ms** et de seuil **40 ms**, faible, désactivable ; arrêter toute vibration à l’annulation. C’est facultatif et hors du besoin souris/clavier actuel ; ni son ni vibration ne peut être la seule preuve de progression. Inscryption montre l’intérêt d’un retour tactile cohérent avec l’objet, pas la nécessité d’en ajouter partout. [S05, S12]

### Envoyé, refusé, accepté

| Moment | Retour proposé | Ce qu’il faut préserver |
|---|---|---|
| **Geste reçu localement** | Appui visuel en **≤50 ms** ; bloquer immédiatement tout double envoi. | Ne pas attendre la fin d’une animation pour envoyer. |
| **Envoi toujours en cours après 150 ms** | Sablier **fixe** et nom de l’action suivi de « … » sur le bouton d’origine. | La sélection reste visible, aucune carte retirée, aucun faux pourcentage réseau. Une réponse rapide ne doit pas provoquer un sablier qui clignote. |
| **Attente prolongée, point de départ 2 s** | « Réponse de l’hôte attendue… » dans le rouleau, si aucun message plus prioritaire n’occupe sa place. | Pas de nouvelle tentative automatique ; ne pas transformer ces 2 s en expiration de commande ou en pause du chrono. Une vraie perte de connexion suit le traitement de session existant. |
| **Refus local ou hôte** | Message concret existant, par exemple « La partie a changé, réessaie », dans le rouleau unique ; petit repère barré **180 ms** sur l’action concernée, son sourd bref. | Aucun transfert de carte. Revalider les cartes encore présentes avant de restaurer les choix ; ne pas restaurer une main périmée. Aucun renvoi automatique. |
| **Jouer accepté** | Les cartes quittent la main vers le tas en **220 ms**, petit arc plafonné à **2 cm**, sans rebond ; dos tournés vers les autres. Son de papier au contact final. | Respect de RULES §9 : aucune face privée montrée aux autres pendant le trajet. Compte et annonce suivent l’état accepté ; pas de « succès » avant lui. |
| **Douter accepté / Défausser accepté** | Passer à la présentation déjà prévue dans UX §5 ; pour la défausse, glissement du tas sur le côté en **220 ms** proposé. | Aucun retournement de défausse ; pas de nouveau verdict anticipé par le bouton. |
| **Nouvel état plus récent pendant un trajet** | Raccourcir la fin du mouvement à **≤80 ms** ou afficher directement la nouvelle place. | La présentation ne met pas en file des commandes périmées, ne retarde ni le tour suivant ni sa saisie. |

« En attente » ne doit cesser que lorsque la réponse ou l’état reçu permet de résoudre **cette commande**. Actuellement, TableActionPanel remet son indicateur à zéro à chaque Render : vérifier ce lien lors de la conception d’implémentation, car une simple mise à jour sans rapport ne prouve pas une acceptation. Il s’agit d’un point de vérification, pas d’une modification réseau effectuée ici. [S02, UX §1]

Les erreurs de partie suivent le rouleau et ses priorités D-134 ; la raison d’un bouton indisponible reste dans l’aide locale du panneau. Pour leur durée de lecture, reprendre le protocole de la [recherche générale, « Messages : priorité, durée et place »](2026-12-01-UX-REGLES-GENERALES.md) plutôt que définir une deuxième règle ici. L’erreur ne peut pas effacer durablement une victoire en attente encore valable.

### Ce qui relève du code ou de nouvelles images

| Besoin | Solution la moins coûteuse à essayer | Quand l’art devient utile |
|---|---|---|
| Survol/appui de boutons texturés | **Code** : petite variation de taille, déplacement de 1 px, voile sombre, bord clair et ombre discrète. uGUI propose teinte, remplacement d’image et animation [S23]. | Pour un véritable autre relief de cire ou un reflet local de laiton, une variante alignée peut être meilleure qu’une teinte globale. |
| Contour des images uGUI | **Code** : cadre simple indépendant ou composant Outline sur Image, après vérification des bords transparents [S25]. | Un halo irrégulier épousant exactement le sceau peut justifier une image de masque, sans nécessité dans l’option sobre. |
| Loupe, sélection et coche des cartes 3D | **Code** : transformations, cadre fin construit autour de la carte et coche simple. Un composant Outline uGUI ne s’applique pas au maillage 3D. | Aucune nouvelle face ou illustration nécessaire. |
| Contour 3D plus complexe | **Shader**, c’est-à-dire programme qui dessine la surface, ou passe URP supplémentaire. Render Objects sait filtrer et redessiner des objets avec matériau/profondeur spécifiques [S26]. Ce n’est pas un bouton magique « contour ». | Pas d’image générée requise ; c’est surtout du développement et des essais supplémentaires. Pour quelques cartes rectangulaires, commencer par le cadre simple. |
| Lueur douce, reflet mobile | **Code** : image simple superposée ou effet de matériau local ; pas besoin d’un éclairage de toute la scène. | Un masque peint précis devient utile seulement si le reflet simple paraît artificiel. |
| Attente, progression, refus | **Code** : remplissage de jauge, sablier fixe, repère barré et texte existant. | Aucune génération. |
| Sons | Déclenchement et volume en **code**, mais enregistrements à créer ou à obtenir avec accord et licence vérifiée. | Nano Banana est un outil d’image ; il ne fournit pas ces sons. |

Les transitions peuvent être écrites avec les outils déjà présents, sans acheter de bibliothèque d’animation. Elles utilisent le temps réel local et ne modifient jamais la vitesse du jeu. Un effet URP concerne le rendu 3D ; il ne faut pas supposer qu’il traite également les images d’un Canvas en surimpression. Le laiton du bouton est une image, pas un métal éclairé dans la salle. [S23, S25, S26]

**Recommandation économique : code d’abord, images existantes conservées, aucun nouvel outil ni paquet nécessaire.** Évaluer les états sur le vrai fond de bois avant de commander des variantes. Les textes restent toujours écrits par Unity, conformément à D-131.

### Trois niveaux d’effets, classés

Les trois conservent les mêmes protections de commande, l’attente hôte, la lisibilité et la loupe D-91. « Sobre » ne signifie pas retirer les états indispensables. Les coûts sont des **estimations de charge**, avec Codex pour préparer le travail et Claude pour intégrer/revoir ; ce ne sont pas des devis ni des durées garanties d’agent. Base : une journée = environ 8 heures de travail de production et de vérification. La fabrication/licence des sons dépendra de la source choisie et n’est pas chiffrée ici.

| Rang / option | Différence visible | Coût estimé total, hors création des sons | Images Nano Banana Pro |
|---|---|---|---|
| **1 — Sobre, recommandé** | Matrice ci-dessus : liseré fixe, appui court, loupe locale, sélection avec coche, trajet de pose court. Aucune pulsation continue de routine. | **1 à 2 jours** : code et intégration environ 5–10 h, essais réseau/tailles/angles et revue environ 3–6 h. Pas de dépense d’outil ou d’image supplémentaire. | **0**. |
| **2 — Moyen** | Même base ; reflet étroit sur le laiton pendant **160 ms** à l’entrée, ombre de bouton plus soignée ; variation de liseré de Douter **70–100 % d’opacité sur 1 800 ms** seulement en victoire en attente. Aucun mouvement de caméra. | **2 à 3 jours** au total : environ 1 jour de plus pour les effets locaux et leur vérification. Quota de génération : zéro. | **0** : reflet, ombre et jauge en code. |
| **3 — Riche** | Même fonctionnement ; variantes de matière au survol et à l’appui pour les trois grands boutons, transitions **80–120 ms**, accompagnement sonore plus varié. Pas de paillettes, souffle de caméra ou secousse pour un clic. | **4 à 6 jours** au total : alignement des variantes, découpes, intégration et contrôles sur toutes les tailles. Prévoir **12–24 images candidates** pour obtenir 6 états validés ; quota Flow et temps de retouche à vérifier, pas de tarif inventé. | **6 images finales**, détail ci-dessous. |

Si le niveau sobre ne permet pas de lire la sélection, la réponse est de corriger les contrastes, la loupe ou ses zones de clic ; monter au niveau riche ne résout pas ce problème. La recette « matière + petit geste + son » suffit à donner une sensation physique sans distraire des joueurs. [S03, S04]

### Images Nano Banana Pro nécessaires, par option

- **Sobre : aucune.** Réutiliser laiton, cire, bois, parchemin et plaques existants ; cadre, coche et sablier en formes simples.
- **Moyen : aucune.** Le reflet bref et l’ombre ne justifient pas trois nouvelles séries d’images.
- **Riche : six fichiers finaux**, dérivés des références existantes : Jouer survolé (reflet local) ; Jouer appuyé (bord intérieur plus sombre) ; Douter survolé (relief de cire éclairé) ; Douter appuyé (creux plus marqué, silhouette conservée) ; Défausser survolé (chant de bois légèrement éclairé) ; Défausser appuyé (ombre intérieure). **Pas de variantes pour chaque carte, chaque plaque, focus, gris ou attente.**

Pour l’option riche : mêmes dimensions en pixels que l’image source correspondante, même silhouette, même cadrage, même transparence et mêmes limites de découpe en neuf zones. Aucun texte, aucune lettre et aucun reflet qui efface le libellé Unity. Comparer les images superposées : un contour qui se déplace fera « sauter » le bouton. La cire appuyée doit donc donner une impression de creux par son éclairage plutôt que changer arbitrairement de forme. Toute découpe/transparence à reprendre entre dans le coût de retouche ; la génération seule ne garantit pas l’alignement.

### Sons nécessaires

**Aucun son n’est présent pour cette passe.** Voici un inventaire de besoins, pas une commande d’achat ou de génération. UX §7 reste la référence pour les événements de partie ; les premières lignes ajoutent les besoins d’interaction à lui proposer. Prévoir un volume d’effets réglable et un arrêt propre des boucles. [S05]

| Événement | Son proposé | Limite et priorité |
|---|---|---|
| Appui Jouer / flèche / Oui | Petit clic de métal mat, **40–90 ms** ; un même son peut servir à ces commandes. | Retour local d’appui, jamais son de pose acceptée. Prioritaire. |
| Appui Douter / début du maintien | Contact sourd de cire, **50–100 ms**. | Une fois au début ; pas un clic chaque image. Prioritaire. |
| Appui Défausser / Non | Petit toc de bois, **50–100 ms**. | Réutilisable, sans gros bruit de marteau. Prioritaire. |
| Sélection / désélection de carte | Frottement sec de papier, **60–120 ms**, variante légèrement différente au retrait. | Un événement par changement réel, pas au simple déplacement du curseur. Prioritaire. |
| Charge Douter / annulation | Frottement discret continu **≤600 ms**, fondu d’arrêt **40 ms** ; annulation possible par simple arrêt. | Boucle facultative ; la jauge doit suffire. |
| Seuil Douter atteint | Petit contact de sceau, **80–120 ms**. | Veut dire « envoyé », jamais « doute juste ». Peut réutiliser le contact de cire. |
| Cinquième carte / refus | Petit toc sourd, **80–140 ms**, accompagné du texte et du repère barré. | Limiter à un son toutes les **300 ms** en cas de clics répétés. Prioritaire. |
| Pose acceptée | Glissement puis contact papier sur bois, **150–250 ms**. | Déclenché par l’acceptation et calé sur l’arrivée au tas ; prévu par UX §7. |
| Retournement / ramassage / défausse | Trois gestes de papier courts et distincts, **100–300 ms**. | Liés aux mouvements prévus dans UX, sans révéler par le son une face privée. |
| Verdict / victoire | Deux signatures reconnaissables pour vérité et mensonge ; son de victoire distinct. | Ni simple opposition rouge/vert ni seule information sonore ; durée à régler dans la passe UX §5/§7. |
| Dix dernières secondes | Alerte brève, **120–200 ms** comme point de départ. | Conserver le chrono visible ; pas de nouvelle cadence de stress ajoutée ici. |
| Survol / focus | Petit frottement ou clic très faible, **30–50 ms**, **facultatif et désactivable**. | Au plus un toutes les **120 ms** ; désactivé pour le balayage des cartes dans l’option sobre. |

Pas de son « succès » à la seule réception du clic. Pas de bruit de marteau sur chaque survol. S’assurer que les alertes, boucles et sons d’interface obéissent au volume réglé ; l’alternative silencieuse garde tous les indices visuels.

### Accessibilité et temps de lecture

Avec **Réduction des animations**, garder les états mais enlever les trajets décoratifs : boutons à taille fixe, appui signalé par ombre/liseré ; pas de pulsation, reflet balayé, rebond, secousse ni zoom caméra. La loupe conserve une carte aussi lisible, avec passage direct à sa pose de lecture ou fondu **≤50 ms**, sans flottement ni bascule. La sélection conserve coche et différence de position. Les cartes acceptées apparaissent à destination sans vol décoratif. La jauge Douter reste continue : c’est une information de progression nécessaire. Ces choix précis sont à essayer avec le propriétaire. [S09]

Vérifier la sélection en niveaux de gris et son coupé. Viser **4,5:1 pour les textes utiles**, au moins **3:1 pour les libellés indisponibles** selon XAG 102 ; mesurer sur la partie de texture offrant le moins de contraste, pas sur sa couleur moyenne [S06]. Un cadre ivoire sur carte blanche nécessite un bord sombre ou une séparation visible. Le petit repère de sélection doit rester identifiable à 720p.

L’aide de commande ou d’indisponibilité peut apparaître après **300 ms** de survol stable, dans la zone d’aide existante, pour éviter son changement à chaque passage ; l’appui et le liseré répondent immédiatement. Aucun indice indispensable ne dépend de ce délai. Les messages à lire reprennent le protocole déjà lié plus haut. Une confirmation reste jusqu’à annulation ou changement de contexte, sous réserve du chrono de partie ; elle ne s’efface pas après un délai arbitraire. [S08, S13]

Le jeu reste chronométré selon RULES. Réduire les mouvements ou utiliser l’alternative au maintien ne suspend pas la table, n’allonge pas un tour et ne demande pas de cliquer pendant une animation. Ne pas introduire de nouvelle limite rapide de double clic. La sélection entièrement au clavier reste une proposition de périmètre à arbitrer, pas une capacité existante. [S08, S13]

### Critères mesurables d’acceptation

Ces vérifications sont à réaliser après une future production ; **elles n’ont pas été exécutées dans cette recherche**. La validation visuelle appartient au propriétaire en Play, pas à une capture isolée.

| Vérification | Critère proposé |
|---|---|
| **Réponse locale** | Au moins **95 %** des survols/appuis commencent visiblement en **≤50 ms** sur le PC cible à 60 images/s ; aucune commande n’attend la fin de son animation pour partir. |
| **Compréhension des états** | Essai exploratoire avec **5 personnes**, dont des débutants : au moins **4/5** distinguent survol, sélection, indisponible et attente en **≤3 s** sur chaque exemple ; personne ne confond jauge pleine et verdict juste. Ce petit essai est un diagnostic, pas une preuve statistique. |
| **Loupe et grandes mains** | Essayer **1, 4, 9, 13, 26 et 40–51 cartes**, puis 52 comme test technique du composant ; toutes les valeurs doivent être inspectables, y compris aux extrémités. Aucune oscillation de cible pendant **2 s** de curseur immobile ; aucune carte impossible à atteindre. Le test technique ne change pas les règles. |
| **Sélection** | Après sortie de la main, les **1 à 4 choix** restent identifiables ; cinquième refusé **20 fois de suite** sans perdre les quatre premiers. Désélection possible à la limite ; aucune suggestion fondée sur la valeur réelle des cartes. |
| **Maintien** | À **550 ms** puis **590 ms**, relâcher : **0 envoi** ; seuil 600 ms atteint : **1 envoi**, jamais une répétition si maintien prolongé de 2 s. Refaire sortie/rentrée, Échap, Alt-Tab, changement de tour et souris + D ; progression visuelle à **±1 image** du temps local de maintien. |
| **Réseau et refus** | Retarder artificiellement la réponse de **300 ms puis 2 s**, accepter/refuser, envoyer une mise à jour sans rapport : pas de double envoi, de faux succès ni de réactivation injustifiée. Sur refus, **0 carte transférée** ; sur acceptation, une seule animation. |
| **Confidentialité et actualité** | Vu depuis un autre siège, **0 face privée visible** pendant la pose ; aucun trajet ancien rejoué après un état plus récent. La présentation n’altère ni chrono ni ordre de résolution. |
| **Disposition A** | À **2/4/6 joueurs**, 1080p et 720p, tester loupe + quatre sélections + message de deux lignes + confirmation, regard neutre puis **−60°, −30°, +30°, +60°** et balayage continu. Aucun recouvrement des valeurs de cartes, cartes révélées, mains utiles ou visages par l’interface ; viser **16 px de marge à 1080p** entre main élargie et rouleau. Si impossible, reprendre la composition avec le propriétaire. |
| **Lisibilité et confort** | Même compréhension en niveaux de gris, son coupé et réduction des animations ; tailles D-135 respectées à 720p ; contraste mesuré sur fonds réels ; aucun mouvement décoratif de caméra pour un clic. |
| **Stabilité et coût de rendu** | **100 alternances** de survol/sortie/appui : retour exact à taille et pose attendues, aucune accumulation de déplacement. Sur RTX 3070, viser un surcoût des seuls effets **≤0,5 ms CPU et ≤0,5 ms GPU par image** par rapport à la même scène sans effets ; mesure dans un build, hors premier chargement. C’est un budget proposé, pas une performance constatée. |
| **Validation** | Présenter côte à côte repos, survol, appui, sélection, indisponible et attente, puis les essayer en vraie partie avec le propriétaire. La fiche de production et ses choix seront validés avant implémentation ; cette recherche ne coche aucune étape de ROADMAP. |

## Sources

Pages effectivement **ouvertes** pendant cette recherche. Les publications datées retenues couvrent **2018–2026** ; les documentations vivantes sont indiquées sans inventer une date de publication. Les pages Microsoft affichent un bandeau d’autorisation, mais leur corps de recommandations était lisible. Les conférences citées le sont à partir de leur notice ou du support ouvert, **pas d’un visionnage intégral prétendu**. Les versions et comportements du code Dubito proviennent de la lecture locale, pas de ces sites.

- **S01 — Kelley Gordon, Nielsen Norman Group**, [Button States: Communicate Interaction](https://www.nngroup.com/articles/button-states-communicate-interaction/), **25 avril 2025**. Distingue états usuels, focus, chargement et sélection ; principes transposés d’interfaces générales au jeu.
- **S02 — Aurora Harley, Nielsen Norman Group**, [Visibility of System Status](https://www.nngroup.com/articles/visibility-system-status/), **3 juin 2018**. Informer du traitement et du résultat ; ne fixe pas de délai réseau pour Dubito.
- **S03 — Mike Salyh, Game Developer**, [6 Mistakes That’ll Drain the “Juice” Out Of Your Game](https://www.gamedeveloper.com/design/6-mistakes-that-ll-drain-the-juice-out-of-your-game), **24 novembre 2020**. Retour de concepteur sur réactivité, petits effets associés et clarté ; pas une mesure expérimentale.
- **S04 — Steph Chow, GDC**, [Immersing a Creative World into a Usable UI](https://www.gdcvault.com/play/1025162/Immersing-a-Creative-World-into), **2018**. Notice ouverte : relation entre univers artistique et usage de l’interface.
- **S05 — Microsoft**, [XAG 103: Additional channels for visual and audio cues](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103), guide vivant. Indices complémentaires et information indépendante de la couleur seule.
- **S06 — Microsoft**, [XAG 102: Contrast](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102), guide vivant. Contraste du texte courant, inactif et sur fond variable.
- **S07 — Unity**, [Input System — Interactions](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/Interactions.html), documentation **1.11.2, 2024**. Phases début/annulation/exécution et progression d’un maintien. Source de principe ; le projet utilise 1.20.1 et possède déjà sa jauge, aucun remplacement de système n’est préconisé.
- **S08 — Microsoft**, [XAG 107: Input](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107), guide vivant. Alternatives aux maintiens, aux gestes exigeants et aux entrées seulement analogiques ; annulation d’une interaction.
- **S09 — Microsoft**, [XAG 117: Visual distractions](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117), guide vivant. Réglages pour mouvements d’interface, clignotements et mouvements de caméra.
- **S10 — JDub et réponses, communauté Steam Balatro**, [New player, what do I even do on this screen?](https://steamcommunity.com/app/2379780/discussions/0/4634862623030125310/), **29–30 novembre 2024**. Témoignage direct : mise en évidence confondue avec sélection ; réponses décrivant les cartes choisies plus hautes.
- **S11 — Mega Crit**, [Slay the Spire — archive officielle, Patch V1.1: The Dealer](https://store.steampowered.com/news/posts/?appids=646570&enddate=1571434733&feed=steam_community_announcements), **1er juillet 2019**, parmi plusieurs annonces de l’archive. Survol agrandi, aperçus, confirmations tactiles et corrections de masquage des ennemis.
- **S12 — Daniel Mullins, PlayStation Blog**, [Psychological horrors stack in devilish deck-builder Inscryption](https://blog.playstation.com/2022/07/07/psychological-horrors-stack-in-devilish-deck-builder-inscryption/), **7 juillet 2022**. Présentation du créateur, sons et retours tactiles propres à la version PlayStation.
- **S13 — Microsoft**, [XAG 116: Time limits](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116), guide vivant. Temps de lecture des interfaces et distinction avec les délais qui constituent une mécanique de jeu.
- **S14 — Blizzard**, [Hearthstone — 26.4 Patch Notes](https://news.blizzard.com/en-us/article/23957168/26-4-patch-notes), **2023**. Mise à jour en temps réel des textes de survol.
- **S15 — Forum officiel Hearthstone**, [Font Size too small on mobile](https://us.forums.blizzard.com/en/hearthstone/t/font-size-too-small-on-mobile/133921), fil **août 2024–juin 2026**. Plaintes de joueurs sur la lecture, dont l’inspection agrandie ; réponse du support le 2 juin 2026. Ne mesure pas la fréquence du problème.
- **S16 — Second Dinner, aide officielle Marvel Snap**, [Grand Arena Known Issues](https://marvelsnap.helpshift.com/hc/en/3-marvel-snap/faq/388-grand-arena-known-issues/?p=all), page vivante, datation relative seulement. Problèmes de couches sur cartes survolées et de clics traversant certains éléments.
- **S17 — Second Dinner**, [Marvel Snap — Patch Notes, Mar 12, 2024](https://marvelsnap.com/patch-notes-mar-12-2024/), **12 mars 2024**. Retour à la préparation du tour sous conditions, nouveaux effets et sons sur certaines cartes.
- **S18 — Daniel Mullins, GDC**, [Sacrifices Were Made: The Inscryption Post-Mortem](https://gdcvault.com/play/1027609/Independent-Games-Summit-Sacrifices-Were), **2022**. Notice ouverte, utilisée seulement pour la cohérence artistique et le contexte de développement.
- **S19 — Riot Games**, [I Can See My Opponent’s Card!](https://support.riotgames.com/en-us/legends-of-runeterra/gameplay/i-can-see-my-opponent-s-card), **16 novembre 2022**. Inspection au survol d’une carte déjà révélée dans Legends of Runeterra.
- **S20 — PokerStars**, [How do I customize my table appearance settings?](https://www.pokerstars.com/help/articles/table-appearance-feature/232136/), aide vivante, date non affichée. Taille/style des cartes et possibilité de désactiver les animations.
- **S21 — Curve Animation**, [Liar’s Bar — page officielle Steam](https://store.steampowered.com/app/3097560/Liars_Bar/), sortie **2 octobre 2024**, page évolutive. Cadre multijoueur à quatre, bluff et présentation en première personne ; pas une spécification de survol.
- **S22 — Max Szlagor, 343 Industries / Microsoft, GDC**, [Halo Wars 2: A UX Postmortem — support PDF](https://media.gdcvault.com/gdc2018/presentations/Szlagor_Max_Halo_Wars_2.pdf), **2018**. Piliers, refontes et compromis de commandes, notamment diapositives finales.
- **S23 — Unity**, [uGUI 2.0 — Transition Options](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-SelectableTransition.html), documentation vivante. Teinte, changement d’image, animation et durée de transition.
- **S24 — Unity**, [Unity 6.3 — Cursor.SetCursor](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cursor.SetCursor.html), documentation vivante. Curseur personnalisé, texture et point actif.
- **S25 — Unity**, [uGUI 2.0 — Outline](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-Outline.html), documentation vivante. Contour d’un composant graphique uGUI, distinct d’un contour de maillage 3D.
- **S26 — Unity**, [Unity 6.3 URP — Render Objects Renderer Feature](https://docs.unity3d.com/6000.3/Documentation/Manual/urp/renderer-features/renderer-feature-render-objects.html), documentation vivante. Filtrage, remplacement de matériau, profondeur et stencil ; possibilité technique, pas effet final prêt à l’emploi.
