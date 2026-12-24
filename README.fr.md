# QAForge — vos tests Python dans un rapport que tout le monde comprend

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo-dark.png"><img src="docs/brand/logo-light.png" alt="QAForge logo" height="72"></picture></p>

*[English](README.md)*

Copiez ce kit dans un projet Python ou Flask et faites un push. GitHub lance vos tests pytest et publie une page web qui dit, en français et en anglais, **ce qui a été testé, ce qui était attendu et ce que votre programme a vraiment donné**.

**[Utiliser ce modèle](https://github.com/youssouf-saouli/qaforge/generate)** · **[Voir un vrai rapport](https://youssouf-saouli.github.io/qaforge/example/?lang=fr)** · [Site](https://youssouf-saouli.github.io/qaforge/?lang=fr)

![Un rapport QAForge](docs/screenshots/report-fr.png)

## Trois étapes
1. **Prenez le kit.** Nouveau projet : cliquez sur **Use this template**. Projet existant : copiez-y `qaforge/`, `qaforge.toml` et `.github/workflows/qaforge.yml`.
2. **Dites où est votre code** dans `qaforge.toml` (pas d'application web ? supprimez la partie `[load]`) :
   ```toml
   title   = "Mon projet"
   project = "."
   code    = ["mon_package"]
   tests   = "tests"
   install = "-r requirements.txt"
   ```
3. **Faites un push.** Une seule fois, choisissez Settings > Pages > Source : **GitHub Actions**. Chaque push met ensuite à jour `https://<vous>.github.io/<depot>/`. Si un test échoue, GitHub affiche une croix rouge et la page dit quoi corriger.

Sur votre ordinateur (Python 3.11+) : `python qaforge install`, puis `python qaforge`, puis ouvrez `report/index.html`. Détails : [docs/INSTALL.fr.md](docs/INSTALL.fr.md).

## Pour qui ?
- **Étudiants et candidats :** un lien qui montre que le projet marche.
- **Équipes et freelances :** un client voit ce qui marche et ce qui a cassé, sans terminal.
- **Vous, dans trois mois :** la liste du code qu'aucun test n'a exécuté.

## Ce que contient le rapport
- Chaque test en mots simples, avec chaque vérification : attendu, obtenu, temps, résultat.
- Les lignes de code que vos tests n'ont jamais exécutées.
- Facultatif : comment votre application web répond à beaucoup de visiteurs simulés.

**Des titres plus clairs :** la première ligne de la docstring d'un test devient son titre ; une ligne commençant par `FR:` donne le titre français. Sans docstring, `test_empty_cart_is_free` devient « Empty cart is free ».

**La page est publique.** Elle montre les valeurs de test et les messages d'erreur : jamais de vrai mot de passe ni de données client dans les tests. QAForge lance et explique vos tests ; il ne les écrit pas.

## Ce qu'il y a dans ce dépôt
```
qaforge.toml        le seul fichier à modifier
qaforge/            le kit : lanceur, plugin pytest, page du rapport
example/            une petite API Flask et un jeu, avec 25 tests : remplacez-le par votre projet
docs/               site, guides, marque, rapport de l'exemple
.github/workflows/  lance QAForge à chaque push (dossier imposé par GitHub)
```
Parti du modèle ? Quand votre propre rapport marche, supprimez `example/` et `docs/`.

## Construit avec
Python · pytest · coverage.py · Locust · Flask (exemple) · GitHub Actions · GitHub Pages

Par **Youssouf SAOULI**. Au départ, un projet de tests logiciels à Nexa / IA School (Bachelor Data & BI).

## Licence
MIT – © 2026 Youssouf SAOULI
