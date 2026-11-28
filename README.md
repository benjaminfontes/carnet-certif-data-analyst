# Carnet de certification — Data Analyst

Application Streamlit de révision construite **sur le référentiel « Ce qu'il faut savoir faire pour la certification »** :
le sommaire reprend ses 12 rubriques (la 13ᵉ, « forme des rendus », est un chapitre de la rubrique 12),
les statuts *à maîtriser / utile / hors programme* sont affichés sur chaque fiche, et la page d'accueil liste les 10 priorités.

- **27 chapitres**, chacun avec une **fiche**, **15 quizz** (question / réponse) et des **exercices** (mise en pratique)
- **405 quizz** : QCM, vrai/faux, code à trous, calcul, remise en ordre, association
- **116 exercices** : 58 en Python, 33 en SQL, exécutés dans un **notebook intégré** et **corrigés automatiquement**
  (comparaison au corrigé, contrôles de graphiques, contrôle anti data leakage), + 25 mises en situation rédigées avec grille d'auto-évaluation
- Données d'entraînement : une boutique en ligne (clients, produits, commandes, lignes) avec des erreurs volontaires,
  et des jeux pour les graphiques, les tests statistiques et le machine learning

## Lancer en local
```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Déployer sur Streamlit Community Cloud
Pousser le dossier sur GitHub (avec `.streamlit/`, qui porte le thème sombre), puis New app → `app.py`.
**Progression** : en local, elle est enregistrée dans `progression.json`. Sur Streamlit Cloud, chaque visiteur a la sienne,
enregistrée dans **son navigateur** (via `streamlit-js-eval`) : elle survit à la mise en veille du site, mais elle est propre
à chaque appareil. Pour passer du PC au téléphone : **Exporter** sur l'un, **Importer** sur l'autre (barre latérale).

## Le notebook intégré
- **Python** : pandas, numpy, matplotlib, scipy, scikit-learn. `pd.read_csv("https://data.carnet-data.fr/boutique/<table>.csv")`
  renvoie les données localement (pas besoin d'internet).
- **SQL** : moteur SQLite avec traduction des syntaxes BigQuery utiles : `dataset.table`, `` `projet.dataset.table` ``,
  `CREATE SCHEMA`, `CREATE OR REPLACE TABLE`, `EXTRACT(YEAR FROM …)`, `SAFE_CAST`, `REGEXP_CONTAINS`, `r'...'`.
  Différence à connaître : ici, une division entre deux entiers est entière.
- `streamlit-ace` ajoute la coloration syntaxique ; sans lui, l'application utilise une zone de texte.

## Structure
```
app.py           interface : sommaire, fiches, quizz, exercices, notebook libre, révisions
moteur.py        constructeurs de quizz / exercices + correction des quizz
execution.py     exécution Python / SQL, traduction BigQuery, vérification des exercices
donnees.py       jeux de données (déterministes)
contenu/s01_sql.py … s12_presentation.py   une rubrique du référentiel par fichier
```

## Ajouter un exercice
```python
exo_python("Titre", "Consigne…", depart="code de départ", solution="corrigé",
           variables=["nom_de_variable_a_comparer"], indices=["indice 1", "indice 2"])
exo_sql("Titre", "Consigne…", depart="SELECT …", solution="SELECT …", table="analyse.ma_table")
exo_texte("Titre", "Consigne…", corrige="…", criteres=["critère 1", "critère 2"])
```
La vérification exécute le corrigé et compare : mêmes valeurs, mêmes lignes (ordre ignoré sauf `ordre=True`).
