"""
Mini-notebook : exécution du Python et du SQL saisis dans l'application, et comparaison au corrigé.

- Python : exécuté avec pandas, numpy, matplotlib préchargés. `pd.read_csv` sur une URL de
  la boutique renvoie le jeu de données local (pas besoin d'internet).
- SQL : moteur SQLite, avec une traduction automatique des syntaxes BigQuery les plus utiles
  (`dataset.table`, backticks, CREATE OR REPLACE TABLE, CREATE SCHEMA, EXTRACT, SAFE_CAST,
  REGEXP_CONTAINS, INT64 / FLOAT64 / STRING).
"""

import ast
import contextlib
import io
import math
import re
import sqlite3
import traceback
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from donnees import URLS, TABLES_BOUTIQUE  # noqa: E402

warnings.filterwarnings("ignore", message=".*non-interactive.*")
warnings.filterwarnings("ignore", category=FutureWarning)

# ---------------------------------------------------------------------------
# pd.read_csv : les URL de la boutique sont servies en local
# ---------------------------------------------------------------------------

_read_csv_original = pd.read_csv


def _read_csv_boutique(chemin, *args, **kwargs):
    if isinstance(chemin, str) and chemin.strip() in URLS:
        return URLS[chemin.strip()]()
    return _read_csv_original(chemin, *args, **kwargs)


pd.read_csv = _read_csv_boutique

# ---------------------------------------------------------------------------
# Python
# ---------------------------------------------------------------------------

def espace_initial():
    return {"pd": pd, "np": np, "plt": plt, "__name__": "__notebook__"}


def message_erreur(exception):
    """Message court, centré sur la ligne du code de l'utilisateur."""
    pile = traceback.extract_tb(exception.__traceback__)
    lignes_utilisateur = [cadre.lineno for cadre in pile if cadre.filename == "<cellule>"]
    ligne = f" (ligne {lignes_utilisateur[-1]})" if lignes_utilisateur else ""
    return f"{type(exception).__name__}{ligne} : {exception}"


def executer_python(code):
    espace = espace_initial()
    sortie = io.StringIO()
    valeur_finale = None
    erreur = None
    plt.close("all")
    try:
        arbre = ast.parse(code, filename="<cellule>")
        derniere_expression = None
        if arbre.body and isinstance(arbre.body[-1], ast.Expr):
            derniere_expression = ast.Expression(arbre.body.pop().value)
        with contextlib.redirect_stdout(sortie):
            exec(compile(arbre, "<cellule>", "exec"), espace)
            if derniere_expression is not None:
                valeur_finale = eval(compile(derniere_expression, "<cellule>", "eval"), espace)
    except SyntaxError as exception:
        erreur = f"SyntaxError (ligne {exception.lineno}) : {exception.msg}"
    except Exception as exception:  # noqa: BLE001 — on restitue toute erreur à l'apprenant
        erreur = message_erreur(exception)
    figures = [plt.figure(numero) for numero in plt.get_fignums()]
    return {"espace": espace, "sortie": sortie.getvalue(), "valeur": valeur_finale,
            "figures": figures, "erreur": erreur, "code": code}

# ---------------------------------------------------------------------------
# SQL (SQLite + traduction BigQuery)
# ---------------------------------------------------------------------------

def _regexp_contains(texte, motif):
    if texte is None or motif is None:
        return None
    return 1 if re.search(motif, str(texte)) else 0


def _type_sqlite(serie):
    if pd.api.types.is_integer_dtype(serie):
        return "INTEGER"
    if pd.api.types.is_float_dtype(serie):
        valeurs = serie.dropna()
        if len(valeurs) and (valeurs == valeurs.round()).all():
            return "INTEGER"
        return "REAL"
    return "TEXT"


def _valeur_sqlite(valeur, type_colonne):
    if valeur is None or (isinstance(valeur, float) and math.isnan(valeur)):
        return None
    if type_colonne == "INTEGER":
        return int(valeur)
    if type_colonne == "REAL":
        return float(valeur)
    return str(valeur)


def nouvelle_base():
    connexion = sqlite3.connect(":memory:")
    connexion.create_function("REGEXP_CONTAINS", 2, _regexp_contains)
    connexion.execute("ATTACH DATABASE ':memory:' AS boutique")
    for nom_table, fabrique in TABLES_BOUTIQUE.items():
        table = fabrique()
        types = {colonne: _type_sqlite(table[colonne]) for colonne in table.columns}
        definition = ", ".join(f"{colonne} {types[colonne]}" for colonne in table.columns)
        connexion.execute(f"CREATE TABLE boutique.{nom_table} ({definition})")
        lignes = [tuple(_valeur_sqlite(valeur, types[colonne]) for colonne, valeur in zip(table.columns, ligne))
                  for ligne in table.itertuples(index=False)]
        marqueurs = ", ".join("?" for _ in table.columns)
        connexion.executemany(f"INSERT INTO boutique.{nom_table} VALUES ({marqueurs})", lignes)
    connexion.commit()
    return connexion


def _sans_chaines(requete):
    """Remplace le contenu des chaînes '...' par des marqueurs pour ne pas les traduire."""
    chaines = []

    def garder(correspondance):
        chaine = correspondance.group(0)
        if chaine[0] in "rR":
            chaine = chaine[1:]  # chaîne brute BigQuery r'...' -> chaîne SQLite
        chaines.append(chaine)
        return f"__CHAINE{len(chaines) - 1}__"

    return re.sub(r"\b[rR]?'(?:[^']|'')*'|(?<!\w)'(?:[^']|'')*'", garder, requete), chaines


def traduire_bigquery(requete):
    texte, chaines = _sans_chaines(requete)

    def nom_complet(correspondance):
        morceaux = correspondance.group(1).split(".")
        return ".".join(morceaux[-2:])

    texte = re.sub(r"`([^`]+)`", nom_complet, texte)
    texte = re.sub(r"\b([A-Za-z_][\w-]*)\.([A-Za-z_]\w*)\.([A-Za-z_]\w*)\b", r"\2.\3", texte)
    texte = re.sub(r"(?i)\bCREATE\s+OR\s+REPLACE\s+TABLE\s+([\w.]+)",
                   r"DROP TABLE IF EXISTS \1; CREATE TABLE \1", texte)
    texte = re.sub(r"(?i)\bCREATE\s+(?:SCHEMA|DATASET)\s+(?:IF\s+NOT\s+EXISTS\s+)?(\w+)",
                   r"ATTACH DATABASE ':memory:' AS \1", texte)
    formats = {"YEAR": "%Y", "MONTH": "%m", "DAY": "%d"}
    texte = re.sub(r"(?i)\bEXTRACT\s*\(\s*(YEAR|MONTH|DAY)\s+FROM\s+([\w.]+)\s*\)",
                   lambda m: f"CAST(strftime('{formats[m.group(1).upper()]}', {m.group(2)}) AS INTEGER)", texte)
    texte = re.sub(r"(?i)\bSAFE_CAST\s*\(", "CAST(", texte)
    texte = re.sub(r"(?i)\bAS\s+INT64\b", "AS INTEGER", texte)
    texte = re.sub(r"(?i)\bAS\s+(FLOAT64|NUMERIC)\b", "AS REAL", texte)
    texte = re.sub(r"(?i)\bAS\s+STRING\b", "AS TEXT", texte)

    for position, chaine in enumerate(chaines):
        texte = texte.replace(f"__CHAINE{position}__", chaine)
    return texte


def _instructions(requete):
    instructions, tampon = [], ""
    for caractere in requete:
        tampon += caractere
        if caractere == ";" and sqlite3.complete_statement(tampon):
            if tampon.strip(" ;\n\t"):
                instructions.append(tampon)
            tampon = ""
    if tampon.strip():
        instructions.append(tampon)
    return instructions


def _sans_commentaires(instruction):
    return "\n".join(ligne for ligne in instruction.splitlines() if not ligne.strip().startswith("--")).strip(" ;\n\t")


def executer_sql(requete, connexion=None):
    connexion = connexion or nouvelle_base()
    resultat = None
    message = None
    erreur = None
    try:
        for instruction in _instructions(traduire_bigquery(requete)):
            if not _sans_commentaires(instruction):
                continue
            curseur = connexion.execute(instruction)
            if curseur.description:
                colonnes = [description[0] for description in curseur.description]
                resultat = pd.DataFrame(curseur.fetchall(), columns=colonnes)
            else:
                message = "Instruction exécutée."
    except sqlite3.Error as exception:
        erreur = f"Erreur SQL : {exception}"
    return {"resultat": resultat, "message": message, "erreur": erreur, "connexion": connexion, "code": requete}


def lire_table(connexion, nom_table):
    try:
        return pd.read_sql_query(f"SELECT * FROM {traduire_bigquery(nom_table)}", connexion)
    except Exception:  # noqa: BLE001
        return None

# ---------------------------------------------------------------------------
# Comparaison au corrigé
# ---------------------------------------------------------------------------

def _cellule(valeur):
    if valeur is None:
        return "∅"
    if isinstance(valeur, (float, np.floating)):
        if math.isnan(valeur):
            return "∅"
        if float(valeur).is_integer():
            return str(int(valeur))
        return f"{float(valeur):.2f}"
    if isinstance(valeur, (int, np.integer, bool, np.bool_)):
        return str(int(valeur))
    if isinstance(valeur, pd.Timestamp):
        return valeur.strftime("%Y-%m-%d")
    return str(valeur)


def _en_table(objet):
    if isinstance(objet, pd.Series):
        objet = objet.reset_index()
    if isinstance(objet, pd.DataFrame):
        if not isinstance(objet.index, pd.RangeIndex) or objet.index.name is not None:
            objet = objet.reset_index()
        return objet
    return None


def comparer(valeur, reference, ordre=False):
    """Compare une valeur de l'apprenant au corrigé, avec tolérance (noms de colonnes et index ignorés)."""
    table_reference = _en_table(reference)
    if table_reference is not None:
        table = _en_table(valeur)
        if table is None:
            return False, f"un tableau (DataFrame) de {len(table_reference)} lignes était attendu"
        if len(table) != len(table_reference):
            return False, f"{len(table)} lignes obtenues, {len(table_reference)} attendues"
        lignes = [tuple(sorted(_cellule(cellule) for cellule in ligne)) for ligne in table.itertuples(index=False)]
        lignes_reference = [tuple(sorted(_cellule(cellule) for cellule in ligne)) for ligne in table_reference.itertuples(index=False)]
        if not ordre:
            lignes, lignes_reference = sorted(lignes), sorted(lignes_reference)
        if lignes == lignes_reference:
            return True, "résultat identique au corrigé"
        # tolérance : colonnes en plus chez l'apprenant
        cellules_reference = [set(ligne) for ligne in lignes_reference]
        if all(reference_ligne <= set(ligne) for ligne, reference_ligne in zip(lignes, cellules_reference)):
            return True, "valeurs attendues présentes (colonnes supplémentaires tolérées)"
        return False, "le nombre de lignes est bon, mais des valeurs diffèrent"

    if isinstance(reference, (list, tuple, set, np.ndarray, pd.Index)):
        if not isinstance(valeur, (list, tuple, set, np.ndarray, pd.Index, pd.Series)):
            return False, "une liste était attendue"
        a = [_cellule(element) for element in list(valeur)]
        b = [_cellule(element) for element in list(reference)]
        if not ordre:
            a, b = sorted(a), sorted(b)
        return (a == b), ("liste identique" if a == b else "les éléments diffèrent")

    if isinstance(reference, (int, float, np.integer, np.floating)) and not isinstance(reference, bool):
        try:
            nombre = float(valeur)
        except (TypeError, ValueError):
            return False, "un nombre était attendu"
        if math.isclose(nombre, float(reference), rel_tol=1e-3, abs_tol=0.01):
            return True, "valeur correcte"
        return False, "valeur différente du corrigé"

    egal = _cellule(valeur) == _cellule(reference)
    return egal, ("valeur correcte" if egal else "valeur différente du corrigé")


_CACHE_REFERENCES = {}


def reference(exercice):
    """Exécute (une fois) le corrigé de l'exercice."""
    if exercice["id"] not in _CACHE_REFERENCES:
        if exercice["langage"] == "python":
            _CACHE_REFERENCES[exercice["id"]] = executer_python(exercice["solution"])
        else:
            _CACHE_REFERENCES[exercice["id"]] = executer_sql(exercice["solution"])
    return _CACHE_REFERENCES[exercice["id"]]


def verifier(exercice, execution):
    """Renvoie (réussi, liste de (ok, message))."""
    if execution["erreur"]:
        return False, [(False, "le code s'arrête sur une erreur : corrige-la d'abord")]
    controles = []
    corrige = reference(exercice)

    if exercice["langage"] == "python":
        for nom in exercice.get("variables") or []:
            if nom not in execution["espace"]:
                controles.append((False, f"`{nom}` n'existe pas : crée cette variable"))
                continue
            ok, detail = comparer(execution["espace"][nom], corrige["espace"][nom], exercice.get("ordre", False))
            controles.append((ok, f"`{nom}` : {detail}"))
        if exercice.get("controle"):
            controles.extend(exercice["controle"](execution, corrige))
    else:
        if exercice.get("resultat", True):
            if execution["resultat"] is None:
                controles.append((False, "aucun tableau de résultat : la requête doit se terminer par un SELECT"))
            else:
                ok, detail = comparer(execution["resultat"], corrige["resultat"], exercice.get("ordre", False))
                controles.append((ok, f"résultat : {detail}"))
        if exercice.get("table"):
            table = lire_table(execution["connexion"], exercice["table"])
            table_corrige = lire_table(corrige["connexion"], exercice["table"])
            if table is None:
                controles.append((False, f"la table `{exercice['table']}` n'existe pas"))
            else:
                ok, detail = comparer(table, table_corrige)
                controles.append((ok, f"table `{exercice['table']}` : {detail}"))
        if exercice.get("controle"):
            controles.extend(exercice["controle"](execution, corrige))

    if not controles:
        controles.append((True, "le code s'exécute sans erreur"))
    return all(ok for ok, _ in controles), controles

# ---------------------------------------------------------------------------
# Contrôles réutilisables (graphiques)
# ---------------------------------------------------------------------------

def axes_de(execution):
    axes = []
    for figure in execution["figures"]:
        axes.extend(figure.axes)
    return axes


def controle_graphique(titre=True, axes_nommes=True, etiquettes=False, legende=False, depart_zero=False,
                       taille=None, hachures=False):
    def controle(execution, _corrige):
        resultats = []
        axes = axes_de(execution)
        if not axes:
            return [(False, "aucun graphique produit")]
        axe = axes[0]
        if titre:
            resultats.append((bool(axe.get_title() or (axe.figure._suptitle and axe.figure._suptitle.get_text())), "titre présent"))
        if axes_nommes:
            resultats.append((bool(axe.get_xlabel()) and bool(axe.get_ylabel()), "axes X et Y nommés"))
        if etiquettes:
            resultats.append((len(axe.texts) > 0, "étiquettes de valeurs (bar_label)"))
        if legende:
            resultats.append((axe.get_legend() is not None, "légende affichée"))
        if depart_zero:
            barres_horizontales = bool(axe.patches) and all(barre.get_x() == 0 for barre in axe.patches)
            bornes = axe.get_xlim() if barres_horizontales else axe.get_ylim()
            resultats.append((min(bornes) <= 0, "axe des valeurs qui part de zéro"))
        if taille:
            largeur, hauteur = axe.figure.get_size_inches()
            resultats.append(((round(largeur, 1), round(hauteur, 1)) == taille, f"figsize={taille}"))
        if hachures:
            motifs = {barre.get_hatch() for barre in axe.patches if barre.get_hatch()}
            styles = {ligne.get_linestyle() for ligne in axe.get_lines()}
            marqueurs = {ligne.get_marker() for ligne in axe.get_lines() if ligne.get_marker() not in (None, "None", "")}
            resultats.append((len(motifs) >= 1 or len(styles) >= 2 or len(marqueurs) >= 2,
                              "un deuxième canal que la couleur (hachures, styles de trait ou marqueurs)"))
        return resultats
    return controle


def controle_commentaire(execution, _corrige):
    return [("--" in execution["code"], "la requête est commentée avec --")]


def controle_contient(*fragments, message=None):
    """Vérifie que le code utilise une notion (ex. 'HAVING', 'stratify')."""
    def controle(execution, _corrige):
        code = execution["code"].upper()
        present = all(fragment.upper() in code for fragment in fragments)
        return [(present, message or f"utilise {', '.join(fragments)}")]
    return controle


def controles(*fonctions):
    def controle(execution, corrige):
        resultats = []
        for fonction in fonctions:
            resultats.extend(fonction(execution, corrige))
        return resultats
    return controle
