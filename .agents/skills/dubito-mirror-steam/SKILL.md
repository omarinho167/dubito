---
name: dubito-mirror-steam
description: Implémente et vérifie Mirror, le protocole et les vues privées de Dubito. À utiliser pour les connexions, salons, invitations et départs Steam, la revanche ou tout échange de données de partie.
---

# Réseau Mirror + Steam

Architecture et flux : `docs/ARCHITECTURE.md` §3 et §5. Règles de départ et d'ordre : `RULES §7–8`. Confidentialité : `RULES §9` et cas `C-PRV-*`.

## Principes non négociables

Les principes (hôte arbitre, siège déduit de la connexion, vue filtrée par joueur, pas d'objet réseau par carte, identifiant + révision par commande) sont dans ARCHITECTURE §3. En pratique avec Mirror :

- `ProtocolCodec` encode les données du protocole. Mirror transporte le résultat dans l'enveloppe `DubitoPacket : NetworkMessage`. Le serveur retrouve le siège à partir de la `NetworkConnectionToClient` qui envoie.
- La vue de chaque destinataire est construite **avant la sérialisation**, y compris pour le client local du joueur hôte.
- Valider toute donnée reçue (taille, valeurs, siège) avant de la passer à Core.

## Versions

- Vérifier les versions installées dans `unity/Packages/manifest.json`, `packages-lock.json` et les dépendances intégrées à `unity/Assets/`, selon ARCHITECTURE §1. Pour installer ou mettre à jour un package, suivre `dubito-unity-foundation`.

## Sessions et parcours

- Reprendre `HostAuthority`, `NetworkGameSession`, `DubitoNetworkManager` et `SteamLobbyService`. Suivre [ARCHITECTURE §5](../../../docs/ARCHITECTURE.md#5-pièges-steam-connus) pour distinguer l'entrée dans le salon Steam de la connexion Mirror. Le code de salon est le chemin vérifié avec l'App ID de test (D-66). Vérifier l'overlay séparément.
- Pour la cible, utiliser les sections connexion, salon et résultat du [catalogue DA.7 v2](../../../docs/fiches/DA.7-inventaire-maquettes.md#écrans-et-états). D-155 décrit la sortie en cas de perte de l'hôte, D-170 le délai de connexion et D-156/D-172 le parcours de revanche. Le retour au salon déjà câblé dans le prototype sert à repérer les points d'intégration. La cible a deux actions distinctes, Revanche et Retour au salon.

## Vérification

- Tests `C-PRV-*` sur les **vrais messages sérialisés** : un client ne reçoit aucune valeur hors de sa main et des révélations.
- Tests de départ (`C-DEC-*`) et de parcours concernés avec plusieurs instances. Pour le réseau local, utiliser KCP sur `localhost` et Multiplayer Play Mode (D-61).
- Steam : deux PC, deux comptes, deux réseaux (le propriétaire fait le test).
- Puis `dubito-cross-review` (réseau et confidentialité sont toujours « importants »).
