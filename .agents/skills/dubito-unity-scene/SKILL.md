---
name: dubito-unity-scene
description: Modifie la scène Table du tribunal de Dubito dans Unity URP, ses sièges, modèles, matériaux et lumières. À utiliser pour le décor jouable, ses prefabs, son générateur et les mesures de rendu.
---

# Scène 3D dans Unity

Lire [ASSETS §2 et §5–7](../../../docs/ASSETS.md), [UX §2](../../../docs/UX.md#2-la-scène) et la fiche de l'étape. Pour une capture de référence DA.7, suivre D-173 et le catalogue avec `dubito-art-direction`. Pour piloter Unity, charger `dubito-unity-editor`.

## Organisation

- Le menu **Dubito → Build Table Scene** lance `DubitoTableSceneBuilder`. `DubitoCourtroomBuilder` assemble le tribunal depuis `Art/Decor/salle-layout.json` et les prefabs et modèles de `Art/`. Pour une retouche qui doit survivre à la reconstruction, modifier la source que lit le générateur et vérifier le résultat reconstruit.
- La disposition des sièges dépend du nombre de joueurs via `TableSeating` et `SeatLayout`. Préserver le repérage depuis la caméra de chaque siège. Confier le regard et le pupitre à `dubito-table-interaction`.
- En mètres, conserver des origines et ancrages cohérents pour la table, les chaises et les modèles. Utiliser les primitives du greybox pour les essais de volume.

## Lumière et matières

- Partir du tribunal déjà assemblé et de la charte ASSETS §6–7. Vérifier depuis la Game View que l'éclairage laisse lire faces, noms, cartes et tas. Pour la couleur des sièges, suivre D-166 et UX §2. Vérifier dans la ROADMAP le statut de la passe 3D.5 avant de reprendre les variantes de veste.
- Commencer en temps réel. Ne cuire l'éclairage (`lighting bake`) que si les mesures le justifient.
- Post-traitement léger dans le Volume global (tonemapping, un peu de vignette) ; pas d'effets lourds tant que la lisibilité n'est pas validée.
- Les guides du plugin Unity (`using-unity`, URP/post-processing) peuvent aider : vérifier qu'ils s'appliquent à Unity 6.3 et à URP 17.3.

## Performance (cible : PC moyen, 1080p, 60 i/s)

- Mesurer avec les commandes `diagnostics` de la CLI avant d'optimiser. Peu de lumières qui projettent des ombres (1 ou 2).
- Les cartes 3D partagent un seul matériau par face (texture d'atlas ou matériaux partagés), pas un matériau unique par carte instanciée.

## Pour aller plus loin

Documentation Scenario Labs (MIT), à lire au besoin : `references/scenario-rendering-lighting/` (exposition, lightmaps, probes, ombres, comparaisons depuis les mêmes vues) et `references/scenario-performance/` (mesures avant/après dans un Player). Leurs scripts `ut_*.py` / AgentKit ne sont **pas** importés : refaire les procédures avec Unity CLI (`dubito-unity-editor`).

## Vérification

- Console sans erreur, scène sauvegardée.
- Captures depuis la caméra d'un siège (2, 4 et 6 joueurs), puis présentation au propriétaire : `dubito-visual-review`.
