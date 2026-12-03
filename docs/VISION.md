# Dubito : vision et périmètre

## Le jeu en une phrase

Un jeu de bluff multijoueur sur Steam : de 2 à 6 amis assis autour d'une table en 3D posent des cartes face cachée, mentent sur leur valeur et se demandent sans arrêt s'il faut **croire, douter ou brûler le tas**.

## Ce qui rend Dubito différent

- **Le dilemme à trois choix** : Jouer, Douter ou Défausser. Le tas est un risque commun qui grossit, et chacun peut le supprimer au prix de son tour. C'est la signature du jeu (`RULES §4.3`).
- **Un vrai jeu de défausse** : on garde sa main d'un tour à l'autre et on gagne en la vidant. Perdre un doute ne fait éliminer personne : tout le monde reste impliqué jusqu'à la fin (seule l'inactivité exclut, `RULES §5`).
- **Le dernier doute** : vider sa main ne suffit pas, il faut survivre à la dernière contestation (`RULES §6`).

## Concurrence (à garder en tête)

**Liar's Bar** (Curve Animation, 2024, environ 57 000 avis Steam, 6,99 $) est déjà un jeu de bluff de cartes à la 1re personne, assis à une table, avec une punition mortelle (roulette russe). D'autres petits jeux l'ont imité depuis, sans grand succès.

Conséquences pour Dubito :

- **Ne pas cloner Liar's Bar**, ni sa présentation (bar sombre, personnages animaux, roulette) ni ses éléments propres.
- Les règles du jeu traditionnel (Cheat, Doute, Menteur…) sont libres, mais la direction artistique, les personnages et la mise en scène doivent être originaux.
- La différence vient du dilemme décrit ci-dessus et de la mise en scène dans le tribunal de Dubito.

Détails et sources : [research/CONCURRENCE.md](research/CONCURRENCE.md).

## Périmètre V1

| Dans la V1 | Pas dans la V1 |
|---|---|
| 2 à 6 joueurs en ligne via Steam (amis, invitations) | Matchmaking public, classement |
| Un joueur héberge la partie (hôte) | Serveurs dédiés, migration d'hôte, reconnexion |
| Règles complètes de [RULES.md](RULES.md) | Bluff sur le nombre, Guillotine, variantes |
| Tribunal en 3D stylisée : table, sièges, cartes et personnages simples | Décors et thèmes supplémentaires |
| 1re personne assis, regard limité | Déplacement, emotes |
| Souris + clavier | Manette, Steam Deck |
| Sons simples | Musique, ambiance dynamique, vocal intégré (Discord suffit) |
| Revanche dans le même salon | Bots, mode solo |
| Un écran de Règles illustré | Tutoriel, bulles d'aide, historique des coups |
| Réglages de l'hôte : chrono, places max | Variantes de règles activables |
| Interface en français (textes prêts à traduire) | Autres langues |

## Direction artistique

Le tribunal et la 3D stylisée ont été retenus pour donner à Dubito son identité de jeu de bluff entre amis. La [charte et le décor](ASSETS.md) donnent les références de style.

L’ambition est de concevoir **l’expérience V1 de bout en bout**. De l’invitation à la revanche, on doit pouvoir comprendre ce que le joueur voit, ce qu’il peut faire et ce que le jeu lui montre en réponse. Les maquettes du tribunal doivent rendre ces décisions lisibles et le dossier doit permettre à quelqu’un de reprendre la production avec des références claires pour les écrans, les interactions et les animations. Le périmètre et le critère de fin sont dans la [fiche DA.7](fiches/DA.7-refonte-conceptuelle.md).

## Pour plus tard (V2 et après)

Bluff sur le nombre de cartes, Guillotine (ou autre enjeu visuel), bots, vocal intégré, manette, 7–8 joueurs, variantes de règles, cosmétiques (dos de cartes, titres, sans avantage de jeu).
