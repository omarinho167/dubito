# Main regroupée — projection et badges (D-141)

## Choix d'implémentation

La fiche validée reste `docs/fiches/5.1-main-regroupee.md` et la spécification reste [MAIN-SELECTION](2026-12-02-MAIN-SELECTION.md), cadre commun et concept 1. Les mécanismes existants sont conservés : tri valeur/enseigne, propriétés de matériau par carte, cibles calculées avant animation et hystérésis 6 px / 30 ms, message unique.

Les compteurs utilisent le Canvas overlay et les disques arrondis déjà fournis par `UiStyle`, avec TMP et les polices de `UiTheme`. Leur centre vient de la projection d'un ancrage fixe par valeur. Un test de cercle dans la même route d'entrée que les cartes évite un second gestionnaire de clic ; les interfaces existantes conservent la priorité. Le badge ne devient pas une carte et compte toujours toutes les cartes possédées de sa valeur. Son affichage est soumis à une vérification d'occlusion de la pièce. Le diamètre est 36 px à 1080p, au moins 30 px physiques à 720p ; le corps TMP est au moins 18 px physiques. La hauteur réelle de l'encre dépend de la police.

Le cadrage réserve les treize positions même pour une petite main. L'enveloppe prudente inclut les quatre exemplaires, l'écartement choisi, la taille de loupe 1,22, la levée maximale D-140, l'inclinaison de sélection et les badges ; les extrêmes indépendants couvrent les transitions. Les positions des cartes sont séparées de leurs poses animées. L'inclinaison de base et l'échelle de présentation de la main sont réglables dans `TableCardsView` ; les levées restent exprimées en centimètres réels. Le placement est calculé dans le repère du regard neutre, sans déplacer la main avec le regard. Le calcul ne place aucune carte sous le plateau. Une impossibilité géométrique est renvoyée par `HandFrame.FitsHandRectangle`, sans réduire silencieusement les cartes ni la levée.

**Limite à arbitrer visuellement** : avec les tailles physiques et les indices actuels, le rectangle D-136 et les seuils de lecture de la spécification ne sont pas simultanément établis. Le facteur par défaut reste 1,0 ; une échelle réduite ne vaut pas validation du propriétaire. La hauteur du coin peut être estimée en projetant les bornes d'encre de Liberation Sans Bold 88 px, utilisées par `tools/cards/generate_cards.py`, sur la texture 504 × 704 ; cela reste une prédiction géométrique, pas une mesure de capture native. La validation doit comprendre 2 joueurs / 26 cartes et 40–51 cartes, ainsi que 4/6 joueurs, à 1080p et 720p.

## Sources techniques consultées le 2026-12-02

- [Unity 6000.3 — Camera.WorldToScreenPoint](https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/camera/worldtoscreenpoint) : coordonnées en pixels depuis le bas gauche, profondeur à vérifier avant de former une cible.
- [uGUI 2.0 — Canvas Scaler](https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-CanvasScaler.html) : les dimensions et polices sont multipliées par le facteur du Canvas ; un minimum de pixels réels demande de compenser ce facteur à 720p.
- Documentation livrée avec le paquet installé : `Documentation~/UICanvas.md`, `script-CanvasScaler.md`, `UIBasicLayout.md` et `class-RectTransform.md` : modes de rendu, coordonnées de référence et ancrages. Le choix reste le Canvas existant ; aucun paquet ajouté.

Les sources de recherche d'usage et les critères de test sont dans [MAIN-SELECTION](2026-12-02-MAIN-SELECTION.md), sans nouvelle règle de jeu.
