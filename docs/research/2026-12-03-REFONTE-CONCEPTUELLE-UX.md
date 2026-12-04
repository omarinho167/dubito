# Reprendre la conception de Dubito : composition et comportement de l'interface

Recherche du **3 décembre 2026**, cadrée par [D-144](../DECISIONS.md). Première synthèse pour préparer l'étude comparative ; ce document ne choisit pas encore la nouvelle disposition.

## Ce que les recherches précédentes couvrent, et ce qui reste ouvert

La [recherche générale du 1er décembre](2026-12-01-UX-REGLES-GENERALES.md) traite déjà de la hiérarchie, de la lisibilité, des états des boutons et des jeux de référence. L'[étude des zones](2026-12-01-UX-ZONES-ECRAN.md) compare trois placements de messages sur une scène largement conservée. L'[étude de la main](2026-12-02-MAIN-SELECTION.md) approfondit la lecture et la sélection. Elles restent utiles ; leurs propositions étaient contraintes par les décisions de leur date.

L'examen de `art/style/_planches/_archive/2026-12-01-ecran-partie-disposition-a.png` et `2026-12-02-main-regroupee-finale.png` porte sur des captures historiques, dont la seconde recadre surtout la main. Il ne prouve pas l'état actuel en Play. On y voit une grande surface de table, des informations publiques dispersées entre plaques et tas, et des commandes dans un petit panneau latéral. Ce sont des points à comparer, pas des défauts d'usage mesurés.

| Question encore ouverte | Travail nécessaire |
|---|---|
| La caméra et la table créent-elles la bonne place pour lire et agir ? | Comparer des cadrages et proportions différents, au lieu de déplacer uniquement les messages. Préserver la vue assise et faire valider tout changement de principe. |
| Qu'est-ce qui est fixe, suit la scène ou change selon l'état ? | Définir un comportement pour chaque information : ancrage, apparition, disparition, hors-champ, conflit avec une autre zone, transition. |
| Que voit-on quand l'actif ou le tas sort du champ ? | Dessiner explicitement le cas, y compris le retour dans le champ et le lien entre nom, chrono et personnage. |
| Que se passe-t-il entre deux captures propres ? | Vérifier les trajets des cartes, la loupe, le ramassage, les changements d'état et le mouvement continu du regard. |
| Un débutant comprend-il les conséquences ? | Tester les libellés, notamment la différence entre préparer sa pose et juger la dernière annonce, sans lui expliquer d'abord la capture. |
| Tous les écrans parlent-ils le même langage ? | Relier la table, le salon, les règles, les options, les résultats et les erreurs par des composants et des parcours cohérents. |

L’étude initiale a relevé un décalage entre les introductions historiques d’UX et de VISION et la charte du tribunal. Pour la version en vigueur, voir [UX](../UX.md), [VISION](../VISION.md) et [ASSETS §6–7](../ASSETS.md).

## Résultats des sources et conséquences proposées

1. **Les cibles de clic gagnent à être stationnaires.** Game Accessibility Guidelines explique les difficultés d'une interface qui bouge pendant la visée [S1]. Proposition pour Dubito : garder la place et l'ordre des actions durant une décision et un maintien ; adapter leur disponibilité sans les déplacer sous le curseur.
2. **La place d'une zone vide compte aussi.** Le tutoriel officiel de Board Game Arena réserve les dimensions des cartes jouées pour éviter que la disposition saute à leur arrivée [S2]. Transposition proposée : prévoir l'espace de l'ouverture, de la sélection et de la confirmation dès la composition, plutôt que réorganiser tout le bas de l'écran à chaque action.
3. **Un texte doit rester associé à ce qu'il explique.** XAG 114 recommande proximité des libellés, contexte suffisant et cohérence des composants [S3]. Cela ne fixe pas automatiquement l'annonce près du tas : il faut comparer proximité dans la scène et regroupement avec la décision, notamment lorsque le regard tourne.
4. **Une étiquette spatiale demande une gestion des conflits.** Les travaux de Bell, Feiner et Höllerer montrent comment préserver des objets importants et limiter l'ambiguïté des annotations [S4]. La source est ancienne et porte sur des systèmes AR/VR, pas sur un essai de Dubito. Elle justifie d'étudier les contraintes de visibilité ; elle ne prouve pas qu'un placement automatique complexe soit nécessaire ici.
5. **La taille se vérifie dans l'image rendue.** XAG 101 distingue les dimensions réelles des caractères d'une simple valeur de police et traite l'agrandissement [S5]. Pour Dubito, mesurer après réduction à la résolution de livraison ; une maquette Flow ne garantit pas les mêmes tailles ni le même cadrage qu'Unity.
6. **Compréhension, préférence et réussite d'une action sont des mesures différentes.** NN/g distingue réaction visuelle, premier clic et évaluation du comportement [S6]. La capture autonome demandée par le propriétaire est un bon livrable de compréhension ; une jolie image ou une préférence ne démontrent pas le fonctionnement complet.

Ces applications sont des **hypothèses de conception**, à comparer et à valider. Aucun de ces guides ne donne une disposition universelle adaptée à Dubito.

## Fixe, lié au monde, ou dépendant de l'état ?

| Famille | Hypothèse à comparer | Condition d'échec |
|---|---|---|
| Commandes de jeu | Ancrages d'écran stables ; mêmes places pour les mêmes actions. État disponible, indisponible, en cours ou refusé distinct. | Déplacement pendant le clic ou le maintien ; panneau qui cache une information nécessaire à la décision. |
| Main personnelle | Zone réservée ; variantes de présentation permises par D-144. Stabiliser les cibles après l'ouverture d'un groupe. | Valeurs illisibles, cartes impossibles à atteindre, chevauchement avec messages ou commandes. |
| Plaques des joueurs | Lien clair avec le personnage, sans passer sur le visage ; solution explicite quand la plaque est hors champ. | Confusion entre deux joueurs, chrono introuvable, nom rabattu sur un visage. Respecter l'information en 3D de RULES §9. |
| Annonce, manche et tas | Comparer un groupe spatial à une zone de lecture fixe ; décider ensemble du lien avec le tas et des cas hors champ. | Confusion entre annonce publique et préparation privée ; texte non attribuable ; recouvrement des cartes révélées. |
| Messages critiques | Zone prévisible et priorité explicite ; durée liée au sens de l'état, pas seulement à une animation. | Message indispensable remplacé par une notification ordinaire, ou disparition avant lecture possible. |
| Révélation et résultat | Composition dédiée possible, annoncée clairement ; transition et retour à la table à dessiner. | Mauvaises cartes révélées, perte d'identité du perdant, changement de règle implicite ou effets gênants. |

« Dynamique » ne veut donc pas forcément dire « se déplacer ». Le contenu, l'accentuation et la visibilité peuvent suivre l'état tout en gardant une géométrie stable. Si une annotation doit se déplacer, sa relation à l'objet et les conditions du déplacement doivent être compréhensibles. Les seuils éventuels seront mesurés au prototype, pas inventés comme des résultats de recherche.

## Trois compositions à comparer

| Composition | Différence à explorer | Compromis principal |
|---|---|---|
| A — Table et annotations spatiales | Table centrale, informations publiques près de leur objet ; caméra, taille de table et échelle des éléments entièrement réétudiées. | Présence physique forte ; cas hors champ et collisions plus difficiles. |
| B — Table et bande de décision stable | Visages et tas dans la scène ; main, consigne et commandes dans une zone personnelle réservée. | Repères faciles à retrouver ; hauteur de scène disponible plus faible. |
| C — Table recadrée et panneau de décision regroupé | Réserver un côté à la lecture de la situation et à la réponse ; adapter le cadrage pour garder les adversaires et la révélation visibles. | Lecture regroupée ; asymétrie et moindre largeur pour la scène. |

Même style, mêmes noms, mêmes cartes et **même état de partie** pour comparer les compositions. Les différences doivent porter sur l'organisation, pas sur une image plus flatteuse. Décliner ensuite la proposition retenue et sa meilleure concurrente dans les situations chargées. Ces concepts ne modifient pas les règles et ne sont pas encore des maquettes validées.

## Incertitudes et validation

- Les dimensions actuelles et les enveloppes des animations devront être relevées sur des vues récentes ; les anciennes planches ne les garantissent pas.
- Les états proposés doivent rester cohérents avec [RULES](../RULES.md), notamment les informations publiques/privées (§9), le doute (§4.2), la victoire (§6) et les erreurs d'état (§8). Les maquettes ne doivent ni inventer ni recopier une règle.
- Les contraintes de présentation précédemment validées peuvent être rediscutées dans ce périmètre ; chaque remplacement précis devra apparaître dans DECISIONS avant sa mise en œuvre.
- Les guides actuels et les références historiques ci-dessous fondent les hypothèses. Cette première passe ne constitue ni une enquête exhaustive sur les jeux contemporains ni un test utilisateur. L'étude comparative devra compléter les références et chercher des retours récents pertinents, datés et séparés des recommandations des éditeurs.
- Programme de livraison, budget et critères proposés : [fiche DA.7](../fiches/DA.7-refonte-conceptuelle.md). Pas de mise en œuvre Unity avant les choix conceptuels validés.

## Sources consultées

- **S1 — Game Accessibility Guidelines**, [Make interactive elements that require accuracy stationary](https://gameaccessibilityguidelines.com/make-interactive-elements-that-require-accuracy-eg-cursor-touch-controlled-menu-options-stationary/), page vivante non datée, consultée le 03/12/2026.
- **S2 — Board Game Arena Studio**, [Hearts tutorial](https://doc.studio.boardgamearena.com/get-started/tutorials/tutorial-hearts/), documentation officielle vivante, consultée le 03/12/2026 ; passage sur la taille réservée à `LineStock`.
- **S3 — Microsoft**, [XAG 114: UI context](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-114-ui-context), documentation actuelle consultée le 03/12/2026. Les anciennes pages Microsoft Learn renvoient désormais vers docs.xbox.com.
- **S4 — Blaine Bell, Steven Feiner, Tobias Höllerer, Columbia University**, [View Management](https://graphics.cs.columbia.edu/projects/ViewManagement/), travaux UIST 2001/2002, page mise à jour le 30/03/2004, consultée le 03/12/2026. Source des auteurs ; pas une recommandation récente de jeu.
- **S5 — Microsoft**, [XAG 101: Text display](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-101-text-display), documentation actuelle consultée le 03/12/2026.
- **S6 — Megan Chan, Nielsen Norman Group**, [Testing Visual Design: A Comprehensive Guide](https://www.nngroup.com/articles/testing-visual-design/), 13/12/2024, consulté le 03/12/2026. Guide de méthode pour interfaces, sans essai spécifique aux jeux de cartes.
