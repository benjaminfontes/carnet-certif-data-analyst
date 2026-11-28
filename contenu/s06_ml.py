from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_python, exo_texte
from execution import controle_contient, controles

M, U = "a maitriser", "utile"
URL = "https://data.carnet-data.fr/boutique/"

PREPARATION = (
    "import pandas as pd\n"
    "from sklearn.model_selection import train_test_split\n\n"
    f"abonnes = pd.read_csv(\"{URL}abonnes.csv\")\n"
    "X = abonnes[[\"anciennete_mois\", \"nb_commandes\", \"reclamations\", \"panier_moyen\"]]\n"
    "y = abonnes[\"desabonne\"]\n"
    "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\n"
)
PREPARATION_IMPUTEE = PREPARATION + (
    "from sklearn.impute import SimpleImputer\n"
    "from sklearn.preprocessing import StandardScaler\n"
    "imputeur = SimpleImputer(strategy=\"median\").fit(X_train)\n"
    "echelle = StandardScaler().fit(imputeur.transform(X_train))\n"
    "X_train_prep = echelle.transform(imputeur.transform(X_train))\n"
    "X_test_prep = echelle.transform(imputeur.transform(X_test))\n"
)


def controle_fit_sur_train(nom_objet, attribut, colonne_reference):
    """Vérifie qu'un transformateur a appris sur X_train et pas sur X (anti data leakage)."""
    def controle(execution, _corrige):
        espace = execution["espace"]
        objet = espace.get(nom_objet)
        if objet is None or not hasattr(objet, attribut):
            return [(False, f"`{nom_objet}` doit être créé puis ajusté (fit)")]
        appris = getattr(objet, attribut)
        attendu_train = espace["X_train"][colonne_reference].median() if attribut == "statistics_" else espace["X_train"][colonne_reference].mean()
        position = list(espace["X_train"].columns).index(colonne_reference)
        ok = abs(float(appris[position]) - float(attendu_train)) < 1e-6
        return [(ok, "appris sur X_train uniquement (pas de data leakage)")]
    return controle


def controle_knn(execution, _corrige):
    modele = execution["espace"].get("modele")
    if modele is None or not hasattr(modele, "get_params"):
        return [(False, "`modele` doit être un KNeighborsClassifier")]
    parametres = modele.get_params()
    manhattan = parametres.get("metric") == "manhattan" or (parametres.get("metric") == "minkowski" and parametres.get("p") == 1)
    return [(type(modele).__name__ == "KNeighborsClassifier", "un KNN de classification"),
            (parametres.get("n_neighbors") == 7, "n_neighbors = 7"),
            (parametres.get("weights") == "distance", "weights = 'distance'"),
            (manhattan, "distance de Manhattan")]


ml1 = chapitre_v2(
    "ml1", "Reconnaître la tâche et choisir le modèle",
    "Supervisé ou non, régression, classification, clustering, KNN",
    notions=[("supervisé et non supervisé", M), ("régression, classification, clustering", M),
             ("reconnaître le type de tâche à partir d'un énoncé", M), ("la régression linéaire", M), ("la régression logistique", M),
             ("la différence entre les deux", M), ("le KNN et ses hyperparamètres", M), ("le k-means", U), ("les arbres, la forêt aléatoire", U)],
    hors_programme=["les SVM, le boosting", "joblib, MLflow, le déploiement", "Streamlit"],
    fiche="""
Aucun modèle n'est à entraîner à la certification : tout est à **savoir expliquer**, avec le code pour certaines questions.

### Reconnaître la tâche dans l'énoncé
| Indice dans l'énoncé | Tâche | Famille |
|---|---|---|
| on a la réponse dans l'historique + on prédit **un nombre** (CA, prix, délai) | **régression** | supervisé |
| on a la réponse + on prédit **une catégorie** (oui/non, risque faible/moyen/fort) | **classification** | supervisé |
| **pas** de réponse connue, on veut **former des groupes** | **clustering** | non supervisé |

### Régression linéaire vs régression logistique
- **Linéaire** : prédit une **valeur continue** (`ca = a + b × surface`)
- **Logistique** : prédit une **probabilité d'appartenir à une classe** (malgré son nom, c'est une **classification**)

### KNN (k plus proches voisins)
Prédit d'après les k observations les plus proches (vote ou moyenne).
| Hyperparamètre | Effet |
|---|---|
| `n_neighbors` | nombre de voisins consultés (petit = sensible au bruit, grand = lisse trop) |
| `weights` | `"uniform"` ou `"distance"` (les plus proches pèsent plus) |
| `metric`, `p` | façon de mesurer la distance (euclidienne p=2, manhattan p=1) |
| `algorithm` | méthode de recherche des voisins (`auto`, `kd_tree`, `ball_tree`, `brute`) |

Deux propriétés : **sensible à l'échelle des variables** (→ StandardScaler) et **coûteux au moment de la prédiction** (il compare à toutes les données).

### Utiles
**k-means** : k groupes autour de centres (clustering). **Arbre** : règles si/alors lisibles ; **forêt aléatoire** : beaucoup d'arbres qui votent.
""",
    quizz=[
        qcm("Tâche", "« Prévoir le CA du mois prochain de chaque magasin » :", ["Régression", "Classification", "Clustering", "Aucune"], 0, "On prédit un nombre."),
        qcm("Tâche", "« Prédire si un abonné va se désabonner (oui/non) » :", ["Classification", "Régression", "Clustering", "Réduction de dimension"], 0, "Une catégorie."),
        qcm("Tâche", "« Regrouper les clients en profils, sans étiquette existante » :", ["Clustering", "Classification", "Régression", "Test de Student"], 0, "Non supervisé."),
        qcm("Concept", "Qu'est-ce qui distingue le supervisé du non supervisé ?", ["En supervisé, on connaît la réponse (la cible) dans les données d'apprentissage", "Le nombre de lignes", "La présence d'un humain", "Le langage"], 0, ""),
        vf("Concept", "La régression logistique est une méthode de régression qui prédit un nombre continu.", False, "Elle prédit une probabilité de classe : c'est une classification."),
        qcm("Concept", "Différence entre régression linéaire et logistique ?", ["Linéaire : valeur continue ; logistique : probabilité d'une classe", "Aucune", "Logistique : valeur continue", "Linéaire : clustering"], 0, ""),
        qcm("KNN", "Que règle `n_neighbors` ?", ["Le nombre de voisins consultés", "La distance utilisée", "La pondération", "La méthode de recherche"], 0, ""),
        qcm("KNN", "Que règle `weights='distance'` ?", ["Les voisins les plus proches pèsent plus dans la décision", "On consulte plus de voisins", "On change de distance", "On accélère la recherche"], 0, ""),
        qcm("KNN", "Que règlent `metric` et `p` ?", ["La façon de mesurer la distance", "Le nombre de voisins", "La pondération", "Le seuil de décision"], 0, "p=2 euclidienne, p=1 manhattan."),
        qcm("KNN", "Pourquoi standardiser avant un KNN ?", ["Il est sensible à l'échelle : une variable en milliers écraserait une variable en unités", "Pour aller plus vite", "C'est obligatoire en Python", "Pour réduire le nombre de voisins"], 0, ""),
        qcm("KNN", "Quand le KNN est-il coûteux ?", ["Au moment de la prédiction : il compare à toutes les données", "À l'entraînement", "Jamais", "Seulement en clustering"], 0, "Il « apprend » en mémorisant ; il calcule au moment de prédire."),
        trou("Syntaxe", "Complète pour un KNN à 5 voisins :", ["n_neighbors"], "", code="from sklearn.neighbors import KNeighborsClassifier\nmodele = KNeighborsClassifier(____=5)"),
        assoc("Tâche", "Associe chaque énoncé à la tâche :", [("Prix d'un appartement", "Régression"), ("Email spam ou non", "Classification"),
                                                              ("Segments de clientèle", "Clustering"), ("Nombre de visites demain", "Régression")], ""),
        vf("Programme", "Les SVM et le boosting sont à réviser.", False, "Classés « inutile »."),
        qcm("Modèles", "Le k-means sert à…", ["Former k groupes autour de centres (clustering)", "Choisir k voisins pour classer", "Mesurer une corrélation", "Faire un test t"], 0,
            "Ne pas confondre k-means (non supervisé) et KNN (supervisé)."),
    ],
    exercices=[
        exo_python("Régler un KNN",
                   "Crée `modele` : un KNN de classification avec **7 voisins**, une pondération **par la distance** et la distance de **Manhattan**.",
                   "from sklearn.neighbors import KNeighborsClassifier\n\nmodele = ",
                   "from sklearn.neighbors import KNeighborsClassifier\n\nmodele = KNeighborsClassifier(n_neighbors=7, weights=\"distance\", metric=\"manhattan\")",
                   controle=controle_knn, indices=["Trois hyperparamètres : n_neighbors, weights, metric.", "Manhattan : metric='manhattan' (ou p=1)."],
                   notion="hyperparamètres KNN"),
        exo_python("Préparer X et y",
                   "Pour prédire le désabonnement : crée `y` (la cible) et `X` avec **uniquement** les colonnes numériques disponibles **avant** la décision du client. Crée `colonnes_x` (liste des colonnes de X).",
                   f"import pandas as pd\n\nabonnes = pd.read_csv(\"{URL}abonnes.csv\")\nprint(abonnes.columns.tolist())\n\ny = \nX = \ncolonnes_x = list(X.columns)",
                   f"import pandas as pd\n\nabonnes = pd.read_csv(\"{URL}abonnes.csv\")\nprint(abonnes.columns.tolist())\n\ny = abonnes[\"desabonne\"]\nX = abonnes[[\"anciennete_mois\", \"nb_commandes\", \"reclamations\", \"panier_moyen\"]]\ncolonnes_x = list(X.columns)",
                   variables=["colonnes_x"],
                   indices=["La cible ne va pas dans X.", "Une colonne n'existe que pour les clients déjà partis : laquelle ? Elle donne la réponse.",
                            "formule et region sont du texte : on les encodera au chapitre suivant."],
                   explication="`jours_depuis_resiliation` est une fuite de données (data leakage) : elle n'est renseignée que si le client est parti.",
                   notion="X, y, leakage"),
        exo_texte("Reconnaître la tâche",
                  "Pour chaque besoin, donne : la tâche, supervisé ou non, un modèle possible, une métrique.\n1. Estimer le délai de livraison d'un colis\n2. Repérer les factures à risque d'impayé\n3. Créer des profils d'acheteurs pour le marketing\n4. Prédire la catégorie (A, B, C) d'un nouveau client",
                  "1. Régression, supervisé, régression linéaire ou forêt aléatoire, MAE (en jours)\n2. Classification, supervisé, régression logistique ou KNN, rappel (ne pas rater les impayés) + précision\n3. Clustering, non supervisé, k-means (après standardisation), interprétation des groupes\n4. Classification multiclasse, supervisé, KNN ou arbre, accuracy / F1 + matrice de confusion",
                  ["Les 4 tâches correctes", "Supervisé / non supervisé correct", "Un modèle cohérent par tâche", "Une métrique cohérente avec la tâche (MAE/RMSE/R² pour la régression)"],
                  notion="reconnaître la tâche"),
    ],
)

ml2 = chapitre_v2(
    "ml2", "Entraîner et évaluer",
    "train_test_split, métriques, sur-apprentissage",
    notions=[("train_test_split", M), ("le surapprentissage, le sous-apprentissage", M), ("accuracy", M), ("la précision, le rappel", M),
             ("la matrice de confusion", M), ("RMSE, MAE, R2", M), ("quelles métriques vont avec quel type de tâche", M),
             ("random_state, stratify", U), ("la validation croisée", U), ("le F1, la courbe ROC", U), ("GridSearchCV", U)],
    fiche="""
### Les étapes d'un entraînement, dans l'ordre (à savoir écrire)
```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)  # 1. séparer
modele = LogisticRegression(max_iter=1000)                                                               # 2. choisir
modele.fit(X_train, y_train)                                  # 3. apprendre : SUR L'ENTRAÎNEMENT
predictions = modele.predict(X_test)                          # 4. prédire  : SUR LE TEST
accuracy_score(y_test, predictions)                           # 5. évaluer  : SUR LE TEST
```
`random_state` : résultat reproductible. `stratify=y` : même proportion de chaque classe dans train et test.

### Quelle métrique pour quelle tâche
| Tâche | Métriques |
|---|---|
| Régression | **MAE** (erreur moyenne, dans l'unité), **RMSE** (pénalise les grosses erreurs), **R²** (part de variance expliquée) |
| Classification | **accuracy**, **précision**, **rappel**, **matrice de confusion**, F1, ROC |
| Clustering | pas de « bonne réponse » : interprétation des groupes |

### Classification
- **Précision** = VP / (VP + FP) : quand le modèle dit « oui », a-t-il raison ?
- **Rappel** = VP / (VP + FN) : parmi les vrais « oui », combien sont trouvés ?
- **Pourquoi une accuracy élevée peut ne rien prouver** : avec 88 % de non-désabonnés, prédire toujours « non » donne 88 % d'accuracy… et 0 % de rappel.

### Sur / sous-apprentissage
- **Surapprentissage** : très bon sur l'entraînement, mauvais sur le test (il a appris le bruit)
- **Sous-apprentissage** : mauvais partout (modèle trop simple)
Validation croisée et `GridSearchCV` : choisir les hyperparamètres sans toucher au test.
""",
    quizz=[
        ordre("Méthode", "Remets dans l'ordre :", ["Séparer train / test", "Choisir le modèle", "fit sur l'entraînement", "predict sur le test", "Calculer les métriques sur le test"], ""),
        qcm("Concept", "Pourquoi séparer train et test ?", ["Évaluer sur des données que le modèle n'a jamais vues", "Accélérer", "Supprimer les NaN", "C'est imposé par Python"], 0, ""),
        qcm("Syntaxe", "À quoi sert `stratify=y` ?", ["Garder la même proportion de chaque classe dans train et test", "Mélanger les colonnes", "Fixer le hasard", "Standardiser"], 0, "Indispensable quand les classes sont déséquilibrées."),
        qcm("Syntaxe", "À quoi sert `random_state=42` ?", ["Rendre le découpage reproductible", "Améliorer le score", "Choisir 42 lignes", "Stratifier"], 0, ""),
        qcm("Diagnostic", "Accuracy : 99 % sur train, 71 % sur test. Diagnostic ?", ["Surapprentissage", "Sous-apprentissage", "Modèle parfait", "Fuite de données certaine"], 0, ""),
        qcm("Diagnostic", "Accuracy : 58 % sur train, 57 % sur test, sur une tâche simple. Diagnostic ?", ["Sous-apprentissage", "Surapprentissage", "Modèle parfait", "Data leakage"], 0, ""),
        calcul("Calcul", "VP = 40, FP = 10, FN = 20, VN = 130. Précision en % ?", 80, "40 / (40 + 10)."),
        calcul("Calcul", "VP = 40, FP = 10, FN = 20, VN = 130. Rappel en % (2 décimales) ?", 66.67, "40 / (40 + 20)."),
        calcul("Calcul", "VP = 40, FP = 10, FN = 20, VN = 130. Accuracy en % ?", 85, "(40 + 130) / 200."),
        qcm("Piège", "88 % des abonnés restent. Un modèle prédit toujours « reste ». Son accuracy ?", ["88 %, et il ne sert à rien", "12 %", "50 %", "100 %"], 0,
            "D'où : une accuracy élevée peut ne rien prouver. Regarder le rappel sur la classe rare."),
        assoc("Métriques", "Associe chaque tâche à sa famille de métriques :", [("Régression", "MAE, RMSE, R²"), ("Classification", "Précision, rappel, matrice de confusion"), ("Clustering", "Interprétation des groupes")], ""),
        qcm("Métriques", "MAE = 12 k€ sur une prévision de CA. Lecture ?", ["En moyenne, la prévision se trompe de 12 k€", "12 k€ de CA", "12 % d'erreur", "R² de 12"], 0, "Dans l'unité de la cible."),
        qcm("Métriques", "Différence RMSE / MAE ?", ["La RMSE pénalise davantage les grosses erreurs", "Aucune", "La MAE est un pourcentage", "La RMSE est pour la classification"], 0, ""),
        qcm("Métriques", "R² = 0,81 :", ["Le modèle explique 81 % de la variance de la cible", "81 % de bonnes réponses", "Erreur de 0,81", "81 % de rappel"], 0, ""),
        qcm("Concept", "À quoi sert GridSearchCV ?", ["Tester des combinaisons d'hyperparamètres en validation croisée", "Séparer train/test", "Standardiser", "Tracer une courbe ROC"], 0, "Notion « utile »."),
    ],
    exercices=[
        exo_python("Séparer proprement",
                   "Sépare `X` et `y` (abonnés) : 20 % de test, `random_state=42`, **stratifié**. Crée `taille_train` et `taux_desabo_test` (% de désabonnés dans y_test).",
                   f"import pandas as pd\nfrom sklearn.model_selection import train_test_split\n\nabonnes = pd.read_csv(\"{URL}abonnes.csv\")\nX = abonnes[[\"anciennete_mois\", \"nb_commandes\", \"reclamations\", \"panier_moyen\"]]\ny = abonnes[\"desabonne\"]\n\n\ntaille_train = \ntaux_desabo_test = ",
                   PREPARATION + "\ntaille_train = len(X_train)\ntaux_desabo_test = y_test.mean() * 100",
                   variables=["taille_train", "taux_desabo_test"], controle=controle_contient("stratify"),
                   indices=["train_test_split(X, y, test_size=..., random_state=..., stratify=...).", "La moyenne d'une colonne 0/1 = la proportion de 1."],
                   explication="≈ 12 % de désabonnés dans le test, comme dans l'ensemble du jeu : c'est l'effet de stratify.", notion="train_test_split, stratify"),
        exo_python("Évaluer un classifieur",
                   "Les données sont déjà préparées. Entraîne une `LogisticRegression(max_iter=1000)` sur l'entraînement, prédis le test, puis crée `accuracy`, `precision`, `rappel` et `matrice`.",
                   PREPARATION_IMPUTEE + "from sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix\n\n",
                   PREPARATION_IMPUTEE + "from sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix\n\nmodele = LogisticRegression(max_iter=1000)\nmodele.fit(X_train_prep, y_train)\npredictions = modele.predict(X_test_prep)\n\naccuracy = accuracy_score(y_test, predictions)\nprecision = precision_score(y_test, predictions)\nrappel = recall_score(y_test, predictions)\nmatrice = confusion_matrix(y_test, predictions)\nprint(matrice)",
                   variables=["accuracy", "precision", "rappel"],
                   indices=["fit(X_train_prep, y_train) ; predict(X_test_prep).", "Chaque métrique prend (y_test, predictions)."],
                   explication="Compare l'accuracy (élevée) au rappel : combien de désabonnés le modèle rate-t-il ? La matrice de confusion le montre.",
                   notion="accuracy, précision, rappel, matrice"),
        exo_python("L'accuracy qui ne prouve rien",
                   "Crée `accuracy_naive` : l'accuracy d'un « modèle » qui prédit **toujours 0** (personne ne part) sur `y_test`, et `rappel_naif`.",
                   PREPARATION + "from sklearn.metrics import accuracy_score, recall_score\n\npredictions_naives = [0] * len(y_test)\naccuracy_naive = \nrappel_naif = ",
                   PREPARATION + "from sklearn.metrics import accuracy_score, recall_score\n\npredictions_naives = [0] * len(y_test)\naccuracy_naive = accuracy_score(y_test, predictions_naives)\nrappel_naif = recall_score(y_test, predictions_naives)",
                   variables=["accuracy_naive", "rappel_naif"],
                   indices=["Mêmes fonctions de métriques, avec les prédictions naïves."],
                   explication="88 % d'accuracy… et un rappel de 0 : le modèle ne détecte aucun départ. Toute accuracy se compare à ce point de référence.",
                   notion="accuracy trompeuse"),
        exo_python("Évaluer une régression",
                   "Sur `magasins` : X = surface_m2, nb_employes, centre_ville ; y = ca_k. Split 20 % (random_state=42), `LinearRegression`, puis `mae`, `rmse`, `r2` sur le test.",
                   f"import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\n\nmagasins = pd.read_csv(\"{URL}magasins.csv\")\n",
                   f"import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\n\nmagasins = pd.read_csv(\"{URL}magasins.csv\")\nX = magasins[[\"surface_m2\", \"nb_employes\", \"centre_ville\"]]\ny = magasins[\"ca_k\"]\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n\nmodele = LinearRegression()\nmodele.fit(X_train, y_train)\npredictions = modele.predict(X_test)\n\nmae = mean_absolute_error(y_test, predictions)\nrmse = np.sqrt(mean_squared_error(y_test, predictions))\nr2 = r2_score(y_test, predictions)",
                   variables=["mae", "rmse", "r2"],
                   indices=["Pas de stratify en régression (cible continue).", "RMSE = racine carrée de la MSE : np.sqrt(...)."],
                   notion="MAE, RMSE, R²"),
    ],
)

ml3 = chapitre_v2(
    "ml3", "Prétraitement, déséquilibre et data leakage",
    "Préparer sans tricher, rééquilibrer, éviter la fuite",
    notions=[("StandardScaler", M), ("OneHotEncoder, get_dummies", M), ("SimpleImputer", M), ("le déséquilibre des classes", M),
             ("class_weight", M), ("le suréchantillonnage", M), ("le sous-échantillonnage", M), ("SMOTE", M), ("le data leakage", M),
             ("MinMaxScaler, LabelEncoder", U), ("le binning, la transformation logarithmique", U), ("Pipeline", U)],
    fiche="""
### Prétraitements
```python
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
X = pd.get_dummies(X, columns=["formule", "region"])           # texte -> colonnes 0/1
imputeur = SimpleImputer(strategy="median").fit(X_train)       # apprend la médiane du TRAIN
echelle = StandardScaler().fit(X_train)                        # apprend moyenne/écart-type du TRAIN
X_test_prep = echelle.transform(imputeur.transform(X_test))    # applique au test sans réapprendre
```
### Le data leakage (fuite de données)
Le modèle a accès, à l'entraînement, à une information qu'il n'aura pas en vrai :
1. une **variable** qui contient la réponse (`jours_depuis_resiliation` pour prédire le départ)
2. un **prétraitement appris sur tout le jeu** (scaler ou imputeur ajusté avant le split)

**Le code qui l'évite** : séparer **d'abord**, puis `fit` sur l'entraînement seulement — le plus sûr est un `Pipeline` :
```python
from sklearn.pipeline import Pipeline
pipeline = Pipeline([("imputeur", SimpleImputer(strategy="median")),
                     ("echelle", StandardScaler()),
                     ("modele", LogisticRegression(class_weight="balanced", max_iter=1000))])
pipeline.fit(X_train, y_train)          # tout est appris sur le train
pipeline.score(X_test, y_test)
```
### Rééquilibrer un jeu déséquilibré (4 façons)
| Méthode | Principe |
|---|---|
| `class_weight="balanced"` | les erreurs sur la classe rare coûtent plus cher |
| **sous-échantillonnage** | retirer des exemples de la classe majoritaire (train seulement) |
| **suréchantillonnage** | dupliquer des exemples de la classe rare (train seulement) |
| **SMOTE** | créer des exemples synthétiques de la classe rare (`imblearn.over_sampling.SMOTE`) |
On rééquilibre **seulement l'entraînement**, jamais le test.
""",
    quizz=[
        qcm("Concept", "À quoi sert StandardScaler ?", ["Mettre chaque variable à moyenne 0 et écart-type 1", "Remplir les vides", "Encoder du texte", "Rééquilibrer"], 0, ""),
        qcm("Concept", "À quoi sert get_dummies / OneHotEncoder ?", ["Transformer une variable texte en colonnes 0/1", "Standardiser", "Supprimer les doublons", "Imputer"], 0, ""),
        qcm("Concept", "À quoi sert SimpleImputer(strategy='median') ?", ["Remplacer les vides par la médiane apprise sur l'entraînement", "Supprimer les vides", "Standardiser", "Encoder"], 0, ""),
        qcm("Leakage", "Qu'est-ce que le data leakage ?", ["Le modèle utilise à l'entraînement une information indisponible au moment de prédire", "Une perte de données", "Un fichier corrompu", "Un modèle trop simple"], 0, ""),
        qcm("Leakage", "Lequel est une fuite de données ?", ["StandardScaler().fit(X) avant train_test_split", "fit sur X_train puis transform sur X_test", "Utiliser random_state", "Stratifier"], 0,
            "Le scaler a « vu » les données de test."),
        qcm("Leakage", "Pour prédire le désabonnement, la colonne `jours_depuis_resiliation` :", ["Est une fuite : elle n'existe que pour ceux qui sont partis", "Est une bonne variable", "Doit être standardisée", "Doit être imputée par 0"], 0, ""),
        vf("Leakage", "On doit appeler fit sur le jeu de test pour que le scaler s'adapte.", False, "fit sur le train, transform sur le test."),
        qcm("Leakage", "Quel outil évite le plus sûrement le leakage des prétraitements ?", ["Pipeline", "get_dummies", "random_state", "plt.show"], 0, "Tout est appris dans le fit, sur le train."),
        ordre("Leakage", "Remets dans l'ordre le code qui évite le leakage :", ["Retirer les variables qui contiennent la réponse", "train_test_split", "fit des prétraitements sur X_train", "transform de X_train et X_test", "fit du modèle sur le train", "évaluation sur le test"], ""),
        assoc("Déséquilibre", "Associe :", [("class_weight='balanced'", "Pénaliser davantage les erreurs sur la classe rare"), ("Sous-échantillonnage", "Retirer des exemples de la classe majoritaire"),
                                            ("Suréchantillonnage", "Dupliquer des exemples de la classe rare"), ("SMOTE", "Créer des exemples synthétiques de la classe rare")], "Les 4 façons de rééquilibrer."),
        vf("Déséquilibre", "On rééquilibre aussi le jeu de test.", False, "Le test doit refléter la réalité. On rééquilibre l'entraînement seulement."),
        trou("Syntaxe", "Complète pour pondérer automatiquement les classes :", ["balanced", "'balanced'", "\"balanced\""], "", code='LogisticRegression(class_weight="____")'),
        qcm("Syntaxe", "SMOTE vient de quelle librairie ?", ["imblearn (imbalanced-learn)", "pandas", "matplotlib", "scipy"], 0, "`from imblearn.over_sampling import SMOTE`."),
        qcm("Concept", "Transformation logarithmique utile quand…", ["Une variable est très asymétrique (quelques valeurs énormes)", "Une variable est binaire", "Il y a des NaN", "Les classes sont équilibrées"], 0, "Notion « utile »."),
        qcm("Concept", "MinMaxScaler ramène les valeurs…", ["Entre 0 et 1", "À moyenne 0", "En colonnes 0/1", "En rangs"], 0, "Notion « utile »."),
    ],
    exercices=[
        exo_python("Encoder les variables texte",
                   "Encode `formule` et `region` avec `pd.get_dummies` dans `X_encode` (avec les colonnes numériques), puis crée `nb_colonnes`.",
                   f"import pandas as pd\n\nabonnes = pd.read_csv(\"{URL}abonnes.csv\")\nX = abonnes[[\"anciennete_mois\", \"nb_commandes\", \"reclamations\", \"panier_moyen\", \"formule\", \"region\"]]\n\nX_encode = \nnb_colonnes = X_encode.shape[1]",
                   f"import pandas as pd\n\nabonnes = pd.read_csv(\"{URL}abonnes.csv\")\nX = abonnes[[\"anciennete_mois\", \"nb_commandes\", \"reclamations\", \"panier_moyen\", \"formule\", \"region\"]]\n\nX_encode = pd.get_dummies(X, columns=[\"formule\", \"region\"])\nnb_colonnes = X_encode.shape[1]",
                   variables=["nb_colonnes"], indices=["pd.get_dummies(df, columns=[...])."],
                   explication="4 numériques + 2 formules + 4 régions = 10 colonnes.", notion="get_dummies"),
        exo_python("Imputer sans tricher",
                   "Crée `imputeur` (SimpleImputer, médiane) **ajusté sur l'entraînement uniquement**, puis `X_train_impute` et `X_test_impute`.",
                   PREPARATION + "from sklearn.impute import SimpleImputer\n\nimputeur = \nX_train_impute = \nX_test_impute = ",
                   PREPARATION + "from sklearn.impute import SimpleImputer\n\nimputeur = SimpleImputer(strategy=\"median\")\nimputeur.fit(X_train)\nX_train_impute = imputeur.transform(X_train)\nX_test_impute = imputeur.transform(X_test)",
                   controle=controle_fit_sur_train("imputeur", "statistics_", "panier_moyen"),
                   indices=["fit sur X_train, transform sur les deux.", "Jamais fit sur X ni sur X_test."], notion="SimpleImputer"),
        exo_python("Standardiser sans tricher",
                   "Après l'imputation, crée `echelle` (StandardScaler) ajusté sur `X_train` imputé, puis `X_train_prep` et `X_test_prep`.",
                   PREPARATION + "from sklearn.impute import SimpleImputer\nfrom sklearn.preprocessing import StandardScaler\n\nimputeur = SimpleImputer(strategy=\"median\").fit(X_train)\nX_train_impute = pd.DataFrame(imputeur.transform(X_train), columns=X.columns)\nX_test_impute = pd.DataFrame(imputeur.transform(X_test), columns=X.columns)\n\nechelle = \n",
                   PREPARATION + "from sklearn.impute import SimpleImputer\nfrom sklearn.preprocessing import StandardScaler\n\nimputeur = SimpleImputer(strategy=\"median\").fit(X_train)\nX_train_impute = pd.DataFrame(imputeur.transform(X_train), columns=X.columns)\nX_test_impute = pd.DataFrame(imputeur.transform(X_test), columns=X.columns)\n\nechelle = StandardScaler()\nechelle.fit(X_train_impute)\nX_train_prep = echelle.transform(X_train_impute)\nX_test_prep = echelle.transform(X_test_impute)",
                   controle=controle_fit_sur_train("echelle", "mean_", "anciennete_mois"),
                   indices=["Même logique que l'imputeur : fit sur le train imputé."], notion="StandardScaler"),
        exo_python("class_weight : retrouver les départs",
                   "Entraîne deux régressions logistiques (max_iter=1000) : sans pondération et avec `class_weight='balanced'`. Crée `rappel_sans` et `rappel_avec`.",
                   PREPARATION_IMPUTEE + "from sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import recall_score\n\nrappel_sans = \nrappel_avec = ",
                   PREPARATION_IMPUTEE + "from sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import recall_score\n\nmodele_sans = LogisticRegression(max_iter=1000).fit(X_train_prep, y_train)\nmodele_avec = LogisticRegression(max_iter=1000, class_weight=\"balanced\").fit(X_train_prep, y_train)\nrappel_sans = recall_score(y_test, modele_sans.predict(X_test_prep))\nrappel_avec = recall_score(y_test, modele_avec.predict(X_test_prep))",
                   variables=["rappel_sans", "rappel_avec"],
                   explication="Le rappel monte nettement avec class_weight : le modèle détecte beaucoup plus de départs (au prix de plus de fausses alertes, donc d'une précision plus faible).",
                   notion="class_weight"),
        exo_python("Sous-échantillonner l'entraînement",
                   "Sans librairie : dans l'**entraînement** seulement, garde tous les désabonnés et tire au hasard (`random_state=42`) autant de non-désabonnés. Crée `train_equilibre` et `effectifs` (value_counts de la cible).",
                   PREPARATION + "\ntrain = X_train.copy()\ntrain[\"desabonne\"] = y_train\n\ndepartis = train[train[\"desabonne\"] == 1]\nrestes = train[train[\"desabonne\"] == 0]\n\ntrain_equilibre = \neffectifs = train_equilibre[\"desabonne\"].value_counts()",
                   PREPARATION + "\ntrain = X_train.copy()\ntrain[\"desabonne\"] = y_train\n\ndepartis = train[train[\"desabonne\"] == 1]\nrestes = train[train[\"desabonne\"] == 0]\n\nrestes_tires = restes.sample(n=len(departis), random_state=42)\ntrain_equilibre = pd.concat([departis, restes_tires])\neffectifs = train_equilibre[\"desabonne\"].value_counts()",
                   variables=["effectifs"],
                   indices=["restes.sample(n=..., random_state=42).", "Rassembler les deux morceaux (pd.concat accepte une liste)."],
                   explication="Le suréchantillonnage ferait l'inverse (sample avec replace=True sur la classe rare) ; SMOTE créerait des exemples synthétiques.",
                   notion="sous-échantillonnage"),
        exo_python("Un pipeline sans fuite",
                   "Construis `pipeline` (imputeur médiane → StandardScaler → LogisticRegression équilibrée, max_iter=1000), entraîne-le sur le train, crée `score_test` (accuracy sur le test).",
                   PREPARATION + "from sklearn.pipeline import Pipeline\nfrom sklearn.impute import SimpleImputer\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LogisticRegression\n\npipeline = \n\nscore_test = ",
                   PREPARATION + "from sklearn.pipeline import Pipeline\nfrom sklearn.impute import SimpleImputer\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LogisticRegression\n\npipeline = Pipeline([\n    (\"imputeur\", SimpleImputer(strategy=\"median\")),\n    (\"echelle\", StandardScaler()),\n    (\"modele\", LogisticRegression(class_weight=\"balanced\", max_iter=1000)),\n])\npipeline.fit(X_train, y_train)\nscore_test = pipeline.score(X_test, y_test)",
                   variables=["score_test"], controle=controle_contient("Pipeline("),
                   indices=["Pipeline([('nom', objet), ...]).", "pipeline.fit(X_train, y_train) ; pipeline.score(X_test, y_test)."], notion="Pipeline"),
    ],
)

ml4 = chapitre_v2(
    "ml4", "Recommander une solution d'IA",
    "Raconter comment une machine trouve que deux choses se ressemblent",
    notions=[("la similarité : mesurer que deux éléments se ressemblent", M), ("les plus proches voisins, le NN", M),
             ("transformer une image ou un texte en nombres pour les comparer", M), ("réutiliser un modèle déjà entraîné", M),
             ("recommander par ressemblance des articles ou des comportements", M), ("embedding, similarité cosinus, filtrage par contenu, filtrage collaboratif", U),
             ("le démarrage à froid", U), ("les CNN, les transformers, une base vectorielle, le RAG", U)],
    hors_programme=["la rétropropagation, la descente de gradient, les couches, les époques"],
    fiche="""
### L'idée en une phrase
**On transforme chaque article en nombres, et on recommande ceux dont les nombres sont les plus proches.** C'est le raisonnement du KNN, appliqué à des produits au lieu de lignes d'un tableau.

### Les briques
| Brique | En clair |
|---|---|
| **Embedding** | la liste de nombres qui représente un produit, un texte, une image |
| **Modèle préentraîné** | un modèle existant (pour le texte : transformer ; pour l'image : CNN) qui fabrique ces nombres — on ne l'entraîne pas |
| **Similarité cosinus** | mesure la ressemblance de deux vecteurs (1 = même direction) |
| **Plus proches voisins (NN)** | trouver les k éléments les plus similaires |
| **Base vectorielle** | stocker et chercher vite des millions d'embeddings |

### Deux façons de recommander
- **Filtrage par contenu** : « ce produit ressemble à celui que vous regardez » (description, photo)
- **Filtrage collaboratif** : « les clients qui ont acheté X ont aussi acheté Y » (comportements)
- **Démarrage à froid** : un nouveau produit n'a pas d'historique → le collaboratif ne marche pas → on s'appuie sur le contenu

Le principe se **raconte** ; les mathématiques ne sont pas évaluées.
""",
    quizz=[
        qcm("Concept", "Comment une machine trouve-t-elle que deux produits se ressemblent ?", ["Elle les transforme en nombres et compare ces nombres", "Elle lit les avis", "Elle demande au vendeur", "Elle compare les prix uniquement"], 0, ""),
        qcm("Concept", "Qu'est-ce qu'un embedding ?", ["Une représentation d'un objet (texte, image, produit) sous forme de vecteur de nombres", "Un graphique", "Une base SQL", "Un test statistique"], 0, ""),
        qcm("Concept", "Pourquoi réutiliser un modèle déjà entraîné ?", ["Il sait déjà transformer textes ou images en nombres pertinents, sans coût d'entraînement", "C'est obligatoire", "Il est toujours meilleur", "Pour éviter le RGPD"], 0, ""),
        qcm("Concept", "« Les clients qui ont acheté ce clavier ont aussi acheté cette souris » :", ["Filtrage collaboratif", "Filtrage par contenu", "Clustering", "Régression"], 0, ""),
        qcm("Concept", "« Ce carnet ressemble (description, photo) à celui que vous regardez » :", ["Filtrage par contenu", "Filtrage collaboratif", "Test t", "GridSearch"], 0, ""),
        qcm("Concept", "Qu'est-ce que le démarrage à froid ?", ["Un nouveau produit ou client sans historique : le filtrage collaboratif ne peut pas l'utiliser", "Un serveur éteint", "Un modèle non entraîné", "Un bug d'été"], 0, ""),
        qcm("Concept", "Solution au démarrage à froid d'un nouveau produit ?", ["S'appuyer sur son contenu (description, image)", "Attendre un an", "Supprimer le produit", "Le recommander à tous"], 0, ""),
        calcul("Concept", "Similarité cosinus de deux vecteurs identiques ?", 1, "Même direction = 1.", tolerance=0),
        qcm("Concept", "Le lien entre recommandation et KNN ?", ["Recommander = chercher les plus proches voisins d'un produit dans l'espace des embeddings", "Aucun", "KNN ne marche que sur des tableaux", "KNN sert au clustering"], 0, ""),
        vf("Programme", "La rétropropagation et la descente de gradient sont évaluées.", False, "Classées « inutile » : le principe se raconte."),
        qcm("Concept", "À quoi sert une base vectorielle ?", ["Stocker des embeddings et retrouver vite les plus proches", "Remplacer SQL partout", "Faire des graphiques", "Chiffrer des données"], 0, "Notion « utile »."),
        qcm("Concept", "Le RAG consiste à…", ["Retrouver des documents pertinents (par similarité) puis les donner à un modèle génératif pour répondre", "Entraîner un modèle de zéro", "Faire un test A/B", "Nettoyer des données"], 0, "Notion « utile »."),
        assoc("Concept", "Associe :", [("CNN", "Transformer une image en nombres"), ("Transformer", "Transformer un texte en nombres"),
                                       ("Similarité cosinus", "Mesurer la ressemblance de deux vecteurs"), ("Plus proches voisins", "Trouver les éléments les plus similaires")], ""),
        ordre("Présentation", "Remets dans l'ordre la description d'une solution de recommandation :",
              ["Représenter chaque produit par un embedding (modèle préentraîné)", "Mesurer la similarité entre produits", "Pour un produit vu, chercher ses plus proches voisins", "Afficher les produits recommandés", "Mesurer l'effet (clics, ventes)"], ""),
        vf("Concept", "Il faut entraîner son propre réseau de neurones pour faire de la recommandation par similarité.", False, "On réutilise un modèle existant."),
    ],
    exercices=[
        exo_python("Les plus proches voisins d'un produit",
                   "Chaque produit est décrit par un petit vecteur (déjà calculé). Crée `similarites` (matrice cosinus) et `recommandation` : le nom du produit le plus proche du **Clavier mécanique** (lui-même exclu).",
                   "import pandas as pd\nfrom sklearn.metrics.pairwise import cosine_similarity\n\nvecteurs = pd.DataFrame(\n    [[0.9, 0.1, 0.0, 0.8], [0.8, 0.2, 0.1, 0.7], [0.7, 0.0, 0.1, 0.9],\n     [0.1, 0.9, 0.2, 0.1], [0.2, 0.7, 0.3, 0.2], [0.0, 0.1, 0.9, 0.1]],\n    index=[\"Clavier mécanique\", \"Souris sans fil\", \"Écran 27 pouces\", \"Chaise de bureau\", \"Lampe LED\", \"Carnet A5\"],\n)\n\nsimilarites = \nrecommandation = ",
                   "import pandas as pd\nfrom sklearn.metrics.pairwise import cosine_similarity\n\nvecteurs = pd.DataFrame(\n    [[0.9, 0.1, 0.0, 0.8], [0.8, 0.2, 0.1, 0.7], [0.7, 0.0, 0.1, 0.9],\n     [0.1, 0.9, 0.2, 0.1], [0.2, 0.7, 0.3, 0.2], [0.0, 0.1, 0.9, 0.1]],\n    index=[\"Clavier mécanique\", \"Souris sans fil\", \"Écran 27 pouces\", \"Chaise de bureau\", \"Lampe LED\", \"Carnet A5\"],\n)\n\nsimilarites = pd.DataFrame(cosine_similarity(vecteurs), index=vecteurs.index, columns=vecteurs.index)\nproches_du_clavier = similarites[\"Clavier mécanique\"].drop(\"Clavier mécanique\")\nrecommandation = proches_du_clavier.idxmax()",
                   variables=["recommandation"],
                   indices=["cosine_similarity(vecteurs) donne une matrice ; mets-la dans un DataFrame avec les noms.", "Prends la colonne du clavier, retire-le (drop), puis idxmax()."],
                   notion="similarité cosinus, NN"),
        exo_texte("Décrire la solution au comité",
                  "La boutique veut afficher « Vous aimerez aussi » sur chaque fiche produit. Décris la solution en 5 à 7 lignes, sans mathématiques, comme dans la présentation de projet IA.",
                  "Nous proposons une recommandation par ressemblance.\n1. Chaque produit est transformé en une liste de nombres (embedding) à partir de sa description et de sa photo, grâce à un modèle déjà entraîné : nous n'entraînons rien.\n2. Deux produits proches ont des nombres proches : on mesure leur similarité (cosinus).\n3. Sur une fiche, on affiche les 4 produits les plus proches (plus proches voisins).\n4. Quand l'historique d'achats sera suffisant, on ajoutera « les clients ont aussi acheté » (filtrage collaboratif) ; les nouveaux produits restent couverts par le contenu (démarrage à froid).\n5. Succès mesuré par le taux de clic et le panier moyen (test A/B).",
                  ["Idée en une phrase : produits → nombres → plus proches", "Modèle préentraîné réutilisé", "Similarité / plus proches voisins nommés", "Contenu vs collaboratif, et démarrage à froid",
                   "Une mesure du succès"],
                  notion="présenter une solution IA"),
        exo_texte("Démarrage à froid",
                  "Un nouveau produit arrive au catalogue. Pourquoi le filtrage collaboratif ne peut pas le recommander, et que proposes-tu ?",
                  "Le filtrage collaboratif s'appuie sur les comportements (achats, clics). Un nouveau produit n'en a aucun : il n'est « proche » de rien. C'est le démarrage à froid.\nSolution : utiliser son contenu (description, catégorie, photo → embedding) pour le rapprocher des produits existants, puis basculer progressivement vers le collaboratif quand l'historique se constitue.",
                  ["Démarrage à froid nommé", "Raison : pas d'historique de comportement", "Solution par le contenu"],
                  notion="démarrage à froid"),
    ],
)

MODULE = {
    "id": "ml", "numero": 6, "titre": "Le machine learning", "icone": "🤖",
    "description": "Reconnaître la tâche, évaluer, éviter le leakage, rééquilibrer, recommander.",
    "chapitres": [ml1, ml2, ml3, ml4],
}
