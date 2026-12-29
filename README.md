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

import os

readme_tp6 = """# TP 6 : Dataclasses en Python — MLIAEdu (Cours 11 / Lab 57)

Ce dépôt contient les implémentations de référence pour le **TP 6 : Dataclasses** de la formation *Programmation orientée objet : Python* sur [MLIAEdu](https://mliaedu.toubkalit.com/student/courses/11/labs/57), structurées autour des deux fichiers demandés : `tp6_exercice1.py` et `tp6_exercice2.py`.

## Structure du dépôt

```text
tp6-dataclasses-python/
├── README.md
├── tp6_exercice1.py        # Exercice 1 : dataclass Livre (immuable, slots, JSON, promo, tri)
├── tp6_exercice2.py        # Exercice 2 : dataclass Film + FavorisFilms (validation, JSON, tri)
└── tests/
    └── test_tp6_film.py    # Tests unitaires optionnels pour Film (cas limites & JSON)
    import os
from weasyprint import HTML

html_content = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<style>
  *, *::before, *::after { box-sizing: border-box; }
  @page {
    size: A4;
    margin: 15mm 12mm;
    background-color: #f3f5f8;
  }
  body {
    margin: 0;
    padding: 0;
    background-color: #f3f5f8;
    color: #1e293b;
    font-family: "DejaVu Sans", Arial, sans-serif;
    font-size: 9.8pt;
    line-height: 1.5;
  }
  .header-banner {
    background-color: #0f172a;
    color: #ffffff;
    padding: 22px 18px;
    margin: -15mm -12mm 18px -12mm;
    border-bottom: 4px solid #2563eb;
  }
  .header-banner h1 {
    margin: 0 0 6px 0;
    font-size: 18pt;
  }
  .header-banner p {
    margin: 0;
    font-size: 9.4pt;
    color: #cbd5e1;
  }
  .meta-table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
  }
  .meta-table td {
    padding: 7px 10px;
    border: 1px solid #cbd5e1;
    font-size: 9.2pt;
  }
  .meta-label {
    font-weight: bold;
    background-color: #e2e8f0;
    color: #0f172a;
    width: 24%;
  }
  h2 {
    color: #0f172a;
    font-size: 13pt;
    margin: 18px 0 8px 0;
    border-left: 4px solid #2563eb;
    padding-left: 8px;
    page-break-after: avoid;
  }
  h3 {
    color: #1d4ed8;
    font-size: 10.4pt;
    font-style: italic;
    margin: 12px 0 4px 0;
    page-break-after: avoid;
  }
  .callout {
    background-color: #dbeafe;
    border: 1px solid #93c5fd;
    padding: 8px 11px;
    border-radius: 4px;
    margin: 6px 0 10px 0;
    font-size: 9.2pt;
    page-break-inside: avoid;
  }
  pre {
    background-color: #0f172a;
    color: #f8fafc;
    padding: 10px 12px;
    border-radius: 5px;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.1pt;
    line-height: 1.42;
    white-space: pre-wrap;
    word-break: break-word;
    margin: 6px 0 12px 0;
    page-break-inside: avoid;
  }
  ul {
    margin: 4px 0 10px 0;
    padding-left: 20px;
  }
  li {
    margin-bottom: 4px;
  }
  .mro-table {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 14px 0;
    background-color: #ffffff;
  }
  .mro-table th, .mro-table td {
    border: 1px solid #cbd5e1;
    padding: 6px 8px;
    font-size: 8.8pt;
    text-align: left;
  }
  .mro-table th {
    background-color: #0f172a;
    color: #ffffff;
  }
</style>
</head>
<body>
  <div class="header-banner">
    <h1>TP 7 : Mixins en Python</h1>
    <p>Programmation Orientée Objet • MLIAEdu (Cours 11 / Lab 58) • Corrigé complet (Exercices 1, 2 et 3)</p>
  </div>

  <table class="meta-table">
    <tr>
      <td class="meta-label">Plateforme</td>
      <td>MLIAEdu — Cours 11 / Lab 58</td>
      <td class="meta-label">Progression</td>
      <td>3 / 3 étapes (100 %)</td>
    </tr>
    <tr>
      <td class="meta-label">Thème</td>
      <td colspan="3">Composition par mixins, MRO coopératif, validation, sérialisation (JSON/CSV/XML), historique et journalisation</td>
    </tr>
  </table>

  <h2>Exercice 1 — Mixins Horodatable, Validable, Serializable et Historisable</h2>
  <div class="callout">
    <strong>Objectif :</strong> Composer une classe <code>Document</code> à partir de mixins réutilisables (horodatage, validation abstraite, sérialisation JSON et historique d'actions).
  </div>
  <pre>from abc import ABC, abstractmethod
from datetime import datetime
import json


class Horodatable:
    def horodatage(self) -&gt; str:
        ts = f"[LOG] Action à {datetime.now()}"
        print(ts)
        return ts


class Validable(ABC):
    @abstractmethod
    def valider(self) -&gt; None:
        """Valide l'état de l'objet."""


class Serializable:
    def to_json(self) -&gt; str:
        donnees = {
            k: v for k, v in self.__dict__.items() if not k.startswith("_")
        }
        return json.dumps(donnees, ensure_ascii=False, indent=2)


class Historisable:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique: list[str] = []

    def enregistrer_action(self, action: str) -&gt; None:
        self._historique.append(f"{datetime.now().isoformat(timespec='seconds')} - {action}")

    def historique(self) -&gt; list[str]:
        return list(self._historique)


class Document(Horodatable, Historisable, Serializable, Validable):
    def __init__(self, titre: str, contenu: str):
        super().__init__()
        self.titre = titre
        self.contenu = contenu

    def valider(self) -&gt; None:
        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")
        print("Validation OK")

    def sauvegarder(self) -&gt; None:
        self.horodatage()
        self.valider()
        self.enregistrer_action(f"Sauvegarde de '{self.titre}'")
        print(f"Document '{self.titre}' sauvegardé.")</pre>

  <h2>Exercice 2 — Sérialisation, Historique et Journalisation (Contrat)</h2>
  <div class="callout">
    <strong>Objectif :</strong> Mettre en œuvre <code>Serializable</code> (JSON, CSV, XML), <code>Historisable</code>, <code>Journalisable</code> et <code>Horodatable</code> sur <code>Contrat</code> (et réutilisation sur <code>Commande</code> / <code>Client</code>).
  </div>
  <pre>from datetime import datetime
from io import StringIO
import csv
import json
import xml.etree.ElementTree as ET


class Horodatable:
    def horodatage(self) -&gt; str:
        return datetime.now().isoformat(timespec="seconds")


class Serializable:
    def _donnees_publiques(self) -&gt; dict:
        return {
            k: v
            for k, v in self.__dict__.items()
            if not k.startswith("_") and k != "historique"
        }

    def to_json(self) -&gt; str:
        return json.dumps(self._donnees_publiques(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str: str):
        return cls(**json.loads(json_str))

    def to_csv(self) -&gt; str:
        donnees = self._donnees_publiques()
        tampon = StringIO()
        writer = csv.DictWriter(tampon, fieldnames=list(donnees.keys()))
        writer.writeheader()
        writer.writerow(donnees)
        return tampon.getvalue().strip()

    def to_xml(self) -&gt; str:
        racine = ET.Element(self.__class__.__name__)
        for cle, valeur in self._donnees_publiques().items():
            elem = ET.SubElement(racine, cle)
            elem.text = str(valeur)
        return ET.tostring(racine, encoding="unicode")


class Historisable:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.historique: list[tuple[datetime, dict]] = []

    def enregistrer_etat(self) -&gt; None:
        etat = {k: v for k, v in self.__dict__.items() if k != "historique"}.copy()
        self.historique.append((datetime.now(), etat))


class Journalisable:
    def journaliser(self, message: str) -&gt; None:
        ts = self.horodatage() if hasattr(self, "horodatage") else str(datetime.now())
        print(f"[Journal] {ts}: {message}")


class Contrat(Serializable, Historisable, Journalisable, Horodatable):
    def __init__(self, id: int, description: str):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc: str) -&gt; None:
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc</pre>

  <h2>Exercice 3 — Système de gestion de tâches (Tache)</h2>
  <div class="callout">
    <strong>Objectif :</strong> Composer <code>Tache</code> à partir de <code>ValidationMixin</code>, <code>HistoriqueMixin</code> et <code>JournalisationMixin</code> sans héritage hiérarchique classique, avec <code>datetime.datetime.now()</code> et <code>copy.deepcopy</code>.
  </div>
  <pre>import copy
import datetime


class ValidationMixin:
    def valider_titre(self, titre: str) -&gt; str:
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre de la tâche est obligatoire et ne peut pas être vide.")
        return titre.strip()


class HistoriqueMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._historique: list[tuple[datetime.datetime, str]] = []

    def enregistrer_version(self, description: str) -&gt; None:
        copie_desc = copy.deepcopy(description)
        self._historique.append((datetime.datetime.now(), copie_desc))

    def afficher_historique(self) -&gt; None:
        if not self._historique:
            print("Aucune version antérieure enregistrée.")
            return
        print(f"Historique des versions pour '{getattr(self, 'titre', 'Tâche')}':")
        for idx, (horodatage, desc) in enumerate(self._historique, start=1):
            print(f"  [{idx}] {horodatage.isoformat(timespec='seconds')} -&gt; {desc}")


class JournalisationMixin:
    def journaliser(self, action: str) -&gt; None:
        maintenant = datetime.datetime.now().isoformat(timespec="seconds")
        print(f"[JOURNAL {maintenant}] {action}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str):
        super().__init__()
        self.titre = self.valider_titre(titre)
        self.description = copy.deepcopy(description)
        self.date_creation = datetime.datetime.now()
        self.journaliser(f"Création de la tâche '{self.titre}'.")

    def mettre_a_jour(self, description: str) -&gt; None:
        self.titre = self.valider_titre(self.titre)
        self.enregistrer_version(self.description)
        self.description = copy.deepcopy(description)
        self.journaliser(f"Mise à jour de la tâche '{self.titre}'.")


if __name__ == "__main__":
    tache = Tache("Rédiger le rapport", "Version initiale du rapport.")
    tache.mettre_a_jour("Ajout des graphiques et de la conclusion.")
    tache.mettre_a_jour("Relecture finale et correction orthographique.")
    tache.afficher_historique()</pre>

  <h2>Synthèse des contraintes techniques</h2>
  <table class="mro-table">
    <tr>
      <th>Contrainte</th>
      <th>Mise en œuvre dans le corrigé</th>
    </tr>
    <tr>
      <td>Composition sans héritage classique</td>
      <td><code>Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin)</code></td>
    </tr>
    <tr>
      <td>Horodatage des journaux</td>
      <td><code>datetime.datetime.now()</code> dans <code>journaliser()</code> et <code>_historique</code></td>
    </tr>
    <tr>
      <td>Clonage de l'état</td>
      <td><code>copy.deepcopy</code> pour éviter les mutations partagées</td>
    </tr>
    <tr>
      <td>Exclusion des données internes</td>
      <td>Filtrage de <code>_historique</code> / <code>historique</code> avant export JSON/CSV/XML</td>
    </tr>
  </table>
</body>
</html>
"""

html_path = "TP7_Mixins_Corrige.html"
pdf_path = "TP7_Mixins_Corrige.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

HTML(filename=html_path).write_pdf(pdf_path)
print("Generated:", os.path.exists(pdf_path), os.path.getsize(pdf_path))

import os
from weasyprint import HTML

parts = []
parts.append("""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<style>
  *, *::before, *::after { box-sizing: border-box; }
  @page {
    size: A4;
    margin: 15mm 12mm;
    background-color: #f2f5f4;
  }
  body {
    margin: 0;
    padding: 0;
    background-color: #f2f5f4;
    color: #1e293b;
    font-family: "DejaVu Sans", Arial, sans-serif;
    font-size: 9.8pt;
    line-height: 1.5;
  }
  .header-banner {
    background-color: #0f292e;
    color: #ffffff;
    padding: 22px 18px;
    margin: -15mm -12mm 18px -12mm;
    border-bottom: 4px solid #0d9488;
  }
  .header-banner h1 {
    margin: 0 0 6px 0;
    font-size: 18pt;
  }
  .header-banner p {
    margin: 0;
    font-size: 9.4pt;
    color: #cbd5e1;
  }
  .meta-table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
  }
  .meta-table td {
    padding: 7px 10px;
    border: 1px solid #cbd5e1;
    font-size: 9.2pt;
  }
  .meta-label {
    font-weight: bold;
    background-color: #e2e8f0;
    color: #0f172a;
    width: 24%;
  }
  h2 {
    color: #0f292e;
    font-size: 13pt;
    margin: 18px 0 8px 0;
    border-left: 4px solid #0d9488;
    padding-left: 8px;
    page-break-after: avoid;
  }
  h3 {
    color: #0f766e;
    font-size: 10.4pt;
    font-style: italic;
    margin: 12px 0 4px 0;
    page-break-after: avoid;
  }
  .callout {
    background-color: #ccfbf1;
    border: 1px solid #5eead4;
    padding: 8px 11px;
    border-radius: 4px;
    margin: 6px 0 10px 0;
    font-size: 9.2pt;
    page-break-inside: avoid;
  }
  .note {
    background-color: #fef3c7;
    border: 1px solid #f59e0b;
    padding: 8px 11px;
    border-radius: 4px;
    margin: 8px 0 14px 0;
    font-size: 9pt;
    page-break-inside: avoid;
  }
  pre {
    background-color: #0f172a;
    color: #f8fafc;
    padding: 10px 12px;
    border-radius: 5px;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.1pt;
    line-height: 1.42;
    white-space: pre-wrap;
    word-break: break-word;
    margin: 6px 0 12px 0;
    page-break-inside: avoid;
  }
  .summary-table {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 14px 0;
    background-color: #ffffff;
  }
  .summary-table th, .summary-table td {
    border: 1px solid #cbd5e1;
    padding: 6px 8px;
    font-size: 8.8pt;
    text-align: left;
  }
  .summary-table th {
    background-color: #0f292e;
    color: #ffffff;
  }
</style>
</head>
<body>
  <div class="header-banner">
    <h1>TP 8 : Gestion de contexte avancée</h1>
    <p>Programmation orientée objet : Python • MLIAEdu (Cours 11 / Lab 59) • Corrigé complet</p>
  </div>

  <table class="meta-table">
    <tr>
      <td class="meta-label">Plateforme</td>
      <td>MLIAEdu — Cours 11 / Lab 59</td>
      <td class="meta-label">Progression</td>
      <td>1 / 3 étapes (33 % — Exercice 1 visible)</td>
    </tr>
    <tr>
      <td class="meta-label">Thème</td>
      <td colspan="3">Context managers (__enter__/__exit__), contextlib.contextmanager, ExitStack et extensions</td>
    </tr>
  </table>

  <h2>Exercice 1 — Gestionnaire de fichiers temporaires</h2>
  <div class="callout">
    <strong>Objectif :</strong> Implémenter et comparer trois approches de gestion de contexte en Python : protocole manuel, générateur décoré et pile de ressources multiples.
  </div>

  <h3>Partie 1 — Gestion manuelle avec __enter__ et __exit__</h3>
  <pre>from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class TempFileWriter:
    def __init__(self, filename: str = "temp.txt"):
        self.filepath = Path(filename)
        self.f = None

    def __enter__(self):
        logging.info("Ouverture du fichier temporaire %s", self.filepath)
        self.f = self.filepath.open("w", encoding="utf-8")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.f is not None and not self.f.closed:
                self.f.close()
        finally:
            if self.filepath.exists():
                self.filepath.unlink()
                logging.info("Suppression du fichier temporaire %s", self.filepath)
        # Retourne False pour ne pas masquer une exception éventuelle
        return False


if __name__ == "__main__":
    with TempFileWriter() as f:
        f.write("Contenu temporaire\n")</pre>

  <h3>Partie 2 — Utilisation de contextlib.contextmanager</h3>
  <pre>from contextlib import contextmanager
from pathlib import Path
import logging


@contextmanager
def temp_file(filename: str = "temp.txt"):
    path = Path(filename)
    logging.info("Création du contexte pour %s", path)
    f = path.open("w", encoding="utf-8")
    try:
        yield f
    finally:
        if not f.closed:
            f.close()
        if path.exists():
            path.unlink()
            logging.info("Nettoyage de %s", path)


if __name__ == "__main__":
    with temp_file() as f:
        f.write("Autre test\n")</pre>

  <h3>Partie 3 — Multiples ressources avec ExitStack</h3>
  <pre>from contextlib import ExitStack
import logging


def ecrire_fichiers_multiples(paths: list[str], contenu: str = "test\n") -> None:
    with ExitStack() as stack:
        files = [
            stack.enter_context(open(p, "w", encoding="utf-8"))
            for p in paths
        ]
        for f in files:
            f.write(contenu)
        logging.info("Écriture terminée sur %d fichiers", len(files))


if __name__ == "__main__":
    paths = ["a.txt", "b.txt", "c.txt"]
    ecrire_fichiers_multiples(paths)</pre>

  <h2>Extensions recommandées (logs, connexions, reprise d'erreur)</h2>
  <pre>from contextlib import contextmanager


@contextmanager
def session_avec_reprise(nom_ressource: str, supprimer_exceptions: tuple = ()):
    print(f"[CONNEXION] Ouverture de {nom_ressource}")
    try:
        yield nom_ressource
    except supprimer_exceptions as exc:
        print(f"[REPRISE] Exception absorbée sur {nom_ressource} : {exc}")
    except Exception as exc:
        print(f"[ERREUR] Échec sur {nom_ressource} : {exc}")
        raise
    finally:
        print(f"[FERMETURE] Libération de {nom_ressource}")</pre>

  <h2>Synthèse pédagogique</h2>
  <table class="summary-table">
    <tr>
      <th>Approche</th>
      <th>Cas d'usage idéal</th>
      <th>Point de vigilance</th>
    </tr>
    <tr>
      <td>__enter__ / __exit__</td>
      <td>Objets réutilisables avec état interne</td>
      <td>Toujours fermer et nettoyer dans finally</td>
    </tr>
    <tr>
      <td>@contextmanager</td>
      <td>Contextes courts et lisibles basés sur yield</td>
      <td>Propager l'exception si non gérée</td>
    </tr>
    <tr>
      <td>ExitStack</td>
      <td>Nombre dynamique ou multiple de ressources</td>
      <td>Ordre LIFO de fermeture automatique</td>
    </tr>
  </table>

  <div class="note">
    <strong>Note sur les étapes 2 et 3 :</strong> Les énoncés des onglets <strong>2 Exercice 2</strong> et <strong>3 Exercice 3</strong> ne sont pas encore ouverts dans la vue active. Ouvrez-les sur MLIAEdu si vous souhaitez une mise à jour du PDF incluant leurs corrigés.
  </div>
</body>
</html>""")

html_content = "".join(parts)
html_path = "TP8_Gestion_Contexte_Corrige.html"
pdf_path = "TP8_Gestion_Contexte_Corrige.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

HTML(filename=html_path).write_pdf(pdf_path)
print("Generated:", os.path.exists(pdf_path), os.path.getsize(pdf_path))

import os
from weasyprint import HTML

parts = []
parts.append("""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<style>
  *, *::before, *::after { box-sizing: border-box; }
  @page {
    size: A4;
    margin: 15mm 12mm;
    background-color: #f4f6f9;
  }
  body {
    margin: 0;
    padding: 0;
    background-color: #f4f6f9;
    color: #1e293b;
    font-family: "DejaVu Sans", Arial, sans-serif;
    font-size: 9.8pt;
    line-height: 1.5;
  }
  .header-banner {
    background-color: #0f172a;
    color: #ffffff;
    padding: 22px 18px;
    margin: -15mm -12mm 18px -12mm;
    border-bottom: 4px solid #0284c7;
  }
  .header-banner h1 {
    margin: 0 0 6px 0;
    font-size: 18pt;
  }
  .header-banner p {
    margin: 0;
    font-size: 9.4pt;
    color: #cbd5e1;
  }
  .meta-table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    background-color: #ffffff;
    border: 1px solid #cbd5e1;
  }
  .meta-table td {
    padding: 7px 10px;
    border: 1px solid #cbd5e1;
    font-size: 9.2pt;
  }
  .meta-label {
    font-weight: bold;
    background-color: #e2e8f0;
    color: #0f172a;
    width: 24%;
  }
  h2 {
    color: #0f172a;
    font-size: 13pt;
    margin: 18px 0 8px 0;
    border-left: 4px solid #0284c7;
    padding-left: 8px;
    page-break-after: avoid;
  }
  h3 {
    color: #0369a1;
    font-size: 10.4pt;
    font-style: italic;
    margin: 12px 0 4px 0;
    page-break-after: avoid;
  }
  .callout {
    background-color: #e0f2fe;
    border: 1px solid #7dd3fc;
    padding: 8px 11px;
    border-radius: 4px;
    margin: 6px 0 10px 0;
    font-size: 9.2pt;
    page-break-inside: avoid;
  }
  pre {
    background-color: #0f172a;
    color: #f8fafc;
    padding: 10px 12px;
    border-radius: 5px;
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8.0pt;
    line-height: 1.42;
    white-space: pre-wrap;
    word-break: break-word;
    margin: 6px 0 12px 0;
    page-break-inside: avoid;
  }
  .crit-table {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0 14px 0;
    background-color: #ffffff;
  }
  .crit-table th, .crit-table td {
    border: 1px solid #cbd5e1;
    padding: 6px 8px;
    font-size: 8.8pt;
    text-align: left;
  }
  .crit-table th {
    background-color: #0f172a;
    color: #ffffff;
  }
</style>
</head>
<body>
  <div class="header-banner">
    <h1>TP 9 : Mini-projet — Gestion de Boutique</h1>
    <p>Programmation orientée objet : Python • MLIAEdu (Cours 11 / Lab 60) • Corrigé complet</p>
  </div>

  <table class="meta-table">
    <tr>
      <td class="meta-label">Plateforme</td>
      <td>MLIAEdu — Cours 11 / Lab 60</td>
      <td class="meta-label">Progression</td>
      <td>1 / 1 étape (100 %)</td>
    </tr>
    <tr>
      <td class="meta-label">Thème</td>
      <td colspan="3">POO, entités Produit &amp; Client, DAO SQLite (boutique.db) &amp; MySQL (boutique), menu CLI main.py</td>
    </tr>
  </table>

  <h2>Objectif du mini-projet</h2>
  <div class="callout">
    Réaliser un mini-projet en Python exploitant la POO et l'accès aux bases de données pour gérer des entités métiers (<strong>Produit</strong> et <strong>Client</strong>) en comparant <strong>SQLite</strong> (base embarquée) et <strong>MySQL</strong> (base distante) avec une interface DAO identique.
  </div>

  <h2>Étape 1 — Définition des classes (models.py)</h2>
  <pre>from dataclasses import dataclass


@dataclass
class Produit:
    id: int | None
    nom: str
    prix: float

    def __str__(self) -&gt; str:
        return f"[{self.id}] {self.nom} — {self.prix:.2f} €"


@dataclass
class Client:
    id: int | None
    nom: str
    email: str

    def __str__(self) -&gt; str:
        return f"[{self.id}] {self.nom} &lt;{self.email}&gt;"</pre>

  <h2>Schéma SQL (schema.sql)</h2>
  <pre>-- SQLite (boutique.db)
CREATE TABLE IF NOT EXISTS produits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prix REAL NOT NULL CHECK (prix &gt;= 0)
);

CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

-- MySQL (base: boutique)
CREATE DATABASE IF NOT EXISTS boutique CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE boutique;

CREATE TABLE IF NOT EXISTS produits (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(120) NOT NULL,
    prix DECIMAL(10, 2) NOT NULL CHECK (prix &gt;= 0)
);

CREATE TABLE IF NOT EXISTS clients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(120) NOT NULL,
    email VARCHAR(180) NOT NULL UNIQUE
);</pre>

  <h2>Étape 2 — Connexion SQLite (sqlite_dao.py)</h2>
  <pre>import sqlite3
from models import Client, Produit


class BoutiqueSQLiteDAO:
    def __init__(self, db_path: str = "boutique.db"):
        self.db_path = db_path
        self._init_db()

    def _connect(self) -&gt; sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -&gt; None:
        try:
            with self._connect() as conn:
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS produits (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nom TEXT NOT NULL,
                        prix REAL NOT NULL CHECK (prix &gt;= 0)
                    )
                    """
                )
                conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS clients (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nom TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE
                    )
                    """
                )
        except sqlite3.Error as exc:
            raise RuntimeError(f"Erreur d'initialisation SQLite : {exc}") from exc

    def ajouter_produit(self, nom: str, prix: float) -&gt; Produit:
        try:
            with self._connect() as conn:
                cur = conn.execute(
                    "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                    (nom, prix),
                )
                return Produit(id=cur.lastrowid, nom=nom, prix=float(prix))
        except sqlite3.Error as exc:
            raise RuntimeError(f"Ajout produit impossible : {exc}") from exc

    def lister_produits(self) -&gt; list[Produit]:
        try:
            with self._connect() as conn:
                rows = conn.execute("SELECT id, nom, prix FROM produits ORDER BY id").fetchall()
                return [Produit(id=r["id"], nom=r["nom"], prix=r["prix"]) for r in rows]
        except sqlite3.Error as exc:
            raise RuntimeError(f"Lecture produits impossible : {exc}") from exc

    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -&gt; bool:
        try:
            with self._connect() as conn:
                cur = conn.execute(
                    "UPDATE produits SET prix = ? WHERE id = ?",
                    (nouveau_prix, produit_id),
                )
                return cur.rowcount &gt; 0
        except sqlite3.Error as exc:
            raise RuntimeError(f"Modification prix impossible : {exc}") from exc

    def ajouter_client(self, nom: str, email: str) -&gt; Client:
        try:
            with self._connect() as conn:
                cur = conn.execute(
                    "INSERT INTO clients (nom, email) VALUES (?, ?)",
                    (nom, email),
                )
                return Client(id=cur.lastrowid, nom=nom, email=email)
        except sqlite3.IntegrityError as exc:
            raise ValueError(f"Email déjà utilisé : {email}") from exc
        except sqlite3.Error as exc:
            raise RuntimeError(f"Ajout client impossible : {exc}") from exc

    def lister_clients(self) -&gt; list[Client]:
        try:
            with self._connect() as conn:
                rows = conn.execute("SELECT id, nom, email FROM clients ORDER BY id").fetchall()
                return [Client(id=r["id"], nom=r["nom"], email=r["email"]) for r in rows]
        except sqlite3.Error as exc:
            raise RuntimeError(f"Lecture clients impossible : {exc}") from exc

    def rechercher_client_par_email(self, email: str) -&gt; Client | None:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    "SELECT id, nom, email FROM clients WHERE email = ?",
                    (email,),
                ).fetchone()
                if row is None:
                    return None
                return Client(id=row["id"], nom=row["nom"], email=row["email"])
        except sqlite3.Error as exc:
            raise RuntimeError(f"Recherche client impossible : {exc}") from exc</pre>

  <h2>Étape 3 — Connexion MySQL (mysql_dao.py)</h2>
  <pre>from models import Client, Produit

try:
    import mysql.connector
    from mysql.connector import Error as MySQLError
except ImportError:
    mysql = None
    MySQLError = Exception


class BoutiqueMySQLDAO:
    def __init__(
        self,
        host: str = "localhost",
        user: str = "root",
        password: str = "",
        database: str = "boutique",
        port: int = 3306,
    ):
        if mysql is None:
            raise RuntimeError("Installez 'mysql-connector-python' pour utiliser MySQL.")
        self.config = {
            "host": host,
            "user": user,
            "password": password,
            "database": database,
            "port": port,
        }
        self._init_db()

    def _connect(self):
        try:
            return mysql.connector.connect(**self.config)
        except MySQLError as exc:
            raise RuntimeError(f"Connexion MySQL impossible : {exc}") from exc

    def _init_db(self) -&gt; None:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS produits (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(120) NOT NULL,
                    prix DECIMAL(10, 2) NOT NULL CHECK (prix &gt;= 0)
                )
                """
            )
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS clients (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nom VARCHAR(120) NOT NULL,
                    email VARCHAR(180) NOT NULL UNIQUE
                )
                """
            )
            conn.commit()
        finally:
            conn.close()

    def ajouter_produit(self, nom: str, prix: float) -&gt; Produit:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("INSERT INTO produits (nom, prix) VALUES (%s, %s)", (nom, prix))
            conn.commit()
            return Produit(id=cur.lastrowid, nom=nom, prix=float(prix))
        except MySQLError as exc:
            conn.rollback()
            raise RuntimeError(f"Ajout produit MySQL impossible : {exc}") from exc
        finally:
            conn.close()

    def lister_produits(self) -&gt; list[Produit]:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nom, prix FROM produits ORDER BY id")
            return [Produit(id=r[0], nom=r[1], prix=float(r[2])) for r in cur.fetchall()]
        finally:
            conn.close()

    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -&gt; bool:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("UPDATE produits SET prix = %s WHERE id = %s", (nouveau_prix, produit_id))
            conn.commit()
            return cur.rowcount &gt; 0
        except MySQLError as exc:
            conn.rollback()
            raise RuntimeError(f"Modification prix MySQL impossible : {exc}") from exc
        finally:
            conn.close()

    def ajouter_client(self, nom: str, email: str) -&gt; Client:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("INSERT INTO clients (nom, email) VALUES (%s, %s)", (nom, email))
            conn.commit()
            return Client(id=cur.lastrowid, nom=nom, email=email)
        except MySQLError as exc:
            conn.rollback()
            if getattr(exc, "errno", None) == 1062:
                raise ValueError(f"Email déjà utilisé : {email}") from exc
            raise RuntimeError(f"Ajout client MySQL impossible : {exc}") from exc
        finally:
            conn.close()

    def lister_clients(self) -&gt; list[Client]:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nom, email FROM clients ORDER BY id")
            return [Client(id=r[0], nom=r[1], email=r[2]) for r in cur.fetchall()]
        finally:
            conn.close()

    def rechercher_client_par_email(self, email: str) -&gt; Client | None:
        conn = self._connect()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nom, email FROM clients WHERE email = %s", (email,))
            row = cur.fetchone()
            if row is None:
                return None
            return Client(id=row[0], nom=row[1], email=row[2])
        finally:
            conn.close()</pre>

  <h2>Étape 4 — Menu CLI et tests (main.py)</h2>
  <pre>import os
from mysql_dao import BoutiqueMySQLDAO
from sqlite_dao import BoutiqueSQLiteDAO


def choisir_dao():
    print("Choisir la base : [1] SQLite (boutique.db)  [2] MySQL (boutique)")
    choix = input("&gt; ").strip()
    if choix == "2":
        return BoutiqueMySQLDAO(
            host=os.getenv("MYSQL_HOST", "localhost"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD", ""),
            database=os.getenv("MYSQL_DB", "boutique"),
        )
    return BoutiqueSQLiteDAO("boutique.db")


def menu() -&gt; None:
    try:
        dao = choisir_dao()
    except RuntimeError as exc:
        print(f"Erreur de connexion : {exc}")
        return

    while True:
        print("\n--- Menu Boutique ---")
        print("1. Ajouter un produit")
        print("2. Lister les produits")
        print("3. Modifier le prix d'un produit")
        print("4. Ajouter un client")
        print("5. Lister les clients")
        print("6. Rechercher un client par email")
        print("0. Quitter")

        choix = input("Choix : ").strip()
        try:
            if choix == "1":
                nom = input("Nom produit : ").strip()
                prix = float(input("Prix : ").strip())
                p = dao.ajouter_produit(nom, prix)
                print("Ajouté :", p)
            elif choix == "2":
                for p in dao.lister_produits():
                    print(p)
            elif choix == "3":
                pid = int(input("ID produit : ").strip())
                prix = float(input("Nouveau prix : ").strip())
                ok = dao.modifier_prix_produit(pid, prix)
                print("Mis à jour." if ok else "Produit introuvable.")
            elif choix == "4":
                nom = input("Nom client : ").strip()
                email = input("Email : ").strip()
                c = dao.ajouter_client(nom, email)
                print("Ajouté :", c)
            elif choix == "5":
                for c in dao.lister_clients():
                    print(c)
            elif choix == "6":
                email = input("Email à rechercher : ").strip()
                c = dao.rechercher_client_par_email(email)
                print(c if c else "Client introuvable.")
            elif choix == "0":
                break
            else:
                print("Option invalide.")
        except (ValueError, RuntimeError) as exc:
            print("Erreur :", exc)


if __name__ == "__main__":
    menu()</pre>

  <h2>Critères d'évaluation couverts</h2>
  <table class="crit-table">
    <tr>
      <th>Critère</th>
      <th>Couverture</th>
    </tr>
    <tr>
      <td>Bonne structuration du code</td>
      <td>Séparation claire : <code>models.py</code>, <code>schema.sql</code>, <code>sqlite_dao.py</code>, <code>mysql_dao.py</code>, <code>main.py</code></td>
    </tr>
    <tr>
      <td>Usage correct des classes</td>
      <td>Dataclasses <code>Produit</code> et <code>Client</code> avec <code>__str__()</code></td>
    </tr>
    <tr>
      <td>Maîtrise des requêtes SQL</td>
      <td>Requêtes paramétrées (<code>?</code> / <code>%s</code>), contraintes <code>UNIQUE</code> et <code>CHECK</code></td>
    </tr>
    <tr>
      <td>Adaptation à deux bases</td>
      <td>Interface identique entre <code>BoutiqueSQLiteDAO</code> et <code>BoutiqueMySQLDAO</code></td>
    </tr>
    <tr>
      <td>Gestion des erreurs</td>
      <td>Exceptions explicites (<code>RuntimeError</code>, <code>ValueError</code>) et <code>rollback()</code></td>
    </tr>
  </table>
</body>
</html>""")

html_content = "".join(parts)
html_path = "TP9_Mini_Projet_Corrige.html"
pdf_path = "TP9_Mini_Projet_Corrige.pdf"

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

HTML(filename=html_path).write_pdf(pdf_path)
print("Generated:", os.path.exists(pdf_path), os.path.getsize(pdf_path))
