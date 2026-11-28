"""
Carnet de certification — Data Analyst
Le sommaire suit, rubrique par rubrique, le référentiel « Ce qu'il faut savoir faire pour la certification ».

Lancer :  streamlit run app.py
"""

import json
import random
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st

from moteur import corriger, melange_stable, est_auto_corrige
from execution import executer_python, executer_sql, verifier
from donnees import DESCRIPTION_DONNEES, TABLES_BOUTIQUE, AUTRES_TABLES
from contenu import (s01_sql, s02_bigquery, s03_pandas, s04_graphiques, s05_stats, s06_ml, s07_visualisation,
                     s08_collecte, s09_rgpd, s10_ethique, s11_projet, s12_presentation)

try:
    from streamlit_ace import st_ace
except ImportError:  # l'application fonctionne aussi sans l'éditeur à coloration syntaxique
    st_ace = None

try:
    from streamlit_js_eval import streamlit_js_eval
except ImportError:  # sans ce module : progression gardée pendant la visite + export / import
    streamlit_js_eval = None

st.set_page_config(page_title="Carnet certification Data Analyst", page_icon="📘", layout="wide")

# ---------------------------------------------------------------------------
# Données du site
# ---------------------------------------------------------------------------

MODULES = [m.MODULE for m in (s01_sql, s02_bigquery, s03_pandas, s04_graphiques, s05_stats, s06_ml, s07_visualisation,
                              s08_collecte, s09_rgpd, s10_ethique, s11_projet, s12_presentation)]

CHAPITRES = {}      # id_chapitre -> (module, chapitre)
QUIZZ = {}          # id_quizz -> (module, chapitre, numero, question)
EXERCICES = {}      # id_exercice -> (module, chapitre, numero, exercice)
for module in MODULES:
    for chap in module["chapitres"]:
        CHAPITRES[chap["id"]] = (module, chap)
        for numero, question in enumerate(chap["exercices"], start=1):
            question["id"] = f"{chap['id']}-{numero:02d}"
            QUIZZ[question["id"]] = (module, chap, numero, question)
        for numero, exercice in enumerate(chap["pratique"], start=1):
            exercice["id"] = f"{chap['id']}-x{numero}"
            EXERCICES[exercice["id"]] = (module, chap, numero, exercice)

NB_QUIZZ = len(QUIZZ)
NB_EXERCICES = len(EXERCICES)
FICHIER_PROGRESSION = Path(__file__).parent / "progression.json"
# Sur Streamlit Community Cloud (code dans /mount/src), un fichier serait partagé entre tous les visiteurs
# et effacé à chaque mise en veille : la progression est alors gardée dans le navigateur de chacun.
SUR_STREAMLIT_CLOUD = Path(__file__).resolve().as_posix().startswith("/mount/src")
CLE_NAVIGATEUR = "carnet_certif_data_analyst_progression"

PRIORITES = [
    ("Relier plusieurs fichiers dans un outil de visualisation", "viz1"),
    ("Joindre trois tables et agréger le résultat en SQL", "sql3"),
    ("Les requêtes SQL qui détectent des erreurs dans une table", "sql5"),
    ("La chaîne de nettoyage en pandas, dans l'ordre", "pd5"),
    ("Savoir justifier une décision de nettoyage, et pas seulement l'appliquer", "pd2"),
    ("Le test de Student, et la lecture d'une p-value", "st2"),
    ("Le lien entre type de tâche et famille de métriques", "ml2"),
    ("Le data leakage, et le code qui l'évite", "ml3"),
    ("Les risques éthiques d'un projet IA, avec une mesure concrète en face de chacun", "eth1"),
    ("Un graphique accessible, testé en noir et blanc", "gr2"),
]

LIBELLES_TYPE = {"qcm": "QCM", "vf": "Vrai / Faux", "trou": "Code à trous", "calcul": "Calcul",
                 "ordre": "Remise en ordre", "assoc": "Association", "ouvert": "Rédaction"}
LIBELLES_LANGAGE = {"python": "🐍 Python", "sql": "🗄️ SQL", "texte": "✍️ Mise en situation"}
LANGAGES_CODE = {"python": "python", "sql": "sql", "bash": "bash", "dax": None, "text": None}
STATUTS = {"a maitriser": ("À maîtriser", "statut-m"), "utile": ("Utile", "statut-u")}

# ---------------------------------------------------------------------------
# Style : sombre, sobre, contrasté sans être agressif
# ---------------------------------------------------------------------------

st.markdown("""
<style>
:root {
    --fond: #13171D; --surface: #1A2028; --surface-2: #202833; --bord: #2A3340;
    --texte: #D8DEE6; --texte-doux: #8E99A8; --accent: #7FB8AE; --accent-doux: rgba(127,184,174,.12);
    --ambre: #D6AE6B; --ok: #7FB89A; --ko: #D38B83;
}
.block-container { padding-top: 2rem; max-width: 1180px; }
h1, h2, h3 { letter-spacing: -0.01em; font-weight: 600; }
p, li { line-height: 1.6; }
.hero { background: linear-gradient(135deg, #1A2028 0%, #1C2630 100%); border: 1px solid var(--bord);
        border-radius: 16px; padding: 26px 30px; margin-bottom: 18px; }
.hero .surtitre { color: var(--accent); font-size: .8rem; letter-spacing: .14em; text-transform: uppercase; }
.hero h1 { margin: 4px 0 6px 0; font-size: 1.9rem; }
.hero p { color: var(--texte-doux); margin: 0; }
.carte { background: var(--surface); border: 1px solid var(--bord); border-radius: 14px; padding: 16px 18px; min-height: 150px; }
.carte .numero { color: var(--texte-doux); font-size: .75rem; letter-spacing: .1em; text-transform: uppercase; }
.carte .titre { font-weight: 600; font-size: 1.02rem; margin: 4px 0 4px 0; }
.carte .desc { color: var(--texte-doux); font-size: .86rem; }
.stat { background: var(--surface); border: 1px solid var(--bord); border-radius: 12px; padding: 12px 14px; }
.stat .valeur { font-size: 1.5rem; font-weight: 600; }
.stat .libelle { color: var(--texte-doux); font-size: .74rem; text-transform: uppercase; letter-spacing: .08em; }
.badge { display: inline-block; padding: 2px 10px; border-radius: 999px; font-size: .75rem; margin: 0 6px 4px 0;
         border: 1px solid var(--bord); color: var(--texte-doux); background: var(--surface-2); }
.badge.accent { color: var(--accent); border-color: rgba(127,184,174,.35); background: var(--accent-doux); }
.badge.ambre { color: var(--ambre); border-color: rgba(214,174,107,.35); background: rgba(214,174,107,.08); }
.statut-m { color: var(--accent); border-color: rgba(127,184,174,.45); background: var(--accent-doux); }
.statut-u { color: #9FB3C8; border-color: rgba(159,179,200,.35); background: rgba(159,179,200,.08); }
.enonce { background: var(--surface); border: 1px solid var(--bord); border-left: 3px solid var(--accent);
          border-radius: 10px; padding: 14px 18px; margin: 8px 0 12px 0; font-size: 1.0rem; }
.retour-ok { background: rgba(127,184,154,.10); border: 1px solid rgba(127,184,154,.35); border-radius: 10px; padding: 10px 14px; margin: 6px 0; }
.retour-ko { background: rgba(211,139,131,.10); border: 1px solid rgba(211,139,131,.35); border-radius: 10px; padding: 10px 14px; margin: 6px 0; }
.hors-programme { background: rgba(142,153,168,.07); border: 1px dashed var(--bord); border-radius: 10px; padding: 10px 14px; color: var(--texte-doux); font-size: .9rem; }
.notions { display: flex; flex-wrap: wrap; gap: 4px; margin-bottom: 10px; }
.pastilles { display: flex; flex-wrap: wrap; gap: 6px; margin: 4px 0 8px 0; }
.pastille { width: 26px; height: 26px; border-radius: 7px; display: flex; align-items: center; justify-content: center;
            font-size: .72rem; border: 1px solid var(--bord); color: var(--texte-doux); background: var(--surface); }
.pastille.ok { background: rgba(127,184,154,.18); border-color: rgba(127,184,154,.5); color: var(--ok); }
.pastille.ko { background: rgba(211,139,131,.15); border-color: rgba(211,139,131,.45); color: var(--ko); }
.pastille.courant { outline: 2px solid var(--accent); outline-offset: 1px; color: var(--texte); }
.priorite { display: flex; gap: 10px; align-items: baseline; padding: 6px 0; border-bottom: 1px solid var(--bord); }
.priorite .rang { color: var(--ambre); font-weight: 600; min-width: 24px; }
.stProgress > div > div > div > div { background-color: var(--accent); }
section[data-testid="stSidebar"] { border-right: 1px solid var(--bord); }
section[data-testid="stSidebar"] .stButton button { justify-content: flex-start; text-align: left; }
.stButton button { border-radius: 10px; }
.stTextArea textarea { font-family: "JetBrains Mono", "Fira Code", Menlo, Consolas, monospace; font-size: .88rem; line-height: 1.45; }
div[data-testid="stExpander"] { border-color: var(--bord); border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Progression
# ---------------------------------------------------------------------------

def progression_vide():
    return {"resultats": {}, "a_revoir": [], "xp": 0, "exercices": {}}


def charger_progression():
    if SUR_STREAMLIT_CLOUD:
        return progression_vide()
    try:
        if FICHIER_PROGRESSION.exists():
            donnees = json.loads(FICHIER_PROGRESSION.read_text(encoding="utf-8"))
            donnees.setdefault("exercices", {})
            return donnees
    except (OSError, json.JSONDecodeError):
        pass
    return progression_vide()


def progression_valide(donnees):
    return isinstance(donnees, dict) and {"resultats", "a_revoir", "xp"} <= set(donnees)


def sauvegarder_progression():
    st.session_state.progression_a_ecrire = True  # écrite dans le navigateur en fin de page
    if SUR_STREAMLIT_CLOUD:
        return
    try:
        FICHIER_PROGRESSION.write_text(json.dumps(st.session_state.prog, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass  # hébergement en lecture seule : l'export manuel reste possible


def lire_progression_navigateur():
    """Récupère la progression enregistrée dans le navigateur du visiteur (une fois par visite)."""
    if streamlit_js_eval is None or st.session_state.get("navigateur_lu"):
        return
    brut = streamlit_js_eval(js_expressions=f"JSON.stringify({{valeur: localStorage.getItem('{CLE_NAVIGATEUR}')}})",
                             key="lecture_progression_navigateur")
    if brut is None:
        return  # le navigateur n'a pas encore répondu : la page se relancera toute seule
    st.session_state.navigateur_lu = True
    try:
        valeur = json.loads(brut).get("valeur")
        donnees = json.loads(valeur) if valeur else None
    except (TypeError, ValueError):
        donnees = None
    if progression_valide(donnees):
        donnees.setdefault("exercices", {})
        st.session_state.prog = donnees
        st.rerun()


def ecrire_progression_navigateur():
    if streamlit_js_eval is None or not st.session_state.get("navigateur_lu"):
        return
    if not st.session_state.get("progression_a_ecrire"):
        return
    numero = st.session_state.get("numero_ecriture", 0) + 1
    st.session_state.numero_ecriture = numero
    st.session_state.progression_a_ecrire = False
    contenu = json.dumps(json.dumps(st.session_state.prog, ensure_ascii=False))
    streamlit_js_eval(js_expressions=f"localStorage.setItem('{CLE_NAVIGATEUR}', {contenu})", key=f"ecriture_progression_{numero}")


if "prog" not in st.session_state:
    st.session_state.prog = charger_progression()
if "page" not in st.session_state:
    st.session_state.page = "accueil"
lire_progression_navigateur()
prog = st.session_state.prog


def enregistrer_quizz(id_question, reussi):
    resultats = prog["resultats"]
    precedent = resultats.get(id_question)
    tentatives = (precedent or {}).get("tentatives", 0) + 1
    deja_reussi = bool(precedent and precedent.get("ok"))
    resultats[id_question] = {"ok": bool(reussi) or deja_reussi, "tentatives": tentatives}
    if reussi:
        if not deja_reussi:
            prog["xp"] += 10 if tentatives == 1 else 5
        if id_question in prog["a_revoir"]:
            prog["a_revoir"].remove(id_question)
            prog["xp"] += 5
    elif id_question not in prog["a_revoir"]:
        prog["a_revoir"].append(id_question)
    sauvegarder_progression()


def enregistrer_exercice(id_exercice, reussi):
    precedent = prog["exercices"].get(id_exercice, {})
    tentatives = precedent.get("tentatives", 0) + 1
    deja_reussi = precedent.get("ok", False)
    prog["exercices"][id_exercice] = {"ok": deja_reussi or bool(reussi), "tentatives": tentatives}
    if reussi and not deja_reussi:
        prog["xp"] += 20
    sauvegarder_progression()


def statut_quizz(id_question):
    resultat = prog["resultats"].get(id_question)
    if resultat is None:
        return "neutre"
    if id_question in prog["a_revoir"]:
        return "ko"
    return "ok" if resultat["ok"] else "ko"


def statut_exo(id_exercice):
    resultat = prog["exercices"].get(id_exercice)
    if resultat is None:
        return "neutre"
    return "ok" if resultat["ok"] else "ko"


def part_reussie(ids, fonction_statut):
    if not ids:
        return 0.0
    return sum(1 for identifiant in ids if fonction_statut(identifiant) == "ok") / len(ids)


def ids_quizz(chap):
    return [question["id"] for question in chap["exercices"]]


def ids_exos(chap):
    return [exercice["id"] for exercice in chap["pratique"]]


def ids_module(module, fonction):
    ids = []
    for chap in module["chapitres"]:
        ids.extend(fonction(chap))
    return ids


def avancement_chapitre(chap):
    ids = ids_quizz(chap) + ids_exos(chap)
    reussis = sum(1 for i in ids_quizz(chap) if statut_quizz(i) == "ok") + sum(1 for i in ids_exos(chap) if statut_exo(i) == "ok")
    return reussis / len(ids) if ids else 0.0


def aller(page, **params):
    st.session_state.page = page
    for cle, valeur in params.items():
        st.session_state[cle] = valeur
    st.rerun()


def pastilles(ids, fonction_statut, index_courant=None, prefixe=""):
    html = "<div class='pastilles'>"
    for position, identifiant in enumerate(ids):
        classe = fonction_statut(identifiant)
        classe = "" if classe == "neutre" else classe
        if position == index_courant:
            classe += " courant"
        html += f"<div class='pastille {classe}'>{prefixe}{position + 1}</div>"
    st.markdown(html + "</div>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Quizz : rendu d'une question
# ---------------------------------------------------------------------------

def texte_reponse(question):
    type_q, attendu = question["type"], question["reponse"]
    if type_q == "qcm":
        return question["choix"][attendu]
    if type_q == "vf":
        return "Vrai" if attendu else "Faux"
    if type_q == "trou":
        return f"`{attendu[0]}`"
    if type_q == "calcul":
        return f"{attendu:g} {question.get('unite', '')}".strip()
    if type_q == "ordre":
        return " → ".join(attendu)
    if type_q == "assoc":
        return "  \n" + "  \n".join(f"• **{gauche}** → {droite}" for gauche, droite in attendu)
    return ""


def rendre_quizz(question, contexte, sur_resultat=None):
    cle = f"{contexte}_{question['id']}"
    cle_resultat = f"resultat_{cle}"
    module, chap, _, _ = QUIZZ[question["id"]]
    st.markdown(f"<span class='badge accent'>{LIBELLES_TYPE[question['type']]}</span>"
                f"<span class='badge'>{question['angle']}</span>"
                f"<span class='badge'>{module['icone']} {chap['titre']}</span>", unsafe_allow_html=True)
    st.markdown(f"<div class='enonce'>{question['enonce']}</div>", unsafe_allow_html=True)
    if question.get("code"):
        st.code(question["code"], language=LANGAGES_CODE.get(question.get("lang")))
    if question.get("indice"):
        with st.expander("Besoin d'un indice ?"):
            st.markdown(question["indice"])

    deja_corrige = cle_resultat in st.session_state
    type_q = question["type"]
    saisie = None
    if type_q == "qcm":
        options = melange_stable(list(range(len(question["choix"]))), question["id"])
        saisie = st.radio("Ta réponse", options, index=None, key=f"w_{cle}",
                          format_func=lambda position: question["choix"][position], disabled=deja_corrige)
    elif type_q == "vf":
        choix = st.radio("Ta réponse", ["Vrai", "Faux"], index=None, horizontal=True, key=f"w_{cle}", disabled=deja_corrige)
        saisie = None if choix is None else (choix == "Vrai")
    elif type_q == "trou":
        saisie = st.text_input("Complète le ____", key=f"w_{cle}", disabled=deja_corrige, placeholder="ta réponse…")
    elif type_q == "calcul":
        unite = question.get("unite", "")
        saisie = st.text_input(f"Résultat{f' ({unite})' if unite else ''}", key=f"w_{cle}", disabled=deja_corrige, placeholder="ex. 12,5")
    elif type_q == "ordre":
        etapes = melange_stable(question["reponse"], question["id"])
        st.caption("Sélectionne les éléments **dans l'ordre** (le premier cliqué = n° 1).")
        saisie = st.multiselect("Ton ordre", etapes, key=f"w_{cle}", disabled=deja_corrige)
        if saisie:
            st.markdown("  \n".join(f"{position}. {etape}" for position, etape in enumerate(saisie, start=1)))
    elif type_q == "assoc":
        definitions = melange_stable(list(dict.fromkeys(droite for _, droite in question["reponse"])), question["id"])
        saisie = {}
        for position, (gauche, _) in enumerate(question["reponse"]):
            colonne_gauche, colonne_droite = st.columns([2, 3])
            colonne_gauche.markdown(f"**{gauche}**")
            saisie[gauche] = colonne_droite.selectbox(gauche, definitions, index=None, key=f"w_{cle}_{position}",
                                                      label_visibility="collapsed", placeholder="Associer à…", disabled=deja_corrige)

    if not deja_corrige:
        if st.button("Valider", key=f"b_{cle}", type="primary"):
            vide = saisie is None or saisie == "" or saisie == [] or (isinstance(saisie, dict) and any(v is None for v in saisie.values()))
            if vide:
                st.warning("Réponds d'abord : même une intuition vaut mieux qu'un blanc.")
            else:
                reussi = corriger(question, saisie)
                st.session_state[cle_resultat] = reussi
                enregistrer_quizz(question["id"], reussi)
                st.rerun()
    resultat = st.session_state.get(cle_resultat)
    if resultat is not None:
        if resultat:
            st.markdown("<div class='retour-ok'><b>✓ Bonne réponse.</b></div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='retour-ko'><b>✗ Pas encore.</b> La question revient dans « À revoir ».</div>", unsafe_allow_html=True)
            st.markdown(f"**Réponse attendue :** {texte_reponse(question)}")
        if question["explication"].strip():
            st.markdown(f"💡 {question['explication']}")
        if st.button("Refaire", key=f"r_{cle}"):
            for cle_session in list(st.session_state.keys()):
                if cle_session.startswith(f"w_{cle}") or cle_session == cle_resultat:
                    del st.session_state[cle_session]
            st.rerun()
    if sur_resultat and resultat is not None:
        sur_resultat(resultat)
    return resultat

# ---------------------------------------------------------------------------
# Exercices : mini-notebook
# ---------------------------------------------------------------------------

def editeur(code_initial, langage, cle):
    lignes = max(8, min(28, code_initial.count("\n") + 4))
    if st_ace is not None:
        return st_ace(value=code_initial, language="python" if langage == "python" else "sql", theme="tomorrow_night",
                      key=cle, font_size=14, tab_size=4, min_lines=lignes, max_lines=40,
                      auto_update=True, show_gutter=True, wrap=False)
    return st.text_area("Ton code", value=code_initial, height=24 * lignes + 20, key=cle, label_visibility="collapsed")


def afficher_execution(execution, langage):
    if execution["erreur"]:
        st.error(execution["erreur"])
    if langage == "python":
        if execution["sortie"]:
            st.code(execution["sortie"], language=None)
        valeur = execution["valeur"]
        if valeur is not None and not execution["erreur"]:
            if hasattr(valeur, "to_frame") or hasattr(valeur, "columns"):
                st.dataframe(valeur, use_container_width=True)
            elif not hasattr(valeur, "figure") and type(valeur).__module__.split(".")[0] != "matplotlib":
                st.code(repr(valeur), language=None)
        for figure in execution["figures"]:
            st.pyplot(figure)
        plt.close("all")
    else:
        if execution["resultat"] is not None:
            st.caption(f"{len(execution['resultat'])} ligne(s)")
            st.dataframe(execution["resultat"], use_container_width=True, hide_index=True)
        elif execution["message"] and not execution["erreur"]:
            st.success(execution["message"])


def panneau_donnees(cle):
    with st.expander("📂 Les données disponibles"):
        st.markdown(DESCRIPTION_DONNEES)
        nom = st.selectbox("Aperçu d'une table", list(TABLES_BOUTIQUE) + list(AUTRES_TABLES), key=f"apercu_{cle}")
        fabrique = {**TABLES_BOUTIQUE, **AUTRES_TABLES}[nom]
        st.dataframe(fabrique(), use_container_width=True, height=240)


def rendre_exercice(exercice):
    cle = exercice["id"]
    version = st.session_state.get(f"version_{cle}", 0)
    st.markdown(f"<span class='badge accent'>{LIBELLES_LANGAGE[exercice['langage']]}</span>"
                + (f"<span class='badge'>{exercice['notion']}</span>" if exercice.get("notion") else ""),
                unsafe_allow_html=True)
    st.markdown(f"#### {exercice['titre']}")
    st.markdown(f"<div class='enonce'>{exercice['consigne']}</div>", unsafe_allow_html=True)

    if exercice["langage"] == "texte":
        rendre_mise_en_situation(exercice)
        return

    panneau_donnees(cle)
    code = editeur(exercice["depart"], exercice["langage"], f"code_{cle}_{version}")
    if exercice["langage"] == "sql":
        st.caption("Moteur SQL de l'application : syntaxe BigQuery acceptée (`dataset.table`, backticks, CREATE OR REPLACE, EXTRACT, SAFE_CAST, REGEXP_CONTAINS). "
                   "Attention : ici une division entre deux entiers est entière, multiplie par 1.0 si besoin.")

    colonne_exec, colonne_verif, colonne_reset = st.columns([1, 1, 1])
    executer = colonne_exec.button("▶ Exécuter", key=f"exec_{cle}", use_container_width=True)
    verifier_code = colonne_verif.button("✓ Vérifier", key=f"verif_{cle}", type="primary", use_container_width=True)
    if colonne_reset.button("↺ Repartir du début", key=f"reset_{cle}", use_container_width=True):
        st.session_state[f"version_{cle}"] = version + 1
        st.session_state.pop(f"verif_resultat_{cle}", None)
        st.session_state.pop(f"derniere_execution_{cle}", None)
        st.rerun()

    if executer or verifier_code:
        execution = (executer_python if exercice["langage"] == "python" else executer_sql)(code or "")
        if verifier_code:
            reussi, controles = verifier(exercice, execution)
            st.session_state[f"verif_resultat_{cle}"] = (reussi, controles)
            st.session_state[f"tente_{cle}"] = True
            enregistrer_exercice(cle, reussi)
        execution.pop("connexion", None)
        execution.pop("espace", None)
        st.session_state[f"derniere_execution_{cle}"] = execution

    if f"derniere_execution_{cle}" in st.session_state:
        afficher_execution(st.session_state[f"derniere_execution_{cle}"], exercice["langage"])

    if f"verif_resultat_{cle}" in st.session_state:
        reussi, controles = st.session_state[f"verif_resultat_{cle}"]
        lignes = "  \n".join(f"{'✅' if ok else '❌'} {message}" for ok, message in controles)
        classe = "retour-ok" if reussi else "retour-ko"
        titre = "Exercice réussi." if reussi else "Pas encore : regarde les contrôles en rouge."
        st.markdown(f"<div class='{classe}'><b>{titre}</b></div>", unsafe_allow_html=True)
        st.markdown(lignes)
        if reussi and exercice.get("explication"):
            st.markdown(f"💡 {exercice['explication']}")

    afficher_indices(exercice)
    if st.session_state.get(f"tente_{cle}"):
        with st.expander("Voir le corrigé (après avoir vraiment essayé)"):
            st.code(exercice["solution"], language="python" if exercice["langage"] == "python" else "sql")
            if exercice.get("explication"):
                st.markdown(f"💡 {exercice['explication']}")
    else:
        st.caption("Le corrigé se débloque après une première vérification.")


def afficher_indices(exercice):
    if not exercice.get("indices"):
        return
    cle = f"indices_{exercice['id']}"
    nombre = st.session_state.get(cle, 0)
    for position in range(nombre):
        st.info(f"Indice {position + 1} : {exercice['indices'][position]}")
    if nombre < len(exercice["indices"]):
        if st.button(f"💡 Indice {nombre + 1} / {len(exercice['indices'])}", key=f"b_{cle}"):
            st.session_state[cle] = nombre + 1
            st.rerun()


def rendre_mise_en_situation(exercice):
    cle = exercice["id"]
    st.text_area("Ta réponse (écris-la vraiment avant de regarder le corrigé)", key=f"reponse_{cle}", height=200)
    afficher_indices(exercice)
    if not st.session_state.get(f"corrige_{cle}"):
        if st.button("Voir le corrigé et la grille", key=f"voir_{cle}", type="primary"):
            st.session_state[f"corrige_{cle}"] = True
            st.rerun()
        return
    st.markdown("**Corrigé proposé**")
    st.code(exercice["solution"], language=None)
    if exercice.get("explication"):
        st.markdown(f"💡 {exercice['explication']}")
    st.markdown("**Grille d'auto-évaluation** — coche ce que ta réponse contenait vraiment :")
    coches = [st.checkbox(critere, key=f"critere_{cle}_{position}") for position, critere in enumerate(exercice["criteres"])]
    if st.button("Enregistrer mon auto-évaluation", key=f"eval_{cle}"):
        score = sum(coches) / len(coches)
        reussi = score >= 0.8
        enregistrer_exercice(cle, reussi)
        st.session_state[f"eval_resultat_{cle}"] = (reussi, score)
        st.rerun()
    if f"eval_resultat_{cle}" in st.session_state:
        reussi, score = st.session_state[f"eval_resultat_{cle}"]
        if reussi:
            st.markdown(f"<div class='retour-ok'><b>Validé ({round(score * 100)} % des critères).</b></div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='retour-ko'><b>{round(score * 100)} % des critères.</b> Réécris ta réponse en t'appuyant sur la grille, puis réévalue-toi.</div>",
                        unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Barre latérale
# ---------------------------------------------------------------------------

with st.sidebar:
    st.markdown("### 📘 Carnet de certification")
    st.caption("Data Analyst — le référentiel, rubrique par rubrique")
    quizz_reussis = sum(1 for i in QUIZZ if statut_quizz(i) == "ok")
    exos_reussis = sum(1 for i in EXERCICES if statut_exo(i) == "ok")
    colonne_xp, colonne_revoir = st.columns(2)
    colonne_xp.markdown(f"<div class='stat'><div class='valeur' style='color:var(--ambre)'>{prog['xp']}</div><div class='libelle'>XP</div></div>", unsafe_allow_html=True)
    colonne_revoir.markdown(f"<div class='stat'><div class='valeur' style='color:var(--ko)'>{len(prog['a_revoir'])}</div><div class='libelle'>À revoir</div></div>", unsafe_allow_html=True)
    st.progress(quizz_reussis / NB_QUIZZ, text=f"Quizz : {quizz_reussis} / {NB_QUIZZ}")
    st.progress(exos_reussis / NB_EXERCICES, text=f"Exercices : {exos_reussis} / {NB_EXERCICES}")

    if st.button("🏠  Sommaire", use_container_width=True):
        aller("accueil")
    if st.button("🎯  Quizz mélangé", use_container_width=True):
        aller("quiz", quiz=None)
    if st.button(f"↻  À revoir ({len(prog['a_revoir'])})", use_container_width=True):
        aller("revoir", liste_revoir=None)
    if st.button("🧪  Notebook libre", use_container_width=True):
        aller("notebook")
    if st.button("🔎  Recherche", use_container_width=True):
        aller("recherche")
    if st.button("📊  Ma progression", use_container_width=True):
        aller("progression")

    st.divider()
    for module in MODULES:
        with st.expander(f"{module['numero']}. {module['icone']} {module['titre']}"):
            for chap in module["chapitres"]:
                pourcentage = round(avancement_chapitre(chap) * 100)
                if st.button(f"{chap['titre']} · {pourcentage} %", key=f"nav_{chap['id']}", use_container_width=True):
                    aller("chapitre", chapitre_id=chap["id"], index_quizz=0, index_exo=0)

    st.divider()
    st.download_button("⬇️ Exporter ma progression", data=json.dumps(prog, ensure_ascii=False, indent=1),
                       file_name="progression_carnet_certif.json", mime="application/json", use_container_width=True)
    fichier_importe = st.file_uploader("Importer une progression", type="json", label_visibility="collapsed")
    if fichier_importe is not None and st.button("Restaurer ce fichier", use_container_width=True):
        try:
            donnees = json.loads(fichier_importe.read().decode("utf-8"))
            if {"resultats", "a_revoir", "xp"} <= set(donnees):
                donnees.setdefault("exercices", {})
                st.session_state.prog = donnees
                sauvegarder_progression()
                st.rerun()
            else:
                st.error("Fichier de progression invalide.")
        except (json.JSONDecodeError, UnicodeDecodeError):
            st.error("Fichier illisible.")

# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def page_accueil():
    st.markdown(f"""
    <div class='hero'>
        <div class='surtitre'>Certification Data Analyst</div>
        <h1>Tout ce qu'il faut savoir faire, rubrique par rubrique</h1>
        <p>{len(MODULES)} rubriques · {len(CHAPITRES)} chapitres · {NB_QUIZZ} quizz · {NB_EXERCICES} exercices pratiques avec notebook intégré.</p>
    </div>""", unsafe_allow_html=True)

    colonnes = st.columns(4)
    quizz_reussis = sum(1 for i in QUIZZ if statut_quizz(i) == "ok")
    exos_reussis = sum(1 for i in EXERCICES if statut_exo(i) == "ok")
    for colonne, (valeur, libelle) in zip(colonnes, [
            (f"{quizz_reussis}/{NB_QUIZZ}", "Quizz réussis"), (f"{exos_reussis}/{NB_EXERCICES}", "Exercices réussis"),
            (f"{len(prog['a_revoir'])}", "Quizz à revoir"), (f"{prog['xp']}", "XP")]):
        colonne.markdown(f"<div class='stat'><div class='valeur'>{valeur}</div><div class='libelle'>{libelle}</div></div>", unsafe_allow_html=True)

    st.write("")
    colonne_sommaire, colonne_priorites = st.columns([3, 2])
    with colonne_priorites:
        st.markdown("### Les dix priorités")
        for rang, (libelle, id_chapitre) in enumerate(PRIORITES, start=1):
            colonne_texte, colonne_bouton = st.columns([5, 1])
            colonne_texte.markdown(f"<div class='priorite'><span class='rang'>{rang}</span><span>{libelle}</span></div>", unsafe_allow_html=True)
            if colonne_bouton.button("→", key=f"prio_{rang}", help=CHAPITRES[id_chapitre][1]["titre"]):
                aller("chapitre", chapitre_id=id_chapitre, index_quizz=0, index_exo=0)
        st.markdown("""
<div class='hors-programme' style='margin-top:14px'>
<b>Légende des notions</b><br>
<span class='badge statut-m'>À maîtriser</span> évalué ou indispensable<br>
<span class='badge statut-u'>Utile</span> fait gagner du temps ou de la qualité<br>
<span class='badge'>Hors programme</span> ne sort pas : arrête de le réviser
</div>""", unsafe_allow_html=True)

    with colonne_sommaire:
        st.markdown("### Sommaire")
        for ligne in range(0, len(MODULES), 2):
            colonnes = st.columns(2)
            for colonne, module in zip(colonnes, MODULES[ligne:ligne + 2]):
                with colonne:
                    ids = ids_module(module, ids_quizz) + ids_module(module, ids_exos)
                    reussis = (sum(1 for i in ids_module(module, ids_quizz) if statut_quizz(i) == "ok")
                               + sum(1 for i in ids_module(module, ids_exos) if statut_exo(i) == "ok"))
                    st.markdown(f"""
                    <div class='carte'>
                        <div class='numero'>Rubrique {module['numero']} · {module['icone']}</div>
                        <div class='titre'>{module['titre']}</div>
                        <div class='desc'>{module['description']}</div>
                        <div class='desc' style='margin-top:6px'>{len(module['chapitres'])} chap. · {len(ids_module(module, ids_quizz))} quizz · {len(ids_module(module, ids_exos))} exercices</div>
                    </div>""", unsafe_allow_html=True)
                    st.progress(reussis / len(ids) if ids else 0)
                    if st.button("Ouvrir", key=f"ouvrir_{module['id']}", use_container_width=True):
                        aller("module", module_id=module["id"])

    st.markdown("### Méthode")
    st.markdown("""
1. **Fiche** (5 min) : repère ce qui est *à maîtriser*, *utile* et *hors programme*.
2. **Quizz** : 15 questions pour fixer les notions sous plusieurs angles.
3. **Exercices** : code dans le notebook intégré, *Exécuter* autant que tu veux, puis *Vérifier*. Les indices se débloquent un par un ; le corrigé après une première vérification.
4. **À revoir** le lendemain, puis un **quizz mélangé** de 10 questions pour finir la séance.
""")


def page_module():
    module = next(m for m in MODULES if m["id"] == st.session_state.get("module_id"))
    st.markdown(f"<span class='badge accent'>Rubrique {module['numero']}</span>", unsafe_allow_html=True)
    st.markdown(f"## {module['icone']} {module['titre']}")
    st.caption(module["description"])
    for chap in module["chapitres"]:
        with st.container(border=True):
            colonne_texte, colonne_action = st.columns([4, 1])
            colonne_texte.markdown(f"**{chap['titre']}**  \n<span style='color:var(--texte-doux)'>{chap['sous_titre']}</span>", unsafe_allow_html=True)
            q = part_reussie(ids_quizz(chap), statut_quizz)
            x = part_reussie(ids_exos(chap), statut_exo)
            colonne_texte.progress(avancement_chapitre(chap),
                                   text=f"Quizz {round(q * 100)} % · Exercices {round(x * 100)} % ({len(chap['pratique'])})")
            if colonne_action.button("Ouvrir", key=f"chap_{chap['id']}", use_container_width=True):
                aller("chapitre", chapitre_id=chap["id"], index_quizz=0, index_exo=0)


def afficher_fiche(chap):
    html = "<div class='notions'>"
    for notion, statut in chap["notions"]:
        libelle, classe = STATUTS[statut]
        html += f"<span class='badge {classe}' title='{libelle}'>{notion}</span>"
    st.markdown(html + "</div>", unsafe_allow_html=True)
    st.caption("Vert : à maîtriser · Bleu-gris : utile")
    st.markdown(chap["fiche"])
    if chap["hors_programme"]:
        st.markdown("<div class='hors-programme'><b>Hors programme (classé « inutile ») — ne pas réviser :</b> "
                    + " · ".join(chap["hors_programme"]) + "</div>", unsafe_allow_html=True)


def navigation(cle_index, total, prefixe):
    index = st.session_state.get(cle_index, 0)
    colonne_prec, colonne_milieu, colonne_suiv = st.columns([1, 2, 1])
    if colonne_prec.button("← Précédent", disabled=index == 0, use_container_width=True, key=f"prec_{prefixe}"):
        st.session_state[cle_index] = index - 1
        st.rerun()
    colonne_milieu.markdown(f"<div style='text-align:center;color:var(--texte-doux);padding-top:8px'>{index + 1} / {total}</div>", unsafe_allow_html=True)
    if colonne_suiv.button("Suivant →", disabled=index == total - 1, use_container_width=True, key=f"suiv_{prefixe}"):
        st.session_state[cle_index] = index + 1
        st.rerun()


def page_chapitre():
    module, chap = CHAPITRES[st.session_state.get("chapitre_id")]
    st.markdown(f"<span class='badge accent'>Rubrique {module['numero']} · {module['icone']} {module['titre']}</span>", unsafe_allow_html=True)
    st.markdown(f"## {chap['titre']}")
    st.caption(chap["sous_titre"])

    onglet_fiche, onglet_quizz, onglet_exos = st.tabs(["📘 Fiche", f"🧠 Quizz ({len(chap['exercices'])})", f"💻 Exercices ({len(chap['pratique'])})"])
    with onglet_fiche:
        afficher_fiche(chap)
    with onglet_quizz:
        ids = ids_quizz(chap)
        index = max(0, min(st.session_state.get("index_quizz", 0), len(ids) - 1))
        st.session_state.index_quizz = index
        pastilles(ids, statut_quizz, index)
        choix = st.selectbox("Aller à la question", list(range(len(ids))), index=index, key=f"sel_q_{chap['id']}_{index}",
                             format_func=lambda p: f"Quizz {p + 1} — {LIBELLES_TYPE[chap['exercices'][p]['type']]} · {chap['exercices'][p]['angle']}")
        if choix != index:
            st.session_state.index_quizz = choix
            st.rerun()
        rendre_quizz(chap["exercices"][index], contexte="chap")
        st.write("")
        navigation("index_quizz", len(ids), f"q_{chap['id']}")
    with onglet_exos:
        ids = ids_exos(chap)
        index = max(0, min(st.session_state.get("index_exo", 0), len(ids) - 1))
        st.session_state.index_exo = index
        pastilles(ids, statut_exo, index, prefixe="E")
        choix = st.selectbox("Aller à l'exercice", list(range(len(ids))), index=index, key=f"sel_x_{chap['id']}_{index}",
                             format_func=lambda p: f"Exercice {p + 1} — {chap['pratique'][p]['titre']}")
        if choix != index:
            st.session_state.index_exo = choix
            st.rerun()
        rendre_exercice(chap["pratique"][index])
        st.write("")
        navigation("index_exo", len(ids), f"x_{chap['id']}")


def page_quiz():
    quiz = st.session_state.get("quiz")
    st.markdown("## 🎯 Quizz mélangé")
    if quiz is None:
        st.caption("Questions tirées au hasard dans les rubriques choisies. Le mélange des sujets est ce qui ancre le mieux.")
        noms = {f"{m['numero']}. {m['icone']} {m['titre']}": m for m in MODULES}
        selection = st.multiselect("Rubriques", list(noms), default=list(noms))
        nb_questions = st.select_slider("Nombre de questions", options=[5, 10, 15, 20, 30, 40], value=10)
        priorite_erreurs = st.toggle("Inclure en priorité mes quizz à revoir", value=True)
        if st.button("Lancer", type="primary", disabled=not selection):
            possibles = [i for nom in selection for i in ids_module(noms[nom], ids_quizz) if est_auto_corrige(QUIZZ[i][3])]
            tirage = [i for i in prog["a_revoir"] if i in possibles][: nb_questions // 2] if priorite_erreurs else []
            reste = [i for i in possibles if i not in tirage]
            random.shuffle(reste)
            tirage = tirage + reste[: nb_questions - len(tirage)]
            random.shuffle(tirage)
            numero = st.session_state.get("numero_quiz", 0) + 1
            st.session_state.numero_quiz = numero
            st.session_state.quiz = {"ids": tirage, "index": 0, "scores": {}, "numero": numero}
            st.rerun()
        return

    ids, index = quiz["ids"], quiz["index"]
    if index >= len(ids):
        bonnes = sum(1 for v in quiz["scores"].values() if v)
        pourcentage = round(bonnes / len(ids) * 100)
        st.markdown(f"<div class='hero'><div class='surtitre'>Résultat</div><h1>{bonnes} / {len(ids)} · {pourcentage} %</h1>"
                    f"<p>{message_score(pourcentage)}</p></div>", unsafe_allow_html=True)
        erreurs = [i for i, v in quiz["scores"].items() if not v]
        if erreurs:
            st.markdown("**À retravailler :**")
            for i in erreurs:
                module, chap, numero, question = QUIZZ[i]
                st.markdown(f"- {module['icone']} {chap['titre']} · quizz {numero} ({question['angle']})")
        if st.button("Nouveau quizz", type="primary"):
            st.session_state.quiz = None
            st.rerun()
        return

    st.progress(index / len(ids), text=f"Question {index + 1} / {len(ids)}")

    def noter(resultat):
        quiz["scores"][ids[index]] = resultat

    resultat = rendre_quizz(QUIZZ[ids[index]][3], contexte=f"quiz{quiz['numero']}", sur_resultat=noter)
    if resultat is not None and st.button("Voir mon score" if index == len(ids) - 1 else "Question suivante →", type="primary"):
        quiz["index"] += 1
        st.rerun()
    if st.button("Abandonner"):
        st.session_state.quiz = None
        st.rerun()


def message_score(pourcentage):
    if pourcentage >= 90:
        return "Excellent. Passe aux exercices pratiques des rubriques concernées."
    if pourcentage >= 70:
        return "Solide. Les erreurs sont dans « À revoir » : reprends-les demain."
    if pourcentage >= 50:
        return "En progrès. Relis les fiches des chapitres concernés avant de recommencer."
    return "C'est le moment d'apprendre : chaque erreur corrigée aujourd'hui est une notion acquise demain."


def page_revoir():
    st.markdown("## ↻ À revoir")
    if not prog["a_revoir"] and not st.session_state.get("liste_revoir"):
        st.success("Rien à revoir. Lance un quizz mélangé pour vérifier que tout tient.")
        return
    st.caption("Les quizz ratés restent ici jusqu'à ce que tu les réussisses (+5 XP chacun).")
    if not st.session_state.get("liste_revoir"):
        st.session_state.liste_revoir = list(prog["a_revoir"])
        st.session_state.index_revoir = 0
    liste = st.session_state.liste_revoir
    index = min(st.session_state.get("index_revoir", 0), len(liste) - 1)
    passage = st.session_state.get("passage_revoir", 0)
    st.progress((index + 1) / len(liste), text=f"Passage {passage + 1} · {index + 1} / {len(liste)} · encore {len(prog['a_revoir'])} dans la pile")
    rendre_quizz(QUIZZ[liste[index]][3], contexte=f"revoir{passage}")
    colonne_prec, colonne_suiv = st.columns(2)
    if colonne_prec.button("← Précédent", disabled=index == 0, use_container_width=True):
        st.session_state.index_revoir = index - 1
        st.rerun()
    dernier = index == len(liste) - 1
    if colonne_suiv.button("Terminer ce passage" if dernier else "Suivant →", use_container_width=True):
        if dernier:
            st.session_state.liste_revoir = None
            st.session_state.passage_revoir = passage + 1
        else:
            st.session_state.index_revoir = index + 1
        st.rerun()


def page_notebook():
    st.markdown("## 🧪 Notebook libre")
    st.caption("Ton bac à sable : toutes les données de la boutique sont disponibles. Rien n'est noté.")
    panneau_donnees("notebook")
    onglet_python, onglet_sql = st.tabs(["🐍 Python", "🗄️ SQL"])
    with onglet_python:
        code = editeur('import pandas as pd\n\nURL = "https://data.carnet-data.fr/boutique/"\nclients = pd.read_csv(URL + "clients.csv")\nclients.head()',
                       "python", "notebook_python")
        if st.button("▶ Exécuter", key="exec_notebook_python", type="primary"):
            afficher_execution(executer_python(code or ""), "python")
    with onglet_sql:
        requete = editeur("-- Écris ta requête\nSELECT *\nFROM boutique.commandes\nLIMIT 10;", "sql", "notebook_sql")
        if st.button("▶ Exécuter", key="exec_notebook_sql", type="primary"):
            afficher_execution(executer_sql(requete or ""), "sql")


def page_recherche():
    st.markdown("## 🔎 Recherche")
    requete = st.text_input("Notion, fonction, mot-clé…", placeholder="ex. HAVING, stratify, p-value, minimisation, DESC")
    if len(requete.strip()) < 2:
        st.caption("Tape au moins 2 caractères.")
        return
    terme = requete.strip().lower()
    st.markdown("#### Fiches")
    trouve = False
    for module, chap in CHAPITRES.values():
        texte = (chap["fiche"] + chap["titre"] + " ".join(n for n, _ in chap["notions"])).lower()
        if terme in texte:
            trouve = True
            if st.button(f"{module['icone']} {chap['titre']}", key=f"rf_{chap['id']}"):
                aller("chapitre", chapitre_id=chap["id"], index_quizz=0, index_exo=0)
    if not trouve:
        st.caption("Aucune fiche.")
    st.markdown("#### Exercices")
    for id_ex, (module, chap, numero, exercice) in EXERCICES.items():
        if terme in (exercice["titre"] + exercice["consigne"] + exercice.get("notion", "")).lower():
            if st.button(f"💻 {chap['titre']} · {exercice['titre']}", key=f"rx_{id_ex}"):
                aller("chapitre", chapitre_id=chap["id"], index_quizz=0, index_exo=numero - 1)
    st.markdown("#### Quizz")
    resultats = [(i, m, c, n, q) for i, (m, c, n, q) in QUIZZ.items()
                 if terme in " ".join(str(q.get(champ) or "") for champ in ("enonce", "code", "explication", "angle")).lower()]
    st.caption(f"{len(resultats)} quizz")
    for i, module, chap, numero, question in resultats[:40]:
        apercu = question["enonce"].replace("*", "").replace("`", "")
        apercu = apercu[:100] + ("…" if len(apercu) > 100 else "")
        if st.button(f"{module['icone']} {chap['titre']} · n°{numero} — {apercu}", key=f"rq_{i}"):
            aller("chapitre", chapitre_id=chap["id"], index_quizz=numero - 1, index_exo=0)


def page_progression():
    st.markdown("## 📊 Ma progression")
    for module in MODULES:
        st.markdown(f"#### {module['numero']}. {module['icone']} {module['titre']}")
        lignes = []
        for chap in module["chapitres"]:
            lignes.append({
                "Chapitre": chap["titre"],
                "Quizz réussis": f"{sum(1 for i in ids_quizz(chap) if statut_quizz(i) == 'ok')}/{len(ids_quizz(chap))}",
                "Exercices réussis": f"{sum(1 for i in ids_exos(chap) if statut_exo(i) == 'ok')}/{len(ids_exos(chap))}",
                "À revoir": sum(1 for i in ids_quizz(chap) if i in prog["a_revoir"]),
                "Avancement": round(avancement_chapitre(chap) * 100),
            })
        st.dataframe(lignes, hide_index=True, use_container_width=True,
                     column_config={"Avancement": st.column_config.ProgressColumn(format="%d %%", min_value=0, max_value=100)})
    st.divider()
    with st.expander("Réinitialiser toute la progression"):
        st.warning("Action définitive (pense à exporter avant).")
        if st.button("Oui, tout remettre à zéro"):
            st.session_state.prog = progression_vide()
            sauvegarder_progression()
            for cle in list(st.session_state.keys()):
                if cle.startswith(("resultat_", "w_", "verif_resultat_", "tente_", "eval_resultat_", "corrige_", "indices_")):
                    del st.session_state[cle]
            st.rerun()


PAGES = {"accueil": page_accueil, "module": page_module, "chapitre": page_chapitre, "quiz": page_quiz,
         "revoir": page_revoir, "notebook": page_notebook, "recherche": page_recherche, "progression": page_progression}
PAGES.get(st.session_state.page, page_accueil)()
ecrire_progression_navigateur()
