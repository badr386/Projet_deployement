# PyLearn — Documentation Python Interactive

Projet Django réalisé par **Badr**.

Ce site présente une documentation organisée et détaillée sur :

- la gestion des exceptions en Python : `try`, `except`, `else`, `finally`, `raise` ;
- la programmation orientée objet en Python ;
- un exercice pratique avec simulation de lancer de deux dés ;
- des exemples de code expliqués.

## Lancement local

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Puis ouvrir :

```text
http://127.0.0.1:8000
```

## Déploiement sur Render

1. Créer un repository GitHub.
2. Envoyer le projet sur GitHub.
3. Créer un compte sur Render.
4. Cliquer sur **New +** puis **Web Service**.
5. Connecter le repository GitHub.
6. Utiliser ces commandes :

```text
Build Command: ./build.sh
Start Command: gunicorn pylearn.wsgi:application --bind 0.0.0.0:$PORT
```

## Variables d'environnement Render

```text
PYTHON_VERSION=3.12.4
DEBUG=False
SECRET_KEY=clé-secrète-générée-par-render
ALLOWED_HOSTS=.onrender.com,127.0.0.1,localhost
```

Après le déploiement, Render donnera un lien public de ce type :

```text
https://nom-du-projet.onrender.com
```

## Auteur

Projet développé par **Badr** avec Django, Python, HTML et CSS.
