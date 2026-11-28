"""
Moteur d'exercices : constructeurs d'exercices + logique de correction.
Indépendant de Streamlit (testable seul).

Types d'exercices :
  qcm     -> une seule bonne réponse parmi des choix
  vf      -> vrai / faux
  trou    -> code ou mot à compléter (réponse saisie, plusieurs variantes acceptées)
  calcul  -> réponse numérique (avec tolérance)
  ordre   -> remettre des étapes dans le bon ordre
  assoc   -> associer chaque élément de gauche à sa définition
  ouvert  -> rédiger (requête, code, phrase de restitution) puis comparer à un corrigé
"""

import random
import re
import unicodedata


# ---------------------------------------------------------------------------
# Constructeurs (utilisés dans les fichiers de contenu)
# ---------------------------------------------------------------------------

def qcm(angle, enonce, choix, reponse, explication, code=None, lang="python", indice=None):
    return {"type": "qcm", "angle": angle, "enonce": enonce, "choix": choix,
            "reponse": reponse, "explication": explication, "code": code,
            "lang": lang, "indice": indice}


def vf(angle, enonce, reponse, explication, code=None, lang="python", indice=None):
    return {"type": "vf", "angle": angle, "enonce": enonce, "reponse": reponse,
            "explication": explication, "code": code, "lang": lang, "indice": indice}


def trou(angle, enonce, reponses, explication, code=None, lang="python", indice=None):
    """reponses : liste des variantes acceptées (comparaison insensible à la casse et aux espaces)."""
    if isinstance(reponses, str):
        reponses = [reponses]
    return {"type": "trou", "angle": angle, "enonce": enonce, "reponse": reponses,
            "explication": explication, "code": code, "lang": lang, "indice": indice}


def calcul(angle, enonce, reponse, explication, tolerance=0.01, unite="", code=None,
           lang="python", indice=None):
    """tolerance : écart absolu accepté."""
    return {"type": "calcul", "angle": angle, "enonce": enonce, "reponse": reponse,
            "tolerance": tolerance, "unite": unite, "explication": explication,
            "code": code, "lang": lang, "indice": indice}


def ordre(angle, enonce, etapes, explication, indice=None):
    """etapes : liste dans le BON ordre (elle sera mélangée à l'affichage)."""
    return {"type": "ordre", "angle": angle, "enonce": enonce, "reponse": etapes,
            "explication": explication, "code": None, "lang": "python", "indice": indice}


def assoc(angle, enonce, paires, explication, indice=None):
    """paires : liste de tuples (élément, définition)."""
    return {"type": "assoc", "angle": angle, "enonce": enonce, "reponse": paires,
            "explication": explication, "code": None, "lang": "python", "indice": indice}


def ouvert(angle, enonce, corrige, explication, code=None, lang="python", indice=None,
           lang_corrige=None):
    return {"type": "ouvert", "angle": angle, "enonce": enonce, "reponse": corrige,
            "explication": explication, "code": code, "lang": lang, "indice": indice,
            "lang_corrige": lang_corrige or lang}


def chapitre(id, titre, sous_titre, fiche, exercices):
    return {"id": id, "titre": titre, "sous_titre": sous_titre, "fiche": fiche,
            "exercices": exercices}


# ---------------------------------------------------------------------------
# Correction
# ---------------------------------------------------------------------------

def normaliser(texte):
    """Minuscules, sans accents, guillemets unifiés, sans espaces, sans ; final."""
    texte = str(texte).strip().lower()
    texte = unicodedata.normalize("NFKD", texte)
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = texte.replace('"', "'").replace("’", "'").replace("`", "'")
    texte = re.sub(r"\s+", "", texte)
    texte = texte.rstrip(";")
    return texte


def lire_nombre(saisie):
    """Accepte '1 250,5', '1250.5', '12 %', '1 250 €'."""
    if saisie is None:
        return None
    texte = str(saisie).replace(" ", "").replace("\xa0", "").replace(" ", "")
    texte = texte.replace("%", "").replace("€", "").replace(",", ".")
    try:
        return float(texte)
    except ValueError:
        return None


def corriger(exercice, saisie):
    """Renvoie True / False (None si non corrigeable automatiquement)."""
    type_ex = exercice["type"]
    attendu = exercice["reponse"]

    if type_ex == "qcm":
        return saisie == attendu
    if type_ex == "vf":
        return saisie == attendu
    if type_ex == "trou":
        if saisie is None or str(saisie).strip() == "":
            return False
        saisie_norm = normaliser(saisie)
        for variante in attendu:
            if saisie_norm == normaliser(variante):
                return True
        return False
    if type_ex == "calcul":
        valeur = lire_nombre(saisie)
        if valeur is None:
            return False
        return abs(valeur - attendu) <= exercice.get("tolerance", 0.01)
    if type_ex == "ordre":
        return list(saisie or []) == list(attendu)
    if type_ex == "assoc":
        if not saisie:
            return False
        for element, definition in attendu:
            if saisie.get(element) != definition:
                return False
        return True
    return None  # ouvert : auto-évaluation


def melange_stable(elements, graine):
    """Mélange reproductible (même ordre à chaque affichage d'un exercice)."""
    copie = list(elements)
    generateur = random.Random(graine)
    generateur.shuffle(copie)
    return copie


def est_auto_corrige(exercice):
    return exercice["type"] != "ouvert"


# ---------------------------------------------------------------------------
# Exercices (mise en pratique)
# ---------------------------------------------------------------------------

def exo_python(titre, consigne, depart, solution, variables=None, controle=None, indices=(), explication="",
               ordre=False, notion=""):
    """Exercice de code Python, vérifié en comparant les `variables` à celles du corrigé."""
    return {"langage": "python", "titre": titre, "consigne": consigne, "depart": depart.strip("\n"),
            "solution": solution.strip("\n"), "variables": variables or [], "controle": controle,
            "indices": list(indices), "explication": explication, "ordre": ordre, "notion": notion}


def exo_sql(titre, consigne, depart, solution, indices=(), explication="", ordre=False, table=None,
            resultat=True, controle=None, notion=""):
    """Exercice SQL, vérifié en comparant le dernier résultat (et/ou une table créée) au corrigé."""
    return {"langage": "sql", "titre": titre, "consigne": consigne, "depart": depart.strip("\n"),
            "solution": solution.strip("\n"), "indices": list(indices), "explication": explication,
            "ordre": ordre, "table": table, "resultat": resultat, "controle": controle, "notion": notion}


def exo_texte(titre, consigne, corrige, criteres, indices=(), explication="", notion=""):
    """Mise en situation rédigée : réponse libre, corrigé et grille d'auto-évaluation."""
    return {"langage": "texte", "titre": titre, "consigne": consigne, "depart": "", "solution": corrige,
            "criteres": list(criteres), "indices": list(indices), "explication": explication, "notion": notion}


def chapitre_v2(id, titre, sous_titre, notions, fiche, quizz, exercices, hors_programme=()):
    """notions : liste de (notion, statut) avec statut 'a maitriser' | 'utile'.
    hors_programme : notions marquées « inutile » dans le référentiel (à ne pas réviser)."""
    return {"id": id, "titre": titre, "sous_titre": sous_titre, "notions": list(notions), "fiche": fiche,
            "exercices": quizz, "pratique": exercices, "hors_programme": list(hors_programme)}
