# DA.7 · Catalogue des écrans et des maquettes V1

Ce catalogue sert à préparer les maquettes et à implémenter les écrans. Les règles restent dans [RULES](../RULES.md). La présentation suit [UX](../UX.md), [ASSETS §5–8](../ASSETS.md#5-personnage-jouable-fiche-da6) et [D-147 à D-168](../DECISIONS.md#2026-12-03--reprise-de-la-conception-visuelle). Les 16 conséquences de la [synthèse du 4 décembre](../research/2026-12-04-SYNTHESE-UX-UI.md#conséquences-retenues-sans-changer-de-décision) s’appliquent à l’ensemble. Le texte et les maquettes décrivent le parcours conformément à D-168.

## Conventions de lecture et contrôles communs

- **Textes.** Les guillemets donnent les libellés à poser dans Unity ou à composer après Flow pour la revue. Les accolades désignent une donnée, par exemple « {nom} a annoncé {n} × {valeur} ». Accords et pluriels s’adaptent à la donnée. Exemples de valeurs et indices selon [RULES §1](../RULES.md#1-résumé) et D-102. Les choix en attente sont marqués « à valider ».
- **Commandes.** Clic au relâchement sur la cible, sortie avant relâchement pour annuler. Dans les menus, Tab et Maj+Tab déplacent le focus, Espace ou Entrée active la commande focalisée, Échap revient à l’écran d’origine ou ferme le panneau au premier plan. Les confirmations sensibles demandent une sélection explicite du bouton. En partie, Tab maintenu affiche le récapitulatif, Entrée joue et D maintenu doute. La sélection des cartes reste à la souris. Les raccourcis suivent les positions physiques sur AZERTY. Le pupitre les rappelle pendant les trois premiers tours du joueur, puis au survol. « Maintenir » reste sur Douter (D-135). Sur une surcouche, les raccourcis de table passent derrière elle et reprennent à sa fermeture.
- **Réponses.** « Local » veut dire visible tout de suite chez soi. « Hôte » désigne un résultat confirmé par l’arbitre. Pour une commande de jeu envoyée, voir P-10 à P-12. Si l’état change avant l’envoi, la sélection ou la confirmation périmée ne s’applique pas au nouvel état. L’horloge de l’hôte tranche, y compris si le client affiche 0 s. [RULES §8](../RULES.md#8-ordre-de-résolution)
- **Visibilité.** La préparation, les faces de sa main, la jauge et l’attente de sa commande sont privées. Les autres sièges, hôte compris, voient des dos, les comptes et les données publiques. Lors d’une révélation, toute la table voit les seules faces autorisées, près de l’annonce jusqu’au départ du tas. Les maquettes changent de siège pour éprouver ce filtre. [RULES §9](../RULES.md#9-information-visible)
- **Pupitre B.** Bande publique fixe en bas, au-dessus de la main et des actions. À gauche, l’annonce et son auteur. À droite, « À toi de jouer · {s} s », « À {nom} de jouer · {s} s » ou « Chrono en pause ». Le tas garde son compte « Tas · {n} cartes » et son état « Ouverture libre » si vide. Les noms et les comptes surplombent les sièges et restent distincts des visages. Le siège actif reçoit une lumière animée, le pupitre le nomme hors champ et le son avertit le joueur qui vient de prendre la main. Regard au clic droit maintenu, sans recadrage ni repère de bord. [UX §2–4](../UX.md#2-la-scène), D-149, D-157–158.
- **Lecture sur capture.** Mesurer à 1920 × 1080 puis à 1280 × 720. À 1080p, corps utile ≥ 18 px, petits libellés ≥ 20 px, annonce, chrono, commandes et noms ≥ 24 px, indices et badges ×N ≥ 28 px. À 720p, indices et badges ≥ 19 px, rail de maintien ≥ 4 px. Contours des commandes ≥ 3:1 contre le pupitre, texte courant viser 4,5:1. Vérifier gris et éclairage de la lampe. Le nom accompagne la couleur, sans symbole de siège. Prévoir le remplacement de la sarcelle. Nom sur une ligne tronquée vers 16 caractères, complet au survol et dans Tab, police de secours pour les alphabets non latins. [Synthèse, points 3–5 et 14](../research/2026-12-04-SYNTHESE-UX-UI.md#conséquences-retenues-sans-changer-de-décision), D-166.
- **Mouvement et son.** Transition visuelle hors révélation ≤ 1 s. En révélation, environ 2,5 s jusqu’au verdict, environ 1 s pour le trajet du tas. Jeu de regard libre, réactions en parallèle. Si un état plus récent est reçu, raccourcir ou sauter l’effet. « Réduction des animations » retire les déplacements décoratifs et garde jauge, textes et faces lisibles. Dans les deux modes, aucun flash plein écran, au plus trois changements brusques de luminosité par seconde. Sons selon [UX §7](../UX.md#7-son-v1-minimal), lecture complète son coupé. [Synthèse, points 1 et 13](../research/2026-12-04-SYNTHESE-UX-UI.md#conséquences-retenues-sans-changer-de-décision), D-159, D-165.
- **Messages.** Un seul message à la fois, sous la bande publique côté commandes, sans jamais masquer l’annonce (D-171). Un niveau plus urgent prime sur un niveau inférieur. Un état durable reste dans son propre espace. Pendant la révélation, seuls les départs qui changent son issue peuvent faire l’objet d’un message. N0 se lit sur l’écran de sortie. Voir P-11, P-12, P-17, P-20, P-25 à P-29 et H-02. [Messages et règles, priorités N0–N4](../research/2026-12-04-MESSAGES-ET-REGLES.md), D-167.

## Écrans et états

**†** signale un écran ou état désormais identifié à part dans le catalogue. Chaque ligne cite les maquettes ou les images clés qui servent à sa revue.

### Lancement et accueil

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| L-01 † | Écran titre. « Dubito », « Continuer ». Tribunal vide en fond. | Clic ou Entrée vers l’accueil, local. Une invitation acceptée ouvre J-02 dès l’initialisation. | [VISION](../VISION.md), D-167 · E-01 |
| L-02 † | « Chargement… » au lancement, sans pourcentage inventé. | L’initialisation mène au titre ou à l’invitation. En cas d’indisponibilité Steam, accueil avec C-01. | D-167 · E-02 |
| L-03 † | Après le salon, « Installation à la table… » puis distribution visible. | L’hôte a confirmé le lancement. Le client attend sa vue avant de montrer sa main. Une perte de l’hôte remplace l’attente par H-02. Revanche directe en F-04. | [RULES §3](../RULES.md#3-mise-en-place), D-156 · E-03 |
| A-01 | « Créer une partie », « Rejoindre », « Règles », « Options », « Quitter ». | Créer amorce J-03. Rejoindre ouvre J-01. Règles et Options reviennent ici. Quitter ouvre A-02. Steam indisponible explique l’accès bloqué aux actions réseau. | [UX §6](../UX.md#6-écrans-hors-partie), D-107 · E-04 |
| A-02 † | « Quitter Dubito ? », « Quitter le jeu », « Annuler ». | Confirmation explicite ferme le jeu. Annuler ou Échap revient à A-01. | [UX §6](../UX.md#6-écrans-hors-partie) · E-05 |

### Rejoindre, connexion et erreurs

Une invitation Steam acceptée mène directement à J-02, jeu ouvert ou fermé. L’overlay est celui de Steam. Il ne suspend pas la table. La présence riche se lit chez les amis, par exemple « Au salon de {nom} ({n}/{max}) », « En partie · {n} joueurs », « Résultats · revanche possible ». La V1 ne déclare pas de multijoueur local à Steam. [D-66, D-167](../DECISIONS.md), [Parcours multijoueur](../research/2026-12-04-PARCOURS-MULTIJOUEUR.md).

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| J-01 | « Rejoindre une partie », « Code du salon », « Saisis ou colle le code numérique reçu. », « Rejoindre », « Retour ». Invitation Steam possible depuis Steam. | Clic pour placer le curseur, saisie clavier ou Ctrl+V. Clic ou Entrée dans le champ lance J-02. Champ vide, « Saisis un code. » Format invalide, « Le code du salon contient uniquement des chiffres. Vérifie le code reçu. » Retour ou Échap vers l’accueil. | D-66, D-167 · E-06 |
| J-02 | « Connexion au salon… », « Annuler ». Variante invitation « Invitation de {nom} » si Steam fournit le nom. | Retour local immédiat, attente Steam et hôte jusqu’au délai maximal de 15 s (D-170, à vérifier en essai). Annuler ou Échap écarte aussi une réponse tardive, puis retourne au champ avec le code ou à l’accueil depuis une invitation directe. Acceptation vers S-02. Refus C-02 à C-06. | [RULES §7](../RULES.md#7-déconnexion-et-exclusion), D-167 · E-07, V-12 |
| J-03 † | « Création du salon… », « Annuler ». | Même logique d’attente bornée et d’annulation. Le salon s’ouvre seulement après création confirmée. Refus C-01 ou C-06. | [UX §6](../UX.md#6-écrans-hors-partie), D-167 · V-13 |
| J-04 † | Invitation Steam reçue alors qu’on est déjà dans un salon ou une partie. « Quitter ta table pour rejoindre {nom} ? », « Rejoindre {nom} », « Rester ». En pleine partie, la conséquence de P-23 ou H-01 s’ajoute selon le rôle. | « Rester » ou Échap ignore l’invitation, la table continue. « Rejoindre » quitte comme S-04, P-23 ou H-01, puis ouvre J-02. Le chrono de la table ne s’arrête pas pendant la question. | [RULES §7](../RULES.md#7-déconnexion-et-exclusion), [Parcours multijoueur](../research/2026-12-04-PARCOURS-MULTIJOUEUR.md), D-167 · V-12 |
| C-01 | « Steam n’est pas lancé. Ouvre Steam, puis réessaie. » Si connexion Steam perdue avant le salon, « Connexion à Steam indisponible. Vérifie que Steam est en ligne, puis réessaie. » | « Réessayer » relance la connexion ou création à la demande. « Retour » ou Échap revient au point de départ. Règles et Options restent accessibles depuis A-01. | [UX §6](../UX.md#6-écrans-hors-partie) · E-08 |
| C-02 | « Ce code ne correspond à aucun salon ouvert. Vérifie le code reçu. » Invitation expirée, « Cette invitation a expiré. Demande une nouvelle invitation ou le code du salon. » | Erreur près de l’entrée. Champ conservé, focus rendu à la saisie ou « Saisir un code » depuis l’invitation. « Retour » ou Échap quitte. | D-167 · E-09 |
| C-03 | « Le salon est plein. Demande une nouvelle invitation quand une place se libère. » | « Réessayer », « Retour ». Le code reste saisi depuis J-01. L’hôte valide la capacité. | [UX §6](../UX.md#6-écrans-hors-partie), D-167 · V-14 |
| C-04 | « La partie a déjà commencé. Demande à tes amis de t’inviter après la partie. » | « Retour » et Échap. Code conservé si présent. L’accès à une partie en cours reste fermé. | [RULES §7](../RULES.md#7-déconnexion-et-exclusion), D-167 · V-15 |
| C-05 † | « Le salon a été fermé. Demande un nouveau code à l’hôte. » Version incompatible, « Les versions de Dubito sont différentes. Vérifiez tous les deux les mises à jour dans Steam, puis réessaie. » | « Retour » ou Échap. Le client reprend le flux de connexion, sans rouvrir le salon fermé. | [UX §6](../UX.md#6-écrans-hors-partie), D-167 · K-05 |
| C-06 † | « La connexion a pris trop de temps. Vérifie ta connexion, puis réessaie. » Échec de création, « Impossible de créer le salon. Vérifie ta connexion à Steam, puis réessaie. » | « Réessayer » ou correction du code conservé. « Retour » ou Échap annule. Ignore toute réponse d’une tentative annulée ou expirée. | D-167 · E-10, K-05 |
| C-07 † | Près de l’invitation, « L’overlay Steam est indisponible. Partage le code à la place. » | Le salon reste utilisable. « Copier le code » donne la solution immédiate. Échap ferme l’éventuel panneau Steam avant de revenir au salon. | D-66, D-167 · V-16 |

### Salon, règles et options

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| S-01 | « Salon de {nom} », « {n}/{max} joueurs », « Hôte », « Prêt », « Pas prêt », « Place libre », « Durée du chrono », « Places max », « Lancer la partie ». | Hôte seul modifie les réglages et lance. Valeurs selon UX §6 et RULES §5. États bloqués expliqués par « Il faut au moins 2 joueurs. », « En attente de {nom}. » ou « Il y a déjà {n} joueurs dans le salon. » Retour local à l’appui, réglage, liste et lancement confirmés par l’hôte. En attente, « Lancement… ». Si les conditions changent, le salon se rafraîchit avec la raison. | [UX §6](../UX.md#6-écrans-hors-partie), D-63, D-164 · E-11, V-17 |
| S-02 | Même liste et réglages en lecture. « Prêt », puis « Annuler mon prêt » et « En attente de l’hôte » quand tous les invités sont prêts. Quand il en manque, « En attente de {nom} ». | Clic ou clavier bascule la demande. « Envoi… » si l’attente se voit, statut confirmé au retour de l’hôte. À l’arrivée ou au départ d’un ami, liste synchronisée. Si lancement, L-03. « Règles » revient à ce salon s’il existe encore. | [UX §6](../UX.md#6-écrans-hors-partie), D-63, D-160, D-164 · E-12, V-18 |
| S-03 † | Bloc commun au salon. « Inviter (Steam) », « Code du salon », « Copier le code », « Masquer le code », puis « Afficher le code ». Confirmation « Code copié » au même endroit. | Clic ou clavier. Masquer et copier sont locaux, y compris si le code est masqué. Inviter ouvre Steam ou C-07. « Impossible de copier le code. » si le presse-papiers échoue. | D-66, D-167 · E-11, V-16, K-04 |
| S-04 † | « Quitter le salon », « Annuler ». Invité « Quitter le salon de {nom} ? » Hôte « Quitter ferme le salon pour les autres joueurs. » | Confirmation, retour à l’accueil. Échap ferme la confirmation. Si le salon se ferme pendant l’attente ou la consultation des règles, C-05 prend le relais. | [UX §6](../UX.md#6-écrans-hors-partie), [RULES §7](../RULES.md#7-déconnexion-et-exclusion) · E-13 |
| R-01 | « Règles de Dubito », « Le but », « Poser », « Douter », « Défausser le tas », « Le dernier doute », « Retour ». Sous « Le but », « Vide ta main et survis au dernier doute. » Pour Poser, « Hugo pose deux cartes face cachée et annonce 2 × Q. » Pour Douter, « Léa doute. Un 7 apparaît. Verdict : MENSONGE. Hugo ramasse le tas. » Pour Défausser, « Léa retire le tas face cachée. Le joueur suivant ouvre. » Pour Le dernier doute, « Hugo n’a plus de cartes. Léa doute, et Hugo a dit vrai. Hugo gagne. » Chaque illustration présente un exemple autonome. | Une page, consultation et retour local par bouton ou Échap à A-01 ou S-01/S-02. Faire relire chaque exemple contre RULES §1, §4 et §6. | [UX §6.3](../UX.md#6-écrans-hors-partie), D-28, D-102, D-108, D-160 · E-14 |
| O-01 | « Options », « Volume », « Sensibilité de la souris », « Réduction des animations », « Masquer le code du salon », « Retour ». Aide sous le réglage de mouvement, « Garde les cartes révélées, les textes et la jauge. » | Clic sur curseurs ou flèches quand focalisés, cases au clic ou Espace. Effet local immédiat, retour avec valeurs conservées. Aucune commande réseau à attendre. Les réglages de partie de l’hôte restent au salon. | [UX §6, §8](../UX.md#6-écrans-hors-partie), D-159, D-167 · E-15, K-04 |

### Partie à la table

Les trois images du premier lot partagent un exemple à quatre. La bande indique « Hugo a annoncé 2 × Q », le tas contient 7 cartes, et la main privée de Camille en contient 6. Reprendre le cadrage de 05, et appliquer les corrections propres à 01 et 06. Les comptes publics de référence sont Hugo 10, Léa 13 et Sam 12, avec 4 cartes déjà retirées du jeu. Les maquettes changent le chrono seulement si l’état est différent.

Le répondant est le siège qui peut contester le coup affiché. L’accusé est son auteur. Un témoin conserve sa propre main au premier plan. La matrice des actions de [RULES §4](../RULES.md#4-le-tour) commande la disponibilité. Les refus utilisent P-12 et les interruptions H-02. Les exemples ci-dessous prennent Hugo comme auteur du coup et Camille comme répondante, sauf indication contraire.

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| P-01 | Ouverture. Tas vide, « Ouverture libre », « Choisis 1 à 4 cartes », « Valeur à annoncer », sélecteur A à K. Public chez les autres, choix de valeur privé. | Clic sur valeur et carte, Entrée ou « Jouer » si préparation valide. Échap ferme d’abord le sélecteur ou annule la sélection. Bloqués, « Rien à douter : le tas est vide » et « Le tas est vide. » | [RULES §4.1](../RULES.md#41-jouer), [UX §4](../UX.md#4-interactions-souris--clavier), D-135 · E-16, V-01 |
| P-02 | Ton tour, annonce publique « Hugo a annoncé 2 × Q », « Choisis 1 à 4 cartes ». | Souris pour préparer. Douter et Défausser selon RULES §4, même sans carte choisie. Jouer grisé explique « Choisis au moins une carte. » | [UX §3–4](../UX.md#3-actions-possibles), D-135, D-149 · E-17 |
| P-03 | Sélection privée « Ton annonce en préparation · 2 × Q ». Les cartes choisies se soulèvent, s’inclinent, sont éclairées et projettent une ombre. Groupe survolé seul ouvert, badge « ×{n} », emprise stable de la main. La carte ne bouge pas sous le curseur pendant le clic. Le regroupement est automatique. | Clic ajoute ou retire. Clic sur badge prend ou retire le groupe si la sélection résultante tient. À quatre, retirer avant d’ajouter. Aucun ajout partiel. Échap efface la sélection. Jouer ou Entrée envoie P-10. | [UX §4](../UX.md#4-interactions-souris--clavier), D-140–141, D-150 · E-18, V-02, V-03, K-03 |
| P-04 | Tour d’un autre. Bande publique fixe, main privée au repos, actif nommé même hors champ. | Regarder ou ouvrir Tab et Échap. Les actions de jeu sont éteintes, « Ce n’est pas ton tour » au survol. L’état hôte rend les commandes quand le tour arrive. | [RULES §4](../RULES.md#4-le-tour), [UX §2–3](../UX.md#2-la-scène), D-157–158 · E-19, V-04 |
| P-05 | « Douter » et « Maintenir », jauge ivoire à mi-course, privée. Annonce et préparation restent distinctes. | Maintenir au clic ou D. Relâcher avant le seuil, sortir de la cible à la souris, perdre le focus de la fenêtre ou perdre l’éligibilité vide la jauge. Au seuil, une demande part et P-10 s’applique. Le tas attend l’hôte. | [RULES §4.2, §8](../RULES.md#42-douter), [UX §4](../UX.md#4-interactions-souris--clavier), D-151, D-167 · E-20, K-02, T-04 |
| P-06 | « Retirer les {n} cartes du tas et passer ton tour ? », « Retirer les cartes », « Annuler ». | Confirmation au relâchement sur le bouton choisi, y compris via Espace après focus explicite. Aucun choix par défaut. Entrée et les clics des 250 premières ms sont sans effet. Annuler ou Échap rend la préparation. Si le tour expire, fermer et suivre l’hôte. | [RULES §4.3](../RULES.md#43-défausser), [UX §4](../UX.md#4-interactions-souris--clavier), D-167 · E-21 |
| P-07 † | Pose acceptée. Coup récent décalé, face cachée. « {nom} a annoncé {n} × {valeur} », compte du tas et prochaine personne active. | Le poseur voit partir ses cartes au retour hôte. Les autres voient le geste public et les comptes. La fenêtre active du répondant relève de RULES §4. | [RULES §4.1, §9](../RULES.md#41-jouer), [UX §5](../UX.md#5-moments-clés), D-167 · T-01 à T-03 |
| P-08 † | N1 privé. « Tu peux choisir jusqu’à 4 cartes. Retire une carte pour en ajouter une autre. » | Clic individuel ou groupe qui dépasserait la limite, refus local immédiat. La préparation existante reste. Un retrait ou Échap permet de reprendre. | [UX §4](../UX.md#4-interactions-souris--clavier), D-141, D-167 · V-05, K-03 |
| P-09 † | Ton tour sans coup doutable. Annonce encore publique, coup sans décalage d’éligibilité. « Ce coup ne peut plus être contesté. » au survol de Douter. | Souris, Entrée et Échap pour préparer Jouer ou Défausser. D ne déclenche rien. Fin de tour et disponibilité viennent de l’hôte. | [RULES §2, §4–5](../RULES.md#2-vocabulaire), D-167 · V-06 |
| P-10 | Attente privée. Après 150 ms, « Jouer… », « Doute envoyé » ou « Défausse envoyée ». Après 1 s, « Réponse de l’hôte attendue… ». | Un appui donne un retour local immédiat et l’envoi bloque les trois commandes. Échap ou l’overlay ne rétracte pas la demande. Les autres gardent le dernier état confirmé. | [RULES §8](../RULES.md#8-ordre-de-résolution), D-138, D-167 · E-22, K-01, K-02 |
| P-11 † | Attente prolongée, « Synchronisation de la table… » vers 5 s. | Demander l’état courant. Rendre les commandes d’après cet état, sans renvoyer automatiquement l’action. Si la connexion est perdue, H-02. | [RULES §8](../RULES.md#8-ordre-de-résolution), D-167 · V-07 |
| P-12 | Refus N1. « Ton tour est terminé. », « Ce coup ne peut plus être contesté. », « La table a changé. Vérifie la dernière annonce. » ou « Révélation en cours. » selon le motif. | L’hôte resynchronise. Le message reste assez longtemps pour être lu. Si le tour est encore valide, réessayer après lecture de l’état. Sinon, passage au tour affiché sans action fantôme. | [RULES §8](../RULES.md#8-ordre-de-résolution), D-167 · V-08, K-01 |
| P-13 † | Doute accepté, N2. Douteur « Tu doutes de Hugo », accusé « Camille doute de toi », témoin « Camille doute de Hugo ». Annonce d’origine, « Chrono en pause ». Les seules faces publiques se découvrent une par une. | Geste public après accord de l’hôte. Douteur, accusé et témoins gardent leur caméra. Regard, Tab ou Échap restent possibles. Action de table bloquée, « Révélation en cours. » | [RULES §4.2, §9](../RULES.md#42-douter), D-165, D-167 · T-05 à T-09 |
| P-14 | N2, mensonge. « MENSONGE », « Hugo a menti », « Hugo ramasse les 7 cartes » ou « Tu ramasses les 7 cartes » pour l’accusé si l’issue l’exige. « Valeur différente » près de la carte fautive, avec forme visible. Exemple 2 × Q, Q♠ et 7♥ visibles, cinq autres dos. | Tout le monde voit le verdict accepté. L’accusé voit sa propre main, le douteur et les témoins la leur. Le bouton Douter cède sa zone au verdict. La résolution vient de l’hôte. | [RULES §4.2, §7, §9](../RULES.md#42-douter), D-165, D-167 · E-23, V-09, T-09 |
| P-15 | N2, vérité. « VÉRITÉ », « Hugo a dit vrai », « Camille ramasse les 7 cartes » ou « Tu ramasses les 7 cartes » pour le douteur dans le cas ordinaire. Exemple Q♠ et Q♦. En mouvement réduit, les faces apparaissent ensemble et restent lisibles. | Même lecture pour tous du verdict, avec mains privées propres à chaque siège. Le résultat confirmé par l’hôte décide entre ramassage, retrait et victoire. | [RULES §4.2, §6–7](../RULES.md#42-douter), [UX §8](../UX.md#8-accessibilité-base-v1), D-159, D-165 · E-24, V-10 |
| P-16 | « {nom} ramasse les {n} cartes ». Vers soi, arrivée dans les groupes de sa main. Vers l’adversaire, paquet de dos et compte mis à jour. | Effet de la résolution hôte, suivi du pupitre du nouvel état. Les anciennes cartes du tas gardent leurs dos pendant le trajet. Seul le destinataire voit ses nouvelles faces privées. | [RULES §4.2, §7, §9](../RULES.md#42-douter), D-150, D-161 · V-11, T-10 à T-12 |
| P-17 | Défausse acceptée, N3. « {nom} a défaussé le tas. » Le tas sort sur le côté, compte à jour, « Ouverture libre » pour la reprise. | Effet public et ouverture après confirmation hôte. Aucun retour en arrière. Échap est utile à la confirmation P-06, avant envoi. | [RULES §4.3, §9](../RULES.md#43-défausser), [UX §5](../UX.md#5-moments-clés) · E-25, T-13 à T-15 |
| P-18 | N2, dernier doute côté répondant. « Hugo n’a plus de cartes ! À toi de répondre. », « Jouer confirme sa victoire. », « Défausse indisponible : dernier doute. » | Jouer par clic ou Entrée après préparation, ou maintien de Douter. Échap annule seulement ce qui est préparé. Issue hôte en P-20. | [RULES §6](../RULES.md#6-victoire), D-147, D-149 · E-26 |
| P-19 † | N2, dernier doute côté accusé « Tu n’as plus de cartes ! Camille peut douter… » avec main vide. Témoin « Hugo n’a plus de cartes ! Camille peut douter… » avec sa propre main. | Observer et regarder. Tab récapitule la table, Échap ouvre son menu. Pas de commande de table pour ces sièges. Le changement de verdict se lit en P-20. | [RULES §6, §9](../RULES.md#6-victoire), D-158 · V-19, V-20 |
| P-20 | N2, issue du dernier doute. « Victoire de Hugo confirmée » ou « Victoire de Hugo annulée ». Révélation déclenchée par le départ du poseur, « Hugo a quitté la partie. Son dernier coup est révélé. » | Résolution d’après l’hôte et RULES §6–7. Une victoire confirmée mène à F-01/F-02. Une annulation reprend à P-01 après ramassage P-16 ou retrait P-29. Une confirmation sans doute passe au résultat sans images de révélation. | [RULES §6–7](../RULES.md#6-victoire), D-165 · E-27, V-21, T-16 à T-18 |
| P-21 | « Table », « Ordre du tour », « Cartes en main », noms complets, compte, actif « En train de jouer », « Parti » si une place sortante reste visible. | Tab maintenu affiche, relâcher ferme. Échap ferme la couche au premier plan. Affichage public seulement, compte et ordre suivent l’hôte. | [UX §4](../UX.md#4-interactions-souris--clavier), [RULES §9](../RULES.md#9-information-visible), D-161, D-167 · E-28 |
| P-22 † | Menu Échap. « Partie en cours », « Reprendre », « Options », « Quitter la partie ». Le tour de table continue. | Échap ferme d’abord la couche ou annule la sélection avant d’ouvrir le menu sur un écran de table libre. Retour d’Options à ce menu. Quitter vers P-23 ou H-01. Une fin de session remplace la couche. | [UX §4, §6](../UX.md#4-interactions-souris--clavier), D-155, D-160, D-167 · E-29 |
| P-23 † | Confirmation côté invité. « Quitter cette partie retire tes cartes du jeu. Tu ne pourras pas la rejoindre. », « Quitter la partie », « Annuler ». | Clic ou clavier sur la commande explicite, Échap annule. Le joueur revient à l’accueil, la table suit l’hôte selon RULES §7 et reçoit P-27. | [RULES §7](../RULES.md#7-déconnexion-et-exclusion), D-167 · E-30 |
| P-24 † | N4, changement de tour et seuil des 10 dernières secondes. « À toi de jouer », chrono « 10 s » puis décompte au même endroit. | Son au joueur concerné, texte et contraste suffisent sans son. Jouer reste soumis à l’hôte. Au verdict, chrono en pause. À l’expiration, attendre l’état confirmé P-25. | [RULES §5](../RULES.md#5-chrono-et-inactivité), [UX §7](../UX.md#7-son-v1-minimal), D-167 · V-22 |
| P-25 † | N3 « Temps écoulé : tour de {nom} sauté ». | Information publique confirmée par l’hôte. L’affichage revient au message utile ou s’efface. Aucun clic de rattrapage. Le coup peut passer à P-09, la fin à P-20 et l’exclusion à H-02/P-27. | [RULES §5–6](../RULES.md#5-chrono-et-inactivité), [UX §5](../UX.md#5-moments-clés), D-162 · K-06 |
| P-26 † | N1 persistant, privé au début du prochain tour. « Ton tour précédent a été sauté. Encore un et tu seras exclu. » | Clignotement de la barre des tâches si la fenêtre est en arrière-plan. Le texte reste jusqu’à la première action confirmée ou au changement d’état qui le rend caduc. | [RULES §5](../RULES.md#5-chrono-et-inactivité), D-162 · V-23, K-06 |
| P-27 † | N3 « {nom} a quitté la partie » ou « {nom} a été exclu pour inactivité ». Place et comptes publics suivent le nouvel état. | Information publique, sans action ni annulation. Si un départ influe sur une révélation, priorité à l’issue hôte et à P-29 ou P-20. Le départ de l’hôte relève de H-02. | [RULES §7–9](../RULES.md#7-déconnexion-et-exclusion), D-155, D-167 · K-06 |
| P-28 † | N2, annonce en cours de révélation interrompue localement par une surcouche ou reçue en mode réduit. « Chrono en pause » avec verdict, annonce et faces de P-14/P-15. | Fermer la surcouche revient à l’état courant. Selon l’état reçu, raccourcir ou sauter l’animation. Pas de zoom ni de retournement manuel. | [UX §1, §5, §8](../UX.md#1-principes), D-165, D-167 · V-10, T-09 |
| P-29 † | Après certaines révélations, « {nom} a quitté la partie. Le tas est retiré du jeu. » Quand l’événement précède le verdict, place pour « {nom} a quitté la partie » puis conséquence confirmée. | L’hôte donne l’issue selon RULES §7. Les faces déjà vues restent lisibles jusqu’au trajet. Le retrait ne montre aucune nouvelle face. Écran de résultat si l’hôte confirme un vainqueur. | [RULES §7, §9](../RULES.md#7-déconnexion-et-exclusion), D-167 · V-24, K-06 |

### Résultat, revanche et fin de session

| ID | Visible et textes | Action, réponse, annulation et refus | Source · Images |
|---|---|---|---|
| F-01 | Résultat côté hôte, « Tu as gagné ! » ou « {nom} a gagné ! ». « Revanche », « Retour au salon », « Quitter ». Si dernier joueur restant, « Tu es le dernier joueur à la table. » | Choisir sa revanche, retourner au salon pour régler la prochaine partie, ou quitter. Pour les autres, l’écran suit l’état de session confirmé. Le gagnant est seul au résultat. | [RULES §6](../RULES.md#6-victoire), [UX §5](../UX.md#5-moments-clés), D-156 · E-31 |
| F-02 | Résultat côté invité, même gagnant et « Revanche », « En attente de l’hôte », « Quitter ». Après accord de l’invité, « Revanche demandée » ; un second clic la retire jusqu’au lancement (D-172). | Clic ou clavier pour demander la revanche. Si l’hôte retourne au salon, S-02. Si l’hôte ferme la session, H-02. Si l’invité quitte, retour à l’accueil. | [UX §5](../UX.md#5-moments-clés), D-156 · E-32 |
| F-03 † | Revanche côté hôte. « Revanche demandée », « En attente de réponse » ou « Parti » à côté du nom, « Lancer la revanche », « Il faut au moins 2 joueurs pour relancer. » Une demande se retire jusqu’au lancement. Aucun nouvel invité au résultat : pour accueillir un ami, « Retour au salon » (D-172). | L’hôte relance directement au seuil D-156 pour le groupe de revanche. Tant que le seuil n’est pas atteint, rester au résultat. Si un départ devance l’accord de l’hôte, actualiser la liste avant de relancer. | D-156, D-167 · E-33, V-25 |
| F-04 † | « La revanche commence… », puis même tribunal avec nouvelle distribution. | Transition après accord hôte. Les cartes de la partie précédente disparaissent avant que la nouvelle vue privée soit reçue. Si la session est perdue, H-02. | [RULES §3](../RULES.md#3-mise-en-place), D-156 · V-26 |
| H-01 † | Confirmation côté hôte. « Quitter arrête la partie pour les {n} autres joueurs. », « Quitter la partie », « Annuler ». | Clic ou clavier sur le bouton explicite. Échap annule. Après confirmation, accueil de l’hôte et H-02 chez les invités, y compris pendant une révélation. | [RULES §7](../RULES.md#7-déconnexion-et-exclusion), D-155 · E-34 |
| H-02 | Fin de session N0 chez le joueur concerné. « Partie interrompue », « L’hôte a quitté la partie. » ou « La connexion à l’hôte a été perdue. » Exclusion locale, « Tu as été exclu pour inactivité. » Après un résultat, « L’hôte a fermé la session. » | « Retour au menu » par clic ou clavier. Cause affichée jusqu’à validation. Le panneau remplace verdict ou préparation si une partie est interrompue. Aucun vainqueur d’interruption ni reconnexion à la table. | [RULES §7](../RULES.md#7-déconnexion-et-exclusion), D-155, D-167 · E-35, V-27, K-06 |

### Matrice des retours et des effets

Voir les [11 états de bouton dans Actions et feedback, §9](../research/2026-12-04-ACTIONS-ET-FEEDBACK.md). K-01 et K-02 servent à les comparer visuellement. Les temps d’attente et les causes de refus se lisent dans P-10 à P-12. Contrôler en jeu la sortie de cible avant relâchement, les entrées répétées, la bascule au même instant que le chrono et les retours sous un délai réseau.

## Maquettes à produire

Une ligne correspond à une image. Pour les écrans, variantes, planches de composants et images clés, composer les vrais textes après génération. Contrôler à 720p et 1080p avec les mesures communes et les textes des états associés. Les références du tableau orientent la composition ou la matière. Les anciens libellés, doublons et cartes visibles par erreur sont corrigés selon le présent catalogue. Une maquette permet la validation visuelle. Les entrées, les chronos et les réponses réseau se vérifient en Play.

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
| E-20 | écran | P-05 · [05-doute-maintien](../../art/style/ui/da7/05-doute-maintien.png) seule référence | Retouche D-151. Contours ≥ 3:1. Jauge ivoire à mi-course ≥ 4 px à 720p. Trois matières préservées, jauge privée et tas de dos. | référence |
| E-21 | écran | P-06 · [Confirmation Unity](../../art/style/_planches/2026-12-02-defausser-confirmation.png) et E-18 | « Retirer les 7 cartes du tas et passer ton tour ? » lisible. Aucun choix présélectionné, annonce dégagée. | référence |
| E-22 | écran | P-10 · E-20 | « Réponse de l’hôte attendue… », commandes bloquées, aucun geste public anticipé. | référence |
| E-23 | écran | P-14 · [06-verdict-mensonge](../../art/style/ui/da7/06-verdict-mensonge.png) | Recadrer Q♠ et 7♥ à côté du tas, hors mains et visages, cinq dos. « MENSONGE », faute et destination lisibles. | référence |
| E-24 | écran | P-15 · E-23 | Q♠ et Q♦, cinq dos. « VÉRITÉ » et « Tu ramasses les 7 cartes » depuis le siège du douteur. Le verdict se lit aussi sans couleur. | référence |
| E-25 | écran | P-17 · E-21 | « Camille a défaussé le tas. » et reprise publique. Aucun indice sur les cartes retirées. | référence |
| E-26 | écran | P-18 · [Dernier doute B](../review/2026-12-03-dernier-doute/B.png) | Répondant, auteur à zéro, conséquence de Jouer lisible, Douter saillant, Défausse éteinte. | référence |
| E-27 | écran | P-20 · E-23 et E-26 | « Victoire de Hugo annulée », annonce encore à sa place. L’issue et le ramassage restent distincts. | référence |
| E-28 | écran | P-21 · E-19 | Six noms, un nom long en entier et un non latin lisibles, comptes et ordre sans historique. | référence |
| E-29 | écran | P-22 · E-19 | « Reprendre », « Options », « Quitter la partie ». Le tour reste lisible et aucune entrée Règles. | référence |
| E-30 | écran | P-23 · E-29 | Conséquence pour l’invité et deux commandes explicites. | référence |
| E-31 | écran | F-01 · [U-fin-partie](../../art/style/ui/U-fin-partie.png) | Un gagnant nommé, « Revanche », « Retour au salon », « Quitter ». Aucun classement. | référence |
| E-32 | écran | F-02 · [U-fin-partie-2](../../art/style/ui/U-fin-partie-2.png) | Gagnant et attente hôte distinguent résultat et relance. Aucun bouton de lancement invité. | référence |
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
| V-08 | variante | P-12 · E-22 | « Ton tour est terminé. » et nouvel actif cohérents. Rien n’a été joué. | référence |
| V-09 | variante | P-14 · E-23 | Point de vue d’un témoin, sa propre main. Quatre seules faces au centre pour un autre coup annoncé à quatre. | référence |
| V-10 | variante | P-15/P-28 · E-24 | Instant lisible en mode réduit, tailles des deux indices et du verdict. Caméra inchangée. | référence |
| V-11 | variante | P-16 · E-24 | Ramassage vers soi côté douteur. Groupe privé se met à jour, les autres mains restent de dos. | référence |
| V-12 | variante | J-02 · E-07 | Invitation Steam acceptée jeu fermé. L’arrivée montre « Invitation de Hugo » et « Annuler » sans saisie de code. | référence |
| V-13 | variante | J-03 · E-07 | « Création du salon… » distingue l’hébergement de la connexion. | référence |
| V-14 | variante | C-03 · E-09 | Salon plein, action claire et code conservé. | référence |
| V-15 | variante | C-04 · E-09 | Partie déjà commencée, message distinct du salon plein et retour visible. | référence |
| V-16 | variante | C-07/S-03 · E-11 | Overlay indisponible, code masqué mais copiable. Le retour « Code copié » ne dévoile rien. | référence |
| V-17 | variante | S-01 · E-11 | Six places occupées, noms longs, lancement bloqué pour un invité non prêt. Raison et réglages lisibles. | référence |
| V-18 | variante | S-02 · E-12 | Demande Prêt en vol, état précédent encore affiché et bouton en attente. La place qui attend se lit même sans couleur. | référence |
| V-19 | variante | P-19 · E-26 | Vue accusé, main vide et répondant nommé. Ses commandes de jeu sont éteintes. | référence |
| V-20 | variante | P-19 · E-26 | Vue témoin, une petite main privée, aucun indice sur les dernières cartes d’Hugo. | référence |
| V-21 | variante | P-20 · E-27 | Départ du poseur, révélation automatique, exemple « VÉRITÉ » et « Victoire de Hugo confirmée ». | référence |
| V-22 | variante | P-24 · E-18 | « 10 s » saillant dans le chrono fixe, sans seconde bannière. Lisible son coupé. | référence |
| V-23 | variante | P-26 · E-17 | Avertissement privé, entier sur deux lignes si nécessaire, sans masquer le pupitre. | référence |
| V-24 | variante | P-29 · E-23 | Personne ne ramasse. Destination « Le tas est retiré du jeu. », aucune nouvelle face. | référence |
| V-25 | variante | F-03 · E-33 | Hôte seul à demander la revanche après un départ, seuil expliqué. « Retour au salon » reste lisible. | référence |
| V-26 | variante | F-04 · E-03 et E-33 | Le tribunal reste en place. « La revanche commence… » avant nouvelle vue, sans carte de la partie précédente. | référence |
| V-27 | variante | H-02 · E-35 | Exclusion et perte de connexion éprouvées en production avec le même panneau. Image de l’exclusion, cause entière et retour clair. | référence |

### Planches de matières et d’éléments détourables

Une image source plane par ligne et un seul échantillon ou élément par image. De face, éclairage uniforme, cadrage isolé, sans texte, ombre portée ni dégradé du fond. Fond vert pur pour les sujets sans vert ni reflet, gris neutre pour le laiton, l’ivoire et les surfaces vernies. Détourage par script, masque géométrique si nécessaire, contrôle des bords sur fond clair et sombre. Exploration 1K, export retenu 2K et vérification du grain à taille de jeu. Formes, contours et états reconstruits par script et dans Unity. [Méthode DA et éléments IA](../research/2026-12-04-DA-UI-ET-ELEMENTS-IA.md), D-163.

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
| K-01 | planche composants (référence) | Boutons et attente · E-20 | Les états cliquables et bloqués du tableau des 11 états se comparent à contour et position constants. | référence |
| K-02 | planche composants (référence) | Douter · E-20 | Repos, progression, annulation et envoi en gros plan. Le rail reste ≥ 4 px à 720p. | référence |
| K-03 | planche composants (référence) | Cartes et ×N · [Sélection C](../../art/ui/selection/C-sans-marque-20261202135134-1.jpg) et V-02 | Repos, survol, levée et limite. Indices et badges contrôlés. Aucun signe ajouté aux cartes sélectionnées. | référence |
| K-04 | planche composants (référence) | Formulaire et salon · E-11 puis E-15 | Focus, saisie, copie, masquage, prêts, curseurs, cases, confirmation. Formes et textes sans ambiguïté. | référence |
| K-05 | planche composants (référence) | Connexion · E-09 et E-10 | Erreurs invalidité, expiration, version, salon fermé et délai. Cause et moyen de reprendre sont lisibles. | référence |
| K-06 | planche composants (référence) | Messages N0 à N4 · V-23 et E-35 | Un exemple par niveau. N0 séparé de la table, N2 intégré à l’état. Le message n’occulte pas l’annonce. | référence |

### Storyboards des gestes publics

Chaque ligne est une image clé. Les cadrages de séquence partagent la caméra assise et la disposition B, même quand les rôles changent. Les actions publiques partent d’un état hôte confirmé. Les cas de départ suivent RULES §7 et empruntent P-20, P-29 ou H-02. Le timing et les performances seront contrôlés en jeu.

| ID | Type | Geste et référence visuelle | Instant et critère d’acceptation | D-163 |
|---|---|---|---|---|
| T-01 | storyboard | Pose 1/3 · E-18 | Avant accord, sélection locale levée. Le tas et les comptes publics gardent leur état. | référence |
| T-02 | storyboard | Pose 2/3 · E-19 | Après accord, vue témoin, main du poseur avance les cartes déjà de dos. | référence |
| T-03 | storyboard | Pose 3/3 · E-19 | Coup décalé, annonce publique, compte et nom du suivant lisibles. | référence |
| T-04 | storyboard | Doute 1/3 · E-20 | Douteur seul, jauge à mi-course. Une sortie avant seuil ne lance aucun geste public. | référence |
| T-05 | storyboard | Doute 2/3 · E-22 | Le douteur a envoyé. Carte encore de dos et chrono qui suit l’état hôte. | référence |
| T-06 | storyboard | Doute 3/3 · E-23 | Doute accepté, geste de doute et marteau, « Tu doutes de Hugo ». Annonce fixe, seule la main du siège local montre ses faces. | référence |
| T-07 | storyboard | Révélation 1/3 · E-23 | Première des deux faces, autres dos. « Chrono en pause », regard libre. | référence |
| T-08 | storyboard | Révélation 2/3 · E-23 | Deuxième face lisible à côté de la première, annonce toujours visible. | référence |
| T-09 | storyboard | Révélation 3/3 · E-23 | « MENSONGE », faute localisable par forme et texte, route du tas compréhensible. Variante vérité E-24. | référence |
| T-10 | storyboard | Ramassage 1/3 · E-23 | Verdict et destinataire encore lisibles juste avant le trajet. | référence |
| T-11 | storyboard | Ramassage 2/3 · E-23 | Tas en trajet vers Hugo depuis le siège du répondant. Les anciennes cartes gardent leurs dos. | référence |
| T-12 | storyboard | Ramassage 3/3 · T-11 et E-16 | Remise en jeu et comptes à jour. Pour l’issue illustrée par T-11, Camille voit arriver le paquet dans la main de Hugo. Le pupitre indique « Ouverture libre » et « À toi de jouer » pour Camille. | référence |
| T-13 | storyboard | Défausse 1/3 · E-21 | Confirmation locale sur sept cartes, annonce et nombre lisibles. | référence |
| T-14 | storyboard | Défausse 2/3 · E-25 | Accord reçu. Tas entier en trajet latéral, toutes les cartes de dos. | référence |
| T-15 | storyboard | Défausse 3/3 · E-25 | Tas retiré, « Ouverture libre » et nom du prochain joueur. | référence |
| T-16 | storyboard | Victoire 1/3 · E-26 | Dernier doute, main à zéro chez Hugo et Camille nommée. La victoire reste en attente. | référence |
| T-17 | storyboard | Victoire 2/3 · E-31 et E-26 | Confirmation reçue, réaction brève et « Victoire de Hugo confirmée ». Exemple sans révélation quand Camille confirme Jouer. | référence |
| T-18 | storyboard | Victoire 3/3 · E-31 | Un gagnant et la commande Revanche, avec la table encore reconnaissable. | référence |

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
| [06-verdict-mensonge.png](../../art/style/ui/da7/06-verdict-mensonge.png) | à refaire | E-23. Replacer les deux grandes faces pour dégager les gestes et ajouter la faute. |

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
| [U-revelation-2.png](../../art/style/ui/U-revelation-2.png) | à refaire | E-24. Reprendre le principe de cartes alignées, bande publique et regard libre, D-165. |
| [U-revelation.png](../../art/style/ui/U-revelation.png) | à refaire | E-23. Remplacer le verdict plein centre par le verdict du pupitre, laisser les gestes dégagés. |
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

Le [bloc commun et le prompt de finition D-151](../../art/style/PROMPTS.md#prochaine-retouche--contours-du-pupitre-d-151) servent à préparer le lot 1. Les prompts détaillés des lots suivants se rédigent au moment du lot avec les références retenues. Après chaque lot, vérifier les textes recomposés, le contraste, le filtre par siège et la lecture à 720p avant de montrer les choix au propriétaire.

| Lot | Priorité et ordre des images | Générations de base |
|---|---|---:|
| 1 | **E-20 → E-18 → E-23.** Retoucher d’abord les contours de [05](../../art/style/ui/da7/05-doute-maintien.png) avec le prompt D-151, décliner la finition sur 01, puis recadrer 06. Corrections dans les [notes du premier lot](../../art/style/ui/da7/NOTES.md). | 3 |
| 2 | Table et main. E-16, E-17, E-19, V-01 à V-05. | 8 |
| 3 | Commandes, vérité et dernier doute. E-21, E-22, E-24 à E-29. | 8 |
| 4 | Sorties de table et variantes de lecture. E-30, E-34, E-35, V-06 à V-10. | 8 |
| 5 | Ramassage, autres sièges, événements et exclusion. V-11, V-19 à V-24, V-27. | 8 |
| 6 | Entrée multijoueur. E-06 à E-12, V-12. | 8 |
| 7 | Variantes de connexion et résultat. V-13 à V-18, E-31, E-32. | 8 |
| 8 | Lancement, accueil, sortie du salon, Règles et Options. E-01 à E-05, E-13 à E-15. | 8 |
| 9 | Revanche directe. E-33, V-25, V-26. | 3 |
| 10 | Matières planes et éléments isolés. M-01 à M-08. | 8 |
| 11 | Composants et états. K-01 à K-06. | 6 |
| 12 | Pose, doute, début de révélation. T-01 à T-08. | 8 |
| 13 | Verdict, ramassage, défausse, victoire en attente. T-09 à T-16. | 8 |
| 14 | Verdict de victoire et résultat. T-17, T-18. | 2 |
| Réserve | Jusqu’à 10 corrections ciblées, intégrées au lot si place disponible ou réparties en deux lots de 8 et 2 au maximum. | 10 |

**Budget.** 94 images de base et jusqu’à 10 retouches, soit **104 générations prévues au plafond**. Une seule variante par appel, conformément à D-111. Explorer en 1K, puis exporter en 2K les images retenues depuis leur résultat Flow, y compris les huit sources destinées à l’intégration. Le plafond de 94 exports 2K correspond à une version retenue par entrée. Un export 2K est compté à part des générations. Coût affiché attendu de 0 crédit par appel. Aucun nouvel abonnement prévu.

**Calendrier.** Provision de **3 jours de quota** à environ 50 générations par jour, dont **2 jours** pour les seules 94 images de base à cette cadence. Exemple de répartition au plafond, validation disponible : 43 appels sur les lots 1 à 6, 41 sur les lots 7 à 12, 20 sur les lots 13 à 14 et la réserve. Les délais de revue du propriétaire s’ajoutent. Le compte est en Google AI Plus (D-129). La cadence de 50 est une hypothèse prudente du projet. L’aide Google annonce jusqu’à 100 générations par jour pour Plus et Pro, et un quota séparé pour le 2K. La capacité effective de ce compte reste à mesurer. [Aide officielle Google Flow sur les quotas d’image](https://support.google.com/flow/answer/16729550?hl=en)

**Si Google refuse.** Arrêter le lot au premier refus de quota et conserver les résultats obtenus. Préparer les prompts restants, composer les libellés, vérifier les références en attente, puis reprendre au premier ID manquant après le rétablissement du quota. Recalculer les jours d’après la capacité observée. Un appel dont le coût affiché devient payant attend une décision du propriétaire. [D-98, D-111, D-129](../DECISIONS.md)
