# Installer et utiliser QAForge

*[English](INSTALL.md)*

Juste pour voir ? Ouvrez le [rapport d'exemple](https://youssouf-saouli.github.io/qaforge/example/?lang=fr) : rien à installer.

## Lancer l'exemple sur votre ordinateur
Il faut Python 3.11 ou plus récent (https://www.python.org/downloads/). Dans un terminal, dans le dossier du projet :
```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
python qaforge install
python qaforge
```
Ouvrez ensuite `report/index.html`. L'exemple lance aussi un test de charge de 20 secondes.

## Le mettre dans votre projet
1. Copiez `qaforge/`, `qaforge.toml` et `.github/workflows/qaforge.yml` dans votre projet.
2. Modifiez `qaforge.toml` :

| Réglage | Sens |
|---|---|
| `title`, `title_fr` | Titre du rapport ; le titre français est facultatif |
| `project` | Dossier de votre projet, `"."` pour celui-ci |
| `code` | Dossiers dont on mesure la couverture |
| `tests` | Dossier de vos tests pytest |
| `install` | Ce que pip installe pour vous : `"-r requirements.txt"`, `"-e ."` ou `""` |
| `[load]` | Test de charge avec [Locust](https://docs.locust.io). Supprimez la partie si vous n'en voulez pas |

3. Lancez les deux commandes ci-dessus pour vérifier.
4. Sur GitHub : Settings > Pages > Source : **GitHub Actions**. Puis faites un push.

La page est publiée seulement depuis la branche principale. Elle l'est même si un test échoue, pour montrer l'état réel ; l'exécution est alors marquée d'une croix rouge.

## Problèmes fréquents
- `No module named pytest` : lancez `python qaforge install`.
- `is already used by another program` : un autre programme utilise l'adresse de `[load]`. Fermez-le ou changez le port.
- `The app did not start` : essayez vous-même la commande `start` dans le dossier du projet.
- Le job `publish` échoue sur GitHub : Pages n'est pas réglé sur **GitHub Actions**, ou le dépôt est privé avec un compte gratuit.
