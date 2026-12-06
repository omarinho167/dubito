---
name: dubito-table-interaction
description: Implémente l'interface jouable de Dubito en uGUI et TextMesh Pro. À utiliser pour le pupitre, la main groupée, les entrées, la caméra, la révélation, les messages, les menus et les écrans de résultat.
---

# Interface jouable de Dubito

Lire [UX](../../../docs/UX.md) et les entrées pertinentes du [catalogue DA.7 v2](../../../docs/fiches/DA.7-inventaire-maquettes.md). Celui-ci donne les textes, les états, les refus et les références visuelles. Suivre la fiche de l'étape autorisée pour passer à Unity. Le code de la phase 5.1 et ses captures antérieures servent à retrouver les composants réutilisables. Ils précèdent certaines décisions DA.7.

## Séparation

- `LocalTableController` branche la présentation sur `IGameSession` en hot-seat comme en réseau. Lire la `PlayerView` et envoyer les intentions à la session selon [ARCHITECTURE §3](../../../docs/ARCHITECTURE.md#3-le-flux-dune-action).
- Réutiliser les composants de `unity/Assets/Dubito/Presentation/` selon la partie de l'interface concernée.
  - `TableHud`, `TableActionPanel` et `TableMessages` pour le pupitre, les commandes, les avertissements et le résultat.
  - `TableCardsView`, `HandRankLayout`, `HandRankFraming` et `CardSelection` pour les cartes et la main privée.
  - `SeatedCameraController` et `RevelationPresenter` pour le regard et le verdict.
  - `LobbyScreen`, `UiTheme`, `UiStyle` et l'outil d'éditeur `DubitoUiBuilder` pour les menus et l'habillage. Pour le parcours de connexion ou de revanche, charger aussi `dubito-mirror-steam`.

## Caméra assise

- Un ancrage par siège ; un pivot horizontal (lacet) et un pivot vertical (tangage), bornés relativement au siège selon `UX §2`. Pas de déplacement.
- Une seule caméra et un seul `AudioListener` actifs par instance.
- Garder le regard libre à la table, y compris lorsque l’actif est hors champ (D-157). Pour la révélation, suivre l’écran plein écran commun D-186 et [UX §5 et §8](../../../docs/UX.md#5-moments-clés). La caméra assise conserve son champ de vision derrière l’interface.

## Entrées

- Conserver l'Input System et centraliser chaque intention dans un seul chemin d'envoi, quel que soit le déclencheur. Quand une surcouche est ouverte, elle reçoit les entrées.
- S'appuyer sur `ActionButtonPointer` et le maintien de `TableActionPanel`. Suivre les conventions du catalogue pour le clic au relâchement, les annulations, les raccourcis AZERTY et la confirmation de défausse. Annuler le maintien ou la confirmation si la commande devient périmée.
- Pour le regard de UX §2, le maintien du clic droit prend le curseur. Le relâchement ou la perte de focus le rend.

## Sélection des cartes

- `Camera.ScreenPointToRay` depuis la caméra du joueur, distance limitée, **masque de couche** « cartes sélectionnables » (seulement sa main).
- Donner la priorité à l'interface. Avec uGUI et Input System, utiliser `InputSystemUIInputModule` dans l'`EventSystem` et vérifier la cible dans l'image courante. `IsPointerOverGameObject` lu dans un callback d'`InputAction` peut refléter l'image précédente.
- Suivre la [fiche de la main groupée](../../../docs/fiches/5.1-main-regroupee.md) pour les positions, le survol, le badge de sélection par valeur et la tenue à 40–51 cartes. Vérifier la stabilité de la cible pendant le clic. L'aspect de la carte choisie suit D-140.

## Interface

- Réutiliser uGUI, TextMesh Pro et le thème existant. L'habillage suit ASSETS §8 et D-163. Préserver la bande publique du pupitre B et ses repères stables (D-158), puis appliquer les conventions de messages du catalogue et les priorités de l'[étude dédiée](../../../docs/research/2026-12-04-MESSAGES-ET-REGLES.md).
- Activer les commandes d'après la vue et localiser l'explication d'un refus dans le catalogue. Marquer l'attente **avant** l'appel à la session, qui peut répondre immédiatement en hot-seat. Utiliser les états P-10 à P-12 pour une réponse retardée, refusée ou périmée. L'hôte confirme le résultat et l'interface réagit à la vue reçue.

## Vérification

Utiliser les suites EditMode voisines pour la logique sans rendu. En Play, vérifier les états concernés, y compris l'attente d'une réponse, le changement de siège et les informations publiques/privées si la tâche les touche. Contrôler le cadrage et la lecture à la résolution de revue selon `dubito-visual-review`.
