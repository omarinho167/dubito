---
name: dubito-core-tests
description: Écrit et exécute les tests NUnit de Dubito. À utiliser pour les cas de CASES.md, les tests .NET de Core, du protocole et de l'autorité réseau, et les vérifications EditMode dans Unity.
---

# Tests de Dubito

Règle du dépôt : tests d'abord pour les règles (`AGENTS.md` règle 4). `docs/RULES.md` a raison sur un test.

## Écrire un test depuis CASES

- Un cas `C-XXX-NN` = un test **nommé** par son identifiant. Un nom de méthode C# ne peut pas contenir de tiret : utiliser `[TestCase(TestName = "C-DOU-03")]` (ou `TestCaseData(...).SetName("C-DOU-03")`), pas `Description`, qui ne change pas le nom du test.
- Construire l'état de départ du cas, appliquer l'action, vérifier **tout** le résultat attendu (main, tas, joueur actif, chrono, coup doutable).
- Hasard : source injectable avec graine ou suite imposée (ARCHITECTURE §3). Temps : passé en paramètre, jamais l'horloge.
- Si le cas semble faux par rapport à RULES : s'arrêter, `dubito-ask-owner`. Ne pas adapter le test au code.

## Partage des sources

- Placer les tests communs dans `unity/Assets/Dubito/Tests/Core/`, `Tests/Protocol/` ou `Tests/Networking/`. `tests/Dubito.Core.Tests` les inclut depuis leurs dossiers Unity et référence les trois bibliothèques `*.DotNet` de Core, Protocol et Networking. Vérifier le périmètre et les exclusions dans les `.csproj`.
- Utiliser Unity EditMode pour la présentation, les prefabs et les tests qui dépendent de l'éditeur. Pour un parcours DA.7, vérifier la logique dans les suites existantes, puis faire les essais visuels et en mouvement selon `dubito-visual-review`.

## Lancer : d'abord dotnet (secondes)

```powershell
dotnet test .\tests\Dubito.Core.Tests --logger "trx;LogFileName=core.trx"
```

## Puis Unity (EditMode)

- Si l'éditeur est ouvert, lancer `unity command test run --mode editor --filter-type Assembly --filter Dubito.Tests` depuis `unity/`, suivant `dubito-unity-editor`. Attendre la fin, lire le résultat et vérifier qu'il correspond à la compilation courante.
- Si le projet est ouvert, utiliser une copie pour le batchmode. L'éditeur ouvert verrouille le projet.
- Chemin de l'exécutable depuis `ProjectVersion.txt` (`C:\Program Files\Unity\Hub\Editor\<version>\Editor\Unity.exe`), jamais une version recopiée.
- Arguments : `-batchmode -nographics -projectPath <unity> -runTests -testPlatform EditMode -testResults <xml unique> -logFile <log>`. **Pas de `-quit`** avec `-runTests`. Lancer avec `Start-Process -Wait -PassThru` pour attendre la fin.

## Verdict

Le verdict en batchmode repose sur quatre contrôles.

1. code de sortie 0 ;
2. fichier XML **créé par ce lancement** (chemin unique par exécution) ;
3. nombre de tests exécutés = nombre attendu (pas 0) et aucun échec dans le XML ;
4. pas d'erreur de compilation dans le log : après une compilation ratée, Unity peut lancer les **anciens** assemblages.

Pour .NET ou l'éditeur ouvert, lire le résultat propre à l'exécution, le nombre non nul de tests et les échecs éventuels. Dans Unity, vérifier aussi la console de compilation. Rapporter les commandes, les totaux et les échecs.
