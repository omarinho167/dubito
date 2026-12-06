# Dubito : prompts d'exploration du style (phase DA.1)

But : choisir le style pas à pas (D-72) : rendu, puis lumière et couleurs, puis décor. Chaque étape compare la même scène où une seule chose change.

## Mode d'emploi

Claude ou Codex génèrent, analysent et classent eux-mêmes (skill `dubito-art-direction`, D-68). À la main : coller les phrases dans l'ordre indiqué par l'étape, générer 2 à 4 variantes, garder la meilleure sous le nom indiqué (`-2` pour une variante en plus).

## Contraintes de toutes les étapes

- **Pas Liar's Bar** (VISION) : pas de bar sombre et enfumé, pas de personnages animaux, pas de roulette ni d'arme.
- **Personnages stylisés simples** : formes lisibles, tête et mains expressives (le doute se lit sur le visage et les gestes), pas de cheveux fins ni de vêtements flottants (plus simple à modéliser et animer).
- **Jouable** : la table, les cartes et les visages doivent rester lisibles de loin, sous une lumière principale au-dessus de la table.

## Étape 1 · Rendu graphique (`0-rendu`)

Déjà choisi : ambiance comique entre amis (D-70), humains stylisés (D-71). On compare d'abord le **rendu**, sur une seule scène identique ; décor et couleurs viennent après (D-72). Format 16:9. Fichiers : `art/style/0-rendu/R<n>-<nom>.png`.

**Scène commune** (à coller après la phrase du rendu)
```text
Video game screenshot, first-person view from a seated player at a round card table in a simple cozy room, one lamp hanging above the table. Three stylized human friends sit around the table, each holding a fan of face-down playing cards, exaggerated comedic reactions: one squints suspiciously, one grins nervously, one laughs. A face-down pile of cards in the center of the table. The player's own hand of cards fanned in the lower part of the frame. Original designs only, no text, no letters, no logos, no watermark, no existing characters or franchises. Simple chunky proportions, big expressive faces and hands, no fine hair strands, no loose flowing clothes.
```

| Rendu | Phrase à coller avant la scène |
|---|---|
| R1 cel-shading (abandonné, D-78) | `Cel-shaded 3D art style: flat color areas, two-tone hard shadows, bold black outlines around every shape, comic-book look.` |
| R2 animation lisse | `Smooth stylized 3D animated-film look: soft rounded shapes, subtle realistic lighting and soft shadows, clean simple materials.` |
| R3 peint à la main | `Hand-painted 3D art style: low-detail models with painted textures, visible brush strokes, lighting painted into the colors.` |
| R4 low-poly | `Low-poly 3D art style: simple geometric shapes with visible flat facets, flat shading, no textures, solid colors.` |

## Étape 2 · Lumière et couleurs (`0-lumiere`)

Rendu fixé : cel-shading (D-73). Prompt = phrase R1 + phrase d'éclairage + scène commune de l'étape 1, mot pour mot. Format 16:9. Fichiers : `art/style/0-lumiere/L<n>-<nom>.png`.

| Éclairage | Phrase à coller entre R1 et la scène |
|---|---|
| **L1 spot (choisi, D-74)** | `Lighting and colors: a single strong warm spotlight from the lamp on the table and faces, the rest of the room falls into deep cool shadow, high contrast.` |
| L2 chaud | `Lighting and colors: the whole room is evenly and brightly lit with warm golden light, soft warm palette of orange, honey and cream, no dark areas.` |
| L3 pop | `Lighting and colors: bright, vivid, saturated pop colors, bold contrasting primary and complementary hues on clothes, walls and furniture, cheerful.` |
| L4 pastel | `Lighting and colors: soft gentle daylight, light pastel palette of mint, peach, lavender and sky blue, low contrast, calm.` |

---

## Étape 3 · Décor (`1-salon`, `2-tribunal`, `3-neon`, `4-garage`)

Image de comparaison faite en cel-shading (D-73, remplacé depuis par la 3D Unity de base, D-78), spot sur la table et fond sombre (D-74). Prompt = phrase R1 + phrase L1 + scène ci-dessous (même réactions et mêmes contraintes que l'étape 1, seuls le lieu, la lampe et les tenues changent). Format 16:9. Fichier gardé : `art/style/<direction>/A-table.png`. Les fiches personnage (B) et objets (C) seront écrites pour le décor choisi.

**Scène** (remplacer `<LIEU>`, `<LAMPE>`, `<TENUES>`)
```text
Video game screenshot, first-person view from a seated player at a round card table in <LIEU>, <LAMPE> hanging above the table. Three stylized human friends <TENUES> sit around the table, each holding a fan of face-down playing cards, exaggerated comedic reactions: one squints suspiciously, one grins nervously, one laughs. A face-down pile of cards in the center of the table. The player's own hand of cards fanned in the lower part of the frame. Original designs only, no text, no letters, no logos, no watermark, no existing characters or franchises. Simple chunky proportions, big expressive faces and hands, no fine hair strands, no loose flowing clothes.
```

| Direction | `<LIEU>` | `<LAMPE>` | `<TENUES>` |
|---|---|---|---|
| 1 Salon années 20 | `an elegant 1920s private art deco salon with brass details, emerald velvet and geometric gold wall patterns` | `an art deco pendant lamp` | `in stylized 1920s outfits` |
| **2 Tribunal des serments (choisi, D-75)** | `a slightly whimsical courtroom with carved wooden balustrades, tall arched windows, red curtains and a judge's bench in the background` | `a large brass courtroom lamp` | `in simple robes and short judge-like hats` |
| 3 Néon rétro-futur | `a retro-futuristic 1980s lounge with smooth rounded furniture and pink and turquoise neon tubes glowing on the walls` | `a round floating lamp` | `in simple retro-futuristic jumpsuits` |
| 4 Garage entre potes | `a cluttered garage turned into a game room, with an old couch, string lights, shelves of boxes and tools` | `a bare bulb lamp` | `in casual hoodies and t-shirts` |

Le premier essai (direction 1 en 3D lisse, avant D-72) reste dans `_gen/flow-manifest.jsonl` et l'historique git.

## Étape 4 · Personnage pour Meshy (`2-tribunal`, D-83)

Meshy (personnage de jeu : géométrie `meshy-t2.5`, texture `meshy-n1`) part d'**une seule image de face** et recopie sa lumière dans la texture. D'où : pose A symétrique, lumière plate, fond gris uni, pièces pleines et attachées (perruque en volumes, pas de mèches), vêtements qui s'arrêtent au-dessus des genoux pour pouvoir s'asseoir. Le personnage est décrit **sans image de référence** : une référence recopiait l'ancien dessin (robe longue) au lieu du prompt. Format 3:4, version 2K gardée : `B-meshy.png`.

Pour un autre personnage, garder tout sauf les deux premières phrases de description (corps, visage, tenue).
```text
Single full-body character reference image for AI image-to-3D modeling. A comedic old courtroom judge: lanky and slightly hunched, a long face with a long pointy chin, a long thin nose with small half-moon spectacles, huge bushy white eyebrows, and a big white judge's wig sculpted as large solid curled rolls on both sides of the head, one solid chunky shape, no thin strands. He wears a fitted short black judge's jacket ending at the hips with a wide red sash belt, a white jabot made of two short thick fabric tabs, white shirt cuffs, grey striped trousers and black shoes with square silver buckles. Strict front view facing the camera, centered, the whole body from wig to shoes with a margin around it, symmetrical A-pose: arms straight and held 45 degrees away from the body, open hands with all five long fingers slightly spread, legs straight and slightly apart, feet flat. Neutral relaxed face, eyes open looking straight ahead, mouth closed. Clothes fitted and solid, nothing below mid-thigh except trousers, no long robe, no cape, no loose cloth, no thin dangling parts. Premium stylized 3D game character render, appealing exaggerated cartoon proportions, slightly big head and big hands, rich texture detail in the fabrics. Flat, even, shadowless lighting from the front, no rim light, no strong specular highlights. Plain uniform light grey background, no floor shadow, no props, nothing in the hands. Original design, no text, no letters, no logos, no watermark.
```

## Après le choix

- Les images **B** serviront aussi de référence pour le test Meshy AI (DA.3) : vue de face et de profil, pose en A, fond uni.
- La charte d'interface (DA.2) partira de la palette et des formes de la direction choisie.

## DA.7 · Lot 1, disposition B

Voir [l’inventaire](../../docs/fiches/DA.7-inventaire-maquettes.md). Références dans cet ordre : vue B du tour normal (organisation), puis A-maquette-jeu-2 (direction 3D). Sorties brutes dans `ui/da7/_gen/` et une image 16:9 par appel.

**Bloc commun**

```text
Design a single original 16:9 PC video game interface concept screenshot for Dubito, a friendly bluffing card game in a whimsical old courtroom. Use the first reference only for the approved B information layout, and the second only for the stylized 3D judges, carved wood, red velvet curtains and amber overhead lighting. Keep a wide seated first-person camera at the round table with exactly three stylized opponents: Hugo on the left in a muted red accent, Léa at center in cool blue, Sam at right in muted green. Their faces and hands are visible. Period courtroom materials with restrained dark burgundy and warm ivory HUD, a high-contrast readable font, clean French typography, no ornate flourishes over text, no watermark, no background lettering. Maintain a generous unoccluded playable table between the faces and the bottom screen-fixed dock. The dock has a steady public top strip and two clear lower zones, private hand on the left and status or actions on the right. Only the local player's hand shows its faces. Opponent decks and earlier pile cards remain face down. Follow the specific state and labels below verbatim.
```

**01-tour-normal**

```text
Normal turn, local player preparing a move. Public strip says “Hugo a annoncé 2 × Q” on the left and “À toi de jouer · 32 s” on the right. At the middle of the table show a small face-down stack and its label “Tas · 7 cartes”. Four-player counts: Hugo 10, Léa 13, Sam 12, local hand 6, pile 7, with clear small labels above each opponent. Show exactly six ordered local cards in the bottom left: 2♣, 4♦, 7♣, 9♣, Q♥, K♦. Raise just 7♣ and Q♥ by a little with a warm highlight. In the lower right clearly separate “Ton annonce en préparation” and “2 × Q” from the public strip. Three stable buttons “Jouer”, “Douter”, “Défausser le tas”, with “Maintenir” inside Douter. All three are available. No modal, no doubt progress bar. One scene only.
```

**05-doute-maintien**

```text
Same ordinary four-player turn as the approved layout reference. The local player is currently holding down Douter and can still release. Show “Hugo a annoncé 2 × Q” and “À toi de jouer · 31 s” in the public strip, the label “Tas · 7 cartes” by the still face-down pile, and the private draft “Ton annonce en préparation · 2 × Q” next to Jouer. The local 7♣ and Q♥ remain lifted. Keep the three buttons in their regular positions. Show a clearly measurable half-filled progress track within the Douter button, with “Maintenir” still legible and a pointer on it. Opponents remain in their normal seated waiting poses and no card has turned over. No verdict. One image of the mid-hold state.
```

**06-verdict-mensonge**

```text
Reveal verdict after a normal turn. Keep the same four-player table and counts immediately before pickup: Hugo 10, Léa 13, Sam 12, local hand 6, pile 7. Above the central stack show exactly TWO large, unobscured face-up cards, Q♠ and 7♥. Keep the five remaining cards underneath face down. The local hand is settled, with no raised cards. Its six cards remain 2♣, 4♦, 7♣, 9♣, Q♥, K♦. In the bottom dock, public top strip “Hugo a annoncé 2 × Q” and “Chrono en pause”. The right decision zone shows “Hugo a menti” and “Hugo ramasse les 7 cartes”. The active play buttons are replaced by the verdict. The 7 and Q on the central cards must be much more legible than decorative details. The cards are still on the table, before the pickup. No winner screen, no extra cards face-up, no bright full-screen effects. One scene only.
```

### Retouches du lot 1

Les blocs suivants documentent l’itération du lot et ses retouches. Le dossier `ui/da7/_gen/` contient le manifeste Flow.

**Verrouillage du pupitre B appliqué à 01 v2**

```text
Composition lock: the public strip containing BOTH the announcement and turn timer must be directly attached to the TOP EDGE OF THE BOTTOM DOCK, at about 68% down from the top of the screenshot, above the local hand and the actions. It spans nearly the full width as one continuous horizontal dark strip with left and right labels. The TOP EDGE of the screenshot contains only the courtroom background. Leave generous safe margins around the six local cards and around the buttons, all inside the bottom dock. Match the first reference's dock structure exactly.
```

**01 v3 · étude des matériaux**

```text
Edit this Dubito screenshot. Preserve the 3D scene, seated view, every opponent, pile, bottom dock structure, names and the two public labels in the strip across the top of the BOTTOM dock. Change only the styling of the bottom dock, the buttons, and the clarity of the selected cards.  Interface refinement: make the bottom panel look like a single crafted courtroom writing desk insert, with a slim dark stained walnut edge, ink-dark burgundy panels, fine recessed rules and discrete brass fastenings. Keep the existing layout and scale. Use short French labels in a warm ivory Spectral-like serif. Give the three controls distinct silhouettes or material treatments inside one straight horizontal row with constant rectangular hit zones. Jouer is a pale matte parchment slip with a dark engraved label and crisp cut corners, Douter is an oxblood inset plaque with a very slim recessed linear hold track below its sublabel, and Défausser le tas is a subdued dark wood control with a narrow brass lead mark. No pills, no identical button frames, no gradients that look like app dashboard cards, no ornamental clutter. Do not mark hover or progress except when the requested state says so. Keep the six local cards and subtly lift both 7♣ and Q♥ above their neighbors. Jouer is labeled simply “Jouer”, Douter says “Douter” and “Maintenir”, the last button reads “Défausser le tas” and “7 cartes”. The announcement and private preparation both read 2 × Q. Make the face cards consistent with the embossed court-illustrated playing card references if supplied. Output one single 16:9 screenshot.
```

**05-doute-maintien · retouche sur 01 v3**

```text
Edit the supplied single Dubito video game screenshot. Keep the same 16:9 camera, characters, bottom walnut courtroom desk user interface and the three distinct controls: pale parchment Jouer, burgundy Douter with recessed linear progress track, dark stained wood Défausser le tas. Fix the privacy mistake: every card held by Hugo, Léa and Sam shows its patterned BACK, no opponent card faces whatsoever. Keep the central stack face down. In the public strip attached to the top edge of the bottom dock, write only “Hugo a annoncé 2 × Q” on the left and “À toi de jouer · 31 s” on the right. Keep “Ton annonce en préparation” and “2 × Q”. Raise both 7♣ and Q♥ above the other four local cards. The three right-hand buttons read exactly “Jouer”, “Douter”, “Défausser le tas”. Add “Maintenir” under Douter and “7 cartes” under Défausser le tas. Jouer has no sublabel, erase the stray English text completely. Show clearly visible half-filled warm ivory progress inside the burgundy Douter button, with the pointer there. No verdict. Do not change the location of labels or buttons elsewhere. Original 16:9 gameplay screen concept.
```

**06-verdict-mensonge · retouche sur 01 v3**

```text
Edit the supplied single Dubito video game screenshot into the verdict of an accepted challenge. Preserve the same seated first-person camera, three stylized judges, exact courtroom and the dark walnut and brass HUD dock at the bottom. Every card held by Hugo, Léa and Sam shows its patterned BACK. At center of the playable table, above the face-down pile, place exactly TWO large unobscured face-up cards: a queen of spades Q♠ on the left and a seven of hearts 7♥ on the right. Both card values and suits are very legible and exactly match these instructions. No other card in the table pile is face up. Keep the six local cards in the bottom left, none lifted. The fixed public strip atop the bottom dock reads “Hugo a annoncé 2 × Q” on the left and “Chrono en pause” on the right. Replace the three controls on the bottom right with a decisive burgundy and brass court verdict: exact French heading “Hugo a menti” and French subline “Hugo ramasse les 7 cartes”. Keep the text away from faces and from the two revealed cards. This is the instant just before pickup. No winner screen, no new symbols, no subtitle anywhere else. Original 16:9 gameplay screen concept.
```

### Prochaine retouche · Contours du pupitre D-151

Le [05 · Maintien](ui/da7/05-doute-maintien.png) sert de référence pour les trois matières. Utiliser une capture Unity pour la scène (D-173). Comparer les contours à la résolution de revue D-174 avant de décliner la finition sur les autres états.

```text
Refine only the outlines of the three action buttons in the supplied Dubito screenshot. Match their border weight, corner treatment and inset depth so they feel crafted for the same walnut courtroom desk. Use a single fine chiseled edge on each control and preserve clear contrast where the edge meets the dock. Preserve the three distinct materials: matte pale parchment for “Jouer”, deep burgundy for “Douter”, and dark stained wood for “Défausser le tas”. Keep the thin half-filled ivory hold indicator visible in the Douter control. Preserve the size, order, placement, exact French labels, and availability of all three controls. Preserve the bottom dock, game state, camera, players, cards, and all other labels exactly as shown in the reference. Output one 16:9 screenshot.
```


## DA.7 · Bloc commun du catalogue v2

Pour une nouvelle source d’image justifiée, compléter ce bloc avec l’état et le cadrage décrits dans le [catalogue DA.7](../../docs/fiches/DA.7-inventaire-maquettes.md#ordre-de-production). Les prompts du lot 1 documentent les essais D-151. Prendre les [maquettes validées](ui/da7/NOTES.md#maquettes-de-linterface-en-partie-validées) comme références de finition et composer les textes exacts d’après le catalogue.

### Écrans, variantes et storyboards · référence

```text
One 16:9 interface reference for Dubito, a stylized 3D courtroom card game. Warm spotlight, varnished walnut, dark burgundy, matte parchment and restrained brass. Use the supplied Dubito images for the requested layout or material. Leave clean space for all text and card indices to be composited afterwards. No generated lettering, numbers, logos or decorative captions. For a table state, use the fixed bottom dock with a public strip, the local hand on the left and the action controls on the right. Give the dock the material and small brass inlays of a courtroom writing desk. Keep the table, gestures and faces unobstructed. Only the local hand faces are visible. Opponent hands are tight face-down packs. Reserve open space above each judge for two lines of text without a panel, frame or badge. Show seat color on the character. Parchment for Play, a burgundy plaque with room for an ivory hold track for Challenge, dark walnut for Discard. Keep outlines distinct against the dock. For an accepted reveal, use the shared full-screen composition with a dark courtroom behind it. Leave clean space for the public cards and verdict. Hide seat-specific hands and controls. No camera zoom, edge arrows, seat symbols or full-screen flashes. For menus, reserve space for French labels and the exact recovery or cancel action from the catalog. Show only the requested state.
```

Utiliser les vraies faces et les libellés français dans la composition de revue. Les formes sont réalisées par script. Les états des commandes, le rail et la progression sont rendus dans Unity. [D-151, D-155 à D-167](../../docs/DECISIONS.md)

### Matières planes et éléments isolés · asset D-163

```text
One isolated flat material swatch or a single small ornament as specified, front-facing and orthographic, centered with generous margin. Use the supplied Dubito reference for color and finish only. Low-detail material with even soft lighting and no reflections of the background. Plain pure green #00FF00 background, or flat medium neutral gray for reflective material, varnished wood and ivory. No text, letters, figures, watermark, shadow, gradient, frame, assembled button, progress track or perspective view. Output one square image, then obtain the selected source at 2K.
```

Choisir le fond dans la ligne M du catalogue. Contrôler le détourage sur deux fonds et utiliser le masque du script pour les formes régulières. [Méthode DA et éléments IA](../../docs/research/2026-12-04-DA-UI-ET-ELEMENTS-IA.md)
