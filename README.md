# M-FILE
# tp3

Ce projet implémente les concepts d'héritage, de polymorphisme, d'utilisation de `super()` et de redéfinition de méthodes en Python.

## Structure du projet

- `exercice1.py` : Gestion des employés (`Employe`, `Manager`, `Developpeur`) avec calcul du salaire total via `salaire_total()`.
- `exercice2.py` : Gestion d'une bibliothèque (`Document`, `Livre`, `Magazine`, `Bibliotheque`) avec la méthode `afficher()`.

## Instructions d'exécution

Assurez-vous d'avoir Python 3 installé, puis exécutez les commandes suivantes dans le terminal :

```bash
python exercice1.py
python exercice2.py

import os

readme_content = """# TP 5 : Exceptions en Python — MLIAEdu (Cours 11 / Lab 56)

Ce dépôt contient les solutions et extensions de référence pour le **TP 5 : Exceptions** de la formation *Programmation orientée objet : Python* sur [MLIAEdu](https://mliaedu.toubkalit.com/student/courses/11/labs/56), avec un accent particulier sur l'**Exercice 2** (système de réservation d'événements).

## Structure du projet

```text
tp5-exceptions-python/
├── README.md
├── tp5_exercice1.py   # Exceptions métier & journalisation (référence conversation)
├── tp5_exercice2.py          # Système de réservation + file d'attente + logger
