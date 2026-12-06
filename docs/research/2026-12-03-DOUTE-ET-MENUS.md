# Douter d’Hugo et revenir au jeu

Étude de conception du 3 décembre 2026 pour DA.7. Les dispositions B validées servent de référence pour le pupitre. Les séquences, textes et mises en scène proposés ici servent à préparer les futures maquettes. Les règles et les cas limites sont définis dans [RULES §4.2, §5–9](../RULES.md) et [CASES](../CASES.md).

La présentation et les pronoms de cette étude précèdent D-186. Pour la composition plein écran commune, les textes publics et le retour à la table, suivre [UX §5](../UX.md#5-moments-clés) et [P-13 à P-15](../fiches/DA.7-inventaire-maquettes.md#partie-à-la-table).

## La scène à faire comprendre

Hugo a annoncé **2 × Q**. Le tas contient **7 cartes**. Dans le scénario de référence à quatre, Hugo et toi avez 11 cartes chacun, Léa en a 12 et Sam 11. Tu as déjà commencé à choisir tes propres cartes. Le joueur doit pouvoir raconter la séquence dans cet ordre : **« J’ai contesté Hugo. J’ai vu ses deux cartes. Je comprends le verdict. Je sais qui ramasse et à qui c’est. »**

Deux variantes avec le même cadrage et la même annonce permettent de juger l’interface. Dans la première, Hugo a posé **Q♠ + 7♥**. Dans la deuxième, il a posé **Q♠ + Q♦**. Les cinq cartes des coups précédents restent face cachée. Le réflexe à préserver est de comparer l’annonce et les faces visibles dans une seule zone de lecture, même si le tas réel est hors champ.

## Ordre et point de vue

| Moment | Toi, le douteur | Hugo, le poseur | Léa et Sam, les témoins |
|---|---|---|---|
| 1. Maintien | « Douter · maintenir » se remplit à l’endroit du bouton. L’annonce et ta sélection restent lisibles. Un relâchement avant la fin vide la jauge et tu reprends ta décision. | Tour en cours. Ses propres cartes et les informations publiques. | Même état public. Chacun voit sa propre main. |
| 2. Demande envoyée | Si l’attente se remarque, « Doute envoyé… » dans le pupitre. Bloquer les envois concurrents. Le chrono suit l’hôte. En cas de refus, message concret et affichage de l’état reçu. | Présentation du tour en cours jusqu’à la décision de l’hôte. | Idem. |
| 3. Doute accepté | Le pupitre passe de la préparation privée à « Tu doutes d’Hugo ». L’annonce reste à sa place. Chrono en pause et commandes verrouillées. C’est le début possible du geste de contestation. | « [Prénom] doute de toi ». Même annonce et même pause. | « [Prénom] doute d’Hugo ». Même annonce et même pause. |
| 4. Cartes retournées | Deux cartes dans une rangée lisible au centre du regard, à côté du rappel « Hugo a annoncé 2 × Q ». | Les deux mêmes cartes, dans le même ordre. | Les deux mêmes cartes, dans le même ordre. |
| 5. Verdict | « Hugo a menti » ou « Hugo a dit vrai », accompagné d’un repère lisible sur les faces. Une phrase désigne le destinataire des cartes. | Même verdict, avec « Tu ramasses les 7 cartes » si Hugo ramasse. | Même verdict, et nom du joueur qui ramasse. |
| 6. Conséquence | Le tas entier suit le destinataire confirmé. Tes propres faces deviennent consultables dans tes groupes si tu ramasses. La sélection du tour précédent laisse place au nouvel état. | Le nombre de cartes et l’épaisseur du paquet traduisent le nouvel état. S’il ramasse, Hugo découvre en privé les faces restées cachées. | Voient le trajet du tas et les comptes. Le pupitre indique la prochaine personne active, ou le résultat final. |

Le maintien et les choix de cartes restent privés. Aucune réaction de personnage ne doit permettre de reconnaître un bluff avant les premières faces. Le geste public de contestation part après acceptation. Une révélation automatique, par exemple si Hugo quitte la partie alors que sa victoire est en attente, emploie la même structure de lecture avec une cause neutre et aucun personnage crédité d’un doute. [RULES §7–9](../RULES.md)

### Les sorties à maqueter

| Cas de référence | Texte de conséquence proposé | État suivant |
|---|---|---|
| Hugo a menti, tour ordinaire | « Hugo ramasse les 7 cartes. À toi d’ouvrir. » | Ouverture par le douteur et chrono complet à la reprise. |
| Hugo a dit vrai, tour ordinaire | « Tu ramasses les 7 cartes. Léa ouvre. » | Le douteur passe la main à son suivant, Léa dans cet exemple. |
| Dernier doute, Hugo a menti | « Victoire annulée. Hugo ramasse les 7 cartes. » | Retour au jeu et ouverture selon RULES §4.2. |
| Dernier doute, Hugo a dit vrai | « Hugo a dit vrai. Hugo gagne. » | Résultat de partie après la résolution. Un éventuel mouvement du tas suit la destination envoyée par l’hôte. |
| Tour expiré ou départ concurrent | « Temps écoulé » ou « Hugo a quitté la partie », selon l’état reçu. | Si l’hôte refuse la commande, aucun début de révélation anticipé. Si la révélation est déjà ouverte, la destination finale vient de RULES §7. Le départ de l’hôte mène à la fin de session sans résultat de jeu. |

### Mise en scène à essayer

- **Lire avant d’interpréter.** Le nom, l’annonce, les faces retournées et la conséquence sont les repères principaux. Donner au verdict un emplacement stable qui laisse voir les indices des cartes et les visages. Afficher le verdict quand le joueur a pu voir le dernier retournement. Dans l’exemple avec un 7, un repère de forme ou de texte peut identifier la carte qui ne correspond pas à Q. Le son et la couleur renforcent ce que les mots et les cartes expliquent. [Xbox XAG 103](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-103-additional-cues)
- **Repartir du même siège.** Le léger rapprochement prévu dans UX §5 reste une piste. Si le joueur regarde ailleurs, tester un rappel des cartes à un emplacement d’écran réservé pendant la révélation. Préférer une lecture stable à un recadrage brusque. En animations réduites, les cartes apparaissent directement et restent lisibles avec le verdict jusqu’à la transition autorisée par l’hôte. L’option agit sur la présentation locale et conserve les mêmes informations. [Xbox XAG 117](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-117-visual-distractions-motion)
- **Le rythme suit l’état de partie.** Les trois secondes de l’UX sont un repère à éprouver, notamment avec quatre cartes et un nom long. Mesurer le temps réellement disponible entre dernière face, verdict et retour des commandes. Si un client reçoit la révélation tard, tester une version condensée avec toutes les faces et le résultat. Éviter qu’un mouvement décoratif masque un nouveau tour ou prive le joueur d’une partie de son chrono. [UX §1, §5 et §8](../UX.md) · [NN/g, visibilité de l’état](https://www.nngroup.com/articles/visibility-system-status/)

## Les gestes à filmer

S’appuyer sur l’[installation iPhone déjà préparée](2026-12-03-DUBITO-EXPERIENCE-ET-TOURNAGE.md) pour le cadrage, l’éclairage, les hauteurs et la pose de départ. Le paquet reste en main droite selon D-110. Prendre deux variantes de chaque geste prioritaire, une discrète et une plus marquée. Laisser une seconde neutre avant et après. Les durées ci-dessous servent à la prise de référence et ne fixent pas la durée en jeu.

| Prise | Ce que tu joues | Repère utile et exploitation |
|---|---|---|
| `doute_conteste` · 3–4 s | Assis, regarde Hugo, penche légèrement le buste et présente la main libre vers lui, puis relâche-la. | Noter le point culminant du geste. Utilisable juste après acceptation, depuis le siège du personnage ou vu par les autres. |
| `doute_attente` · 4–5 s | Regard vers le tas puis retour au repos. Faire une prise qui convient aussi bien à quelqu’un qui a bluffé qu’à quelqu’un qui dit vrai. | Sert au court temps avant les faces. Variante réutilisable pour l’accusé et les témoins. |
| `doute_recul` et `doute_soulagement` · 2–3 s chacune | Petit recul ou épaules qui tombent pour la première. Expiration et sourire discret pour la seconde. Revenir au repos à chaque fois. | Réactions déclenchées après le verdict, attribuées selon le rôle et la conséquence. Conserver buste et tête exploitables même si le visage doit être animé séparément. |
| `doute_ramasse` · 4–5 s | Avec la main libre, tire un petit paquet repéré vers toi, soulève-le et rejoins ta main droite. Faire la même prise avec un paquet plus épais seulement si la première est lisible. | Noter le premier contact, le soulèvement et le raccord avec la main droite. Une prise générique sert à Hugo comme au douteur. Le jeu traite la quantité et le trajet exacts. Si le pilote de ramassage existe déjà et permet ces repères, le réutiliser. |
| `doute_marteau` · après placement à l’écran | Si le marteau est atteignable dans le décor final, filmer à part prise, frappe légère et repose sur un repère. | Noter le contact de frappe. Le geste de contestation peut être exploité séparément. Éviter de lier le mouvement ou le son au maintien du bouton. |

Filmer en priorité **contester et ramasser**, puis les réactions avant et après verdict. Les cartes qui se retournent, le trajet précis du tas, le chrono et les textes sont des éléments pilotés par le jeu. Une courte prise de retournement peut servir de référence de rythme si nécessaire. Pour chaque clip, garder le nom, le rôle, l’angle, le paquet utilisé et les moments de contact. Vérifier la lisibilité à vitesse normale puis au ralenti, notamment le pied, le poignet et la jonction des cartes. Le geste du joueur local et celui vu de l’autre côté de la table peuvent demander un cadrage différent.

## Menus et panneaux à revoir

Lecture du parcours V1 et des composants [LobbyScreen](../../unity/Assets/Dubito/Presentation/LobbyScreen.cs), [TableActionPanel](../../unity/Assets/Dubito/Presentation/TableActionPanel.cs) et [TableMessages](../../unity/Assets/Dubito/Presentation/TableMessages.cs). Il s’agit d’un audit textuel. La priorité indique le coût d’une incompréhension pour le joueur.

| Surface | Priorité et raison | Proposition pour la future maquette |
|---|---|---|
| **Rejoindre / erreurs** | Haute. Un invité bloqué n’atteint jamais la table. Le code est déjà un chemin réellement utilisé. | Accès clair depuis l’accueil, champ avec format attendu, code conservé en cas de refus. Tester code invalide, salon plein, partie commencée et Steam fermé. Chaque message indique l’action réalisable. |
| **Salon hôte et invité** | Haute. Les deux rôles n’attendent pas la même chose. | Même disposition, repères nom et statut, invitation et copie de code faciles à trouver. L’invité voit « En attente de l’hôte » quand il est prêt. L’hôte voit ce qui empêche de lancer et peut repérer les réglages. Le bouton indique le passage vers l’overlay Steam. |
| **Résultat / revanche** | Haute. Il doit expliquer qui a gagné et garder le groupe ensemble s’il veut rejouer. | Afficher gagnant et cause quand l’état permet de la nommer, puis actions. En réseau, le code actuel réserve la relance à l’hôte. L’invité reçoit un libellé d’attente au même endroit et garde une sortie claire. Traiter le départ de l’hôte comme une fin de session. |
| **Confirmations à la table** | Haute pour Défausser. Le premier clic peut être compris comme une sélection de cartes de sa main. | Confirmer près du bouton, avec le nombre de cartes du tas et l’effet sur le tour. Annuler revient à la sélection si l’état est encore valable. « Quitter la partie » explique la conséquence en réseau là où cette action est proposée. |
| **Règles** | Haute pour un nouveau joueur. C’est l’aide V1 retenue. | Une page accessible depuis accueil et salon, organisée autour de questions concrètes. Commencer par « Que peux-tu annoncer ? » et « Qui ramasse ? ». Donner un exemple du dernier doute avec les mêmes termes que le pupitre et un retour clair vers l’écran d’origine. |
| **Accueil** | Moyenne. Une hiérarchie claire suffit au premier essai. | Mettre Créer/Rejoindre ensemble. Règles et Options sont faciles à retrouver. Tester la recherche de ces commandes et la compréhension des libellés, puis définir l’habillage. |
| **Options** | Moyenne. L’effet du réglage doit être clair avant de jouer. | Volume, sensibilité et réduction des animations selon UX §6. Expliquer l’effet de cette dernière sur la révélation et prévoir un moyen de revenir aux valeurs par défaut. Si l’accès en partie est retenu, son intitulé doit éviter de laisser croire qu’il suspend le chrono partagé. |

Critères communs aux menus : un bouton décrit une destination ou une conséquence, les confirmations gardent une sortie explicite, et les champs conservent les données utiles après une erreur. Donner un retour visible pendant connexion, copie ou attente de l’hôte. Tester les pseudos longs et les libellés sur deux lignes à 720p. [Xbox XAG 114](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-114-ui-context) · [Xbox XAG 115](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-115-error-messages)

## Briefs des futures maquettes et vérification

- **Table, doute en cours.** Disposition B, même tribunal, même siège et mêmes comptes que dans le scénario de référence. Montrer le maintien privé à une fraction de la jauge, avec les deux annonces encore distinctes. Les adversaires attendent. Cette vue sert à tester « Puis-je encore annuler ? ».
- **Table, révélation et résolution.** Partir du même scénario. Montrer une première face, puis l’état avec toutes les faces et le verdict. Préparer les deux issues `Q♠ + 7♥` et `Q♠ + Q♦`. Pour le dernier doute, reprendre la vue B correspondante et vérifier les issues de victoire séparément. Décliner au moins un verdict du point de vue d’un témoin. Un carnet de séquence garde le passage entre instants et les variantes caméra réduite.
- **Parcours hors table.** Lot initial : rejoindre avec erreur récupérable, salon invité prêt et salon hôte avant lancement, résultat côté hôte et côté invité. Deuxième lot : règles, options et accueil. Chaque futur prompt précisera l’écran d’entrée, la raison d’attendre ou d’agir, le libellé de la commande et la destination. [Fiche DA.7](../fiches/DA.7-refonte-conceptuelle.md)

Faire un essai à quatre avec compteur de sept cartes, puis vérifier un duel et une table de six avec un personnage hors champ. Inclure un maintien relâché, une demande refusée à la limite du chrono, une révélation de quatre cartes, la réduction des animations, un départ pendant le verdict et une fin de session. Demander à chaque personne de nommer qui est contesté, combien de cartes elle devrait voir, qui ramasse ou gagne, et qui peut agir ensuite. Tester également une arrivée par code, une erreur récupérable et une revanche par l’hôte. Les comportements et la lecture à vitesse réelle se vérifieront en jeu. Les maquettes pourront montrer les états à comparer.
