# DA.7 · Inventaire des maquettes d’interface

Le catalogue couvre le parcours V1, du menu à la revanche, et les retours des commandes entre deux écrans. Le pupitre et sa finition suivent [D-149 à D-151](../DECISIONS.md). Les règles et leur ordre de résolution sont dans [RULES](../RULES.md). La séquence du doute, les points de vue et les gestes filmés sont dans [Doute et menus](../research/2026-12-03-DOUTE-ET-MENUS.md).

## Images à produire

Une ligne correspond à une image de référence. Les variantes de contenu de la colonne « À couvrir » servent à éprouver cette référence sur les autres états de l’interface. Les planches de composants rassemblent les petits états visuels. Les prompts du premier lot sont dans [PROMPTS.md](../../art/style/PROMPTS.md).

| ID | Image de référence | À couvrir dans la conception et les essais |
|---|---|---|
| 01 | Tour normal, deux cartes choisies | Annonce publique et préparation privée identiques en valeur. Chrono courant et avertissement des 10 dernières secondes. Avant sélection, une carte, quatre cartes, tentative de cinquième, retrait individuel, Échap et retour à la préparation vide. |
| 02 | Main de 40 cartes, un groupe ouvert | Valeurs A–K, compte à l’arrêt, survol en bord gauche et droit, groupe seul agrandi, une carte levée dans un autre groupe, groupes vides, capture à 51 cartes. Badge ×N au repos, survol, prise/retrait d’une valeur et refus sans ajout partiel. |
| 03 | Ouverture sur tas vide, sélecteur de valeur ouvert | Ouverture libre sans sélection, choix de A à K, avant/après sélection, fermeture du sélecteur, Jouer disponible ou grisé selon préparation, raisons de l’indisponibilité des autres actions. |
| 04 | Tour d’un autre avec le nom de l’actif | Nouvelle annonce, pose en cours face cachée, comptes publics, main personnelle au repos. Vérifier actif hors champ, table à deux et à six, rotation du regard, reprise du tour et fenêtre de doute fermée après un tour sauté. |
| 05 | Pupitre avec Douter maintenu à mi-course | Douter au repos, survol, maintien, relâchement avant la fin, envoi, attente, refus et acceptation. La jauge est privée. Le pupitre et les autres commandes gardent leurs repères. |
| 06 | Révélation, verdict « Hugo a menti » | Entrée après acceptation, cartes successivement retournées, verdict, destinataire du tas, ouverture par le douteur. Comparer les sièges douteur, poseur et témoin. Premier lot depuis le siège du répondant. |
| 07 | Révélation, verdict « Hugo a dit vrai » | Mêmes repères visuels que 06. Le douteur ramasse dans le cas ordinaire et le suivant ouvre. Essayer cartes identifiables avec mouvement réduit, son coupé et sans se fier à la couleur. |
| 08 | Ramassage et retour à l’ouverture | Tas entier vers le bon siège, anciennes faces cachées, compte visible et groupe privé mis à jour. Trajet vers soi et vers un adversaire. Vérifier le retour des commandes et du chrono sans recouvrement par les effets. |
| 09 | Dernier doute, vue du répondant | Main du poseur à zéro, déclaration en attente, conséquence de Jouer ou de laisser le temps passer, Douter disponible, Défausser interdit. Variantes pour l’accusé et le témoin. |
| 10 | Dernier doute, résolution | Victoire confirmée ou annulée, révélation automatique si le poseur part, destination du tas ou retrait selon l’état reçu, transition vers jeu ou résultat. |
| 11 | Confirmation de défausse | Nombre de cartes du tas, tour passé, confirmer, annuler, Échap, expiration pendant l’ouverture de la confirmation. Défausse appliquée face cachée. |
| 12 | Récapitulatif de la table ouvert avec Tab | Ordre, noms, cartes restantes, siège actif et place vide ou joueur sorti. Fermeture au relâchement. Vérifier que le résumé affiche les données publiques. |
| 13 | Événements et erreurs de partie | Planche du message unique : tour sauté, avertissement d’exclusion, joueur parti, action refusée ou périmée, retour après désynchronisation, hôte parti pendant un tour ou un verdict. Priorité et durée de lecture à éprouver. |
| 14 | Accueil | Créer, Rejoindre, Règles, Options, Quitter. Retour depuis les sous-écrans, Steam indisponible et libellé de la destination. |
| 15 | Rejoindre par code, erreur récupérable | Champ vide, focus et saisie, code invalide, connexion, annulation si possible, plein, déjà commencé, succès vers le salon. Invitation Steam reçue et retour d’erreur. |
| 16 | Salon côté hôte | Places, joueurs prêts et en attente, chrono et places max, refus d’un nombre de places insuffisant, invitation Steam, copie du code, lancement disponible/indisponible/en cours, quitter le salon. |
| 17 | Salon côté invité prêt | Code et invitation, état non prêt puis prêt, annulation de Prêt, attente de l’hôte, arrivée/départ d’un ami, retour de Règles, changement d’écran quand la partie démarre. Revanche avec retour au même salon. |
| 18 | Page Règles | Poser, douter, défausser et dernier doute. Exemples compatibles avec les règles, titres faciles à parcourir et retour vers l’accueil ou le salon. |
| 19 | Options | Volume, sensibilité, réduction des animations. Valeur actuelle, modification, valeurs par défaut proposées, retour et description de l’effet sur le doute. |
| 20 | Résultat côté hôte | Gagnant et cause si disponible. Revanche, attente, refus si applicable, retour au salon, Quitter et distinction avec une interruption de session. |
| 21 | Résultat côté invité | Gagnant, attente de l’hôte, Quitter, reprise au salon si l’hôte relance, hôte parti. |
| 22 | Planche de composants du pupitre | Même bouton au repos, survol, appui, relâchement, focus lorsque la commande y donne accès, indisponibilité, aide, tenue, progression, envoi, refus et retour. Décliner pour Jouer, Douter et Défausser. Voir matrice ci-dessous. |
| 23 | Planche de composants des cartes et menus | Carte au repos, groupe ouvert, sélection et retrait, badge de groupe, transition de ramassage et pose ; champ, sélection de liste, curseur de réglage, état prêt, retour de copie, message d’erreur et confirmation. |

### Matrice des retours et des effets

| Interaction | À figer dans une image ou un détail de planche | Transition à décrire et contrôler en jeu |
|---|---|---|
| Survol de bouton | Contraste ou liseré et aide courte si nécessaire. Toujours montrer le libellé. | Entrée/sortie, appui avant relâchement, appui hors cible, maintien interrompu. Les cibles restent stables. |
| Survol de carte, de groupe et de badge | Valeur lisible au repos, groupe visé plus ouvert, carte pointée distincte d’une sélection, badge compréhensible comme commande. | Passage entre groupes, déplacement vers une carte ouverte, retrait d’une carte levée, ouverture aux bords, curseur immobile et absence d’oscillation. |
| Sélection et préparation | Carte levée, nombre préparé, position de Jouer, auteur de l’annonce publique. | 0→1→4, remplacement en deux clics, cinquième refusé, sélection complète par badge, retour après annulation. Aucun effet public avant acceptation. |
| Commande de partie | Disponible, survol, appui, maintien pour Douter, attente, refus et état accepté. | Pas de double action, fin du chrono, actualisation hôte, pose face cachée, défausse entière et fin de l’effet si l’état avance. |
| Chrono, siège et compte public | Tour local/adverse, actif hors champ, près de zéro, chrono suspendu, nombre avant/après conséquence. | Changement d’actif, fermeture de la fenêtre de doute, pause de révélation et reprise. Le décor et les sons servent de renfort. |
| Révélation et ramassage | Annonce d’origine, faces autorisées, verdict, destination du tas, nouvel actif ou résultat. | Séparer attente, retournement, verdict, réaction, trajet et reprise. Variante animations réduites et interruption réseau. |
| Navigation et formulaire | Survol, focus visible, pressé, écrit, valide/invalide, indisponible, connexion, succès et sortie. | Accueil→salon, retour de l’overlay, copie, contexte de retour de Règles, bouton bloqué avec raison et texte conservé après erreur. |
| Réglage et confirmation | Valeur actuelle, valeur en cours de changement, conséquence, annulation et confirmation. | Annuler, réessayer, revenir à l’écran d’origine. Test en fenêtres petites et avec texte long. |

### Ordre de production

1. **Lot 1 : 01, 05, 06.** Même tour à quatre, même caméra et mêmes repères pour la sélection, le maintien et le verdict. Voir les [images et corrections](../../art/style/ui/da7/NOTES.md) et les [prompts](../../art/style/PROMPTS.md#da7--lot-1-disposition-b).
2. **Table et grandes mains : 02, 03, 04, 07, 08, 09, 10, 11, 12, 13.** Faire des passes courtes et réutiliser les compositions validées pour les issues proches.
3. **Parcours multijoueur : 14 à 21.** Commencer par rejoindre, salon et revanche.
4. **Détails : 22 et 23.** Reprendre les boutons, cartes et menus retenus. Les variantes de texte et d’état se vérifient ensuite à 720p, 1080p et en mouvement. Une image générée sert de référence pour une intention visuelle. Les vrais textes, cibles et réactions aux clics se vérifient dans Unity.

Le lot 1 est autorisé par le propriétaire dans cette conversation. Pour ce lot : 1 image par appel, 16:9, 1K, uniquement à 0 crédit affiché. Les 23 entrées couvrent les références prévues. Le nombre d’appels dépendra des résultats et du quota Flow.
