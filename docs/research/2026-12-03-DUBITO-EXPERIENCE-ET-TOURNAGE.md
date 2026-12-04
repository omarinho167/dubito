# Dubito, de la première invitation au dernier doute

Étude de conception du 3 décembre 2026. Le propriétaire a choisi l'option B du programme DA.7. Les pistes et les critères ci-dessous sont proposés pour les essais. L'autorité sur les règles reste [RULES](../RULES.md). Le style du tribunal est décrit dans [ASSETS §6–7](../ASSETS.md).

## Ce que le projet doit démontrer

Imagine que tu reçoives une capture dans le groupe de tes amis. Hugo vient de poser ses dernières cartes et annonce « 2 × Q ». Si tu vois immédiatement que c'est à toi de répondre, **ce que tu mets en jeu en doutant** mérite l'espace le plus lisible de l'écran. Le regard d'Hugo donne envie de l'accuser. Le nombre de cartes au milieu donne du poids à la décision. Le verdict fera une deuxième image. Cette distinction permet de choisir ce que chaque capture doit raconter.

Le moteur et les essais réseau existent déjà ([feuille de route](../ROADMAP.md), phases 1–4). Le salon actuel expose le code à partager, l'état prêt et l'attente de l'hôte ([LobbyScreen](../../unity/Assets/Dubito/Presentation/LobbyScreen.cs)). Les boutons et confirmations de table ont déjà leur [panneau](../../unity/Assets/Dubito/Presentation/TableActionPanel.cs). Les [études de lisibilité](2026-12-01-UX-ZONES-ECRAN.md) et de [grandes mains](2026-12-02-MAIN-SELECTION.md) identifient des conflits précis. Mon diagnostic est qu'on a souvent optimisé chaque pièce avant de choisir la scène qui doit les faire travailler ensemble. Aucun essai présenté ici n'établit encore qu'un inconnu comprend la situation ou qu'un groupe a envie de rejouer.

| Personne et moment | Question concrète | Preuve à préparer |
|---|---|---|
| L'ami qui propose le jeu | « Qu'est-ce qu'on va se faire entre nous ? » | Une séquence muette où l'on peut raconter l'accusation et son résultat en une phrase. |
| L'ami qui reçoit l'invitation | « Comment rejoindre les autres et qu'attend-on de moi ? » | Du code reçu jusqu'au premier tour, un premier essai sans aide orale de l'hôte. |
| Le répondant | « Qui vient de parler, qu'est-ce que je risque et où agir ? » | Une capture de décision avec l'annonce, le tas, la main privée et des verbes précis. |
| Celui qui attend son tour | « Qu'est-ce qui est en train de se jouer entre les deux autres ? » | La même situation vue d'un troisième siège, sans panneau de décision personnel. |
| Le groupe après le verdict | « Qui ramasse et qui reprend la main ? On en relance une ? » | Une transition lisible et un parcours de revanche qui garde le groupe réuni. |

## Quelle promesse tester sur Steam ?

**Accroche de travail.** « Tes amis te jurent qu'ils ont posé deux dames. Qui osera dire “je doute” ? » Pour la description courte, tester « Un jeu de cartes et de bluff pour 2 à 6 amis. Au tribunal, même celui qui vient de poser sa dernière carte peut encore se faire prendre. » Le mot *tribunal* pose le décor. La dernière carte explique une tension particulière à Dubito. Ces textes sont des essais internes.

| Référence publique | Ce qu'elle montre | Ce qu'il faut découvrir pour Dubito |
|---|---|---|
| [Liar’s Bar](https://store.steampowered.com/app/3097560/Liars_Bar/) | Une confrontation de bluff autour d'une table et une punition spectaculaire. | Si l'on retire le titre de la capture, la décision de cartes et le tribunal suffisent-ils à identifier notre jeu ? |
| [Cheater’s Table](https://store.steampowered.com/app/3951810/) | Le geste de triche physique donne une raison de surveiller les autres. | Chez nous, un spectateur doit pouvoir soupçonner l'annonce même si les mains adverses restent entièrement cachées de face. |
| [Bogos Binted?](https://store.steampowered.com/app/3588490/) | La présentation fait une large place aux personnages et au jeu entre amis. | Les juges stylisés donnent-ils envie de s'accuser entre amis ou la salle fait-elle attendre une simulation judiciaire sérieuse ? |

**Premier public à rencontrer.** Des groupes francophones qui se retrouvent déjà sur PC. Hypothèse secondaire, les joueurs de cartes qui connaissent le Menteur et ont besoin d'identifier ce que Dubito ajoute. Recruter aussi un ami qui arrive sans connaître la règle. Tester séparément l'envie de proposer le jeu et la capacité à entraîner le reste du groupe. Les chiffres de concurrence du dépôt sont datés et ne permettent de prévoir ni ventes ni prix.

**Premier matériel à préparer après l'étude.** Une capture jouable du dernier doute avec les vrais textes, puis une séquence de 12–15 secondes avec trois temps proposés : dernière pose, hésitation du répondant, verdict et déplacement du tas. Comparer à une seconde accroche où l'on retire un gros tas au prix de son tour. Utiliser le même graphisme et la même durée. Faire regarder sans son avant de révéler le titre. Pour la future page Steam, privilégier la partie réelle dès les premières secondes. Les schémas de ce dossier servent à la conception interne. [Guide vidéo de Valve](https://partner.steamgames.com/doc/store/trailer)

**Canaux et mesures.** Commencer par une invitation privée à des groupes déjà constitués. Quand une page jouable et des captures réelles existent, essayer le même extrait dans deux contextes, communauté de jeux de cartes et groupe de jeux de soirée PC. Demander quelle personne ils inviteraient, puis observer combien invitent réellement quelqu'un, combien de groupes rejoignent la table et combien lancent une revanche. Noter les effectifs bruts, la provenance et le motif d'abandon. Plus tard, des liens UTM distincts permettront de lire les visites attribuables et les ajouts en liste de souhaits parmi les visites suivies. Steam ne peut attribuer toutes les recherches ou ouvertures depuis une autre application. Les invitations Steam Playtest sont une piste pour accueillir des groupes si la phase privée est concluante. [Mesures Steam](https://partner.steamgames.com/doc/marketing/utm_analytics) · [Steam Playtest](https://partner.steamgames.com/doc/features/playtest)

## Comment les menus et les appuis doivent répondre

Chaque ligne est un scénario à essayer sur le parcours. Les durées et gestes déjà décidés sont dans [UX §4–8](../UX.md) et [D-135 à D-142](../DECISIONS.md). Un feedback local reconnaît le geste du joueur. L'effet que toute la table peut voir attend l'acceptation de l'hôte.

| Geste ou événement | Réponse immédiate proposée | Suite, annulation ou échec |
|---|---|---|
| Créer ou rejoindre | Enfoncement bref puis libellé « Création… » ou « Connexion… » au même endroit. Préserver le code saisi. | Succès vers le salon. Si code invalide, plein ou partie commencée, raison près du champ, texte conservé, retour au champ. Steam indisponible expliqué dès l'entrée. |
| Copier / inviter | Après copie, « Code copié » sur le bouton. « Inviter via Steam » annonce l'ouverture de l'overlay. | Au retour, retrouver le salon et son état. Si l'invitation échoue, le code reste accessible. |
| Prêt / lancer | Distinguer « Je suis prêt » de « En attente de l'hôte ». Afficher les places occupées et ce qui empêche le départ à côté de Lancer. | Le changement de pseudo ou de statut conserve la place des boutons. Vérifier arrivée, départ, double clic et retour de l'overlay. |
| Lire les règles / régler les options | Accès depuis le contexte prévu. Montrer l'effet du volume et de la réduction de mouvement sur un exemple court. | Fermer ramène à l'écran d'origine. Si la partie démarre depuis le salon, signaler le changement de contexte. |
| Survoler / sélectionner une carte | La valeur visée devient lisible. Une carte choisie garde un relief distinct après la sortie du curseur. L'annonce en préparation se met à jour. | Second clic retire la sélection. À la cinquième, conserver les quatre et expliquer le refus. Cette préparation reste privée. |
| Jouer / ouvrir le tas | À l'ouverture le sélecteur indique la valeur annoncée. Au clic confirmé, bouton enfoncé, puis attente lisible si nécessaire. | Après accord de l'hôte, le bras adverse pose et l'annonce publique apparaît. Refus ou tour expiré, resynchroniser et montrer la raison avant toute nouvelle saisie. |
| Douter | Jauge locale continue pendant le maintien. Le bouton garde sa position. | Relâchement précoce remet la jauge à zéro. Un seul envoi à la fin du maintien. Le marteau et la révélation suivent l'acceptation. |
| Défausser le tas | Confirmation qui indique le nombre de cartes retirées et le tour passé. Le mot « tas » évite la confusion avec sa main. | Annuler retrouve sa préparation si le même tour continue. Si l'état change entre-temps, fermer la confirmation périmée. |
| Verdict / nouveau tour | Montrer ensemble les cartes contestées et le verdict, puis la destination du tas. Garder les visages visibles autant que le permet le cadrage. | Avec réduction des animations, passer directement à un état lisible. Un événement réseau plus récent reprend la priorité selon UX §1 et RULES §7–8. |
| Dernière pose / résultat / départ | « Dernier doute » doit faire reconnaître une décision encore ouverte. Réserver la célébration pour le résultat confirmé. | Résultat puis revanche ou sortie. Si l'hôte part, message de fin de session et retour au menu. Tester aussi le départ pendant la révélation. |

Au premier essai, faire distinguer « Hugo annonce 2 × Q » de « Je prépare 2 × Q ». Sur la case Défausser, demander ce qui va disparaître **avant** le clic. Ces deux réponses diront davantage qu'une préférence pour un bouton doré. Les principes de stabilité, de contexte et de premier clic sont sourcés dans [l'étude de disposition](2026-12-03-REFONTE-CONCEPTUELLE-UX.md).

## Ce que tu aurais à filmer

**Premier essai proposé, trois gestes seulement.** Une attente assise, une pose face cachée, puis un ramassage. Ces prises éprouvent respectivement la stabilité du personnage, le contact avec la table et les doigts qui passent derrière le paquet. Filmer quand le siège et la hauteur du plateau d'essai sont repérés. Le tournage complet dépend de ce que la caméra retenue laisse effectivement voir.

Poser l'iPhone sur un support fixe à trois quarts, côté main libre, avec une lumière stable. Filmer en paysage à 1080p/30 selon l'essai déjà documenté. Cadrer la personne entière assise, pieds, coudes et mains visibles. Si le plateau cache les jambes ou les poignets, déplacer la caméra avant la prise. Utiliser un petit paquet et marquer le point de contact sur la table. Mesurer hauteur de la chaise et du plateau, garder une photo de l'installation. Paquet en main droite selon D-110. Partir et revenir à la même pose. Laisser une seconde immobile à chaque extrémité. Proposer deux prises de chaque geste, naturelle puis légèrement accentuée. Garder les originaux avec des noms comme `poser_01`. Durées ci-dessous pour l'acteur, à ajuster ensuite au jeu.

| Prise | Direction à l'acteur | Moment à relever et usage |
|---|---|---|
| Pilote 1 · Attente, 6–8 s | Assis, paquet en main droite, avant-bras détendus. Respire, regarde l'interlocuteur, reviens au centre. | Raccord d'une boucle calme. Vérifier siège, pieds et dérive du poignet. |
| Pilote 2 · Poser, 3–4 s | Main libre, prélève une carte, avance-la face cachée, lâche au repère et reviens. | Noter l'image du lâcher. Le jeu place la quantité choisie. Même mouvement public pour toute valeur réelle. |
| Pilote 3 · Ramasser, 4–5 s | Rapproche le tas avec la main libre, joins-le au paquet, retrouve le repos. | Noter premier contact, soulèvement et jonction au paquet. Examiner doigts et traversée de table de face et de profil. |
| Ensuite · Contester | Fixe le poseur, redresse-toi, tends la main libre ou mime une frappe légère au repère. | Début après doute accepté. Vérifier que le marteau est atteignable dans la composition choisie avant d'en capter la version définitive. |
| Ensuite · Écarter le tas | Pousse le paquet central de côté, faces cachées, puis ramène le bras. | Trajet différent du ramassage. Arrêt de la main au bord de table. |
| Ensuite · Réagir au verdict | Deux prises séparées, recul bref du perdant et rire contenu du gagnant du doute. | Après verdict public. Vérifier si le visage animé ou seulement les épaules portent l'émotion sur le juge. |
| Ensuite · Fin de partie | Soulagement puis salut assis, une seule fois après la victoire confirmée. | Comparer au rire d'un simple doute. Si les deux se confondent, garder le salut pour la fin. |

**Répartition.** L'acteur fournit rythme, intention, buste et trajectoires des bras. Le déplacement exact des cartes, le retournement des seules cartes autorisées, les compteurs, le curseur, les jauges et les boutons se pilotent par les états du jeu. Le regard et les expressions servent de référence vidéo à part entière. Avant le verdict, tirer les variantes de jeu d'acteur indépendamment de la vérité des cartes. Les deux vues, privée et adverse, doivent raconter le même événement public.

**Critère avant une séance complète.** Revoir le même clip sur l'armature du juge depuis deux angles, au ralenti puis à vitesse de jeu. Marquer chaque perte du paquet, chaque traversée du plateau et chaque glissement du bassin. Si la main masque le contact, reprendre uniquement la pose avec un angle mieux dégagé. Si le mouvement du corps se lit mais que les doigts restent faux, conserver le corps capturé et reprendre les poses de prise à la main. Le pilote reste à exécuter. Les dépôts décrivent la reconstruction monoculaire et le transfert de mouvement, mais ne démontrent pas ce contact précis sur notre juge. [RGB MoCap](https://github.com/toyxyz/toyxyz_RGBMocap) · [FlowHMR](https://github.com/flowhmr/flowhmr) · [Essai technique déjà conçu pour Dubito](2026-11-29-MOCAP-OPEN-SOURCE.md)

## Trois schémas pour mettre les hypothèses à l'épreuve

[Planche comparative](../review/2026-12-03-compositions/comparaison.png). Même tour ordinaire à quatre dans les trois vues, 32 secondes, Hugo vient d'annoncer deux dames, tas de cinq, main locale de douze et sélection vide. Cet état offre les trois choix stratégiques et permet de tester la confusion entre défausser sa main et retirer le tas. Le dernier doute constitue le deuxième scénario à tester pour la promesse marketing. Les silhouettes, cartes et plaques simplifiées permettent de comparer l'espace. Les gestes, l'éclairage et la typographie définitive restent à éprouver.

| Piste et question | Test où elle risque d'échouer | Si cela arrive |
|---|---|---|
| [A · Au plus près du tas](../review/2026-12-03-compositions/_archive/A.png). Le lien entre déclaration, cartes et poseur aide-t-il à suivre le bluff ? | Tourner la tête quand Hugo et le tas quittent l'écran. Demander qui a annoncé quoi. | Essayer un relais unique dans la zone de décision lorsque l'objet sort du champ. Vérifier le retour sans saut ni doublon. |
| [B · Le pupitre du joueur](../review/2026-12-03-compositions/B.png). Une bande personnelle fixe permet-elle d'agir tout en regardant les autres ? | Six sièges et grande main. Observer si la bande coupe les poignets proches ou attire tous les regards pendant le verdict. | Essayer un pupitre plus bas hors décision et réserver les places des boutons quand il revient. |
| [C · Le dossier latéral](../review/2026-12-03-compositions/_archive/C.png). Regrouper le coup à juger et les réponses améliore-t-il le premier clic ? | À 720p, demander de relier Hugo dans le panneau à sa place et à sa réaction lors du verdict. | Rapprocher le cadrage de l'acteur ou redonner de la largeur à la scène. |

**Ordre de test proposé.** Commencer par B et A, qui opposent deux façons de lire la même déclaration. C sert à vérifier si une personne trouve plus facilement la conséquence d'un bouton quand toute la décision est regroupée. Alterner l'ordre de présentation d'une personne à l'autre.

## Questions encore ouvertes et décisions qu'elles débloquent

| Recherche | Essai et trace à conserver | Décision permise |
|---|---|---|
| Attrait de la promesse | Montrer les deux accroches dans un ordre alterné à 5 personnes. Recueillir leur description spontanée, le moment qu'elles raconteraient et qui elles inviteraient. | Choisir le sujet du premier extrait et le vocabulaire du pitch. |
| Lecture d'une capture | Montrer un seul schéma à la fois, sans légende extérieure. Demander de désigner actif, poseur, annonce et tas, puis où cliquer pour contester. Noter premier clic, hésitation, confusion et temps. | Retenir une disposition candidate si au moins 4/5 comprennent chaque élément. Seuil exploratoire proposé. |
| Regard, densité, mouvement | Pour la candidate, simuler siège à 2/4/6, 40+ cartes, voisin hors champ, révélation de quatre cartes, pseudo long et mode réduit à 720p et 1080p. Noter élément masqué, angle et instant. | Fixer les ancrages, les zones réservées et les conditions du relais hors champ. |
| Arrivée d'un groupe | Deux groupes déjà constitués essaient le code puis la revanche. Observer qui doit expliquer, qui reste bloqué, et à quel écran. | Prioriser l'aide et les messages du salon. |
| Doute et équité | Rejouer deux annonces publiques identiques avec vérités cachées différentes. Comparer ce qui se voit chez les autres avant révélation. | Écarter tout indice déterministe de mensonge et toute fuite de sélection. |
| Tournage | Trois gestes pilotes, relevé des contacts et du temps de retouche par prise. | Choisir cadrage de tournage, gestes réutilisables et liste définitive des prises. |
| Plaisir et rythme | Faire jouer une partie réelle en groupe, noter le premier doute compris, les temps morts et les demandes spontanées de revanche. Demander ensuite quel moment chacun raconterait. | Prioriser les réactions et les écrans à finaliser. Toute question de règle remonte séparément au propriétaire. |

Cette phase livre une hypothèse de positionnement, un plan de tournage, le comportement proposé des commandes et trois supports de comparaison. Les entretiens, le transfert d'une prise sur le juge et les essais de caméra restent les preuves à recueillir avant d'engager les maquettes finales.
