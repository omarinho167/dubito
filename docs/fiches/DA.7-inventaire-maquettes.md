# DA.7 · Catalogue des écrans et des maquettes V1

Ce catalogue sert à préparer les maquettes et à implémenter les écrans. Les règles restent dans [RULES](../RULES.md). La présentation suit [UX](../UX.md), [ASSETS §5–8](../ASSETS.md#5-personnage-jouable-fiche-da6) et les [décisions de conception](../DECISIONS.md#2026-12-03--reprise-de-la-conception-visuelle). La [synthèse du 4 décembre](../research/2026-12-04-SYNTHESE-UX-UI.md#conséquences-retenues-sans-changer-de-décision) donne la base retenue en D-167. Les décisions ultérieures s’appliquent aux états concernés.

## Conventions de lecture et contrôles communs

- **Textes.** Les guillemets donnent les libellés à poser dans Unity ou à composer après Flow pour la revue. Les accolades désignent une donnée, par exemple « {nom} a annoncé {n} × {valeur} ». Accords et pluriels s’adaptent à la donnée. Exemples de valeurs et indices selon [RULES §1](../RULES.md#1-résumé) et D-102. Les choix en attente sont marqués « à valider ».
- **Commandes.** Clic au relâchement sur la cible, sortie avant relâchement pour annuler. Dans les menus, Tab et Maj+Tab déplacent le focus, Espace ou Entrée active la commande focalisée, Échap revient à l’écran d’origine ou ferme le panneau au premier plan. Les confirmations sensibles demandent une sélection explicite du bouton. En partie, Tab maintenu affiche le récapitulatif, Entrée joue et D maintenu doute. La sélection des cartes reste à la souris. Les raccourcis suivent les positions physiques sur AZERTY. Le pupitre les rappelle pendant les trois premiers tours du joueur, puis au survol. « Maintenir » reste sur Douter (D-135). La surcouche reçoit les entrées. Pour le retour aux commandes de table, voir P-22.
- **Réponses.** « Local » veut dire visible tout de suite chez soi. « Hôte » désigne un résultat confirmé par l’arbitre. Pour une commande de jeu envoyée, voir P-10 à P-12. Revalider la préparation si l’état change avant l’envoi. Pour l’ordre de traitement et l’expiration, voir [RULES §8](../RULES.md#8-ordre-de-résolution).
- **Visibilité.** Avant acceptation, le poseur seul voit sa préparation, valeur et nombre sélectionné compris. La jauge de doute et l’attente d’une commande restent privées. Les autres gardent le dernier état public confirmé. Après une pose appliquée, tous voient les dos du coup, le nombre posé dans l’annonce et les comptes actualisés. Chaque siège, hôte compris, utilise le même filtre de présentation pour sa main et les mains adverses. Les faces publiques d’un doute se lisent dans P-13. [RULES §9](../RULES.md#9-information-visible)
- **Révélation.** L’écran commun P-13 et ses verdicts E-23/E-24 remplacent les faces sur la table et le verdict dans le pupitre (D-186). V-09 vérifie quatre faces, V-10 le mouvement réduit. V-24 appartient à l’ancien parcours de départ.
- **Pupitre B.** À la table, la bande publique reste fixe en bas, au-dessus de la main et des actions. À gauche, l’annonce et son auteur. À droite, « À toi de jouer · {s} s » ou « À {nom} de jouer · {s} s ». Les actions sont en bas à droite, à côté de la main. Le tas garde son compte « Tas · {n} cartes » et son état « Ouverture libre » si vide. Les noms et les comptes surplombent les sièges et restent distincts des visages. Le siège actif reçoit une lumière animée, le pupitre le nomme hors champ et le son avertit le joueur qui vient de prendre la main. Regard au clic droit maintenu, sans recadrage ni repère de bord. La révélation utilise P-13. [UX §2–4](../UX.md#2-la-scène), D-149, D-157–158, D-185.
- **Lecture sur capture.** Mesurer à la résolution de revue D-174. Corps utile ≥ 18 px, petits libellés ≥ 20 px, annonce, chrono, commandes et noms ≥ 24 px, indices et badges ×N ≥ 28 px. Contours des commandes ≥ 3:1 contre le pupitre, texte courant viser 4,5:1. Vérifier gris et éclairage de la lampe. Le nom accompagne la couleur, sans symbole de siège (D-166). Appliquer D-175 au repère de siège. Nom sur une ligne tronquée vers 16 caractères, complet au survol et dans Tab, police de secours pour les alphabets non latins. [Synthèse, points 3–5 et 14](../research/2026-12-04-SYNTHESE-UX-UI.md#conséquences-retenues-sans-changer-de-décision).
- **Mouvement et son.** Transition visuelle hors révélation ≤ 1 s. Repères initialement retenus pour l’essai de révélation : environ 2,5 s jusqu’au verdict et 1 s pour le trajet du tas au retour à la table. Si un état plus récent est reçu, raccourcir ou sauter l’effet. « Réduction des animations » retire les déplacements décoratifs et garde jauge, textes et faces lisibles. Dans les deux modes, aucun flash plein écran, au plus trois changements brusques de luminosité par seconde. Sons selon [UX §7](../UX.md#7-son-v1-minimal), lecture complète son coupé. [Synthèse, points 1 et 13](../research/2026-12-04-SYNTHESE-UX-UI.md#conséquences-retenues-sans-changer-de-décision), D-159, D-167, D-186.
- **Messages.** Un seul message à la fois sous la bande publique, côté commandes, avec l’annonce dégagée (D-171). Un niveau plus urgent prime. Les états durables gardent leur emplacement. Pour l’alternance refus et avertissement, voir P-26 (D-192). Sur l’écran commun, le verdict occupe sa propre zone. Un départ remplace l’écran courant par P-27 ou H-02 (N0). [Messages et règles, priorités N0–N4](../research/2026-12-04-MESSAGES-ET-REGLES.md), D-167.

## Écrans et états

**†** signale un écran ou état désormais identifié à part dans le catalogue. Chaque ligne cite les maquettes ou les images clés qui servent à sa revue.

### Lancement et accueil

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| L-01 † | Panneau latéral de l’accueil (E-01) sur le tribunal vide. Titre « Dubito » et bouton « Continuer ». | Clic ou Entrée vers l’accueil, local. Une invitation acceptée ouvre J-02 dès l’initialisation. | [VISION](../VISION.md), D-167 · E-01 |
| L-02 † | Même panneau et même titre que L-01. Un état « Chargement… » sans pourcentage prend la place du bouton. | L’initialisation mène au titre ou à l’invitation. En cas d’indisponibilité Steam, accueil avec C-01. | D-167 · E-02 |
| L-03 † | Après le salon, « Installation à la table… » puis distribution visible. | L’hôte a confirmé le lancement. Le client attend sa vue avant de montrer sa main. Une perte de l’hôte remplace l’attente par H-02. Revanche directe en F-04. | [RULES §3](../RULES.md#3-mise-en-place), D-156 · E-03 |
| A-01 | « Créer une partie », « Rejoindre », « Règles », « Options », « Quitter ». | Créer amorce J-03. Rejoindre ouvre J-01. Règles et Options reviennent ici. Quitter ouvre A-02. Steam indisponible explique l’accès bloqué aux actions réseau. | [UX §6](../UX.md#6-écrans-hors-partie), D-107 · E-04 |
| A-02 † | « Quitter Dubito ? », « Quitter le jeu », « Annuler ». | Confirmation explicite ferme le jeu. Annuler ou Échap revient à A-01. | [UX §6](../UX.md#6-écrans-hors-partie) · E-05 |

### Rejoindre, connexion et erreurs

Une invitation Steam acceptée mène directement à J-02, jeu ouvert ou fermé. L’overlay est celui de Steam. Il ne suspend pas la table. La présence riche se lit chez les amis, par exemple « Au salon de {nom} ({n}/{max}) », « En partie · {n} joueurs », « Résultats · revanche possible ». La V1 ne déclare pas de multijoueur local à Steam. [D-66, D-167](../DECISIONS.md), [Parcours multijoueur](../research/2026-12-04-PARCOURS-MULTIJOUEUR.md).

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| J-01 | Panneau latéral de l’accueil (E-06). Titre « Rejoindre une partie », champ « Code du salon », aide « Saisis ou colle le code numérique reçu. », boutons « Rejoindre » et « Retour ». | Clic pour placer le curseur, saisie clavier ou Ctrl+V. Clic ou Entrée dans le champ lance J-02. Champ vide, « Saisis un code. » Format invalide, « Le code du salon contient uniquement des chiffres. Vérifie le code reçu. » Retour ou Échap vers l’accueil. | D-66, D-167 · E-06 |
| J-02 | Panneau de J-01 en attente (E-07). « Connexion au salon… » et « Annuler » remplacent le formulaire. Variante « Invitation de {nom} » si Steam fournit le nom. | Retour local immédiat, attente Steam et hôte jusqu’au délai maximal de 15 s (D-170, à vérifier en essai). Annuler ou Échap écarte aussi une réponse tardive, puis retourne au champ avec le code ou à l’accueil depuis une invitation directe. Acceptation vers S-02. Refus C-02 à C-06. | [RULES §7](../RULES.md#7-départ-dun-joueur), D-167 · E-07, V-12 |
| J-03 † | « Création du salon… », « Annuler ». | Même logique d’attente bornée et d’annulation. Le salon s’ouvre seulement après création confirmée. Refus C-01 ou C-06. | [UX §6](../UX.md#6-écrans-hors-partie), D-167 · V-13 |
| J-04 † | Invitation Steam reçue alors qu’on est déjà dans un salon ou une partie. Réutiliser la confirmation de départ du contexte. Titre « Quitter ta table pour rejoindre {nom} ? », conséquence de S-04, P-23 ou H-01 selon le rôle, boutons « Rejoindre {nom} » et « Rester ». | « Rester » ou Échap ignore l’invitation. « Rejoindre » applique le départ, puis ouvre J-02. Le chrono continue pendant la question. Une révélation ferme la confirmation selon P-13. | [RULES §7](../RULES.md#7-départ-dun-joueur), [Parcours multijoueur](../research/2026-12-04-PARCOURS-MULTIJOUEUR.md), D-167, D-191 · E-13, E-30 ou E-34 |
| C-01 | « Steam n’est pas lancé. Ouvre Steam, puis réessaie. » Si connexion Steam perdue avant le salon, « Connexion à Steam indisponible. Vérifie que Steam est en ligne, puis réessaie. » | « Réessayer » relance la connexion ou création à la demande. « Retour » ou Échap revient au point de départ. Règles et Options restent accessibles depuis A-01. | [UX §6](../UX.md#6-écrans-hors-partie) · E-08 |
| C-02 | « Ce code ne correspond à aucun salon ouvert. Vérifie le code reçu. » Invitation expirée, « Cette invitation a expiré. Demande une nouvelle invitation ou le code du salon. » | Erreur près de l’entrée. Champ conservé, focus rendu à la saisie ou « Saisir un code » depuis l’invitation. « Retour » ou Échap quitte. | D-167 · E-09 |
| C-03 | « Le salon est plein. Demande une nouvelle invitation quand une place se libère. » | « Réessayer », « Retour ». Le code reste saisi depuis J-01. L’hôte valide la capacité. | [UX §6](../UX.md#6-écrans-hors-partie), D-167 · V-14 |
| C-04 | « La partie a déjà commencé. Demande à tes amis de t’inviter après la partie. » | « Retour » et Échap. Code conservé si présent. | [RULES §7](../RULES.md#7-départ-dun-joueur), D-167 · V-15 |
| C-05 † | « Le salon a été fermé. Demande un nouveau code à l’hôte. » Version incompatible, « Les versions de Dubito sont différentes. Vérifiez tous les deux les mises à jour dans Steam, puis réessaie. » | « Retour » ou Échap. Le client reprend le flux de connexion, sans rouvrir le salon fermé. | [UX §6](../UX.md#6-écrans-hors-partie), D-167 · K-05 |
| C-06 † | « La connexion a pris trop de temps. Vérifie ta connexion, puis réessaie. » Échec de création, « Impossible de créer le salon. Vérifie ta connexion à Steam, puis réessaie. » | « Réessayer » ou correction du code conservé. « Retour » ou Échap annule. Ignore toute réponse d’une tentative annulée ou expirée. | D-167 · E-10, K-05 |
| C-07 † | Près de l’invitation, « L’overlay Steam est indisponible. Partage le code à la place. » | Le salon reste utilisable. « Copier le code » donne la solution immédiate. Échap ferme l’éventuel panneau Steam avant de revenir au salon. | D-66, D-167 · V-16 |

### Salon, règles et options

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| S-01 | « Salon de {nom} », « {n}/{max} joueurs », « Hôte », état « Prêt » ou « Pas prêt » des invités, « Place libre », « Durée du chrono », « Places max », « Lancer la partie ». | Hôte seul modifie les réglages et lance. États bloqués expliqués par « Il faut au moins 2 joueurs. », « En attente de {nom}. » ou « Il y a déjà {n} joueurs dans le salon. » Retour local à l’appui, réglage, liste et lancement confirmés par l’hôte. En attente, « Lancement… ». Si les conditions changent, le salon se rafraîchit avec la raison. | [UX §6](../UX.md#6-écrans-hors-partie), [RULES §5](../RULES.md#5-chrono-et-inactivité), D-63, D-164 · E-11, V-17 |
| S-02 | Même liste et réglages en lecture. « Prêt », puis « Annuler mon prêt » et « En attente de l’hôte » quand tous les invités sont prêts. Quand il en manque, « En attente de {nom} ». | Clic ou clavier bascule la demande. « Envoi… » si l’attente se voit, statut confirmé au retour de l’hôte. À l’arrivée ou au départ d’un ami, liste synchronisée. Si lancement, L-03. « Règles » revient à ce salon s’il existe encore. | [UX §6](../UX.md#6-écrans-hors-partie), D-63, D-160, D-164 · E-12, V-18 |
| S-03 † | Bloc commun au salon. « Inviter (Steam) », « Code du salon », « Copier le code », « Masquer le code », puis « Afficher le code ». Confirmation « Code copié » au même endroit. | Clic ou clavier. Masquer et copier sont locaux, y compris si le code est masqué. Inviter ouvre Steam ou C-07. « Impossible de copier le code. » si le presse-papiers échoue. | D-66, D-167 · E-11, V-16, K-04 |
| S-04 † | « Quitter le salon », « Annuler ». Invité « Quitter le salon de {nom} ? » Hôte « Quitter ferme le salon pour les autres joueurs. » | Confirmation, retour à l’accueil. Échap ferme la confirmation. Si le salon se ferme pendant l’attente ou la consultation des règles, C-05 prend le relais. | [UX §6](../UX.md#6-écrans-hors-partie) · E-13 |
| R-01 | « Règles de Dubito », « Le but », « Poser », « Douter », « Défausser le tas », « Le dernier doute », « Retour ». Sous « Le but », « Vide ta main et survis au dernier doute. » Pour Poser, « Hugo pose deux cartes face cachée et annonce 2 × Q. » Pour Douter, « Léa doute. Un 7 apparaît. Verdict : MENSONGE. Hugo ramasse le tas. » Pour Défausser, « Léa retire le tas face cachée. Le joueur suivant ouvre. » Pour Le dernier doute, « Hugo n’a plus de cartes. Léa doute, et Hugo a dit vrai. Hugo gagne. » Chaque illustration présente un exemple autonome. | Une page, consultation et retour local par bouton ou Échap à A-01 ou S-01/S-02. Faire relire chaque exemple contre RULES §1, §4 et §6. | [UX §6.3](../UX.md#6-écrans-hors-partie), D-28, D-102, D-108, D-160 · E-14 |
| O-01 | Panneau d’options E-15, dans l’habillage de l’accueil ou celui du menu Échap en partie. Titre « Options », curseurs « Volume » et « Sensibilité de la souris », cases « Réduction des animations » et « Masquer le code du salon », bouton « Retour ». Aide sous le réglage de mouvement, « Garde les cartes révélées, les textes et la jauge. » | Clic sur curseurs ou flèches quand focalisés, cases au clic ou Espace. Effet local immédiat. Retour au panneau d’origine avec les valeurs conservées. Les réglages de partie de l’hôte restent au salon. | [UX §6, §8](../UX.md#6-écrans-hors-partie), D-159, D-167 · E-15, K-04 |

### Partie à la table

Les trois images du premier lot partagent un exemple à quatre. La bande indique « Hugo a annoncé 2 × Q », le tas contient 7 cartes, et la main privée de Camille en contient 6. Reprendre le cadrage de la [capture Unity à quatre joueurs](../../art/style/_planches/ux-captures/vue-4-joueurs.png) (D-173) et appliquer les corrections propres aux trois états. Les comptes publics de référence sont Hugo 10, Léa 13 et Sam 12, avec 4 cartes déjà retirées du jeu. Les maquettes changent le chrono seulement si l’état est différent.

Le répondant est défini dans [RULES §2](../RULES.md#2-vocabulaire). L’accusé est l’auteur du coup contesté. À la table, un témoin conserve sa propre main au premier plan. La matrice de [RULES §4](../RULES.md#4-le-tour) commande la disponibilité des actions. Les refus utilisent P-12 et les interruptions P-27 ou H-02. Les exemples prennent Hugo comme auteur du coup et Camille comme répondante, sauf indication contraire.

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| P-01 | Tous voient le tas vide, « Ouverture libre » et l’actif. Lui seul voit « Choisis 1 à 4 cartes », le sélecteur « Valeur à annoncer » et le nombre choisi. | Clic sur valeur et carte, Entrée ou « Jouer » si préparation valide. Échap ferme d’abord le sélecteur ou annule la sélection. Sur Douter et Défausser, expliquer que le tas est vide. Voir P-07 pour la publication de la pose. | [RULES §4.1](../RULES.md#41-jouer), [RULES §9](../RULES.md#9-information-visible), [UX §4](../UX.md#4-interactions-souris--clavier), D-135 · E-16, V-01 |
| P-02 | Ton tour, annonce publique « Hugo a annoncé 2 × Q », « Choisis 1 à 4 cartes ». | Souris pour préparer. Douter et Défausser selon RULES §4, même sans carte choisie. Jouer grisé explique « Choisis au moins une carte. » | [UX §3–4](../UX.md#3-actions-possibles), D-135, D-149 · E-17 |
| P-03 | Sélection privée « Ton annonce en préparation · 2 × Q ». Les cartes choisies se soulèvent, s’inclinent, sont éclairées et projettent une ombre. Groupe survolé seul ouvert, badge « ×{n} », emprise stable de la main. La carte ne bouge pas sous le curseur pendant le clic. Le regroupement est automatique. | Clic ajoute ou retire. Clic sur badge prend ou retire le groupe si la sélection résultante tient. À quatre, retirer avant d’ajouter. Aucun ajout partiel. Échap efface la sélection. Jouer ou Entrée envoie P-10. | [UX §4](../UX.md#4-interactions-souris--clavier), D-140–141, D-150 · E-18, V-02, V-03, K-03 |
| P-04 | Tour d’un autre. Bande publique fixe, main privée au repos, actif nommé même hors champ. | Regarder ou ouvrir Tab et Échap. Les actions de jeu sont éteintes, « Ce n’est pas ton tour » au survol. L’état hôte rend les commandes quand le tour arrive. | [RULES §4](../RULES.md#4-le-tour), [UX §2–3](../UX.md#2-la-scène), D-157–158 · E-19, V-04 |
| P-05 | « Douter » et « Maintenir », jauge ivoire à mi-course, privée. Annonce et préparation restent distinctes. | Maintenir au clic ou D. Relâcher avant le seuil, sortir de la cible à la souris, perdre le focus de la fenêtre ou perdre l’éligibilité vide la jauge. Au seuil, une demande part et P-10 s’applique. Le tas attend l’hôte. | [RULES §4.2, §8](../RULES.md#42-douter), [UX §4](../UX.md#4-interactions-souris--clavier), D-151, D-167 · E-20, K-02, T-04 |
| P-06 | « Retirer les {n} cartes du tas et passer ton tour ? », « Retirer les cartes », « Annuler ». | Confirmation au relâchement sur le bouton choisi, y compris via Espace après focus explicite. Aucun choix par défaut. Entrée et les clics des 250 premières ms sont sans effet. Annuler ou Échap rend la préparation. Si le tour expire, fermer et suivre l’hôte. | [RULES §4.3](../RULES.md#43-défausser), [UX §4](../UX.md#4-interactions-souris--clavier), D-167 · E-21 |
| P-07 † | Préparation privée jusqu’à l’acceptation, selon les conventions. Après une pose appliquée, tous voient le coup décalé de dos, « {nom} a annoncé {n} × {valeur} », les comptes et le prochain actif. Le répondant voit ses commandes. | L’accord de l’hôte déclenche le trajet de la main du poseur vers le tas. Les autres voient le geste de dos. Au dernier doute, Jouer mène à P-20. Les cartes du répondant restent dans sa main. | [RULES §4.1](../RULES.md#41-jouer), [RULES §6](../RULES.md#6-victoire), [RULES §9](../RULES.md#9-information-visible), D-167 · T-01 à T-03, T-17 |
| P-08 † | N1 privé. « Tu peux choisir jusqu’à 4 cartes. Retire une carte pour en ajouter une autre. » | Clic individuel ou groupe qui dépasserait la limite, refus local immédiat. La préparation existante reste. Un retrait ou Échap permet de reprendre. | [UX §4](../UX.md#4-interactions-souris--clavier), D-141, D-167 · V-05, K-03 |
| P-09 † | Ton tour sans coup doutable. Quand la fenêtre se ferme, retirer le décalage du dernier coup qui signalait l’éligibilité. Si le tas reste en place, garder le compte et l’annonce publics. Douter est grisé, avec « Ce coup ne peut plus être contesté. » au survol. | Jouer et Défausser suivent l’état confirmé. Vérifier le retour du même répondant en duel (C-DOU-12) et le passage au siège suivant à six (C-DOU-09). Voir P-25. | [RULES §2](../RULES.md#2-vocabulaire), [RULES §5](../RULES.md#5-chrono-et-inactivité), [RULES §8](../RULES.md#8-ordre-de-résolution), [CASES DOU](../CASES.md#douter-dou), D-167 · V-06 |
| P-10 | Attente privée. Après 150 ms, « Jouer… », « Doute envoyé » ou « Défausse envoyée ». Après 1 s, « Réponse de l’hôte attendue… ». | Un appui donne un retour local immédiat et l’envoi bloque les trois commandes. Échap ou l’overlay ne rétracte pas la demande. Les autres gardent le dernier état confirmé. | [RULES §8](../RULES.md#8-ordre-de-résolution), D-138, D-167 · E-22, K-01, K-02 |
| P-11 † | Attente prolongée, « Synchronisation de la table… » vers 5 s. | Demander l’état courant. Rendre les commandes d’après cet état, sans renvoyer automatiquement l’action. Si la connexion à l’hôte est perdue, H-02. | [RULES §8](../RULES.md#8-ordre-de-résolution), D-167 · V-07 |
| P-12 | Refus N1. « Ton tour est terminé. », « Ce coup ne peut plus être contesté. », « La table a changé. Vérifie la dernière annonce. » ou « Révélation en cours. » selon le motif. | Afficher l’état resynchronisé avant de rendre les commandes. Si la fenêtre s’est fermée, retirer le repère selon P-09. Après un saut, éprouver les deux cadrages de V-08. Si l’avertissement d’inactivité est présent, appliquer P-26. | [RULES §8](../RULES.md#8-ordre-de-résolution), D-167, D-192 · V-08, K-01 |
| P-13 † | Après accord de l’hôte, interface plein écran commune sur fond de tribunal assombri. « Camille doute de Hugo », annonce d’origine, compte du tas, « Chrono en pause » et « Révélation en cours… ». Les cartes publiques du dernier coup sont agrandies et se retournent une par une. | L’ouverture ferme le menu Échap et toute confirmation ouverte (D-191). Le douteur, l’accusé et les témoins voient le même écran, verdict compris. Les mains privées et les actions de table restent derrière. Voir P-28 pour la sortie ordinaire et P-29 pour une interruption. | [RULES §4.2](../RULES.md#42-douter), [RULES §9](../RULES.md#9-information-visible), [UX §5](../UX.md#5-moments-clés), D-186 · T-06 à T-09 |
| P-14 | Dans l’écran P-13, « MENSONGE » et « Hugo ramasse les 7 cartes » dans le cas ordinaire. « Valeur différente » près de la carte fautive, avec forme visible. Exemple 2 × Q, seules Q♠ et 7♥ apparaissent. | Tout le monde lit les mêmes noms et le même verdict. Pour la reprise, P-16. Au dernier doute, P-20. En cas de départ, P-29. | [RULES §4.2](../RULES.md#42-douter), [RULES §9](../RULES.md#9-information-visible), D-186 · E-23, V-09, T-09 |
| P-15 | Dans l’écran P-13, « VÉRITÉ » et « Camille ramasse les 7 cartes » dans le cas ordinaire. Exemple Q♠ et Q♦. Voir V-10 pour le mode réduit. | Verdict commun. Pour la reprise, P-16. Au dernier doute, P-20. En cas de départ, P-29. | [RULES §4.2](../RULES.md#42-douter), [RULES §6](../RULES.md#6-victoire), D-159, D-186 · E-24, V-10 |
| P-16 | Au verdict plein écran, « {nom} ramasse les {n} cartes » et « Chrono en pause ». Au retour à la table, paquet de dos en trajet, tas vide et « Ouverture libre ». | Dès la reprise, afficher l’actif et le chrono confirmés par l’hôte. Seul le destinataire voit les nouvelles faces dans sa main groupée. Les autres voient son paquet de dos et le compte mis à jour. | [RULES §4.2](../RULES.md#42-douter), [RULES §5](../RULES.md#5-chrono-et-inactivité), [RULES §9](../RULES.md#9-information-visible), D-150, D-161 · V-11, T-10 à T-12 |
| P-17 | Défausse acceptée, N3. « {nom} a défaussé le tas. » Le tas sort sur le côté, compte à jour, « Ouverture libre » pour la reprise. | Effet public et ouverture après confirmation hôte. Aucun retour en arrière. Échap est utile à la confirmation P-06, avant envoi. | [RULES §4.3, §9](../RULES.md#43-défausser), [UX §5](../UX.md#5-moments-clés) · E-25, T-13 à T-15 |
| P-18 | N2, dernier doute côté répondant. « Hugo n’a plus de cartes ! À toi de répondre. », « Jouer confirme sa victoire. », « Défausse indisponible : dernier doute. » | Jouer par clic ou Entrée après préparation, ou maintien de Douter. Échap annule seulement ce qui est préparé. Issue hôte en P-20. | [RULES §6](../RULES.md#6-victoire), D-147, D-149 · E-26 |
| P-19 † | N2, dernier doute côté accusé « Tu n’as plus de cartes ! Camille peut douter… » avec main vide. Témoin « Hugo n’a plus de cartes ! Camille peut douter… » avec sa propre main. | Observer et regarder. Tab récapitule la table, Échap ouvre son menu. Pas de commande de table pour ces sièges. Le changement de verdict se lit en P-20. | [RULES §6, §9](../RULES.md#6-victoire), D-158 · V-19, V-20 |
| P-20 | Issue du dernier doute. « Victoire de Hugo confirmée » ou « Victoire de Hugo annulée ». Si un doute a été accepté, le texte se lit sous les faces dans P-13. | Une victoire confirmée mène à F-01/F-02, directement après Jouer ou après l’expiration qui la confirme. Pour C-CHR-09, afficher le résultat de victoire, y compris si le répondant menacé d’exclusion est l’hôte (D-190). Une annulation reprend par P-16. Si un joueur part avant la résolution, P-27 ou H-02. | [RULES §5](../RULES.md#5-chrono-et-inactivité), [RULES §6](../RULES.md#6-victoire), [RULES §7](../RULES.md#7-départ-dun-joueur), [C-CHR-09](../CASES.md#chrono-et-inactivité-chr) · E-27, T-16 à T-18 |
| P-21 | « Table », « Ordre du tour », « Cartes en main », noms complets, compte, actif « En train de jouer ». | Tab maintenu affiche, relâcher ferme. Échap ferme la couche au premier plan. Affichage public seulement, compte et ordre suivent l’hôte. | [UX §4](../UX.md#4-interactions-souris--clavier), [RULES §9](../RULES.md#9-information-visible), D-161, D-167 · E-28 |
| P-22 † | Menu Échap centré sur l’écran. Un voile sombre couvre la scène et le pupitre derrière le panneau. « Partie en cours », « Reprendre », « Options », « Quitter la partie ». Le tour continue et son chrono reste lisible dans le pupitre. | Échap ferme d’abord la couche ou annule la sélection avant d’ouvrir le menu sur un écran de table libre. Retour d’Options à ce menu. Quitter vers P-23 ou H-01. À la fermeture, afficher le dernier état reçu. Rétablir seulement les commandes et la préparation encore valides. Une révélation ferme le menu selon P-13. Une interruption ouvre P-27 ou H-02. | [UX §4, §6](../UX.md#4-interactions-souris--clavier), D-183, D-191 · E-29 |
| P-23 † | Confirmation côté invité. « Ton départ arrêtera la partie pour tout le monde. », « Quitter la partie », « Annuler ». | Clic ou clavier sur la commande explicite. Échap annule. Le joueur revient à l’accueil et les restants reçoivent P-27. Une révélation ferme la confirmation selon P-13. | [RULES §7](../RULES.md#7-départ-dun-joueur), D-189, D-191 · E-30 pour le panneau |
| P-24 † | N4, changement de tour et seuil des 10 dernières secondes. « À toi de jouer », chrono « 10 s » puis décompte au même endroit. Au verdict plein écran, « Chrono en pause ». | Son au joueur concerné, texte et contraste suffisants sans son. Reprendre le décompte à la table selon P-16 et [RULES §4.2](../RULES.md#42-douter). À l’expiration, suivre P-25. | [RULES §5](../RULES.md#5-chrono-et-inactivité), [UX §7](../UX.md#7-son-v1-minimal), D-167 · V-22 |
| P-25 † | N3 « Temps écoulé : tour de {nom} sauté ». À la fermeture de la fenêtre de doute, retirer le repère du dernier coup selon P-09. Garder la bande publique. | Après confirmation de l’hôte, afficher le siège actif suivant à six ou le même répondant s’il redevient actif en duel. V-08 vérifie que le repère reste absent dans les deux cas. Fin sur victoire en P-20 selon RULES §5 (D-190), exclusion en P-27 ou H-02. | [RULES §5](../RULES.md#5-chrono-et-inactivité), [CASES C-DOU-09 et C-DOU-12](../CASES.md#douter-dou), [UX §5](../UX.md#5-moments-clés), D-158 · K-06 |
| P-26 † | N1 persistant, privé au début du prochain tour. « Ton tour précédent a été sauté. Encore un et tu seras exclu. » | Clignotement de la barre des tâches si la fenêtre est en arrière-plan. Le texte reste jusqu’à la première action confirmée ou à la fin de partie. Un refus le remplace 2 s, puis l’avertissement revient s’il s’applique toujours. | [RULES §5](../RULES.md#5-chrono-et-inactivité), D-162, D-192 · V-23, K-06 |
| P-27 † | Départ d’un invité, N0. Chaque siège restant, hôte compris, voit un seul écran « Partie interrompue », sans vainqueur. Afficher « {nom} a quitté la partie. », « {nom} a été déconnecté. » ou « {nom} a été exclu pour inactivité. » | Réutiliser F-01/F-02 pour les commandes, avec revanche entre restants selon F-03 ou retour au salon par l’hôte. Cet écran remplace la table et l’éventuel écran commun. Pour le départ de l’hôte ou le motif affiché au joueur exclu, voir H-02. | [RULES §7](../RULES.md#7-départ-dun-joueur), [C-DEC-11](../CASES.md#déconnexion-dec), D-189 · F-01/F-02 et E-35 pour la cause, K-06 |
| P-28 † | Écran commun P-13, de la révélation au verdict. V-10 présente le mouvement réduit. | À l’arrivée de la révélation, la fermeture des surcouches suit P-13. À la sortie, afficher l’état confirmé le plus récent, par P-16 ou P-20. Raccourcir une animation dépassée. Les menus et confirmations fermés ne se rouvrent pas automatiquement. | [UX §5](../UX.md#5-moments-clés), [UX §8](../UX.md#8-accessibilité-base-v1), D-159, D-186, D-191 · V-10, T-09 |
| P-29 † | Départ pendant la révélation. Dès que l’arrêt est confirmé, l’écran de fin P-27 ou H-02 prend la place du plein écran. | Le chrono en pause appartient à la révélation et au verdict ordinaire. Ici, passer à la cause d’interruption sans afficher de verdict ni animer le tas. Le retour à la table avec actif et chrono confirmés correspond au parcours ordinaire P-16. | [RULES §7](../RULES.md#7-départ-dun-joueur), [C-DEC-04](../CASES.md#déconnexion-dec), D-189 · E-35 pour la cause, K-06 |

### Résultat, revanche et fin de session

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| F-01 | Résultat côté hôte, « Tu as gagné ! » ou « {nom} a gagné ! ». En cas d’interruption, motif P-27. « Revanche », « Retour au salon », « Quitter ». | Demander la revanche (F-03), retourner au salon pour régler la prochaine partie ou quitter. Pour les invités, l’écran suit l’état de session confirmé. | [RULES §6](../RULES.md#6-victoire), [UX §5](../UX.md#5-moments-clés), D-156, D-189 · E-31 |
| F-02 | Résultat côté invité, même gagnant ou même motif P-27. « Revanche », « En attente de l’hôte », « Quitter ». Après accord, « Revanche demandée ». | Un second clic retire la demande jusqu’au lancement (D-172). Si l’hôte retourne au salon, S-02. Si l’hôte ferme la session, H-02. Si l’invité quitte, accueil. À la relance, un invité sans demande active revient à l’accueil avec « La revanche a commencé sans toi. » (D-193). | [UX §5](../UX.md#5-moments-clés), D-156, D-172, D-193 · E-32 |
| F-03 † | Revanche côté hôte. « Revanche demandée », « En attente de réponse » ou « Parti » à côté du nom. « Lancer la revanche » et, si nécessaire, « Il faut au moins 2 joueurs pour relancer. » « Retour au salon » permet d’inviter de nouveaux joueurs (D-172). | L’hôte relance directement dès deux joueurs pour la revanche (D-156). Si un retrait de demande fait repasser sous deux avant l’accord de l’hôte, rester au résultat, mettre à jour la liste et griser le lancement (D-194). | D-156, D-167, D-172, D-194 · E-33, V-25 |
| F-04 † | « La revanche commence… », puis même tribunal avec nouvelle distribution. | Transition après accord de l’hôte. Voir F-02 pour les invités sans demande et F-03 si le seuil retombe avant l’accord. Les anciennes cartes disparaissent avant la réception de la nouvelle vue privée. Si la session est perdue, H-02. | [RULES §3](../RULES.md#3-mise-en-place), D-156 · V-26 |
| H-01 † | Confirmation côté hôte. « Quitter arrête la partie pour les {n} autres joueurs. », « Quitter la partie », « Annuler ». | Clic ou clavier sur le bouton explicite. Échap annule. Après confirmation, menu de l’hôte et H-02 chez les invités. Si une révélation s’ouvre avant la confirmation, P-13 ferme la question. | [RULES §7](../RULES.md#7-départ-dun-joueur), [UX §6](../UX.md#6-écrans-hors-partie), D-155, D-191 · E-34 |
| H-02 | « Partie interrompue », N0. Si l’hôte part, chaque invité restant voit la cause « {nom}, l’hôte, a quitté la partie. », « La connexion à {nom}, l’hôte, a été perdue. » ou « {nom}, l’hôte, a été exclu pour inactivité. » Le joueur exclu voit « Tu as été exclu pour inactivité. » Après un résultat, « L’hôte a fermé la session. » | Le panneau remplace l’écran courant. Afficher la cause jusqu’au clic ou à la validation clavier de « Retour au menu ». L’hôte qui quitte revient au menu directement. | [RULES §7](../RULES.md#7-départ-dun-joueur), [UX §6](../UX.md#6-écrans-hors-partie), D-155, D-189 · E-35, V-27, K-06 |

### Matrice des retours et des effets

Voir les [11 états de bouton dans Actions et feedback, point 9](../research/2026-12-04-ACTIONS-ET-FEEDBACK.md#conséquences-pour-dubito). K-01 couvre le focus et l’annulation de l’appui. K-02 couvre le maintien. K-06 couvre l’expiration et les écrans de fin. À l’expiration, fermer la confirmation périmée, vider la jauge et garder la bande publique (D-158). Suivre P-25 si la table reprend, P-20 pour une victoire ou P-27/H-02 pour une exclusion. Les temps d’attente et les refus se lisent dans P-10 à P-12.

## Maquettes à produire

Chaque ligne décrit un écran, un état, une matière ou un instant à couvrir. Les entrées peuvent partager un gabarit, une planche ou une référence existante selon l’[ordre de production](#ordre-de-production). Composer les vrais textes et les faces de cartes dans le gabarit. Appliquer les mesures communes et les textes des états associés. Les entrées, les chronos et les réponses réseau se vérifient en Play.

### Écrans

| ID | Type | État et référence visuelle | À lire et critère d’acceptation | D-163 |
|---|---|---|---|---|
| E-01 | écran | L-01 · [U-menu](../../art/style/ui/U-menu.png) | « Dubito » et « Continuer » identifiables d’emblée. Tribunal vide. | référence |
| E-02 | écran | L-02 · E-01 | « Chargement… » lisible sans commande factice. | référence |
| E-03 | écran | L-03 · [01-tour-normal](../../art/style/ui/da7/01-tour-normal.png) | « Installation à la table… » et placement à quatre. Aucune face avant remise de la vue privée. | référence |
| E-04 | écran | A-01 · [U-menu-2](../../art/style/ui/U-menu-2.png) | Cinq libellés exacts et « Rejoindre » inclut le chemin du code. Pas d’entrée hors V1. | référence |
| E-05 | écran | A-02 · [U-menu](../../art/style/ui/U-menu.png) | « Quitter le jeu » et « Annuler » distincts, conséquence évidente. | référence |
| E-06 | écran | J-01 · [U-menu](../../art/style/ui/U-menu.png) | « Code du salon », champ et focus lisibles. Coller et revenir sont repérables. | référence |
| E-07 | écran | J-02 · E-06 | « Connexion au salon… » et « Annuler » visibles ensemble. | référence |
| E-08 | écran | C-01 · [U-menu-2](../../art/style/ui/U-menu-2.png) | Message Steam complet et action « Réessayer ». Accès aux Règles et Options compréhensible. | référence |
| E-09 | écran | C-02 · E-06 | Code numérique conservé, message sous le champ et focus de reprise. Le champ accepte l’identifiant Steam complet. | référence |
| E-10 | écran | C-06 · E-07 | Le texte du délai expiré remplace l’attente et « Réessayer » est net. | référence |
| E-11 | écran | S-01/S-03 · [U-salon](../../art/style/ui/U-salon.png) | Hôte identifiable, réglages, Prêt des invités, code copiable et lancement. Aucun bouton Prêt hôte. | référence |
| E-12 | écran | S-02 · [U-salon-2](../../art/style/ui/U-salon-2.png) | « Annuler mon prêt » et « En attente de l’hôte » lisibles. Réglages discernables en lecture. | référence |
| E-13 | écran | S-04 · E-11 | Conséquence de fermeture par l’hôte et bouton « Annuler » identifiables. | référence |
| E-14 | écran | R-01 · [U-regles](../../art/style/ui/U-regles.png) | Une page, quatre illustrations et le but. Titres exacts et exemples J/Q/K. Contenu relu contre RULES. | référence |
| E-15 | écran | O-01 · [U-menu](../../art/style/ui/U-menu.png) | Deux curseurs, deux cases et leurs valeurs. « Réduction des animations » lisible. | référence |
| E-16 | écran | P-01 · [B sans sélection](../review/2026-12-03-tour-normal-b/0-choisies.png) | « Ouverture libre », sélecteur fermé, commandes éteintes au bon endroit, tas vide. | référence |
| E-17 | écran | P-02 · [B sans sélection](../review/2026-12-03-tour-normal-b/0-choisies.png) | « Choisis 1 à 4 cartes » et « Hugo a annoncé 2 × Q » séparés. Douter et Défausser reconnaissables. | référence |
| E-18 | écran | P-03 · [01-tour-normal](../../art/style/ui/da7/01-tour-normal.png) et [B sélection](../review/2026-12-03-tour-normal-b/2-choisies.png) | Décliner E-20 sur 01. Deux cartes nettement levées, Q comprise, sans marque. Aucun libellé parasite. | référence |
| E-19 | écran | P-04 · [01-tour-normal](../../art/style/ui/da7/01-tour-normal.png) | À quatre, bande publique au même endroit et actif nommé. Mains adverses de dos. | référence |
| E-20 | écran | P-05 · [05-doute-maintien](../../art/style/ui/da7/05-doute-maintien.png) pour le pupitre, capture Unity pour la scène (D-173) | Retouche D-151. Contours ≥ 3:1. Jauge ivoire lisible à mi-course. Trois matières préservées, jauge privée et tas de dos. | référence |
| E-21 | écran | P-06 · [Confirmation Unity](../../art/style/_planches/2026-12-02-defausser-confirmation.png) et E-18 | « Retirer les 7 cartes du tas et passer ton tour ? » lisible. Aucun choix présélectionné, annonce dégagée. | référence |
| E-22 | écran | P-10 · E-20 | « Réponse de l’hôte attendue… », commandes bloquées, aucun geste public anticipé. | référence |
| E-23 | écran | P-14 · [Verdict Mensonge plein écran](../../art/style/ui/da7/revue-interface/E-23-verdict-mensonge.png) | Q♠ et 7♥ au centre, 7♥ repéré. « MENSONGE » et destination du tas lisibles sous les cartes. | référence |
| E-24 | écran | P-15 · [Verdict Vérité plein écran](../../art/style/ui/da7/revue-interface/E-24-verdict-verite.png) | Q♠ et Q♦ au centre. « VÉRITÉ » et « Camille ramasse les 7 cartes » sont communs aux sièges. Le verdict se lit aussi sans couleur. | référence |
| E-25 | écran | P-17 · E-21 | « Camille a défaussé le tas. » et reprise publique. Aucun indice sur les cartes retirées. | référence |
| E-26 | écran | P-18 · [Dernier doute B](../review/2026-12-03-dernier-doute/B.png) | Répondant, auteur à zéro, conséquence de Jouer lisible, Douter saillant, Défausse éteinte. | référence |
| E-27 | écran | P-20 · E-23 pour le verdict, E-26 pour l’état précédent | « Victoire de Hugo annulée » sous le verdict dans l’écran commun. Le trajet du tas intervient au retour à la table (P-16). | référence |
| E-28 | écran | P-21 · E-19 | Six noms, un nom long en entier et un non latin lisibles, comptes et ordre sans historique. | référence |
| E-29 | écran | P-22 · [Menu Échap corrigé](../../art/style/ui/da7/lot3-v2/E-29-menu-echap.png) | Menu centré et voile sombre. Les trois commandes du P-22 et le chrono restent lisibles. | référence |
| E-30 | écran | P-23 · E-29 | Conséquence pour l’invité et deux commandes explicites. | référence |
| E-31 | écran | F-01 · [U-fin-partie](../../art/style/ui/U-fin-partie.png) | Un gagnant nommé, « Revanche », « Retour au salon », « Quitter ». Aucun classement. | référence |
| E-32 | écran | F-02 · [U-fin-partie-2](../../art/style/ui/U-fin-partie-2.png) | Gagnant ou motif P-27, demande de revanche et attente de l’hôte lisibles. | référence |
| E-33 | écran | F-03 · E-31 et E-32 | L’hôte identifie les joueurs prêts à la revanche et « Lancer la revanche ». Le parcours ne repasse pas par un salon. | référence |
| E-34 | écran | H-01 · E-29 | « Quitter arrête la partie pour les 3 autres joueurs. » domine le panneau. Annuler repérable. | référence |
| E-35 | écran | H-02 · E-34 et [U-menu](../../art/style/ui/U-menu.png) | « Partie interrompue », cause et « Retour au menu ». Aucune annonce gagnante, même avec la table en fond. | référence |

### Variantes qui changent la lecture

| ID | Type | État et référence visuelle | À lire et critère d’acceptation | D-163 |
|---|---|---|---|---|
| V-01 | variante | P-01 · E-16 | Sélecteur ouvert, A à K et focus visible. Tas et annonce dégagés. | référence |
| V-02 | variante | P-03 · E-18 et [Main 2–4–6](../../art/style/_planches/2026-12-02-main-regroupee-2-4-6.png) | Duel, 40 cartes, un seul groupe ouvert en bord gauche. Visage adverse et indice lisibles. | référence |
| V-03 | variante | P-03 · V-02 | 51 cartes en duel, groupe en bord droit et quatre cartes choisies. Les 13 valeurs et badges tiennent sans masquer Jouer. | référence |
| V-04 | variante | P-04 · E-19 et [Vue à six](../../art/style/_planches/ux-captures/vue-6-joueurs.png) | Actif hors champ à six, nommé dans le pupitre. Nom long tronqué, complet au survol. Aucun repère de bord. | référence |
| V-05 | variante | P-08 · E-18 | Quatre cartes choisies restent levées, refus privé de la cinquième, message dégagé de l’annonce. | référence |
| V-06 | variante | P-09 · E-17 | Annonce maintenue, coup non détaché, raison d’indisponibilité Douter lisible. | référence |
| V-07 | variante | P-11 · E-22 | « Synchronisation de la table… » visible sans cacher la dernière annonce. | référence |
| V-08 | variante | P-09/P-12/P-25 · [Refus de tour terminé](../../art/style/ui/da7/lot4-v2/V-08-tour-termine.png) et [vue à six](../../art/style/_planches/ux-captures/vue-6-joueurs.png) | À six, le siège suivant devient actif après le saut (C-DOU-09). En duel, le même répondant redevient actif (C-DOU-12). Dans les deux vues, l’annonce reste et le dernier coup perd son décalage. Un doute tardif affiche le motif de P-12. | référence |
| V-09 | variante | P-14 · [Essai plein écran à quatre cartes](../../art/style/ui/da7/revue-interface/V-09-essai-plein-ecran-quatre-cartes.jpg), [ancien essai sur la table](../../art/style/ui/da7/lot4-v2/V-09-temoin-quatre-faces.png) | Le gabarit E-23 remplace les quatre faces sur la table et le verdict dans le pupitre. Même composition depuis tous les sièges. L’essai donne la disposition des quatre cartes. Pour l’état cible, utiliser une annonce cohérente « 4 × Q ». | référence |
| V-10 | variante | P-15/P-28 · E-24, [ancien essai sur la table](../../art/style/ui/da7/lot4-v2/V-10-verite-mouvement-reduit.png) | E-24 remplace les faces apparues sur la table et « VÉRITÉ » dans le pupitre. En mode réduit, les grandes faces apparaissent ensemble. Le verdict et la destination se lisent sous les cartes, avec le chrono en pause. | référence |
| V-11 | variante | P-16 · E-24 pour le verdict, [ramassage vers soi](../../art/style/ui/da7/lot5-v2/V-11-ramassage-vers-soi.png) pour le trajet | « Chrono en pause » dans E-24 seulement. Au retour, le douteur destinataire voit le trajet vers sa main et ses groupes mis à jour. Les autres voient des dos. Actif et chrono selon P-16. | référence |
| V-12 | variante | J-02 · E-07 | Invitation Steam acceptée jeu fermé. L’arrivée montre « Invitation de Hugo » et « Annuler » sans saisie de code. | référence |
| V-13 | variante | J-03 · E-07 | « Création du salon… » distingue l’hébergement de la connexion. | référence |
| V-14 | variante | C-03 · E-09 | Salon plein, action claire et code conservé. | référence |
| V-15 | variante | C-04 · E-09 | Partie déjà commencée, message distinct du salon plein et retour visible. | référence |
| V-16 | variante | C-07/S-03 · E-11 | Overlay indisponible, code masqué mais copiable. Le retour « Code copié » ne dévoile rien. | référence |
| V-17 | variante | S-01 · E-11 | Six places occupées, noms longs, lancement bloqué pour un invité non prêt. Raison et réglages lisibles. | référence |
| V-18 | variante | S-02 · E-12 | Demande Prêt en vol, état précédent encore affiché et bouton en attente. La place qui attend se lit même sans couleur. | référence |
| V-19 | variante | P-19 · E-26 | Vue accusé, main vide et répondant nommé. Ses commandes de jeu sont éteintes. | référence |
| V-20 | variante | P-19 · E-26 | Vue témoin, une petite main privée, aucun indice sur les dernières cartes d’Hugo. | référence |
| V-21 | variante | [Ancienne victoire après départ](../../art/style/ui/da7/lot5-v2/V-21-victoire-confirmee-apres-depart.png) | Hors V1 (D-189). Si le poseur part, voir P-27 ou H-02. | essai |
| V-22 | variante | P-24 · E-18 | « 10 s » saillant dans le chrono fixe, sans seconde bannière. Lisible son coupé. | référence |
| V-23 | variante | P-26 · E-17 | Avertissement privé, entier sur deux lignes si nécessaire, sans masquer le pupitre. | référence |
| V-24 | variante | [Ancien retrait après départ](../../art/style/ui/da7/lot5-v2/V-24-tas-retire-apres-depart.png) | Hors V1 (D-189). Dans le doute ordinaire, P-13 et E-23/E-24 remplacent les faces sur la table et les textes d’issue dans le pupitre (D-186). Le chrono reste en pause au verdict. La reprise ordinaire suit P-16. Le départ relève de P-29. | essai |
| V-25 | variante | F-03 · E-33 | Hôte seul à demander la revanche après un départ, seuil expliqué. « Retour au salon » reste lisible. | référence |
| V-26 | variante | F-04 · E-03 et E-33 | Le tribunal reste en place. « La revanche commence… » avant nouvelle vue, sans carte de la partie précédente. | référence |
| V-27 | variante | H-02 · E-35 | Exclusion et perte de connexion éprouvées en production avec le même panneau. Image de l’exclusion, cause entière et retour clair. | référence |

### Planches de matières et d’éléments détourables

Un échantillon ou élément isolé par ligne. Reprendre la matière ou l’asset du projet quand il passe les contrôles ci-dessous. Pour une nouvelle source Flow, demander une vue de face, un éclairage uniforme et un cadrage isolé, sans texte, ombre portée ni dégradé du fond. Fond vert pur pour les sujets sans vert ni reflet, gris neutre pour le laiton, l’ivoire et les surfaces vernies. Détourage par script, masque géométrique si nécessaire, contrôle des bords sur fond clair et sombre. Exploration 1K, export retenu 2K et vérification du grain à taille de jeu. Formes, contours et états reconstruits par script et dans Unity. [Méthode DA et éléments IA](../research/2026-12-04-DA-UI-ET-ELEMENTS-IA.md), D-163.

| ID | Type | Élément et référence visuelle | Critère d’acceptation | D-163 |
|---|---|---|---|---|
| M-01 | planche matière | Parchemin mat de Jouer · E-20 | Vert. Fibres faibles, plage centrale uniforme pour le texte foncé. | asset |
| M-02 | planche matière | Noyer teinté · E-20 | Gris. Grain discret, aucun cadre généré, bords sans frange. | asset |
| M-03 | planche matière | Bordeaux de Douter · E-20 | Vert. Surface mate, jauge ivoire détachable en gris. | asset |
| M-04 | planche matière | Laiton patiné · E-20 | Gris. Matière plane, sans reflet vert ni rendu chromé. | asset |
| M-05 | planche matière | Cire bordeaux plane · [Sceau existant](../../art/ui/sceau/apercu-sur-bois.png) | Vert. Texture régulière sans empreinte, espace utilisable sous texte. | asset |
| M-06 | planche matière | Ivoire de jauge · E-20 | Gris. Teinte uniforme, pas de rail ou de forme de jauge. Contraste au test sur M-03. | asset |
| M-07 | planche matière | Sceau isolé · [Sceau existant](../../art/ui/sceau/sceau-cire-20261201155446-1.jpg) | Vert. Cire de face, centre vierge, bord détourable, aucun libellé. | asset |
| M-08 | planche matière | Petit ornement de laiton · E-20 | Gris. Un motif discret de coin, sans texte ni cadre entier, lisible à taille réelle. | asset |

### Planches de composants

| ID | Type | État et référence visuelle | À lire et critère d’acceptation | D-163 |
|---|---|---|---|---|
| K-01 | planche composants (référence) | Boutons et attente · E-20, E-22 et K-04 pour le focus de menu | Comparer les 11 états à position constante. Focus distinct du survol, avec le double cadre du point 9. Sortir de la cible avant le relâchement annule l’appui. Après envoi, voir P-10/P-12. Pour l’expiration, K-06. | référence |
| K-02 | planche composants (référence) | Douter · E-20, E-22 et V-08 | Montrer le repos, le maintien, l’annulation de P-05 et l’envoi. Relâchement avant le seuil, sortie de cible ou perte du focus ramènent la jauge à zéro. Si le tour expire, appliquer K-06. | référence |
| K-03 | planche composants (référence) | Cartes et ×N · [Sélection C](../../art/ui/selection/C-sans-marque-20261202135134-1.jpg) et V-02 | Repos, survol, levée et limite. Indices et badges contrôlés. Aucun signe ajouté aux cartes sélectionnées. | référence |
| K-04 | planche composants (référence) | Formulaire et salon · E-11 puis E-15 | Focus, saisie, copie, masquage, prêts, curseurs, cases, confirmation. Formes et textes sans ambiguïté. | référence |
| K-05 | planche composants (référence) | Connexion · E-09 et E-10 | Erreurs invalidité, expiration, version, salon fermé et délai. Cause et moyen de reprendre sont lisibles. | référence |
| K-06 | planche composants (référence) | Messages N0 à N4 · V-08, V-23 et E-35 | Un exemple par niveau. À l’expiration, la confirmation et la jauge disparaissent, la bande publique reste (D-158). Montrer le refus puis le retour de l’avertissement selon P-26. Un départ se lit sur l’écran de fin P-27 ou H-02. | référence |

### Storyboards des gestes publics

Chaque ligne décrit un instant clé. Assembler les étapes manquantes à partir des gabarits indiqués. À la table, garder la caméra assise et la disposition B. Les gestes publics suivent l’état confirmé par l’hôte. Un départ remplace la séquence par P-27 ou H-02. [RULES §7](../RULES.md#7-départ-dun-joueur)

| ID | Type | Geste et référence visuelle | Instant et critère d’acceptation | D-163 |
|---|---|---|---|---|
| T-01 | storyboard | Pose 1/3 · E-18 | Avant accord, sélection locale levée. Le tas et les comptes publics gardent leur état. | référence |
| T-02 | storyboard | Pose 2/3 · [E-18 côté poseur](../../art/style/ui/da7/lot1-v2/E-18-tour-normal.png), [E-19 côté répondant et témoins](../../art/style/ui/da7/lot2-v2/E-19-tour-adverse.png) | Après accord, animer le départ de la sélection du poseur vers le tas. Pour le répondant et les témoins, cadrer le même trajet depuis la main adverse, cartes de dos. | référence |
| T-03 | storyboard | Pose 3/3 · [E-17 côté répondant](../../art/style/ui/da7/lot2-v2/E-17-tour-sans-selection.png), E-19 côté poseur et témoins | Garder le coup de dos décalé, l’annonce, les comptes et le nouvel actif publics. Afficher les commandes du répondant dans E-17. Le poseur voit sa main réduite et chaque témoin garde sa propre main. | référence |
| T-04 | storyboard | Doute 1/3 · E-20 | Douteur seul, jauge à mi-course. Une sortie avant seuil ne lance aucun geste public. | référence |
| T-05 | storyboard | Doute 2/3 · E-22 | Le douteur a envoyé. Carte encore de dos et chrono qui suit l’état hôte. | référence |
| T-06 | storyboard | Doute 3/3 · [Cadre de révélation](../../art/style/ui/da7/revue-interface/P-13-revelation.png), au premier instant avec les deux cartes de dos | À l’acceptation, même en-tête pour Camille (douteuse), Hugo (accusé) et les témoins. « Camille doute de Hugo », annonce fixe, « Chrono en pause ». Fermer les surcouches selon P-13. | référence |
| T-07 | storyboard | Révélation 1/3 · [Révélation plein écran](../../art/style/ui/da7/revue-interface/P-13-revelation.png) | Première face dévoilée. La seconde carte du coup reste de dos. Même image chez Camille, Hugo et les témoins. | référence |
| T-08 | storyboard | Révélation 2/3 · [Cadre Mensonge](../../art/style/ui/da7/revue-interface/E-23-verdict-mensonge.png), avant l’apparition du cartouche et du repère de faute | Deuxième face lisible à côté de la première, annonce et chrono en pause. Le douteur, le destinataire du tas et les témoins voient les mêmes faces. | référence |
| T-09 | storyboard | Révélation 3/3 · E-23 | « MENSONGE », faute localisable par forme et texte, route du tas compréhensible. Variante vérité E-24. | référence |
| T-10 | storyboard | Ramassage 1/3 · E-23 | Verdict et destinataire encore lisibles juste avant le trajet. | référence |
| T-11 | storyboard | Ramassage 2/3 · [V-11 pour le trajet vers soi](../../art/style/ui/da7/lot5-v2/V-11-ramassage-vers-soi.png), [E-19 pour le cadrage d’un autre siège](../../art/style/ui/da7/lot2-v2/E-19-tour-adverse.png) | Retour à la table selon P-16. Dans l’exemple Mensonge, Hugo voit les dos arriver vers lui. Camille et les témoins voient le paquet de dos aller vers Hugo. Prendre le trajet de V-11 et le chrono de l’état repris. | référence |
| T-12 | storyboard | Ramassage 3/3 · [E-16 côté actif](../../art/style/ui/da7/lot2-v2/E-16-ouverture.png), E-19 côté destinataire et témoins, V-11 pour la main groupée | Paquet arrivé, comptes à jour. Hugo voit les nouvelles faces dans sa main. Camille et les témoins voient ses dos et son compte. Camille voit « À toi de jouer » et « Ouverture libre ». Hugo et les témoins voient Camille nommée dans le pupitre. | référence |
| T-13 | storyboard | Défausse 1/3 · E-21 | Confirmation locale sur sept cartes, annonce et nombre lisibles. | référence |
| T-14 | storyboard | Défausse 2/3 · E-25 | Accord reçu. Tas entier en trajet latéral, toutes les cartes de dos. | référence |
| T-15 | storyboard | Défausse 3/3 · E-25 | Tas retiré, « Ouverture libre » et nom du prochain joueur. | référence |
| T-16 | storyboard | Victoire 1/3 · E-26 côté répondant, V-19/V-20 côté accusé et témoin | Dernier doute, main à zéro chez Hugo et Camille nommée. Si un joueur part, aller à P-27 ou H-02. | référence |
| T-17 | storyboard | Victoire 2/3 · E-26 vers E-31/E-32 | Camille confirme Jouer. Hugo gagne et les cartes de Camille restent dans sa main. Le trajet T-02 appartient aux poses appliquées. Pour la confirmation par expiration, voir P-20 (D-190). | référence |
| T-18 | storyboard | Fin 3/3 · E-31/E-32 pour le résultat, E-35 pour le panneau de cause | Sur victoire, un gagnant nommé. Sur départ, afficher la cause dans P-27 avec les commandes de fin prévues, ou H-02 avec retour au menu si l’hôte part. | référence |

## Tri de l’existant

Les images sont classées sur leur usage en DA.7. « Garder comme référence » peut viser une partie précise de l’image, comme la lumière ou la matière. « À refaire » désigne la maquette de remplacement, l’ancienne restant consultable pendant la comparaison. Tri validé (D-169) : les images obsolètes sont rangées dans un dossier `_archive/` à côté de leur dossier d’origine, liens mis à jour. Conserver les sources des maquettes à refaire près de leur dossier de revue.


### `art/style/_planches/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [2026-11-30-cartes-objets.png](../../art/style/_planches/2026-11-30-cartes-objets.png) | garder comme référence | E-14, E-23 et K-03. Les faces J/Q/K et le dos au sceau forment la référence cartes D-112. |
| [2026-12-01-ecran-partie-disposition-a.png](../../art/style/_planches/_archive/2026-12-01-ecran-partie-disposition-a.png) | obsolète | Disposition A et annonce au tas, remplacées par le pupitre de D-149/D-158. |
| [2026-12-01-ecran-partie-unity.png](../../art/style/_planches/_archive/2026-12-01-ecran-partie-unity.png) | obsolète | Bulle et ancien panneau, D-133 et D-149. |
| [2026-12-01-vues-2-4-6.png](../../art/style/_planches/2026-12-01-vues-2-4-6.png) | garder comme référence | V-02, V-04 et E-28. Écart de cadrage 2, 4 et 6, hors ancien pupitre. |
| [2026-12-01-zones-01-diagnostic.png](../../art/style/_planches/_archive/2026-12-01-zones-01-diagnostic.png) | obsolète | Diagnostic de l’ancien affichage distribué, D-149/D-158. |
| [2026-12-01-zones-02-ouverture-attente.png](../../art/style/_planches/_archive/2026-12-01-zones-02-ouverture-attente.png) | obsolète | Bande publique absente hors tour sur cette étude, D-158. |
| [2026-12-01-zones-03-2-4-6-joueurs.png](../../art/style/_planches/2026-12-01-zones-03-2-4-6-joueurs.png) | garder comme référence | V-04. Occupation du champ à six, hors anciens repères d’interface. |
| [2026-12-01-zones-04-a-recommande.png](../../art/style/_planches/_archive/2026-12-01-zones-04-a-recommande.png) | obsolète | Message et actions séparés de la bande, D-149/D-158. |
| [2026-12-01-zones-05-b-message-gauche.png](../../art/style/_planches/_archive/2026-12-01-zones-05-b-message-gauche.png) | obsolète | Message en bas à gauche et actions isolées, D-149. |
| [2026-12-01-zones-06-c-message-actions.png](../../art/style/_planches/_archive/2026-12-01-zones-06-c-message-actions.png) | obsolète | Message plaqué sur la zone d’action de l’ancien pupitre, D-149. |
| [2026-12-01-zones-07-a-six-joueurs.png](../../art/style/_planches/2026-12-01-zones-07-a-six-joueurs.png) | garder comme référence | V-04. Les sièges latéraux coupés aident à contrôler le regard libre, D-157. |
| [2026-12-02-defausser-confirmation.png](../../art/style/_planches/2026-12-02-defausser-confirmation.png) | à refaire | E-21. Remplacer « Oui / Non » par les commandes de conséquence et donner sa place au pupitre B. |
| [2026-12-02-loupe-main.png](../../art/style/_planches/2026-12-02-loupe-main.png) | garder comme référence | K-03. Effet loupe et indices, à appliquer au seul groupe survolé. |
| [2026-12-02-main-2-joueurs.png](../../art/style/_planches/2026-12-02-main-2-joueurs.png) | à refaire | V-02/V-03. Passer de l’éventail du duel aux groupes D-150. |
| [2026-12-02-main-regroupee-2-4-6.png](../../art/style/_planches/2026-12-02-main-regroupee-2-4-6.png) | garder comme référence | V-02/V-04. Emprise de la main groupée à 2, 4 et 6. |
| [2026-12-02-main-regroupee-finale.png](../../art/style/_planches/2026-12-02-main-regroupee-finale.png) | garder comme référence | V-03/K-03. Groupes et variations d’échelle, hors pupitre ancien. |
| [2026-12-02-main-regroupee-options.png](../../art/style/_planches/2026-12-02-main-regroupee-options.png) | garder comme référence | K-03. Retenir la taille de l’option C, D-142. |
| [2026-12-02-retours-interaction.png](../../art/style/_planches/2026-12-02-retours-interaction.png) | garder comme référence | K-01/K-02. Survol et appui sobres, sélection sans contour d’après D-140. |

### `art/style/_planches/ux-captures/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [ouverture.png](../../art/style/_planches/ux-captures/ouverture.png) | à refaire | E-16/V-01. Refaire l’ouverture avec la bande et le sélecteur intégré. |
| [ton-tour-hotseat.png](../../art/style/_planches/ux-captures/ton-tour-hotseat.png) | à refaire | E-17. Refaire le tour sur le pupitre B, avec textes réseau. |
| [tour-autre.png](../../art/style/_planches/ux-captures/tour-autre.png) | à refaire | E-19. Bande publique et nom de l’actif fixes. |
| [vue-2-joueurs.png](../../art/style/_planches/ux-captures/vue-2-joueurs.png) | garder comme référence | V-02. Composition du duel, hors éventail et ancien pupitre. |
| [vue-4-joueurs.png](../../art/style/_planches/ux-captures/vue-4-joueurs.png) | garder comme référence | E-19. Disposition des sièges à quatre, hors ancien affichage. |
| [vue-6-joueurs.png](../../art/style/_planches/ux-captures/vue-6-joueurs.png) | garder comme référence | V-04. Voisins aux bords du champ à six, D-157. |

### `art/style/ui/da7/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [01-tour-normal.png](../../art/style/ui/da7/01-tour-normal.png) | à refaire | E-18. Q plus levée, libellé parasite retiré et finition de 05 déclinée. |
| [05-doute-maintien.png](../../art/style/ui/da7/05-doute-maintien.png) | à refaire | E-20. Source maîtresse des trois matières, retouche D-151 sur les contours. |
| [06-verdict-mensonge.png](../../art/style/ui/da7/06-verdict-mensonge.png) | référence historique | E-23 donne le verdict et la carte fautive dans l’écran commun de D-186. |

### `art/style/ui/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [U-fin-partie-2.png](../../art/style/ui/U-fin-partie-2.png) | à refaire | E-32. Résultat invité et état d’attente selon D-156. |
| [U-fin-partie.png](../../art/style/ui/U-fin-partie.png) | à refaire | E-31. Gagnant et retour au salon visibles, revanche directe D-156. |
| [U-hud-v1.png](../../art/style/ui/_archive/U-hud-v1.png) | obsolète | Bannière haute, annonce « DAME » et panneau dispersé, D-102 et D-149. |
| [U-menu-2.png](../../art/style/ui/U-menu-2.png) | garder comme référence | E-04/E-08. Menu posé devant le tribunal, libellés de DA.7 à composer. |
| [U-menu.png](../../art/style/ui/U-menu.png) | garder comme référence | E-01/E-02/E-06. Vue d’ensemble du tribunal vide et hiérarchie du titre. |
| [U-option-A.png](../../art/style/ui/_archive/U-option-A.png) | obsolète | Option d’étiquettes sur la table avec actions isolées, D-149. |
| [U-option-B.png](../../art/style/ui/_archive/U-option-B.png) | obsolète | Registre de table latéral et valeur de manche en haut, D-149 et D-158. |
| [U-option-C.png](../../art/style/ui/_archive/U-option-C.png) | obsolète | Bulle d’annonce près du joueur, D-133. |
| [U-planche-ecrans.png](../../art/style/ui/U-planche-ecrans.png) | garder comme référence | E-04/E-11/E-14/E-31 pour la cohérence des menus uniquement. Les vues de table suivent D-149. |
| [U-regles.png](../../art/style/ui/U-regles.png) | à refaire | E-14. Garder les quatre illustrations, refaire les textes depuis RULES et les indices J/Q/K. |
| [U-revelation-2.png](../../art/style/ui/U-revelation-2.png) | référence historique | E-24 montre l’écran commun choisi en D-186. |
| [U-revelation.png](../../art/style/ui/U-revelation.png) | référence historique | E-23 montre le verdict sous les grandes cartes dans l’écran commun de D-186. |
| [U-salon-2.png](../../art/style/ui/U-salon-2.png) | garder comme référence | E-12/V-17. Liste et réglages lisibles. Ajouter le code et appliquer D-63. |
| [U-salon.png](../../art/style/ui/U-salon.png) | garder comme référence | E-11. Rôle d’audience, hiérarchie de la liste et des réglages. |
| [U-ton-tour-2.png](../../art/style/ui/U-ton-tour-2.png) | à refaire | E-18. Passer au pupitre B et à la sélection sans marque. |
| [U-ton-tour-ref.png](../../art/style/ui/U-ton-tour-ref.png) | garder comme référence | E-18/E-19. Perspective et étiquettes hautes seulement, hors annonce au tas et anciens boutons. |
| [U-ton-tour.png](../../art/style/ui/U-ton-tour.png) | à refaire | E-17. Remplacer rouleau et valeur en double par la bande B. |
| [U-tour-autre.png](../../art/style/ui/_archive/U-tour-autre.png) | obsolète | Bulle supprimée par D-133, annonce redistribuée dans le pupitre D-158. |
| [U-victoire-attente.png](../../art/style/ui/U-victoire-attente.png) | à refaire | E-26/V-19. Mettre l’attente de victoire dans le pupitre B. |
| [U-zones-v1.png](../../art/style/ui/_archive/U-zones-v1.png) | obsolète | Répartition ancienne des zones de table, D-149/D-158. |

### `art/ui/elements/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [banniere-20261201162157-1.jpg](../../art/ui/elements/banniere-20261201162157-1.jpg) | garder comme référence | M-01. Grain parchemin utile, le rouleau entier reste une référence selon D-163. |
| [bouton-defausser-20261201162705-1.jpg](../../art/ui/elements/bouton-defausser-20261201162705-1.jpg) | garder comme référence | M-02/E-20. Noyer du bouton, forme refaite selon D-163. |
| [bouton-douter-20261201162548-1.jpg](../../art/ui/elements/bouton-douter-20261201162548-1.jpg) | garder comme référence | M-03. Teinte bordeaux de la plaque, bord du bouton selon D-151. |
| [bouton-jouer-20261201162424-1.jpg](../../art/ui/elements/_archive/bouton-jouer-20261201162424-1.jpg) | obsolète | Jouer en laiton au lieu de parchemin, D-151. |
| [bulle-20261201162935-1.jpg](../../art/ui/elements/_archive/bulle-20261201162935-1.jpg) | obsolète | Bulle d’annonce supprimée par D-133. |
| [panneau-20261201162310-1.jpg](../../art/ui/elements/panneau-20261201162310-1.jpg) | garder comme référence | M-02/M-04. Bois et laiton du cadre comme références de matière, D-163. |
| [planche-decoupe.png](../../art/ui/elements/planche-decoupe.png) | à refaire | M-01 à M-08/K-01. Ancienne planche découpée en boutons entiers. Refaire en matières et références selon D-163. |
| [planche-elements.png](../../art/ui/elements/planche-elements.png) | à refaire | K-01/K-04. Refaire la planche avec le pupitre et les rôles d’éléments de D-163. |
| [plaque-nom-20261201162820-1.jpg](../../art/ui/elements/plaque-nom-20261201162820-1.jpg) | garder comme référence | K-04. Référence de finition de plaque, forme et états dans Unity. |

### `art/ui/elements/ref/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [banniere.png](../../art/ui/elements/ref/_archive/banniere.png) | obsolète | Rouleau « À toi de jouer » en plus du pupitre fixe, D-149/D-158. |
| [bulle.png](../../art/ui/elements/ref/_archive/bulle.png) | obsolète | Bulle supprimée, D-133, et « Dame » à la place de Q, D-102. |
| [defausser.png](../../art/ui/elements/ref/defausser.png) | garder comme référence | E-20. Détail du liseré bois et laiton à harmoniser selon D-151. |
| [douter.png](../../art/ui/elements/ref/_archive/douter.png) | obsolète | Douter en sceau complet à la place de la plaque, D-151. |
| [etiquette.png](../../art/ui/elements/ref/_archive/etiquette.png) | obsolète | Annonce à part écrite « Dame », D-102 et D-149. |
| [jouer.png](../../art/ui/elements/ref/_archive/jouer.png) | obsolète | Jouer en laiton, D-151. |
| [panneau.png](../../art/ui/elements/ref/panneau.png) | à refaire | K-01. Ancien panneau, annonce « Dame » et raccourcis permanents à corriger selon D-102/D-135/D-149. |
| [plaque.png](../../art/ui/elements/ref/plaque.png) | garder comme référence | E-19/V-04. Nom et compte lisibles au-dessus du siège. |

### `art/ui/main-26/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [concept1-groupes-20261202143024-1.jpg](../../art/ui/main-26/concept1-groupes-20261202143024-1.jpg) | garder comme référence | V-02/K-03. Concept groupé retenu, ouvrir le seul groupe survolé selon D-150. |
| [concept2-rangees-20261202143135-1.jpg](../../art/ui/main-26/_archive/concept2-rangees-20261202143135-1.jpg) | obsolète | Main en rangées écartée, D-141/D-150. |
| [planche-concepts.png](../../art/ui/main-26/planche-concepts.png) | garder comme référence | V-02. Comparatif pour retrouver le concept 1, D-141. |

### `art/ui/main-26/ref/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [main-26-actuelle.png](../../art/ui/main-26/ref/_archive/main-26-actuelle.png) | obsolète | Éventail de 26 cartes remplacé, D-141/D-150. |

### `art/ui/sceau/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [apercu-sur-bois.png](../../art/ui/sceau/apercu-sur-bois.png) | garder comme référence | M-05/M-07. Sceau sur bois clair et test de bord. |
| [apercu-sur-fond.png](../../art/ui/sceau/apercu-sur-fond.png) | garder comme référence | M-07. Sceau sur fond sombre pour contrôler le contraste. |
| [sceau-cire-20261201155446-1.jpg](../../art/ui/sceau/sceau-cire-20261201155446-1.jpg) | garder comme référence | M-07. Sceau frontal vierge, référence de D-163. |

### `art/ui/selection/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [A-cachet-cire-20261202134913-1.jpg](../../art/ui/selection/_archive/A-cachet-cire-20261202134913-1.jpg) | obsolète | Cachet sur la carte sélectionnée, écarté par D-140. |
| [B-cadre-dore-f6285aba6230-1k.jpg](../../art/ui/selection/_archive/B-cadre-dore-f6285aba6230-1k.jpg) | obsolète | Cadre de sélection, écarté par D-140. |
| [C-sans-marque-20261202135134-1.jpg](../../art/ui/selection/C-sans-marque-20261202135134-1.jpg) | garder comme référence | E-18/K-03. Référence C pour lumière, inclinaison et levée. |
| [planche-selection.png](../../art/ui/selection/planche-selection.png) | garder comme référence | K-03. Retenir C uniquement, D-140. |
| [unity-selection-C.png](../../art/ui/selection/unity-selection-C.png) | garder comme référence | K-03. Levée et inclinaison Unity, hors ancien éventail. |

### `art/ui/selection/ref/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [main-selection-actuelle.png](../../art/ui/selection/ref/_archive/main-selection-actuelle.png) | obsolète | Ancienne sélection marquée, D-140. |

### `docs/review/2026-12-03-compositions/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [A.png](../../docs/review/2026-12-03-compositions/_archive/A.png) | obsolète | Disposition A écartée pour le dernier doute, D-147/D-149. |
| [B.png](../../docs/review/2026-12-03-compositions/B.png) | garder comme référence | E-17/E-19. Composition B et bande publique, libellés à reprendre. |
| [C.png](../../docs/review/2026-12-03-compositions/_archive/C.png) | obsolète | Panneau latéral C écarté au profit de B, D-147/D-149. |
| [comparaison.png](../../docs/review/2026-12-03-compositions/comparaison.png) | garder comme référence | E-19/E-26. Comparatif pour retrouver la composition B uniquement. |

### `docs/review/2026-12-03-dernier-doute/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [A.png](../../docs/review/2026-12-03-dernier-doute/_archive/A.png) | obsolète | Dernier doute A écarté, D-147. |
| [B.png](../../docs/review/2026-12-03-dernier-doute/B.png) | garder comme référence | E-26/V-19/V-20. Composition de dernier doute validée, D-149. |

### `docs/review/2026-12-03-tour-normal-b/`

| Image | Tri | Usage ou décision |
|---|---|---|
| [0-choisies.png](../../docs/review/2026-12-03-tour-normal-b/0-choisies.png) | garder comme référence | E-16/E-17. Bande et préparation privée vide dans B. |
| [2-choisies.png](../../docs/review/2026-12-03-tour-normal-b/2-choisies.png) | garder comme référence | E-18. État de sélection validé, D-149. |

### Hors périmètre UI

Dans `art/style/_planches/`, les études de décor, éclairage, rendu, personnages et objets 3D suivantes restent dans leur dossier.

- [2026-11-28-decor.png](../../art/style/_planches/2026-11-28-decor.png)
- [2026-11-28-huissier.png](../../art/style/_planches/2026-11-28-huissier.png)
- [2026-11-28-juge-concept.png](../../art/style/_planches/2026-11-28-juge-concept.png)
- [2026-11-28-juge-meshy.png](../../art/style/_planches/2026-11-28-juge-meshy.png)
- [2026-11-28-juge2.png](../../art/style/_planches/2026-11-28-juge2.png)
- [2026-11-28-lumiere.png](../../art/style/_planches/2026-11-28-lumiere.png)
- [2026-11-28-rendu.png](../../art/style/_planches/2026-11-28-rendu.png)
- [2026-11-30-chaise-lampe-3d.png](../../art/style/_planches/2026-11-30-chaise-lampe-3d.png)
- [2026-11-30-decor-objets.png](../../art/style/_planches/2026-11-30-decor-objets.png)
- [2026-11-30-juge-v3-face.png](../../art/style/_planches/2026-11-30-juge-v3-face.png)
- [2026-11-30-juge-v3-meshy.png](../../art/style/_planches/2026-11-30-juge-v3-meshy.png)
- [2026-11-30-juge-v3-vues.png](../../art/style/_planches/2026-11-30-juge-v3-vues.png)
- [2026-11-30-meshy7-apercu.png](../../art/style/_planches/2026-11-30-meshy7-apercu.png)
- [2026-11-30-objets-2.png](../../art/style/_planches/2026-11-30-objets-2.png)
- [2026-11-30-objets-3d.png](../../art/style/_planches/2026-11-30-objets-3d.png)
- [2026-11-30-table-banc-retouche.png](../../art/style/_planches/2026-11-30-table-banc-retouche.png)

Sur 101 images, 38 à garder comme références, 28 obsolètes, 19 à refaire et 16 hors périmètre UI. Les dossiers `_gen/` sont exclus de ce relevé.

## Ordre de production

Les lots 1 à 5 ont produit 35 références. Le [dossier de revue](../../art/style/ui/da7/NOTES.md) donne leurs fichiers et l’état de validation. Appliquer D-173 à D-175 pour le rendu de la scène, les repères et la résolution de revue.

E-30 et E-34 partagent la confirmation de départ. E-35 et V-27 donnent le panneau de cause. E-22, V-07 et V-08 partagent la zone de messages du pupitre. V-09 vérifie l’espacement des quatre cartes. E-24 donne le verdict de V-10 en mouvement réduit. V-19 et V-20 servent aux vues privées du dernier doute. V-11 donne le trajet du ramassage. Les variantes V-21 et V-24 sont hors V1 (D-189).

Le catalogue sert à l’implémentation avec ses libellés, conditions et effets. La revue de l’interface en partie se limite à **cinq maquettes maximum, menu Échap validé compris** (D-184). Les images des lots 1 à 5 restent disponibles comme essais. La sélection des vues suit les choix du propriétaire sur les actions et l’écran de révélation (D-185 et D-186).

| Vue de revue | Point à valider | Maquette |
|---|---|---|
| Ton tour | Emplacement de la main groupée, de l’annonce, du chrono et des actions Jouer, Douter et Défausser. | [E-18](../../art/style/ui/da7/lot1-v2/E-18-tour-normal.png). |
| Doute accepté | Ce que voient les joueurs quand les cartes du dernier coup se retournent et que le chrono est en pause. | [P-13](../../art/style/ui/da7/revue-interface/P-13-revelation.png). |
| Verdict Mensonge | Indiquer la carte différente et qui ramasse. | [E-23](../../art/style/ui/da7/revue-interface/E-23-verdict-mensonge.png). |
| Verdict Vérité | Indiquer que les cartes correspondent à l’annonce et qui ramasse. | [E-24](../../art/style/ui/da7/revue-interface/E-24-verdict-verite.png). |
| Menu Échap | Référence validée en D-183. | [E-29](../../art/style/ui/da7/lot3-v2/E-29-menu-echap.png). |

L’accueil, le salon, le résultat et la revanche restent documentés à partir des références existantes. Les matières sont vérifiées à leur taille d’usage lors de l’intégration. Les instants T-01 à T-18 servent au brief des gestes et à l’essai en jeu. La revue en partie prend la place des anciens lots 6 à 14.

**Budget.** Le plafond de cinq concerne les références présentées à la revue (D-184). Réutiliser une maquette si elle correspond aux choix retenus. Composer avec les décors, cartes et composants du projet. Si une source indispensable manque, utiliser le [bloc artistique commun](../../art/style/PROMPTS.md#prochaine-retouche--contours-du-pupitre-d-151), une seule variante par appel (D-111) et un coût affiché de 0 crédit. Vérifier textes, contraste, filtre par siège et lecture au format de revue avant présentation.

**Si Google refuse.** Arrêter le lot au premier refus de quota et conserver les résultats obtenus. Préparer les prompts restants, composer les libellés, vérifier les références en attente, puis reprendre au premier ID manquant après le rétablissement du quota. Recalculer les jours d’après la capacité observée. Un appel dont le coût affiché devient payant attend une décision du propriétaire. [D-98, D-111, D-129](../DECISIONS.md)
