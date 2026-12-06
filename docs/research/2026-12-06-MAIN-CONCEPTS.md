# Main du joueur : trois concepts après le retour du 6 décembre

Retour du propriétaire : la main posée à plat sur la table (groupes par valeur, badges ×N) est confuse, peu lisible et pas réaliste. Les principes de [MAIN-SELECTION](2026-12-02-MAIN-SELECTION.md) restent valables (valeurs visibles sans survol, emplacements stables, retrait direct d'une carte choisie) ; c'est le support qui change.

Planche : [art/style/ui/main-concepts/planche-main-concepts.png](../../art/style/ui/main-concepts/planche-main-concepts.png) (maquettes Flow, Nano Banana Pro, à partir d'une capture Unity).

| Concept | Pour | Contre |
|---|---|---|
| A · Éventail tenu par les mains du joueur | Le plus naturel (geste du vrai jeu) | Bras à la première personne à modéliser et animer ; à 26–51 cartes l'éventail s'écrase (cause de l'abandon de `HandFanLayout`) |
| B · Chevalet de bois au bord de la table, cartes debout | Objet réaliste du tribunal ; 13 emplacements fixes A…K = logique actuelle de `HandRankLayout` ; cartes debout face à la caméra, donc lisibles ; tient 40–51 cartes en empilant dans chaque emplacement | Un modèle à produire (Meshy ou Blender) |
| C · Main en surcouche 2D en bas de l'écran | Le plus lisible et le moins cher | Casse l'immersion 3D, aspect « jeu mobile » |

Constats des sources : la vue à la première personne nuit à la lecture des cartes si elles sont vues en biais (S2) ; le chevauchement gêne la lecture et le clic même à 6 cartes (S3) ; un éventail grand nombre demande un espacement adaptatif et une mise à l'échelle (S4). Aucune source trouvée ne traite une main de 20+ cartes en 3D.

## Sources

- S1 · Inscryption, choix de la première personne et lisibilité des cartes : https://www.gamedeveloper.com/design/how-game-jam-sacrifices-became-inscryption
- S2 · Retour d'un développeur sur la première personne illisible : https://itch.io/post/5646213
- S3 · Board Game Arena, chevauchement et zoom au survol : https://it.boardgamearena.com/bug?id=53051
- S4 · Paramètres d'un éventail (rayon, angle, mise à l'échelle) : https://cdn.jsdelivr.net/npm/cardsJS@1.1.1/fiddle.html
