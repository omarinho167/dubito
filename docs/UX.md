# Dubito : expérience joueur (V1)

> Ce que le joueur voit, peut faire et ressent. Les règles elles-mêmes sont dans [RULES.md](RULES.md).
> La charte du tribunal figure dans [ASSETS §6–8](ASSETS.md). La [fiche DA.7](fiches/DA.7-refonte-conceptuelle.md) décrit le travail de conception en cours. Les deux vues B validées sont référencées dans [D-149](DECISIONS.md).

## 1. Principes

1. **Le jeu marche avant d'être beau.** Formes simples, couleurs unies, textes lisibles.
2. **L'écran répond toujours à 4 questions** : c'est à qui ? quelle est l'annonce à juger ? qu'est-ce que je peux faire maintenant ? combien de cartes a chacun ?
3. **L'affichage suit l'hôte, il ne décide jamais.** Une animation montre un résultat déjà validé. Si un état plus récent arrive, l'animation se termine vite ou saute.
4. **Rien n'est cliquable sans raison.** Une action impossible est grisée et explique pourquoi au survol.

## 2. La scène

- **Caméra** : à la 1re personne, assis à sa place. On tourne la tête en **maintenant le clic droit** et en bougeant la souris, dans une limite (environ ±60° à gauche/droite, un peu en haut/bas). Sans clic droit, le curseur est libre pour cliquer. Pas de déplacement.
- **Table** : ronde, de 2 à 6 places réparties régulièrement. On est toujours placé face au centre. Le joueur suivant est assis à sa droite (D-55).
- **Adversaires** : personnages stylisés simples assis (en phase 2 : mannequins neutres, `ASSETS.md`), avec **nom Steam** et **couleur** de siège. Affichage du nom et du compte selon D-175.
- **Main des adversaires** : chacun tient ses cartes de dos en **paquet serré dans une main** (D-92), dont l'épaisseur suit le nombre ; l'autre main reste libre pour les gestes. Le nombre exact est affiché en 3D au-dessus du joueur (`RULES §9`).
- **Sa propre main** : les cartes sont regroupées par valeur dans des positions stables. Seul le groupe survolé s’ouvre et s’agrandit, même après un gros ramassage. Les cartes choisies se soulèvent. Voir la [fiche de la main regroupée](fiches/5.1-main-regroupee.md) et D-150.
- **Tas** : au centre, cartes de dos. Son nombre de cartes est affiché, ainsi que la **valeur de manche** en grand (ou « Ouverture libre » si le tas est vide).
- **Dernière annonce** : dans les deux vues B du répondant, le pupitre garde visible l’annonce publique. Pendant la sélection, la préparation privée se lit près de Jouer ([D-149](DECISIONS.md)).
- **Joueur actif** : son siège est mis en évidence par la lumière et le pupitre affiche le tour et le chrono (D-158, D-173).

## 3. Actions possibles

Quelles actions sont possibles : voir la matrice de `RULES §4`. Côté affichage :

- les trois boutons sont en bas à droite, à côté de la main, pendant son tour (D-185). Ils sont grisés quand l’action est impossible.
- **Douter est mis en avant** (couleur, pulsation légère) quand on peut douter, surtout face à une victoire en attente ;
- hors de son tour, la bande publique du pupitre (dernière annonce, joueur actif, chrono) reste visible à la même place ; seuls les boutons et la préparation disparaissent ou se grisent (D-158).

Message au survol d'une action grisée, exemples : « Ce n'est pas ton tour », « Rien à douter : le tas est vide », « Interdit : Léa attend sa victoire ».

Au repos, au survol, à l’appui et au maintien, chaque commande doit rester identifiable et à la même place. La [matrice des retours](fiches/DA.7-inventaire-maquettes.md#matrice-des-retours-et-des-effets) précise les états à représenter. La finition retenue est décrite en D-151.

## 4. Interactions (souris + clavier)

### Jouer

1. **Clic gauche sur une carte** de sa main (sélection à la souris uniquement, D-57) : elle se soulève (sélectionnée). Nouveau clic : elle redescend. Maximum 4 cartes ; la 5e est refusée avec un message.
2. Le **panneau d'action** (petit, en bas de l'écran, seulement pendant son tour) affiche l'annonce :
   - **Ouverture** : choix de la valeur (A à K), le nombre suit la sélection : « 2 × [ Q ▾ ] ».
   - **Manche en cours** : valeur fixe, le nombre suit la sélection : « 2 × Q ».
3. **Confirmer** bloque les boutons pendant l’attente. Le trajet vers le tas commence à la confirmation d’une pose appliquée. Au dernier doute, Jouer mène au résultat de victoire. Les cartes du répondant restent dans sa main. [RULES §6](RULES.md#6-victoire)

### Douter

- Bouton **Douter** : **maintenir** environ 0,6 s pour valider (pas de clic accidentel). Une jauge se remplit.
- Le maintien et sa jauge sont visibles par le joueur qui agit. La révélation commence à l’acceptation par l’hôte. Voir l’[étude de conception du doute](research/2026-12-03-DOUTE-ET-MENUS.md) pour les propositions par point de vue.

### Défausser

- Bouton **Défausser** : un clic, puis une confirmation légère (« Retirer les 7 cartes du tas et passer ton tour ? »).

### Raccourcis clavier

| Touche | Action |
|---|---|
| Entrée | Confirmer Jouer |
| D (maintenir) | Douter |
| Échap | Annuler la sélection ou fermer le panneau au premier plan. À la table libre, ouvrir le [menu Échap](fiches/DA.7-inventaire-maquettes.md#partie-à-la-table). |
| Tab (maintenir) | Récapitulatif de la table : joueurs, cartes, ordre |

## 5. Moments clés

- **Pose d’un adversaire**. À l’acceptation, ses cartes glissent de dos vers le tas. L’annonce apparaît avec un son discret.
- **Doute** (D-186). Une interface plein écran s’ouvre sur un fond commun de tribunal assombri. Tous les sièges voient la même annonce, les mêmes grandes cartes au centre et le même verdict. L’écran montre les seules cartes publiques du dernier coup. Les mains et actions de table restent derrière cette interface. En mouvement normal, les cartes se retournent une par une. Le verdict (« MENSONGE » ou « VÉRITÉ ») et sa conséquence s’affichent sous les cartes. Le retour à la table suit l’état confirmé par l’hôte. [RULES §4.2](RULES.md#42-douter) · [RULES §5](RULES.md#5-chrono-et-inactivité) · [Fermeture des surcouches (P-13) et reprise (P-16)](fiches/DA.7-inventaire-maquettes.md#partie-à-la-table)
- **Défausse** : le tas part sur le côté, disparaît.
- **Victoire en attente** : bannière « Léa n'a plus de cartes ! [Suivant] peut douter… ».
- **Fin de partie**. L’écran de résultat nomme le gagnant. Pour un départ, chaque siège restant voit à la place « Partie interrompue », le nom et la cause (départ volontaire, déconnexion ou exclusion pour inactivité). Cet écran remplace la table et toute révélation en cours. Si l’hôte est parti, voir le retour au menu au §6. [RULES §7](RULES.md#7-départ-dun-joueur)
- **Revanche ou salon**. Depuis le résultat ou l’interruption avec hôte présent, les joueurs restants peuvent demander une **Revanche** directe. L’hôte relance dès deux joueurs ou choisit **Retour au salon**. **Quitter** reste disponible (D-156, D-172, D-189).
- **Tour sauté**. « Temps écoulé : tour de Léa sauté ». Pour l’avertissement et les refus, voir [P-26](fiches/DA.7-inventaire-maquettes.md#partie-à-la-table). Si l’expiration confirme une victoire en attente, l’écran de résultat s’affiche. [RULES §5](RULES.md#5-chrono-et-inactivité)

## 6. Écrans hors partie

1. **Menu principal**. Créer une partie, Rejoindre (invitation Steam ou code du salon), **Règles**, Options, Quitter.
2. **Salon**. Chaque invité dispose du bouton **Prêt**. Pour l’hôte, **Lancer la partie** vaut prêt (D-63). Il peut lancer dès deux joueurs si tous les invités sont prêts. Le salon donne accès à l’invitation Steam, au code et aux **Règles**.
   - L’hôte règle **Durée du chrono** avant le lancement. [RULES §5](RULES.md#5-chrono-et-inactivité)
   - **Places max** va de 2 à 6, avec 6 par défaut et le nombre de joueurs présents comme minimum.
   - Voir la mise en place et le placement des sièges dans [RULES §3](RULES.md#3-mise-en-place).
3. **Écran Règles** : une page illustrée qui résume `RULES §1, §4 et §6` en langage simple (schémas : poser, douter, défausser, dernier doute). C'est **la seule aide au jeu en V1** : pas de tutoriel, pas de bulles d'aide, pas d'historique des coups.
4. **Options** : volume, sensibilité de la souris, réduction des animations.
5. **Messages d'erreur** clairs : salon plein, partie déjà commencée, hôte parti, Steam non lancé.
   - L’hôte qui quitte en partie confirme d’abord « Quitter arrête la partie pour les {n} autres joueurs. » En cas de départ de l’hôte, les invités voient l’écran d’interruption avec la cause et **Retour au menu**. L’hôte rejoint le menu s’il quitte. En cas d’exclusion, il voit le motif avant le menu (D-155, D-189). [RULES §7](RULES.md#7-départ-dun-joueur)

## 7. Son (V1 minimal)

Sons simples : poser, retourner, verdict du doute, ramasser, défausser, victoire, alerte des 10 dernières secondes. Pas de musique obligatoire en V1.

## 8. Accessibilité (base V1)

- Option **Réduction des animations** : révélation instantanée mais lisible. Les autres options d'accessibilité sont pour la V2 (D-159).
- Le résultat ne repose jamais sur la couleur seule (texte + icône).
- Textes lisibles à la résolution de revue fixée par D-174.

## 9. Mode debug hot-seat (phase 2)

Une seule instance, sans réseau ; une personne joue tous les sièges (D-47).

- Après chaque action validée, la caméra et la main affichée passent **automatiquement** au siège du joueur actif ; la sélection de cartes est remise à zéro.
- Pendant la révélation et le verdict, on reste au siège du douteur. Au retour à la table, on bascule au siège actif confirmé.
- Après un tour sauté, on bascule seulement si la partie reprend. L’exclusion suit le parcours d’interruption du §5.
- Noms locaux « Joueur 1 » à « Joueur 6 » (les noms Steam arrivent en phase 4).
- Les textes nomment le joueur au lieu de dire « tu » (« Joueur 2 annonce : 2 × Q », « À Joueur 2 de jouer ») ; à chaque changement de siège, un message « Au tour de Joueur 2 » (D-59).
- Suppr simule un départ du siège affiché en hot-seat. En réseau, Suppr fait quitter le joueur local. Vérifier l’écran d’interruption du §5 et, si l’hôte part, le retour au menu du §6. [RULES §7](RULES.md#7-départ-dun-joueur)
