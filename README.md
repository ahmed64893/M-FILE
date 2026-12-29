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
