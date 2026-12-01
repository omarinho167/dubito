# Habiller l'écran de partie dans Unity (uGUI) d'après le canevas validé

## Question

Comment reproduire dans Unity l'interface validée (D-100, canevas Design « Dubito · Interface en jeu ») : étiquettes au-dessus des têtes, bulle d'annonce, sceau de manche, message du moment, panneau d'actions ; avec quelle police et quels graphismes, sans alourdir le jeu ?

## Ce qu'on a trouvé

1. **Le canevas est surtout fait de formes simples** : pastilles arrondies, cercles, panneaux à coins arrondis, aplats de couleur (laiton `#C9A24A`, cire `#9E2A2B`, parchemin `#EDE2C8`, fond `#1A1316`) et la police **Spectral / Spectral SC**. La règle 7 du canevas dit « thème par petites touches, jamais de grands cadres ». Presque rien n'exige d'image générée.
2. **Spectral** (Production Type pour Google Fonts) est sous **licence SIL OFL 1.1** : usage commercial et intégration dans un jeu permis, à condition de joindre le texte de la licence et de ne pas vendre la police seule.
3. **TextMesh Pro (Unity 6)** : une police en mode **dynamique SDF** ajoute les glyphes manquants à l'exécution, donc les accents français sont couverts sans liste figée. Atlas de 512×512 pour l'ASCII, plus grand (ou multi-atlas) au-delà.
4. **Formes arrondies en uGUI** : le plus simple et le plus robuste est une **image 9-slice** (coins arrondis antialiasés, générée par script) ; un shader de coins arrondis est une alternative plus souple, mais c'est plus de code. Le projet utilise déjà uGUI + TMP (`TableHud`, `TableActionPanel`, `TableMessages`).

## Ce que ça donne pour Dubito

uGUI + TMP existants. Police Spectral (OFL) en police TMP dynamique. Pastilles, cercles et panneaux en sprites 9-slice générés par script, aux couleurs du canevas. Nano Banana Pro seulement si on veut une vraie matière de cire pour le sceau de manche (1 à 3 images), sinon un aplat comme sur le canevas.

## Sources

- [Spectral sur Google Fonts (à propos)](https://fonts.google.com/specimen/Spectral/about)
- [Dépôt Spectral (Production Type, OFL.txt)](https://www.github.com/productiontype/Spectral)
- [FAQ de la licence OFL](https://ctan.math.washington.edu/tex-archive/fonts/gentium-sil/GentiumBook/OFL-FAQ.txt)
- [Licence Spectral SC (Font Squirrel)](https://www.fontsquirrel.com/license/spectral-sc)
- [TextMesh Pro : polices dynamiques](https://docs.unity3d.com/Packages/com.unity.textmeshpro@3.2/manual/FontAssetsDynamicFonts.html)
- [Unity 6.2 : font asset (taille d'atlas, multi-atlas)](https://docs.unity3d.com/6000.2/Documentation/Manual/UIE-font-asset.html)
- [Unity Discussions : multi-atlas dans le Font Asset Creator](https://discussions.unity.com/t/textmeshpro-font-asset-creator-multi-atlas-textures-only-generates-1-texture-with-notocoloremoji-font/1672472)
