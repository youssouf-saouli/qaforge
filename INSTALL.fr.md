# Installation et lancement (guide débutant)

*[English](INSTALL.md)*

Rien à installer pour **voir** les résultats : ouvrez la démo en ligne (lien dans le README).

Pour tout lancer vous-même :
1. Installez **Python 3.10 ou plus** : https://www.python.org/downloads/ (sous Windows, cochez « Add Python to PATH »).
2. Téléchargez le projet : bouton vert **Code** sur GitHub -> **Download ZIP**, puis décompressez.
3. Lancez :
   - **Windows** : double-cliquez sur `run.bat`.
   - **macOS / Linux** : ouvrez un terminal dans le dossier et tapez `./run.sh`.
4. Le script crée un environnement virtuel, installe les dépendances, lance les tests et un test de charge de 20 secondes, puis ouvre `docs/index.html` avec les rapports.

## Commandes manuelles
```bash
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
pytest -v                                           # tests seuls
python -m app.api                                   # API sur http://127.0.0.1:8000
locust -f load/locustfile.py --host=http://127.0.0.1:8000   # interface Locust sur http://localhost:8089
```

## Problèmes fréquents
- `python n'est pas reconnu` : réinstallez Python en cochant « Add Python to PATH ».
- Port 8000 déjà utilisé : fermez l'autre programme ou changez le port dans `app/api.py`.
