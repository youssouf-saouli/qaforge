# QAForge — Tests unitaires, d'API et de charge dans un protocole de test lisible (pytest, Locust, CI)

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/logo-dark.png"><img src="brand/logo-light.png" alt="QAForge logo" height="72"></picture></p>

*[English](README.md)*

![QAForge — Capture d'écran](docs/screenshots/desktop-fr.png)

**Démo en ligne : https://yous-ai.github.io/qaforge/** (rapports de tests, de couverture et de charge dans le navigateur)

Projet de tests logiciels de **Youssouf SAOULI** (Bachelor Data & BI, Nexa / IA School). Il met en œuvre un protocole de test complet sur une petite base de code Python :

| Niveau | Contenu | Outil |
|---|---|---|
| Tests unitaires | Classes de jeu `Assassin`, `Mage`, `Slayer`, `Demon` (fixtures, parametrize, exceptions) | pytest |
| Tests d'intégration | Combats entre personnages ; test de non-régression d'un bug révélé par l'intégration (un personnage mort pouvait encore lancer un sort) | pytest |
| Tests d'API | CRUD sur l'API REST Flask `/articles` (codes HTTP, validation, 404) | pytest + client de test Flask |
| Couverture | Couverture des lignes de `app/` | pytest-cov |
| Test de charge | 20 utilisateurs virtuels, tâches pondérées : lister 3, lire un article 1, créer 1 (environ 4 lectures pour 1 écriture) | Locust |
| CI/CD | Tests à chaque push, rapports publiés sur GitHub Pages | GitHub Actions |

## Démarrage rapide
- Windows : double-cliquer sur `run.bat` · macOS/Linux : `./run.sh`
- Guide pas à pas : [INSTALL.fr.md](INSTALL.fr.md)

## Stack
Python 3.12 · pytest · pytest-cov · pytest-html · Flask · Locust · GitHub Actions · GitHub Pages

## Mots-clés
tests logiciels, recette, assurance qualité, QA, tests unitaires, tests d'intégration, non-régression, tests d'API, test de charge, performance, pytest, Locust, couverture de code, CI/CD, Python, Youssouf SAOULI

## Licence
MIT – © 2026 Youssouf SAOULI
