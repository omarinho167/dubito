# Synthèse de l'étude UX et UI (phase 1 de D-152)

Que retenir des huit recherches du 4 décembre pour concevoir les écrans, les parcours et les maquettes de Dubito ? Qu'est-ce qui confirme l'existant, et qu'est-ce que le propriétaire doit trancher ?

Pour appliquer cette synthèse après la revue visuelle, lire les décisions D-174 à D-187 et la [reprise de DA.7](../reprise-DA.7.md). Le plein écran commun D-186 remplace la présentation du doute en vue assise proposée ici.

## Corpus

| Abréviation | Recherche |
|---|---|
| PM | [Parcours multijoueur](2026-12-04-PARCOURS-MULTIJOUEUR.md) |
| HUD | [Interface d'une table en 1re personne](2026-12-04-HUD-TABLE-1RE-PERSONNE.md) |
| CMR | [Cartes, main, révélation](2026-12-04-CARTES-MAIN-REVELATION.md) |
| AF | [Actions risquées et retours](2026-12-04-ACTIONS-ET-FEEDBACK.md) |
| MR | [Messages, erreurs et règles](2026-12-04-MESSAGES-ET-REGLES.md) |
| ACC | [Accessibilité](2026-12-04-ACCESSIBILITE.md) |
| DA | [Direction de l'interface et éléments générés](2026-12-04-DA-UI-ET-ELEMENTS-IA.md) |
| AS | [Avis Steam des jeux proches](2026-12-04-AVIS-STEAM-JEUX-PROCHES.md) |

Environ 370 sources distinctes, en anglais et en français (D-154). Sur les liens contrôlés automatiquement, 227 des 234 liens des sept premières recherches répondent ; les autres sont des sites qui refusent les robots, aucun lien mort inventé. Les avis Steam ont été lus sur les pages publiques de la communauté, car l'adresse JSON prévue redirigeait vers l'accueil. AS couvre environ 1 560 avis de 19 jeux, et PM environ 2 900 avis de 13 jeux. Reddit, Game UI Database et les talks GDC réservés aux membres sont restés inaccessibles.

## Ce qui est confirmé

- **Pupitre B fixe en bas d'écran** (D-147/D-149) : les débutants préfèrent l'information fixe, la scène sert de redondance (HUD 1–2).
- **Main groupée par valeur** (D-141, D-150) : aucune source ne la remet en cause ; les autres jeux recourent à des fenêtres faute de regroupement (CMR 11, AS 15).
- **Matières des boutons et thème par petites touches** (D-130, D-151) : ce qui nuit, c'est l'incohérence, pas la matière (DA).
- **Maintien de Douter à 0,6 s** : durée courte et adaptée à une action sans annulation possible (AF 1).
- **Personne n'est éliminé, et le tour sauté ne joue aucun coup automatique** : c'est la meilleure réponse aux départs de perdants et aux coups automatiques exploités (AS 3–4, D-07, D-08).
- **Caméra assise limitée** : les plaintes de nausée sont rares (moins de 1 % des avis, AS).

## Les plaintes qui dominent chez les concurrents

1. **Entrer dans la partie** : connexions et invitations ratées, chargements sans issue, comptes tiers (PM, AS catégorie A).
2. **L'hôte qui part et arrête tout** : plainte multijoueur la plus votée de Liar's Bar, qui a ajouté la migration d'hôte en novembre 2024 (PM, MR, AS).
3. **Animations lentes et non sautables** : Liar's Bar, Buckshot Roulette, Poker Night 2 ; Hearthstone a raccourci les siennes de 0,8 à 0,2 s (CMR 1–2, AF 8, AS 6).
4. **Mauvais clics irréversibles** et boutons sans réponse (AF, AS 7).
5. **Repérer un joueur par la seule couleur** (AS 9, ACC 3).
6. **Revanche qui oblige à refaire un salon** (PM, AS 4).

## Conséquences retenues sans changer de décision

Elles précisent UX, ASSETS et les fiches sans contredire RULES ni une décision validée.

1. **Rythme** : aucune transition hors révélation au-delà d'une seconde. Révélation bornée à environ 2,5 s jusqu'au verdict, plus environ 1 s pour le trajet du tas. Les réactions des personnages jouent en parallèle et aucune réplique ne bloque le jeu (CMR 7, AF 10, AS 8).
2. **« À qui le tour » sur trois canaux** : lumière animée sur le siège, texte au pupitre qui nomme l'actif, son seulement quand on devient actif. Jamais une couleur ou un halo seuls (HUD 2, CMR 6).
3. **Couleur jamais seule** : le nom accompagne toujours la couleur du siège. Remplacer la sarcelle de `SeatPalette.cs`, confondue avec le vert en tritanopie (ACC 4, AS 11).
4. **Tailles mesurées sur capture** : 18 px minimum de hauteur de corps à 1080p pour tout texte utile, 20 px pour les petits libellés, 24 px ou plus pour l'annonce, le chrono, les boutons et les noms ; indice de carte et badge ×N à 28 px à 1080p (ACC 1, HUD 8, CMR 2). Relève les 17 px de la fiche 5.1. Résolution de revue selon [D-174](../DECISIONS.md#2026-12-03--reprise-de-la-conception-visuelle).
5. **Contraste des commandes** : le contour des boutons porte la forme (3:1 contre le pupitre), puisque les fonds Douter et Défausser ne s'en détachent qu'à 1,5–1,7:1. Ce point s'inscrit dans la retouche des contours de D-151 (ACC 3).
6. **Commandes** : déclenchement au relâchement, une seule commande en vol, attente graduée (150 ms, 1 s, puis reprise de l'état après environ 5 s), raison toujours donnée pour un bouton grisé. Tableau des 11 états de bouton dans AF 9 (AF 5–9).
7. **Confirmation de Défausser** : elle nomme la conséquence (« Retirer les 7 cartes »), n'a pas de validation par défaut, ne se valide pas avec Entrée, ignore un clic dans les 250 ms qui suivent l'ouverture (AF 3).
8. **Messages** : un seul à la fois, hiérarchie N0 à N4, un état qui dure reste visible à sa place, le message ne recouvre jamais l'annonce publique. Ton neutre du « greffier » pour les refus et le réseau, ton du « tribunal » pour le verdict et la victoire (MR 1–8).
9. **Rejoindre** : invitation Steam et code copiable (option pour masquer le code), lancement direct sur invitation, présence riche lisible par les amis, connexion avec « Annuler » et délai maximal, messages d'erreur qui disent quoi faire, salon qui montre qui attend quoi (PM 1–7, AS 12).
10. **Quitter en pleine partie** : confirmation qui dit la conséquence, pour l'invité comme pour l'hôte (PM 9, MR 9, AS 2).
11. **Main et tas** : une carte ne bouge pas sous le curseur pendant le clic ; pas de tri manuel ; le dernier coup reste décalé sur le tas tant qu'on peut le douter ; l'indice de valeur domine la face, y compris pour J, Q et K (D-102) (CMR 1–5).
12. **Révélation lisible** : les faces restent visibles à côté de l'annonce jusqu'au départ du tas ; la carte fautive est marquée par une forme et un texte (CMR 8). Pas de retournement manuel par le douteur (CMR 10).
13. **« Réduire les animations » défini précisément** : coupe les mouvements non essentiels, garde la jauge, les textes et les faces. Dans tous les modes, aucun flash plein écran et pas plus de 3 changements brusques de luminosité par seconde (ACC 6, AF 12).
14. **Noms longs** : une ligne coupée par « … » vers 16 caractères, nom complet dans Tab et au survol, polices de secours pour les alphabets non latins (ACC 8).
15. **Clavier et langue** : raccourcis par position physique (AZERTY), interface entièrement en français dès le premier lancement (AS 13).
16. **Steam** : l'overlay ne met jamais la partie en pause ; ne pas déclarer de multijoueur local, pour que Remote Play Together ne s'active pas (PM 13–14).

## Points à trancher par le propriétaire

| # | Proposition | Touche | Sources |
|---|---|---|---|
| A | Départ de l'hôte : la partie s'arrête sans vainqueur, mais le groupe reste dans le salon Steam et un autre joueur devient hôte | RULES §7, VISION | PM 10, MR 9, AS 2 |
| B | Revanche lancée directement depuis l'écran de résultat, sans repasser par le salon | D-63 | PM 12, AS 1 |
| C | Joueur actif hors champ à 5 et 6 joueurs : recadrer la caméra et ajouter un repère de bord | UX §2, D-90 | HUD 4–6 |
| D | Bande publique du pupitre visible aussi hors de son tour | UX §3, D-149 | HUD 3 |
| E | Options d'accessibilité en V1 : Douter sans maintien, taille du texte, champ de vision, volumes séparés, touches modifiables | UX §4, §6 | AF 2, ACC 9–12, HUD 7, AS 14 |
| F | Aide aux nouveaux : Règles depuis Échap, encadré « Tu connais le Menteur ? », éventuel mode « Première partie » | UX §6.3, D-28 | MR 11–13, AS 7 |
| G | Aides mémoire privées : « +N » après un ramassage, rappel des dernières annonces dans Tab, marque sur ses cartes déjà vues | D-140, D-141, UX §6.3, RULES §9 | CMR 12–13, MR 10 |
| H | Chrono et inactivité : avertissement d'exclusion au début du tour suivant, éventuel chrono long ou sans exclusion | UX §5, RULES §5, D-29 | MR 3, AS 4 |
| I | Méthode des éléments générés : matière par l'IA, forme par script, états par le moteur ; liste des assets et des références | D-153 | DA 1–13 |
| J | Retrait d'un joueur par l'hôte, au salon seulement | UX §6 | PM 8, AS 15 |
| K | Révélation sans zoom imposé, regard libre | UX §5 | AS 9, HUD 5 |
| L | Symbole ou motif par siège en plus de la couleur et du nom | D-99, UX §8 | AS 11 |

## Décisions du propriétaire

A → D-155 (retour au menu, bien expliqué) · B → D-156 (revanche directe) · C → D-157 (rien : regard libre) · D → D-158 (bande visible) · E → D-159 (V2) · F → D-160 (page Règles seule) · G → D-161 (aucune) · H → D-162 (avertissement déplacé, RULES §5 inchangé) · I → D-163 (matière IA, forme script) · J → D-164 (non) · K → D-165 (sans zoom) · L → D-166 (nom + couleur). Les 16 conséquences retenues : D-167.

## Incertitudes communes

Elles se vérifient en capture Unity ou en playtest : champ de vision réel à 5 et 6 joueurs, lisibilité de Spectral pour les chiffres à 18–24 px, durée exacte de la révélation, fréquence des départs d'hôte, utilité du bouton Prêt entre amis, délai avant d'abandonner une connexion.
