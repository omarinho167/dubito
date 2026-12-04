# Messages en partie et apprentissage des règles — 4 décembre 2026

**Question.** Comment Dubito doit-il annoncer ce qui se passe à la table (tour sauté, risque d'exclusion, départ, action refusée, réseau instable, hôte parti, fin du chrono) sans que personne ne dise « je n'ai pas vu ce qui s'est passé » ?
Et comment un groupe d'amis, dont un seul connaît le Menteur, apprend-il à jouer en une minute sans tutoriel lourd ?

Complète, sans les refaire, [UX-REGLES-GENERALES](2026-12-01-UX-REGLES-GENERALES.md) (priorités, durées de lecture, une seule place par message), [DOUTE-ET-MENUS](2026-12-03-DOUTE-ET-MENUS.md) (textes de révélation, menus) et [EXPERIENCE-ET-TOURNAGE](2026-12-03-DUBITO-EXPERIENCE-ET-TOURNAGE.md). Règles : [RULES §5–§8](../RULES.md). Ce document propose, il ne change ni les règles ni les décisions.

## Ce qu'on retient

1. **Un état qui dure se lit à sa place, pas dans le message unique.** Le message signale un événement ; l'annonce, le chrono, le dernier doute et le nombre de cartes restent visibles là où ils vivent. Un journal ne remplace pas une table qu'on a eu le temps de voir (M15).
2. **Un seul message à la fois, le plus important remplace l'autre**, sans pile : c'est aussi la règle des « snackbars » de Material Design (M02). La gravité choisit la forme : bande pour l'ordinaire, écran plein pour la fin de session (M01).
3. **Le joueur inactif n'est pas devant son écran au moment où son tour saute.** Un avertissement de 4 s à cet instant sera manqué. Il doit l'attendre au retour, au début de son tour suivant, et rester affiché jusqu'à son action. Un signal Windows (barre des tâches) et un son aident s'il a changé de fenêtre (M16, M17, M06).
4. **Les erreurs parlent simplement, sans blâmer ni plaisanter.** On nomme la cause, on rappelle la règle et on garde la sélection quand elle reste valable. L'humour du tribunal va dans les moments de jeu, jamais dans les refus, le réseau ou l'exclusion (M01, M19).
5. **Le départ de l'hôte est la plainte réseau la plus nette chez Liar's Bar** (« game killing bad »). Dubito a la même règle (RULES §7). Il faut donc au moins la prévenir et l'expliquer clairement. La migration d'hôte reste une question à arbitrer, hors V1 (M30).
6. Dans les 200 avis négatifs les plus utiles de chaque jeu étudié, **les plaintes sur l'absence de tutoriel sont rares** : 0 à 2 %. La triche et le réseau dominent (M30–M34). Le manque de règles n'est donc pas la première cause de rejet, mais il revient chez Liar's Bar et Tabletop Simulator.
7. **Pour un jeu simple, un tutoriel apporte peu** : l'étude CHI 2012 sur 45 000 joueurs ne mesure de gain que dans le jeu le plus complexe (M07). Les guides d'accessibilité préfèrent toutefois l'aide pratiquée en contexte à l'écran de règles seul (M04).
8. **On apprend un jeu dans cet ordre** : but, tour, exceptions au moment où elles arrivent. Un tour d'essai réel vaut mieux qu'un long exposé (M11, M12).
9. **Ceux qui connaissent le Menteur arrivent avec d'autres règles.** Le plus souvent, n'importe qui peut accuser et la valeur monte à chaque tour (M20, M21). La page Règles doit montrer d'abord ce qui change dans Dubito. Une règle différente de celle attendue est vécue comme un bug (avis UNO, M32).
10. **Jackbox intègre l'explication au premier tour**, permet au premier joueur de la passer pour tout le groupe et propose des délais rallongés (M08, M09). C'est le modèle le plus proche d'une soirée entre amis.
11. **L'entraînement contre des bots est courant chez les jeux de cartes, mais reste hors V1 chez nous** (RULES §10). Among Us apprend les gestes avec des mannequins immobiles, sans simuler le jeu social (M13). Un avis Liar's Bar réclame un mode d'entraînement (M30).
12. **L'aide doit se trouver facilement.** Liar's Bar place la sienne sous une icône « ? » en jeu (M14). Un joueur de Tabletop Simulator n'a trouvé le tutoriel qu'en passant par les succès (M33).

## Constats sourcés

### A. Où et comment afficher un événement

- **Choisir la forme selon la gravité.** NN/g demande de placer l'erreur près de sa source, de la rendre visible sans dépendre de la couleur ou de l'animation et d'adapter sa forme à la gravité. Une fenêtre bloquante est réservée aux cas graves. Une erreur ne s'affiche pas avant que la faute ait réellement eu lieu (M01). *Preuve : guide professionnel, fondé sur leurs études d'utilisabilité.*
- **Un message à la fois, sans empilement.** Material Design 1 : un seul message temporaire à l'écran. Le suivant remplace le précédent après sa sortie. Un message important ou demandant deux actions devient un dialogue (M02). *Guide d'application, à transposer.* Cela confirme D-134. La règle de priorité et la formule de durée sont déjà proposées dans [UX-REGLES-GENERALES](2026-12-01-UX-REGLES-GENERALES.md#messages--priorité-durée-et-place).
- **Le journal ne remplace pas la table.** Sur le forum Board Game Arena, des joueurs de Dame de pique demandent 1,5 à 2 s avant que le pli disparaisse. Un participant répond que l'historique existe, d'autres que lire le journal ne remplace pas le temps de voir le pli sur la table (M15). *Témoignages, pas une mesure.* Pour Dubito, l'annonce et le verdict doivent tenir en place ; l'historique complet reste exclu (UX §6).
- **Le joueur parti ne voit pas le message de son absence.** Sur le forum Hearthstone, un joueur distrait par une lecture demande que le jeu revienne au premier plan avec un son au début de son tour. Un autre lui conseille de ne pas lire pendant la partie (M16). *Opinion isolée.* L'API Windows `FlashWindowEx` sert justement à signaler qu'une fenêtre sans focus demande l'attention (M17). Les jeux PC peuvent donc faire clignoter la barre des tâches à leur tour.
- **Exclusion pour inactivité et chrono imposé.** Un avis négatif d'UNO regrette de ne pas pouvoir couper le chrono ou mettre en pause : on est exclu après quelques tours absents et le chrono force la main (M32, 1er juin 2024). *Opinion isolée, utile pour RULES §11 (« l'exclusion au 2e tour sauté est-elle trop sévère ? »).* Au poker, PokerStars fait passer la main et met le joueur en retrait s'il n'a rien misé, sans l'exclure (M18).
- **Le son ne porte jamais seul une information.** Les Game Accessibility Guidelines demandent un équivalent visuel pour toute information sonore essentielle, des sons distincts pour chaque événement important et des volumes séparés (M03, M06). Elles proposent de tester une première partie son coupé (M06).

### B. Erreurs, refus et réseau

- **Écrire une erreur.** NN/g recommande un langage simple, sans code technique, une description précise et un conseil constructif. Ses autres règles : ton neutre sans blâme, garder ce que l'utilisateur a saisi et expliquer brièvement la règle qui a causé le refus. Il déconseille l'humour, qui lasse quand l'erreur se répète, sauf en cas de panne totale (M01). Ce guide s'applique tel quel à RULES §8.2 (« un message explique pourquoi »).
- **Le ton suit l'état émotionnel du lecteur.** Le guide de style de Mailchimp n'admet l'humour que s'il vient naturellement et demande de rester sérieux en cas de doute. Il adapte aussi le ton à quelqu'un d'inquiet ou de perdu (M19). *Guide de marque, pas de jeu, mais transposable au ton du tribunal.*
- **Départ de l'hôte.** Dans les avis Liar's Bar, cinq des 200 avis négatifs les plus utiles décrivent des parties détruites quand l'hôte quitte, souvent juste après avoir perdu. Un testeur la juge prioritaire et propose de transférer l'hôte (M30). Un autre regrette de revenir soudain au menu sans le résultat de la partie. *Avis répétés, surtout dans des salons publics : chez Dubito, entre amis invités, le motif « l'hôte part parce qu'il perd » sera sans doute plus rare.*
- **Déconnexions et retour impossible.** Les avis UNO citent beaucoup de déconnexions et l'impossibilité de revenir : il faut recréer le salon (M32). Dans UNO, un bot remplace le joueur déconnecté. Among Us traite une déconnexion involontaire comme un départ et la sanctionne (M34). *Chez UNO, c'est surtout la fiabilité technique qui est en cause, pas l'interface.* Pour Dubito, il faut distinguer « a quitté », « connexion perdue » et « exclu pour inactivité » afin de ne pas accuser à tort.
- **Le pouvoir d'expulsion de l'hôte en cours de partie.** Dans Buckshot Roulette, l'hôte peut renvoyer un joueur en pleine partie : au moins deux avis négatifs s'en plaignent (M31). Les règles de Dubito ne donnent pas ce pouvoir ; il faut le garder ainsi.

### C. Apprendre les règles

- **Tutoriel et complexité.** Andersen et al. (CHI 2012) ont testé 8 conceptions de tutoriel sur 3 jeux et plus de 45 000 joueurs. Les tutoriels ont augmenté le temps de jeu jusqu'à 29 % seulement dans le jeu le plus complexe. Dans les deux plus simples, l'effet n'est pas significatif (M07). *Preuve expérimentale, sur des jeux solo de réflexion : à transposer avec prudence à un jeu social.*
- **Faire plutôt que lire.** Les GAG jugent le tutoriel interactif plus utile qu'un écran d'instructions, et l'aide intégrée au jeu encore meilleure. Elles recommandent aussi de pouvoir s'entraîner sans risque d'échec (M04, M05). Leur liste contient aussi « rappel des objectifs », « aide contextuelle » et « rejouer les consignes » (M03).
- **Comment on explique un jeu à table.** Meeple Mountain (2016) conseille de commencer par le but, de partir de lui pour présenter les actions et de garder les cas particuliers pour plus tard. Il propose une ou deux manches d'essai qui ne comptent pas (M11). Giant Brain (2021, mis à jour en 2023) donne le même ordre (thème, victoire, tour). Il conseille d'apprendre en jouant, d'expliquer à quoi sert chaque action et de donner une aide-mémoire (M12). *Avis d'animateurs expérimentés, convergents.*
- **Jackbox.** La présentation fonctionne comme un animateur : une seule action demandée à la fois, et le joueur sait toujours ce qu'on attend de lui (M08). Depuis le Party Pack 6, le premier arrivé (VIP) peut passer le tutoriel pour toute la salle. Les délais rallongés sont un réglage (M09). Le guide pour débutants propose de regarder ensemble la vidéo « comment jouer » avant de commencer (M10).
- **Liar's Bar.** Les règles de chaque mode se trouvent en jeu, derrière une icône jaune « ? ». Un joueur demande pourtant une explication sur le forum (M14). Plusieurs avis négatifs regrettent l'absence de tutoriel : un juge que les instructions existent mais que l'interface ne les fait pas comprendre. Un joueur a posé une autre carte que voulu à sa première partie, et un troisième réclame un mode d'entraînement (M30). *Peu d'avis, mais concrets.*
- **Tabletop Simulator.** Ces avis montrent les problèmes d'une table sans règles appliquées : tutoriel introuvable (trouvé via les succès), tutoriel bloquant et impossible à passer, et débutants perdus sans arbitrage (M33).
- **Among Us.** Le mode Freeplay, devenu Practice, est hors ligne. Il sert à apprendre la carte et les gestes face à des personnages immobiles, sans simuler la déduction sociale (M13).
- **Règles traditionnelles.** Dans les versions courantes de Cheat, Bullshit ou I Doubt It, la valeur monte d'un rang à chaque tour et **n'importe quel joueur peut accuser** avant la pose suivante. Certaines variantes gardent la même valeur jusqu'à un défi (M20). Une version française du Menteur laisse aussi tout le monde crier, mais l'accusateur officiel est le premier à gauche (M21). Un avis UNO accuse le jeu d'appliquer des règles inexactes (M32) : l'écart avec ce que l'on connaît surprend.

### D. Ce que donnent les avis Steam (méthode et chiffres)

Le point d'accès JSON `store.steampowered.com/appreviews/…` renvoyait vers l'accueil de la boutique le 3 décembre 2026 (redirection 302 pour tous les jeux testés). Les avis ont donc été lus sur les pages publiques « avis négatifs, les plus utiles » de la communauté Steam : 200 par jeu avec l'interface anglaise. Avec l'interface française, ces pages mélangent les langues. Seule une partie des avis est réellement en français, et elle ne contient presque rien sur nos sujets.

| Jeu (200 avis négatifs) | Triche / pirates | Réseau, déconnexion | Hôte qui part | Tutoriel, consignes | Inactivité, chrono |
|---|---|---|---|---|---|
| Liar's Bar | ≈ 50 | ≈ 12 | 5 | 4 | 0 |
| UNO (Ubisoft) | 2 | ≈ 51 | 0 | 1 | 3 |
| Among Us | ≈ 33 | ≈ 13 | 0 | 0 | 0 |
| Buckshot Roulette | ≈ 5 | ≈ 7 | 2 | 1 | 1 |
| Tabletop Simulator | 2 | ≈ 6 | 0 | 3 | 1 |

Ce comptage par mots-clés est approximatif. Une mention ne prouve pas une plainte, et l'échantillon ne compte que les avis jugés « utiles » sur une longue période. Il indique des ordres de grandeur, pas des fréquences.

## Conséquences pour Dubito

1. **Hiérarchie des messages proposée.** Elle complète la proposition du 1er décembre et D-134. La gravité détermine la place, puis le message le plus important passe en premier.

   | Niveau | Exemples | Forme et place | Durée |
   |---|---|---|---|
   | **N0 — Fin de session** | Hôte parti, connexion à l'hôte perdue, toi exclu | Écran plein ou menu de destination, avec la cause et un seul bouton « Retour au menu ». Jamais dans le message de table. | Jusqu'au clic |
   | **N1 — Te concerne, à corriger maintenant** | Action refusée ou périmée, 5e carte, avertissement d'exclusion | Message unique, au plus près du pupitre. Pour l'avertissement : persistant pendant ton tour (voir 3) | Lecture complète, ou jusqu'à ton action |
   | **N2 — Change la décision de la table** | Dernier doute, révélation | **État** porté par la scène et le pupitre (UX §5), pas un simple message temporaire | Tant que l'état existe |
   | **N3 — Événement public** | « Temps écoulé : Sam passe son tour », « Léa a quitté la partie : ses 9 cartes sont retirées », défausse | Message unique | Formule de lecture, puis s'efface ; abandonné s'il devient faux |
   | **N4 — Signal** | C'est ton tour, 10 dernières secondes | Le chrono, le pupitre et le son portent l'état ; le message ne fait que l'annoncer | Bref ; l'état reste visible |

   Règles : un niveau inférieur n'efface jamais un niveau supérieur. Deux N3 récents se suivent seulement s'ils restent vrais. Rien ne s'affiche pendant la révélation, sauf un départ qui change son issue (RULES §7). Un état qui dure garde sa place même après la fin du message. Sources : M01, M02, M15 ; [UX-REGLES-GENERALES](2026-12-01-UX-REGLES-GENERALES.md). *À arbitrer : D-134 (place exacte du message dans le pupitre B, D-147/D-149).*

2. **Le message ne doit pas recouvrir l'annonce publique.** Dans le pupitre B, l'emplacement du message et la bande où se lit l'annonce d'Hugo doivent rester distincts, ou l'annonce doit revenir dès la fin du message. Une seule place par information (D-133), et l'annonce à juger ne disparaît jamais comme une notification. Sources : M01 (place près de la source), M15. *À arbitrer : D-149 si la bande publique sert aussi aux messages.*

3. **Avertir au retour, pas pendant l'absence.** Au 1er tour sauté, les autres lisent un message N3. Le joueur concerné trouve au **début de son tour suivant** une ligne persistante dans son pupitre : « Ton tour précédent a été sauté. Encore un et tu seras exclu. » Elle disparaît à sa première action confirmée, qui remet le compteur à zéro (RULES §5). Sources : M16, M32, M03. *À arbitrer : UX §5 (« Tour sauté »), qui place aujourd'hui l'avertissement au moment du saut.*

4. **Rappeler l'attention quand la fenêtre est en arrière-plan.** Faire clignoter la barre des tâches au début de son tour et à 10 s de la fin s'il est en arrière-plan. Jouer un son de tour distinct, avec un équivalent visuel. Réglage « Alerter quand c'est mon tour » activé par défaut. Sources : M17, M16, M06, M03. *À arbitrer : UX §7 (sons V1) et options UX §6.4.*

5. **Quatre familles de sons faciles à distinguer**, jamais seules à porter l'information : *ton tour* (doux), *chrono 10 s* (tic régulier, déjà prévu en UX §7), *refus* (bref et sourd), *quelqu'un part ou est exclu* (neutre). Le verdict garde son propre son. Volume des effets séparé. Essai prévu : une partie entière son coupé. Sources : M03, M06. *Touche UX §7 ; les sons sont reportés à l'étape 5.2 (D-138).*

6. **Écrire les refus selon RULES §8.2 sans jargon.** Nommer la cause et la règle, proposer la suite et garder la sélection si elle reste jouable. Exemples :
   - « Trop tard : le temps était écoulé. »
   - « Sam a quitté la partie : son coup ne peut plus être contesté. »
   - « Tu ne peux pas défausser : Léa attend sa victoire. »

   Jamais « désynchronisation », « erreur 3 » ou « action invalide ». Le client se resynchronise sans bruit et ne montre un message que si l'action du joueur a été refusée. Source : M01.

7. **Deux registres de ton.** Le **greffier**, neutre et bref, pour les refus, le réseau, les départs et l'exclusion. Le **tribunal**, plus libre, pour le verdict, la victoire, les titres de la page Règles et les écrans de fin. Aucun jeu de mots dans un message qui peut se répéter. Sources : M01, M19.

8. **Nommer la cause d'un départ sans accuser.** Afficher « a quitté la partie », « connexion perdue » ou « exclu (2 tours sautés) » quand l'hôte connaît la cause. Préciser aussi la conséquence publique : cartes retirées, coup qui n'est plus contestable. Le joueur concerné voit l'explication sur son menu : « Tu as été exclu de la partie de Léa : 2 tours sautés d'affilée. » Sources : M01, M34. *Touche RULES §7 seulement pour la présentation, aucune règle modifiée.*

9. **Prévenir et expliquer le départ de l'hôte.** Quand l'hôte veut quitter, la confirmation précise : « Quitter arrête la partie pour les 3 autres joueurs. » Chez les invités, l'écran de fin dit : « Léa (hôte) a quitté : partie interrompue, sans vainqueur. » Il propose de rejoindre un nouveau salon si l'hôte en recrée un. Sources : M30, M01. *Point à arbitrer, hors V1 : migration d'hôte ou retour après déconnexion (RULES §7 « Pas de migration », « Pas de reconnexion »), d'après les plaintes Liar's Bar et UNO (M30, M32).*

10. **Pas d'historique complet en V1, mais un rappel court à envisager.** La lecture en place passe en premier (proposition 2). Un rappel des **3 derniers événements publics**, sans aucune carte, pourrait figurer dans le récapitulatif Tab. Exemple : « Hugo : 2 × Q · Sam passe · Léa : 1 × Q ». Ce rappel sert celui qui a détourné les yeux. Revers : il facilite le comptage des annonces, qui fait partie du jeu de mémoire du Menteur. Sources : M15, M03 (« rappel des objectifs »). *À arbitrer : UX §6.3 (« pas d'historique des coups ») et D-134.*

11. **Page Règles ordonnée comme une explication à table.** 1) Le but en une phrase (« Vide ta main et survis au dernier doute »). 2) Ton tour : trois choix illustrés. 3) Le doute et qui ramasse. 4) Les exceptions : défausse, dernier doute, chrono et inactivité. Ajouter un encadré **« Tu connais le Menteur ? Trois différences »** :
    - seul le joueur suivant peut douter ;
    - la valeur reste celle de la manche ;
    - le nombre de cartes posé est toujours vrai.

    Ajouter aussi la défausse du tas. Mêmes mots que le pupitre. Sources : M11, M12, M20, M21, M32. *Précise UX §6.3, qui prévoit déjà la page illustrée.*

12. **Règles accessibles pendant la partie.** Mettre une entrée « Règles » dans le menu Échap. Elle indique « Le chrono continue » puisque rien ne s'arrête en réseau. Le salon montre « Règles » à tous les joueurs, pas seulement à l'hôte. Sources : M14, M33. *À arbitrer : UX §6 (le menu en partie n'est pas encore décrit).*

13. **Option de salon « Première partie », choisie par l'hôte (modèle Jackbox).** Elle active pour toute la table une ligne d'aide **la première fois** que chaque situation se présente : ouvrir le tas, être répondant, pouvoir défausser, dernier doute. Elle suggère aussi le chrono de 90 s (déjà permis par RULES §5). La première arrivée de chaque cas sert de tour d'essai réel, sans changer aucune règle. Sources : M07, M04, M08, M09, M11. *À arbitrer : UX §6.3 (« pas de bulles d'aide ») et D-135, qui ne prévoit que des rappels de touches.*

14. **Pas d'entraînement contre des bots en V1** (RULES §10). Si la demande revient en playtest, la version la moins coûteuse serait une table d'essai solo avec des mannequins qui ne doutent jamais. Elle servirait seulement à apprendre la sélection, l'annonce et le maintien de Douter, comme le mode Practice d'Among Us. Sources : M13, M05, M30. *À arbitrer après la V1 : RULES §10.*

15. **Garder l'hôte sans pouvoir d'expulsion en cours de partie.** Le chrono et l'exclusion automatique (RULES §5) suffisent. Un renvoi par l'hôte serait vécu comme injuste. Source : M31.

## Incertitudes à tester en playtest

- **Retour d'absence.** Une personne quitte la table pendant deux tours puis revient : comprend-elle seule qu'elle a été sautée et ce qu'elle risque ? Le clignotement de la barre des tâches l'a-t-il fait revenir ?
- **Regard détourné.** Pendant la pose d'Hugo, un joueur regarde ailleurs pendant 5 s. Peut-il dire ensuite qui a posé combien, et ce qui reste contestable ? Le rappel des 3 derniers événements est-il réclamé ?
- **Collisions.** Un départ arrive pendant un avertissement, ou un refus pendant le dernier doute. Le message le plus important gagne-t-il sans faire disparaître l'état ?
- **Ton.** Les joueurs trouvent-ils les messages du greffier froids ou reposants ? L'humour du verdict lasse-t-il après 20 révélations ?
- **Apprentissage à 4 dont 3 débutants.** Combien de temps avant le premier doute volontaire ? L'ami qui connaît le Menteur réclame-t-il l'accusation par n'importe qui ou la valeur montante ? L'encadré « Trois différences » est-il lu ?
- **Option « Première partie ».** Les lignes d'aide gênent-elles les habitués à la même table ? Un seul réglage pour toute la table suffit-il, ou faut-il un choix par joueur ?
- **Exclusion au 2e tour sauté** (RULES §11). Combien de joueurs sont exclus pour une absence courte, par exemple une sonnette ? Avec un avertissement visible au retour, est-ce encore jugé trop sévère ?
- **Fin par départ de l'hôte.** Le groupe se reforme-t-il vite ? La phrase de l'écran de fin évite-t-elle de croire à un plantage ?
- **Son coupé.** Une partie entière peut-elle être suivie sans son (M06) ?

## Sources

Consultées les 3 et 4 décembre 2026. Seules les pages réellement ouvertes et lisibles sont citées. Les pages de Game UI Database (403), un article Medium sur les « Jack Principles » (403), Game8 (403) et un site français de règles (domaine introuvable) n'ont pas pu être lus et ne sont pas utilisés. Les avis Steam datés sans année (« Posted: July 20 ») sont de 2026.

- **M01 — Tim Neusesser et Evan Sunwall, Nielsen Norman Group**, [Error-Message Guidelines](https://www.nngroup.com/articles/error-message-guidelines/), **14 mai 2023**. Douze règles : place, gravité, langage clair, ton sans blâme ni humour, garder la saisie, expliquer la règle.
- **M02 — Google, Material Design 1**, [Snackbars & toasts](https://m1.material.io/components/snackbars-toasts.html), archive de Material Design 1, non datée. Un seul message à la fois, sans empilement ; dialogue pour le message important.
- **M03 — Game Accessibility Guidelines**, [Full list](https://gameaccessibilityguidelines.com/full-list/), guide vivant, non daté. Catégories cognitive et auditive : tutoriels interactifs, aide contextuelle, rappel des objectifs, sons distincts, volumes séparés.
- **M04 — Game Accessibility Guidelines**, [Include interactive tutorials](https://gameaccessibilityguidelines.com/include-interactive-tutorials/), non daté. Pratique guidée préférée à l'écran de règles ; aide intégrée au jeu encore meilleure.
- **M05 — Game Accessibility Guidelines**, [Include a means of practicing without failure](https://gameaccessibilityguidelines.com/include-a-means-of-practicing-without-failure-such-as-a-practice-level-or-sandbox-mode/), non daté. Entraînement sans risque d'échec.
- **M06 — Game Accessibility Guidelines**, [Ensure no essential information is conveyed by sounds alone](https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-sounds-alone/), non daté. Équivalent visuel des alertes sonores ; test son coupé.
- **M07 — Andersen, O'Rourke, Liu et al., CHI 2012**, [The Impact of Tutorials on Games of Varying Complexity](https://grail.cs.washington.edu/projects/game-abtesting/chi2012/), **2012**. Plus de 45 000 joueurs : gain des tutoriels seulement dans le jeu le plus complexe.
- **M08 — Hal Koss, Built In**, [These Design Principles Made Jackbox a Party Game Phenomenon](https://builtin.com/media-gaming/jackbox-games-design-party-pack), **19 juin 2020**. Animateur, une action à la fois, interface simple pour les non-joueurs.
- **M09 — Jackbox Games**, [Responding to Your Questions from the Jackbox Customer Survey](https://www.jackboxgames.com/blog/responding-to-your-questions-from-the-jackbox-customer-survey), **14 novembre 2022**. Le VIP passe le tutoriel pour la salle ; délais rallongés en réglage.
- **M10 — Belia Portillo, Jackbox Games**, [A Guide to Jackbox Games for Tech and Gaming Novices](https://www.jackboxgames.com/blog/a-guide-to-jackbox-games-for-tech-and-gaming-novices), **5 juillet 2020**. Regarder ensemble la vidéo « comment jouer » avant de commencer.
- **M11 — E. Longwell, Meeple Mountain**, [“The Goal of the Game is to Win” – How to Teach Games](https://www.meeplemountain.com/articles/the-goal-of-the-game-is-to-win-how-to-teach-games-in-an-engaging-way-that-sticks/), **23 juillet 2016**. But d'abord, cas particuliers ensuite, manches d'essai.
- **M12 — Iain McAllister, Giant Brain**, [How to Teach Games Part 1 – The Fundamentals](https://giantbrain.co.uk/2021/09/22/how-to-teach-games/), **22 septembre 2021**, mis à jour le 6 juillet 2023. Ordre thème, victoire, tour ; apprendre en jouant ; aide-mémoire.
- **M13 — Maria Meluso, Screen Rant**, [How to play Among Us solo (Freeplay mode)](https://screenrant.com/play-among-us-solo-freeplay-mode-practice), **2 avril 2021**. Entraînement hors ligne avec mannequins immobiles, sans jeu social.
- **M14 — Big Red One et réponses, communauté Steam Liar's Bar**, [rules](https://steamcommunity.com/app/3097560/discussions/0/603018753649740391), **7 janvier 2025**. Règles par mode derrière l'icône « ? » en jeu ; touches.
- **M15 — Fil du forum Board Game Arena (Dame de pique)**, [Cards disappear too quickly](https://forum.boardgamearena.com/viewtopic.php?p=82577), **10 mars – 9 juillet 2021**. Demande d'un délai de 1,5 à 2 s ; le journal ne remplace pas la table.
- **M16 — Forum officiel Hearthstone**, [Feature request: Bring to front at start of turn](https://us.forums.blizzard.com/en/hearthstone/t/feature-request-bring-to-front-at-start-of-turn/103685), **6 mars 2023**. Demande d'alerte sonore et de retour au premier plan au début du tour.
- **M17 — Microsoft Learn**, [FlashWindowEx function](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-flashwindowex), mise à jour **1er juillet 2025**. Clignotement de fenêtre pour signaler qu'elle demande l'attention.
- **M18 — PokerStars**, [Decision time and time bank](https://www.pokerstars.com/help/articles/trn-time-bank/220398/), aide officielle non datée. Temps écoulé sans mise : main passée et joueur en retrait ; bouton TIME près de l'échéance.
- **M19 — Mailchimp**, [Voice and Tone](https://styleguide.mailchimp.com/voice-and-tone/), © 2023. Humour seulement s'il est naturel ; ton adapté à l'état du lecteur.
- **M20 — Wikipédia (anglais)**, [Cheat (game)](https://en.wikipedia.org/wiki/Cheat_(game)), page vivante consultée le **4 décembre 2026**. Valeur montante, accusation par n'importe qui, variantes.
- **M21 — Règles du Jeu.net**, [Règles de jeu du Menteur](https://www.regles-du-jeu.net/regles-de-jeu-du-menteur/), non daté. Version française (cases de personnages) : tout le monde peut crier, accusateur officiel à gauche.
- **M30 — Avis négatifs Steam, Liar's Bar** ([liste des avis négatifs les plus utiles](https://steamcommunity.com/app/3097560/negativereviews/?browsefilter=toprated&l=english)) :
  - [arkoi, 6 oct. 2024](https://steamcommunity.com/id/arkoi/recommended/3097560/) — départ de l'hôte jugé prioritaire, transfert d'hôte proposé ;
  - [13 oct. 2024](https://steamcommunity.com/profiles/76561197999212085/recommended/3097560/) — l'hôte part quand il perd, la partie est effacée ;
  - [29 oct. 2024](https://steamcommunity.com/profiles/76561198092267530/recommended/3097560/) — retour soudain au menu sans résultat ;
  - [15 nov. 2024](https://steamcommunity.com/profiles/76561199070833975/recommended/3097560/) — tout le salon expulsé au départ de l'hôte ;
  - [uknownada, 10 nov. 2024](https://steamcommunity.com/id/uknownada/recommended/3097560/) — pas de tutoriel, consignes mal amenées par l'interface ;
  - [27 juin 2025](https://steamcommunity.com/profiles/76561198031571564/recommended/3097560/) — symboles non expliqués, mauvaise carte posée à la première partie ;
  - [20 oct. 2024](https://steamcommunity.com/id/REALiNSaNgAMingGODPrODIgY/recommended/3097560/) — demande d'un mode solo pour s'entraîner.
- **M31 — Avis négatifs Steam, Buckshot Roulette** :
  - [23 janv. 2025](https://steamcommunity.com/profiles/76561198128255283/recommended/2835570/) et [23 déc. 2024](https://steamcommunity.com/profiles/76561199098915670/recommended/2835570/) — l'hôte peut expulser en pleine partie ;
  - [maxspecter, 3 nov. 2024](https://steamcommunity.com/id/maxspecter/recommended/2835570/) — temps d'attente entre les tours en multijoueur.
- **M32 — Avis négatifs Steam, UNO (Ubisoft)** :
  - [1er juin 2024](https://steamcommunity.com/profiles/76561198210051964/recommended/470220/) — impossible de couper le chrono ou de mettre en pause, exclusion après quelques tours d'absence ;
  - [Jobko, 19 mars 2026](https://steamcommunity.com/id/Jobko/recommended/470220/) — salon à recréer après chaque déconnexion ;
  - [7 juin 2026](https://steamcommunity.com/profiles/76561198392422179/recommended/470220/) — impossible de revenir après une déconnexion ;
  - [zero_filth, 24 juin 2018](https://steamcommunity.com/id/zero_filth/recommended/470220/) — bot à la place du joueur déconnecté ;
  - [13 déc. 2025](https://steamcommunity.com/id/heymemesaucemichaelhere/recommended/470220/) — règles jugées différentes de celles qu'on connaît.
- **M33 — Avis négatifs Steam, Tabletop Simulator** :
  - [13 déc. 2025](https://steamcommunity.com/profiles/76561199021075987/recommended/286160/) — tutoriel trouvé seulement via les succès ;
  - [21 janv. 2017](https://steamcommunity.com/profiles/76561198039727936/recommended/286160/) — tutoriel bloquant et impossible à passer ;
  - [17 févr. 2018](https://steamcommunity.com/profiles/76561198425746213/recommended/286160/) — débutants perdus sans règles appliquées.
- **M34 — Avis négatif Steam, Among Us**, [6 sept. 2025](https://steamcommunity.com/profiles/76561198129923270/recommended/945360/). Déconnexions traitées comme un départ volontaire, avec pénalité.

Sources déjà utilisées et non reprises ici : durées de lecture, XAG 101–116, Fluent, Hearthstone, Marvel Snap et Balatro dans [UX-REGLES-GENERALES](2026-12-01-UX-REGLES-GENERALES.md#sources) ; visibilité de l'état et XAG 114–115 dans [DOUTE-ET-MENUS](2026-12-03-DOUTE-ET-MENUS.md).
