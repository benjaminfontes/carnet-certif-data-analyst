from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_python
from execution import controle_contient

M, U = "a maitriser", "utile"
URL = "https://data.carnet-data.fr/boutique/"


def charger(*tables):
    lignes = ["import pandas as pd", "", f'URL = "{URL}"']
    for table in tables:
        lignes.append(f'{table} = pd.read_csv(URL + "{table}.csv")')
    return "\n".join(lignes) + "\n"


def controle_justification(execution, _corrige):
    texte = execution["espace"].get("justification", "")
    return [(isinstance(texte, str) and len(texte.strip()) >= 40,
             "une justification écrite (variable `justification`, au moins une phrase)")]


# ===========================================================================
# 3. PANDAS
# ===========================================================================

pd1 = chapitre_v2(
    "pd1", "Charger et regarder",
    "read_csv depuis une URL, puis le premier diagnostic",
    notions=[("pd.read_csv depuis une URL", M), ("describe", M), ("mean, median, std, min, max", M),
             ("head, shape, columns, dtypes, info", U), ("value_counts", U), ("nunique", U)],
    hors_programme=["open, os, pathlib, try, except", "requests, le scraping, les API, le JSON", "numpy pour lui-même"],
    fiche=f"""
### Charger
```python
import pandas as pd
URL = "{URL}"
clients = pd.read_csv(URL + "clients.csv")
```
### Regarder (étape 2 de la chaîne de nettoyage)
```python
clients.shape          # (lignes, colonnes)
clients.head()         # premières lignes
clients.columns        # noms des colonnes
clients.dtypes         # types
clients.info()         # types + valeurs non nulles
clients.describe()     # count, mean, std, min, quartiles, max (colonnes numériques)
```
### Statistiques d'une colonne
```python
clients["age"].mean(), clients["age"].median(), clients["age"].std()
clients["age"].min(), clients["age"].max()
clients["ville"].value_counts()      # effectifs par modalité
clients["ville"].nunique()           # nombre de valeurs distinctes
```
### Lire `describe()` comme un contrôle
- `count` < nombre de lignes → des manquants
- `min` négatif ou `max` démesuré → des valeurs impossibles
- moyenne ≠ médiane → valeurs extrêmes
- une colonne de nombres absente → elle est lue comme du texte
""",
    quizz=[
        qcm("Lecture", "`clients.shape` renvoie `(12, 7)`. Que signifie-t-il ?", ["12 lignes, 7 colonnes", "7 lignes, 12 colonnes", "12 manquants", "12 colonnes numériques"], 0,
            "`shape` = (lignes, colonnes)."),
        trou("Syntaxe", "Complète pour charger le fichier depuis l'URL :", ["read_csv"], "`pd.read_csv` accepte un chemin local ou une URL.",
             code='clients = pd.____(URL + "clients.csv")'),
        qcm("Concept", "Quelle commande donne le type de chaque colonne et le nombre de valeurs non nulles ?", ["info()", "describe()", "head()", "shape"], 0,
            "`info()` = carte d'identité technique."),
        qcm("Lecture", "Dans `describe()`, `count` vaut 11 pour la colonne age alors que la table a 12 lignes. Interprétation ?",
            ["Un âge est manquant", "Un âge est en double", "Un âge est négatif", "Une erreur de pandas"], 0,
            "`count` ne compte que les valeurs non nulles."),
        vf("Concept", "Par défaut, `describe()` résume aussi les colonnes texte.", False, "Seulement les numériques ; `include='all'` pour tout."),
        qcm("Lecture", "`describe()` sur age : min = −4, max = 212. Que fais-tu ?",
            ["Je note deux valeurs impossibles à traiter (et à justifier)", "Rien, ce sont des stats", "Je supprime la colonne", "Je remplace par la moyenne sans regarder"], 0,
            "describe est un détecteur d'anomalies."),
        calcul("Calcul", "Âges : 23, 27, 29, 31, 34. Que renvoie `.median()` ?", 29, "Valeur du milieu de 5 valeurs triées.", tolerance=0),
        qcm("Concept", "Moyenne des âges = 52, médiane = 34. Que suggère cet écart ?",
            ["Des valeurs extrêmes tirent la moyenne vers le haut", "Des valeurs manquantes", "Une distribution symétrique", "Une erreur de type"], 0,
            "La médiane résiste aux extrêmes (ici, un âge de 212)."),
        trou("Syntaxe", "Complète pour compter les clients par ville :", ["value_counts", "value_counts()"], "Trié du plus fréquent au moins fréquent.",
             code='clients["ville"].____()'),
        qcm("Syntaxe", "Nombre de villes différentes ?", ['clients["ville"].nunique()', 'clients["ville"].count()', 'len(clients)', 'clients["ville"].unique'], 0,
            "`nunique()` → un nombre ; `unique()` → la liste."),
        qcm("Concept", "`df['ca']` et `df[['ca']]` renvoient respectivement :", ["Une Series, un DataFrame", "Un DataFrame, une Series", "Deux Series", "Deux DataFrame"], 0,
            "Double crochet = liste de colonnes = DataFrame."),
        trou("Syntaxe", "Complète pour afficher les types de colonnes :", ["dtypes"], "Attribut, sans parenthèses.", code="clients.____"),
        assoc("Concept", "Associe :", [("shape", "Dimensions"), ("head()", "Premières lignes"), ("info()", "Types et non-nuls"), ("describe()", "Statistiques descriptives")],
              "L'étape « regarder » de la chaîne."),
        qcm("Diagnostic", "Une colonne de prix apparaît en `object`. Cause probable ?",
            ["Elle contient du texte (virgule décimale, symbole €)", "Elle est vide", "C'est normal", "Elle contient des dates"], 0,
            "Un seul « 12,50 € » suffit à rendre la colonne textuelle."),
        vf("Programme", "`try` / `except` et `os` font partie des attendus pandas de la certification.", False, "Classés « inutile »."),
    ],
    exercices=[
        exo_python("Charger et mesurer",
                   "Charge `clients` depuis l'URL, puis crée `nb_lignes` et `nb_colonnes` à partir de `shape`.",
                   charger("clients") + "\nnb_lignes = \nnb_colonnes = ",
                   charger("clients") + "\nnb_lignes = clients.shape[0]\nnb_colonnes = clients.shape[1]",
                   variables=["nb_lignes", "nb_colonnes"],
                   indices=["`shape` est un tuple (lignes, colonnes).", "On lit un tuple par position : [0], [1]."], notion="shape"),
        exo_python("Colonnes et types",
                   "Crée `colonnes` (la liste des noms de colonnes de `clients`) et `type_age` (le type de la colonne age, en texte, ex. `'int64'`).",
                   charger("clients") + "\ncolonnes = \ntype_age = ",
                   charger("clients") + "\ncolonnes = list(clients.columns)\ntype_age = str(clients[\"age\"].dtype)",
                   variables=["colonnes", "type_age"], ordre=True,
                   indices=["`clients.columns` donne les noms ; `list(...)` les transforme en liste.", "`clients['age'].dtype`, puis `str(...)`."],
                   explication="L'âge est en `float64` et non `int64` : c'est le signe qu'il contient au moins un vide (NaN est un float).",
                   notion="columns, dtypes"),
        exo_python("Lire describe",
                   "Sur `produits`, crée `prix_median` et `prix_min` (colonne prix_unitaire). Affiche aussi `produits.describe()`.",
                   charger("produits") + "\nprix_median = \nprix_min = \n",
                   charger("produits") + "\nprix_median = produits[\"prix_unitaire\"].median()\nprix_min = produits[\"prix_unitaire\"].min()\nproduits.describe()",
                   variables=["prix_median", "prix_min"],
                   indices=["`.median()` et `.min()` sur la colonne."],
                   explication="Un prix minimum négatif (−59 €) : valeur impossible, repérée dès le describe.", notion="describe, median, min"),
        exo_python("Répartition par ville",
                   "Crée `nb_villes` (nombre de villes distinctes) et `repartition` (nombre de clients par ville).",
                   charger("clients") + "\nnb_villes = \nrepartition = ",
                   charger("clients") + "\nnb_villes = clients[\"ville\"].nunique()\nrepartition = clients[\"ville\"].value_counts()",
                   variables=["nb_villes", "repartition"], indices=["nunique / value_counts."], notion="nunique, value_counts"),
        exo_python("Moyenne, médiane, écart-type",
                   "Calcule `age_moyen`, `age_median` et `age_ecart_type` des clients (données brutes, sans nettoyage). Que remarques-tu ?",
                   charger("clients") + "\nage_moyen = \nage_median = \nage_ecart_type = ",
                   charger("clients") + "\nage_moyen = clients[\"age\"].mean()\nage_median = clients[\"age\"].median()\nage_ecart_type = clients[\"age\"].std()",
                   variables=["age_moyen", "age_median", "age_ecart_type"],
                   indices=["mean, median, std."],
                   explication="Moyenne ≈ 48 ans, médiane 34 ans, écart-type ≈ 56 : l'âge de 212 ans écrase la moyenne et l'écart-type. Toujours regarder la médiane à côté.",
                   notion="mean, median, std"),
        exo_python("Combien d'annulations ?",
                   "Charge `commandes` et crée `nb_annulees` : le nombre de commandes au statut `annulée`.",
                   charger("commandes") + "\nnb_annulees = ",
                   charger("commandes") + "\nnb_annulees = commandes[\"statut\"].value_counts()[\"annulée\"]",
                   variables=["nb_annulees"],
                   indices=["value_counts() puis lire la bonne case,", "ou un masque : `(commandes['statut'] == 'annulée').sum()`."], notion="value_counts"),
    ],
)

pd2 = chapitre_v2(
    "pd2", "Manquants et doublons : compter, décider, corriger",
    "L'étape 4 est celle qui est évaluée : la décision et sa justification",
    notions=[("isna, suivi de .sum()", M), ("duplicated()", M), ("duplicated(subset=[...])", M), ("drop_duplicates()", M),
             ("dropna(subset=, how=)", M), ("fillna", M)],
    fiche="""
### Compter
```python
clients.isna().sum()                                      # manquants par colonne
clients.isna().mean() * 100                               # en %
commandes.duplicated().sum()                              # lignes 100 % identiques
commandes.duplicated(subset=["client_id", "date_commande"]).sum()   # même événement
```
### Décider, puis justifier (c'est ÇA qui est évalué)
| Situation | Décision possible | Justification type |
|---|---|---|
| Doublon d'événement | `drop_duplicates(subset=..., keep="first")` | même client, même date, même contenu : double saisie |
| Clé indispensable manquante | `dropna(subset=["client_id"])` | sans client, la commande ne peut pas être rattachée |
| Champ facultatif vide | `fillna("non renseigné")` | absence légitime (le client n'a pas donné son email) |
| Colonne vide à ~90 % | **ni supprimer ni remplir** | le vide porte une information (ex. « pas résilié ») |

Supprimer ou remplir n'a **pas de bonne réponse en soi** : ce qui compte est d'avoir dit **pourquoi**.

```python
commandes = commandes.drop_duplicates(subset=["client_id", "date_commande"], keep="first")
commandes = commandes.dropna(subset=["client_id"])           # how="any" (défaut) / how="all"
clients["email"] = clients["email"].fillna("non renseigné")
```
""",
    quizz=[
        qcm("Syntaxe", "Quelle commande compte les valeurs manquantes par colonne ?", ["df.isna().sum()", "df.count()", "df.nan()", "df.missing()"], 0,
            "isna() → True/False ; sum() compte les True."),
        vf("Piège", "`df.duplicated().sum()` = 0 garantit qu'il n'y a aucun doublon.", False,
           "Il ne détecte que les lignes 100 % identiques. Deux commandes identiques avec des numéros différents passent : utiliser `subset`."),
        trou("Syntaxe", "Complète pour chercher les doublons sur client et date :", ["subset"], "",
             code='commandes.duplicated(____=["client_id", "date_commande"]).sum()'),
        qcm("Syntaxe", "Que fait `drop_duplicates(subset=['client_id', 'date_commande'], keep='first')` ?",
            ["Garde la première occurrence de chaque couple client/date", "Supprime toutes les occurrences", "Garde la dernière", "Supprime les NaN"], 0,
            "`keep='last'` garde la dernière, `keep=False` supprime tout."),
        qcm("Syntaxe", "Comment supprimer seulement les lignes où client_id est vide ?",
            ['dropna(subset=["client_id"])', "dropna()", "fillna(0)", 'drop("client_id")'], 0,
            "Sans subset, une seule colonne vide n'importe où suffit à supprimer la ligne."),
        qcm("Syntaxe", "Que fait `dropna(how='all')` ?", ["Supprime les lignes entièrement vides", "Supprime toute ligne avec un vide", "Supprime les colonnes vides", "Remplit les vides"], 0,
            "how='any' (défaut) : au moins un vide ; how='all' : tout est vide."),
        qcm("Décision", "La colonne `jours_depuis_resiliation` est vide à 88 %. Que fais-tu ?",
            ["Je la garde telle quelle : le vide signifie « pas résilié »", "Je supprime la colonne", "Je remplis par la moyenne", "Je supprime les lignes vides"], 0,
            "Une colonne vide à ~90 % ne se supprime ni ne se remplit : le vide est une information."),
        vf("Décision", "Un vide est forcément une erreur de saisie.", False, "Ce peut être une absence légitime (pas de deuxième prénom, pas de résiliation)."),
        trou("Syntaxe", "Complète pour remplacer les emails vides par « non renseigné » :", ["fillna"], "",
             code='clients["email"] = clients["email"].____("non renseigné")'),
        qcm("Décision", "Ce qui est évalué à l'étape « décider » :", ["La justification de la décision", "Le fait de supprimer", "Le fait de remplir", "La rapidité"], 0,
            "Supprimer ou remplir n'a pas de bonne réponse en soi."),
        calcul("Calcul", "600 lignes, 30 paniers manquants. Taux de manquants en % ?", 5, "30 / 600 = 5 %."),
        qcm("Piège", "Remplacer les paniers manquants par 0 avant de calculer le panier moyen :",
            ["Fait baisser artificiellement la moyenne", "Ne change rien", "Augmente la moyenne", "Est obligatoire"], 0,
            "0 € n'est pas « inconnu ». La moyenne de pandas ignore déjà les NaN."),
        ordre("Méthode", "Remets dans l'ordre :", ["Compter les manquants et les doublons", "Comprendre leur origine", "Décider et écrire la justification", "Corriger", "Recompter pour vérifier"],
              "Compter → comprendre → décider → corriger → vérifier."),
        assoc("Décision", "Associe chaque situation à une décision défendable :",
              [("Commande saisie deux fois", "drop_duplicates sur les colonnes de l'événement"), ("Commande sans client", "dropna sur client_id"),
               ("Email non communiqué", "fillna('non renseigné')"), ("Colonne vide à 88 % qui signifie « pas résilié »", "Ne rien faire")],
              "Chaque décision s'accompagne de sa phrase de justification."),
        qcm("Syntaxe", "Taux de manquants en % par colonne :", ["df.isna().mean() * 100", "df.isna().sum() * 100", "df.count() / 100", "df.mean().isna()"], 0,
            "La moyenne de True/False = la proportion de True."),
    ],
    exercices=[
        exo_python("Compter les manquants",
                   "Crée `manquants` : le nombre de valeurs manquantes par colonne de `clients`.",
                   charger("clients") + "\nmanquants = ",
                   charger("clients") + "\nmanquants = clients.isna().sum()",
                   variables=["manquants"], indices=["isna(), puis sum()."], notion="isna().sum()"),
        exo_python("Doublons : clé ou événement ?",
                   "Sur `commandes`, crée `nb_doublons_cle` (doublons de commande_id) et `nb_doublons_evenement` (même client_id et même date_commande).",
                   charger("commandes") + "\nnb_doublons_cle = \nnb_doublons_evenement = ",
                   charger("commandes") + "\nnb_doublons_cle = commandes.duplicated(subset=[\"commande_id\"]).sum()\nnb_doublons_evenement = commandes.duplicated(subset=[\"client_id\", \"date_commande\"]).sum()",
                   variables=["nb_doublons_cle", "nb_doublons_evenement"],
                   indices=["duplicated(subset=[...]).sum()", "Pour l'événement : deux colonnes dans subset."],
                   explication="0 doublon de clé, mais 1 doublon d'événement : un doublon n'est pas toujours une clé répétée.", notion="duplicated(subset)"),
        exo_python("Supprimer le doublon",
                   "Crée `commandes_sans_doublon` en gardant la **première** occurrence de chaque couple client/date, et `nb_supprimees`.",
                   charger("commandes") + "\ncommandes_sans_doublon = \nnb_supprimees = len(commandes) - len(commandes_sans_doublon)",
                   charger("commandes") + "\ncommandes_sans_doublon = commandes.drop_duplicates(subset=[\"client_id\", \"date_commande\"], keep=\"first\")\nnb_supprimees = len(commandes) - len(commandes_sans_doublon)",
                   variables=["commandes_sans_doublon", "nb_supprimees"], indices=["drop_duplicates avec subset et keep."], notion="drop_duplicates"),
        exo_python("Commandes sans client",
                   "Crée `commandes_rattachees` : les commandes dont le client_id est renseigné (supprime uniquement selon cette colonne).",
                   charger("commandes") + "\ncommandes_rattachees = ",
                   charger("commandes") + "\ncommandes_rattachees = commandes.dropna(subset=[\"client_id\"])",
                   variables=["commandes_rattachees"], indices=["dropna avec subset."], notion="dropna(subset=)"),
        exo_python("Remplir un champ facultatif",
                   "Dans `clients`, remplace les emails vides par `\"non renseigné\"` (sans toucher aux autres colonnes) et crée `nb_non_renseignes`.",
                   charger("clients") + "\n\nnb_non_renseignes = (clients[\"email\"] == \"non renseigné\").sum()",
                   charger("clients") + "\nclients[\"email\"] = clients[\"email\"].fillna(\"non renseigné\")\nnb_non_renseignes = (clients[\"email\"] == \"non renseigné\").sum()",
                   variables=["clients", "nb_non_renseignes"],
                   indices=["fillna sur la seule colonne email, réaffectée à elle-même."],
                   explication="L'âge manquant n'est pas rempli : inventer un âge fausserait les statistiques.", notion="fillna"),
        exo_python("Décider et justifier",
                   "Sur `abonnes` : crée `taux_manquants` (% de manquants par colonne, arrondi à 1 décimale). Puis écris dans `justification` ta décision pour `panier_moyen` et pour `jours_depuis_resiliation`.",
                   charger("abonnes") + "\ntaux_manquants = \n\njustification = \"\"\"\n\n\"\"\"",
                   charger("abonnes") + "\ntaux_manquants = (abonnes.isna().mean() * 100).round(1)\n\njustification = \"\"\"\npanier_moyen : 5 % de vides, sans lien apparent avec le désabonnement.\nJe garde les lignes et je laisse les NaN (pandas les ignore) ; en ML, je les imputerai par la médiane\ncalculée sur l'entraînement.\njours_depuis_resiliation : 88 % de vides = clients non résiliés. Le vide est une information :\nje ne supprime pas et je ne remplis pas la colonne.\n\"\"\"",
                   variables=["taux_manquants"], controle=controle_justification,
                   indices=["isna().mean() * 100, puis .round(1).", "Pour chaque colonne : quelle part de vides ? Que signifie un vide ici ?"],
                   explication="Il n'y a pas une seule bonne décision ; il faut une décision **cohérente avec le sens du vide**, écrite.",
                   notion="décider et justifier"),
    ],
)

pd3 = chapitre_v2(
    "pd3", "Types, dates et filtres",
    "astype, to_datetime, masques booléens, loc / iloc",
    notions=[("masque booléen, df[df.col > 0]", M), ("loc, iloc", M), ("astype", U), ("pd.to_datetime", U),
             (".dt.year, .dt.month", U), ("query, isin, between", U), ("sort_values, nlargest", U)],
    hors_programme=["str.contains, les expressions régulières"],
    fiche="""
### Types et dates
```python
commandes["date_commande"] = pd.to_datetime(commandes["date_commande"])
commandes["annee"] = commandes["date_commande"].dt.year
commandes["mois"] = commandes["date_commande"].dt.month
commandes["client_id"] = commandes["client_id"].astype("Int64")   # entier qui accepte les vides
```
### Filtrer
```python
produits[produits["prix_unitaire"] > 50]                          # masque booléen
clients.loc[clients["ville"] == "Lyon", ["nom", "prenom"]]        # loc : condition + colonnes
commandes.iloc[:3]                                                # iloc : positions
clients[(clients["ville"] == "Lyon") & (clients["age"] > 30)]     # & | ~ et des parenthèses
clients[clients["ville"].isin(["Lyon", "Paris"])]
clients[clients["age"].between(0, 120)]                          # bornes incluses
clients.query("age > 30 and ville == 'Lyon'")
```
### Trier
```python
produits.sort_values("prix_unitaire", ascending=False)
produits.nlargest(3, "prix_unitaire")
```
""",
    quizz=[
        qcm("Syntaxe", "Quelle ligne garde les produits à plus de 50 € ?", ['produits[produits["prix_unitaire"] > 50]', 'produits["prix_unitaire" > 50]', 'produits.filter(> 50)', 'produits.loc[50]'], 0,
            "Le masque booléen est le filtre de base."),
        qcm("Concept", "Différence entre loc et iloc ?", ["loc : étiquettes et conditions ; iloc : positions", "Aucune", "iloc : conditions ; loc : positions", "loc ne marche que sur les colonnes"], 0,
            "`iloc[0:3]` = 3 premières lignes ; `loc[condition, colonnes]`."),
        calcul("Prédire la sortie", "Combien de lignes renvoie `commandes.iloc[0:3]` ?", 3, "Positions 0, 1, 2 (fin exclue).", tolerance=0),
        trou("Syntaxe", "Complète l'opérateur ET entre deux conditions pandas :", ["&"], "& (et), | (ou), ~ (non), avec des parenthèses.",
             code='clients[(clients["ville"] == "Lyon") ____ (clients["age"] > 30)]'),
        qcm("Débogage", "`clients[clients['ville'] == 'Lyon' & clients['age'] > 30]` plante. Pourquoi ?",
            ["Il manque les parenthèses autour de chaque condition", "Il faut and", "loc est obligatoire", "age est un texte"], 0,
            "& est prioritaire sur == et > : chaque condition entre parenthèses."),
        vf("Syntaxe", "`clients['age'].between(0, 120)` inclut 0 et 120.", True, "Bornes incluses par défaut."),
        trou("Syntaxe", "Complète pour garder Lyon et Paris :", ["isin"], "", code='clients[clients["ville"].____(["Lyon", "Paris"])]'),
        trou("Syntaxe", "Complète pour convertir en date :", ["to_datetime"], "", code='commandes["date_commande"] = pd.____(commandes["date_commande"])'),
        trou("Syntaxe", "Complète pour extraire l'année :", ["year"], "`.dt` donne accès à year, month, day…", code='commandes["annee"] = commandes["date_commande"].dt.____'),
        qcm("Débogage", "`commandes['date_commande'].dt.month` plante : « Can only use .dt accessor with datetimelike values ». Correction ?",
            ["Convertir d'abord avec pd.to_datetime", "Utiliser .str.month", "Utiliser astype(int)", "Supprimer la colonne"], 0,
            "Après read_csv, les dates sont du texte."),
        qcm("Syntaxe", "Les 3 produits les plus chers :", ['produits.nlargest(3, "prix_unitaire")', 'produits.max(3)', 'produits.head(3)', 'produits.top(3)'], 0,
            "= sort_values(..., ascending=False).head(3)."),
        qcm("Syntaxe", "Équivalent de `clients[clients['age'] > 30]` avec query :", ['clients.query("age > 30")', 'clients.query(age > 30)', 'clients.where("age > 30")', 'clients.filter("age > 30")'], 0,
            "La condition s'écrit dans une chaîne."),
        qcm("Concept", "Pourquoi `client_id` est-il en float64 après read_csv ?", ["Il contient un vide : NaN est un float", "C'est un identifiant", "pandas transforme tout en float", "Une erreur du fichier"], 0,
            "`astype('Int64')` (I majuscule) donne des entiers qui acceptent les vides."),
        assoc("Syntaxe", "Associe :", [("isin", "Une liste de valeurs"), ("between", "Une plage de valeurs"), ("~", "Inverser un filtre"), ("iloc", "Sélection par position")],
              "Les outils de filtre."),
        vf("Programme", "`str.contains` et les expressions régulières sont attendus en pandas.", False, "Classés « inutile » par le référentiel."),
    ],
    exercices=[
        exo_python("Commandes de mars",
                   "Convertis `date_commande` en date, crée la colonne `mois`, puis `nb_commandes_mars` (mois = 3).",
                   charger("commandes") + "\n\nnb_commandes_mars = ",
                   charger("commandes") + "\ncommandes[\"date_commande\"] = pd.to_datetime(commandes[\"date_commande\"])\ncommandes[\"mois\"] = commandes[\"date_commande\"].dt.month\nnb_commandes_mars = (commandes[\"mois\"] == 3).sum()",
                   variables=["nb_commandes_mars"], indices=["to_datetime, puis .dt.month.", "Un masque `== 3` puis `.sum()`."], notion="to_datetime, dt.month"),
        exo_python("Masque booléen",
                   "Crée `produits_chers` : les produits dont le prix dépasse 50 €.",
                   charger("produits") + "\nproduits_chers = ",
                   charger("produits") + "\nproduits_chers = produits[produits[\"prix_unitaire\"] > 50]",
                   variables=["produits_chers"], indices=["df[df['colonne'] > valeur]."], notion="masque booléen"),
        exo_python("loc : lignes et colonnes",
                   "Crée `lyonnais` : `nom` et `prenom` des clients de Lyon, avec `loc`.",
                   charger("clients") + "\nlyonnais = ",
                   charger("clients") + "\nlyonnais = clients.loc[clients[\"ville\"] == \"Lyon\", [\"nom\", \"prenom\"]]",
                   variables=["lyonnais"], controle=controle_contient(".loc"), indices=["loc[condition, liste_de_colonnes]."], notion="loc"),
        exo_python("iloc : par position",
                   "Crée `trois_premieres` (3 premières commandes) et `derniere` (la dernière ligne, en DataFrame d'une ligne) avec `iloc`.",
                   charger("commandes") + "\ntrois_premieres = \nderniere = ",
                   charger("commandes") + "\ntrois_premieres = commandes.iloc[:3]\nderniere = commandes.iloc[[-1]]",
                   variables=["trois_premieres", "derniere"], indices=["iloc[:3]", "Position −1 ; double crochet pour garder un DataFrame."], notion="iloc"),
        exo_python("isin et between",
                   "Crée `ages_plausibles` (clients d'âge entre 0 et 120 inclus) et `clients_sud` (clients de Marseille ou Bordeaux).",
                   charger("clients") + "\nages_plausibles = \nclients_sud = ",
                   charger("clients") + "\nages_plausibles = clients[clients[\"age\"].between(0, 120)]\nclients_sud = clients[clients[\"ville\"].isin([\"Marseille\", \"Bordeaux\"])]",
                   variables=["ages_plausibles", "clients_sud"], indices=["between(0, 120)", "isin([...])"],
                   explication="9 clients plausibles : 212, −4 et l'âge vide sont exclus (NaN n'est jamais « entre » deux bornes).", notion="isin, between"),
        exo_python("Top 3 des prix",
                   "Crée `top3` : `nom_produit` et `prix_unitaire` des 3 produits les plus chers, du plus cher au moins cher.",
                   charger("produits") + "\ntop3 = ",
                   charger("produits") + "\ntop3 = produits.nlargest(3, \"prix_unitaire\")[[\"nom_produit\", \"prix_unitaire\"]]",
                   variables=["top3"], ordre=True, indices=["nlargest(n, colonne), ou sort_values + head.", "Puis double crochet pour les colonnes."], notion="nlargest"),
    ],
)

pd4 = chapitre_v2(
    "pd4", "Joindre et agréger",
    "merge, groupby, agg, pivot_table, crosstab",
    notions=[("pd.merge(on=, how=)", M), ("groupby, puis sum, mean, count", M), ("left_on, right_on, suffixes", U),
             ("groupby sur plusieurs colonnes", U), ("groupby(...).size()", U), ("agg avec plusieurs fonctions", U),
             ("pivot_table", U), ("crosstab", U), ("reset_index", U)],
    hors_programme=["pd.concat, df.join", "melt, stack, unstack", "sqlite3, du SQL exécuté en Python"],
    fiche="""
### Joindre
```python
lignes_detail = pd.merge(lignes_commande, produits, on="produit_id", how="left")
commandes_clients = pd.merge(commandes, clients, on="client_id", how="inner")
pd.merge(a, b, left_on="id_client", right_on="client_id", suffixes=("_cmd", "_cli"))
```
`how` : `inner` (correspondances) · `left` (toute la gauche). **Compter les lignes avant / après.**

### Agréger
```python
lignes_detail["montant"] = lignes_detail["quantite"] * lignes_detail["prix_unitaire"]
lignes_detail.groupby("categorie")["montant"].sum()
commandes_clients.groupby(["ville", "statut"]).size().reset_index(name="nb")
synthese = (detail.groupby("client_id")
                  .agg(nb_commandes=("commande_id", "nunique"), quantite=("quantite", "sum"))
                  .reset_index())
```
### Tableaux croisés
```python
pd.pivot_table(df, values="montant", index="categorie", columns="statut", aggfunc="sum", fill_value=0)
pd.crosstab(commandes_clients["ville"], commandes_clients["statut"])   # comptages croisés
```
""",
    quizz=[
        qcm("Concept", "`pd.merge(commandes, clients, on='client_id', how='inner')` garde :", ["Les commandes dont le client existe", "Toutes les commandes", "Tous les clients", "Les commandes empilées sous les clients"], 0,
            "Comme un INNER JOIN SQL."),
        trou("Syntaxe", "Complète pour garder toutes les lignes de commande, même si le produit est inconnu :", ["left", "'left'"], "",
             code='pd.merge(lignes_commande, produits, on="produit_id", how="____")'),
        qcm("Syntaxe", "La clé s'appelle `id_client` à gauche et `client_id` à droite :", ['left_on="id_client", right_on="client_id"', 'on=["id_client", "client_id"]', 'key="client_id"', "Impossible"], 0,
            "left_on / right_on, notion « utile »."),
        vf("Piège", "Après un merge, le nombre de lignes peut augmenter.", True, "Si la clé est répétée dans la table de droite, les lignes se multiplient."),
        qcm("Lecture", "Après un merge tu vois `nom_x` et `nom_y`. Pourquoi ?", ["Les deux tables ont une colonne `nom` qui n'est pas la clé", "Erreur", "Clé dupliquée", "how='outer'"], 0,
            "`suffixes=('_client', '_produit')` pour des noms clairs."),
        trou("Syntaxe", "Complète pour le CA par catégorie :", ["groupby"], "", code='lignes_detail.____("categorie")["montant"].sum()'),
        qcm("Syntaxe", "Que renvoie `groupby(['ville', 'statut']).size()` ?", ["Le nombre de lignes par couple ville/statut", "La taille du DataFrame", "La somme", "Les valeurs uniques"], 0,
            "`size()` compte les lignes du groupe (NaN compris), `count()` les valeurs non nulles par colonne."),
        trou("Syntaxe", "Complète pour remettre la clé de groupe en colonne :", ["reset_index", "reset_index()"], "", code='ca = df.groupby("categorie")["montant"].sum().____()'),
        qcm("Syntaxe", "Plusieurs statistiques nommées par client :", ['agg(nb=("commande_id", "nunique"), quantite=("quantite", "sum"))', 'sum().mean()', 'apply(["sum", "count"])', 'describe(["sum"])'], 0,
            "Agrégations nommées : colonnes propres directement."),
        qcm("Concept", "`count` vs `nunique` sur commande_id après jointure avec les lignes :", ["count compte les lignes, nunique les commandes distinctes", "Identiques", "nunique compte les NaN", "count compte les valeurs distinctes"], 0,
            "Une commande à 2 lignes compte 2 avec count, 1 avec nunique."),
        qcm("Syntaxe", "Tableau des effectifs ville × statut :", ['pd.crosstab(df["ville"], df["statut"])', 'df.groupby("ville").sum()', 'pd.merge(ville, statut)', 'df.value_counts("statut")'], 0,
            "crosstab = comptages croisés ; pivot_table = agrégations croisées."),
        trou("Syntaxe", "Complète pour remplacer les cases vides du pivot_table par 0 :", ["fill_value=0", "fill_value = 0"], "",
             code='pd.pivot_table(df, values="montant", index="categorie", columns="statut", aggfunc="sum", ____)'),
        calcul("Prédire la sortie", "commandes : 20 lignes ; 2 ont un client inconnu ou vide. Lignes après merge inner avec clients ?", 18, "", tolerance=0),
        vf("Programme", "pd.concat et melt sont attendus.", False, "Classés « inutile »."),
        assoc("Concept", "Associe :", [("merge", "Rapprocher deux tables par une clé"), ("groupby", "Résumer par catégorie"),
                                       ("pivot_table", "Tableau croisé d'agrégats"), ("crosstab", "Tableau croisé de comptages")],
              "Quatre outils du chapitre."),
    ],
    exercices=[
        exo_python("Lignes enrichies",
                   "Joins `lignes_commande` et `produits` (garde toutes les lignes) dans `lignes_detail`, ajoute `montant` = quantité × prix, puis `ca_total`.",
                   charger("lignes_commande", "produits") + "\nlignes_detail = \n\nca_total = ",
                   charger("lignes_commande", "produits") + "\nlignes_detail = pd.merge(lignes_commande, produits, on=\"produit_id\", how=\"left\")\nlignes_detail[\"montant\"] = lignes_detail[\"quantite\"] * lignes_detail[\"prix_unitaire\"]\nca_total = lignes_detail[\"montant\"].sum()",
                   variables=["lignes_detail", "ca_total"], indices=["merge on='produit_id', how='left'.", "Calcul vectorisé de colonne."], notion="merge"),
        exo_python("CA par catégorie",
                   "À partir de `lignes_detail`, crée `ca_par_categorie` (somme des montants par catégorie), trié décroissant.",
                   charger("lignes_commande", "produits") + "lignes_detail = pd.merge(lignes_commande, produits, on=\"produit_id\", how=\"left\")\nlignes_detail[\"montant\"] = lignes_detail[\"quantite\"] * lignes_detail[\"prix_unitaire\"]\n\nca_par_categorie = ",
                   charger("lignes_commande", "produits") + "lignes_detail = pd.merge(lignes_commande, produits, on=\"produit_id\", how=\"left\")\nlignes_detail[\"montant\"] = lignes_detail[\"quantite\"] * lignes_detail[\"prix_unitaire\"]\n\nca_par_categorie = lignes_detail.groupby(\"categorie\")[\"montant\"].sum().sort_values(ascending=False)",
                   variables=["ca_par_categorie"], ordre=True, indices=["groupby → ['montant'] → sum → sort_values."], notion="groupby"),
        exo_python("Combien de commandes perdues ?",
                   "Fais un merge **inner** entre commandes et clients dans `commandes_clients`, puis crée `nb_perdues` (commandes perdues par la jointure).",
                   charger("commandes", "clients") + "\ncommandes_clients = \nnb_perdues = ",
                   charger("commandes", "clients") + "\ncommandes_clients = pd.merge(commandes, clients, on=\"client_id\", how=\"inner\")\nnb_perdues = len(commandes) - len(commandes_clients)",
                   variables=["commandes_clients", "nb_perdues"], indices=["Compare len() avant et après."],
                   explication="2 commandes perdues : client 99 inconnu et client vide. Un contrôle à faire après chaque jointure.", notion="merge inner, contrôle"),
        exo_python("Ville × statut",
                   "Crée `nb_par_ville_statut` : le nombre de commandes par ville et par statut, sous forme de DataFrame (colonnes ville, statut, nb).",
                   charger("commandes", "clients") + "commandes_clients = pd.merge(commandes, clients, on=\"client_id\", how=\"inner\")\n\nnb_par_ville_statut = ",
                   charger("commandes", "clients") + "commandes_clients = pd.merge(commandes, clients, on=\"client_id\", how=\"inner\")\n\nnb_par_ville_statut = commandes_clients.groupby([\"ville\", \"statut\"]).size().reset_index(name=\"nb\")",
                   variables=["nb_par_ville_statut"], indices=["groupby sur une liste de deux colonnes.", "size(), puis reset_index(name='nb')."], notion="groupby multi, size"),
        exo_python("Synthèse par client",
                   "Joins lignes et commandes, puis crée `synthese` par client_id : `nb_commandes` (commandes distinctes) et `quantite` (quantité totale).",
                   charger("lignes_commande", "commandes") + "\ndetail = \nsynthese = ",
                   charger("lignes_commande", "commandes") + "\ndetail = pd.merge(lignes_commande, commandes, on=\"commande_id\", how=\"inner\")\nsynthese = (\n    detail.groupby(\"client_id\")\n    .agg(nb_commandes=(\"commande_id\", \"nunique\"), quantite=(\"quantite\", \"sum\"))\n    .reset_index()\n)",
                   variables=["synthese"], indices=["merge sur commande_id.", "agg(nom=(colonne, fonction)) ; nunique pour les commandes."], notion="agg, nunique"),
        exo_python("Tableau croisé",
                   "Crée `tableau` : le nombre de commandes par ville (lignes) et par statut (colonnes) avec `pd.crosstab`.",
                   charger("commandes", "clients") + "commandes_clients = pd.merge(commandes, clients, on=\"client_id\", how=\"inner\")\n\ntableau = ",
                   charger("commandes", "clients") + "commandes_clients = pd.merge(commandes, clients, on=\"client_id\", how=\"inner\")\n\ntableau = pd.crosstab(commandes_clients[\"ville\"], commandes_clients[\"statut\"])",
                   variables=["tableau"], indices=["pd.crosstab(colonne_lignes, colonne_colonnes)."], notion="crosstab"),
    ],
)

pd5 = chapitre_v2(
    "pd5", "Valeurs aberrantes et chaîne de nettoyage complète",
    "Les 9 étapes dans l'ordre, du chargement au graphique",
    notions=[("la chaîne de nettoyage dans l'ordre", M), ("describe", M), ("quantile, l'écart interquartile", U),
             ("pd.cut", U), ("apply, map, lambda", U), ("corr", U), ("df.plot", U)],
    hors_programme=["la programmation orientée objet", "numpy pour lui-même"],
    fiche="""
### La chaîne, dans l'ordre (à connaître par cœur)
1. charger · 2. regarder (shape, info, head) · 3. compter doublons et manquants · **4. décider et justifier** · 5. corriger · 6. joindre · 7. describe · 8. traiter les valeurs aberrantes · 9. agréger et visualiser

### Valeurs aberrantes : la règle de l'écart interquartile
```python
q1 = clients["age"].quantile(0.25)
q3 = clients["age"].quantile(0.75)
iqr = q3 - q1
borne_basse, borne_haute = q1 - 1.5 * iqr, q3 + 1.5 * iqr
aberrants = clients[(clients["age"] < borne_basse) | (clients["age"] > borne_haute)]
```
Regarder **toute** la distribution : une colonne peut contenir plusieurs anomalies de natures différentes (un âge négatif = saisie impossible ; un âge de 95 ans = rare mais possible).

```python
clients.loc[~clients["age"].between(0, 120), "age"] = np.nan   # impossible -> inconnu
```
### Transformer
```python
clients["tranche"] = pd.cut(clients["age"], bins=[0, 30, 45, 120], labels=["≤ 30", "31-45", "> 45"])
commandes["livree"] = commandes["statut"].map({"livrée": 1, "annulée": 0})
produits["prix_ttc"] = produits["prix_unitaire"].apply(lambda prix: round(prix * 1.2, 2))
```
""",
    quizz=[
        ordre("Méthode", "Remets la chaîne de nettoyage dans l'ordre :",
              ["Charger", "Regarder (shape, info, head)", "Compter doublons et manquants", "Décider et justifier", "Corriger", "Joindre", "describe", "Traiter les aberrantes", "Agréger et visualiser"],
              "L'enchaînement à connaître par cœur (référentiel, section 3)."),
        qcm("Méthode", "Quelle étape de la chaîne est évaluée en priorité ?", ["Décider et justifier", "Charger", "Visualiser", "Joindre"], 0,
            "Supprimer ou remplir n'a pas de bonne réponse en soi ; dire pourquoi, si."),
        calcul("Calcul", "Q1 = 28, Q3 = 46. Que vaut l'écart interquartile ?", 18, "Q3 − Q1.", tolerance=0),
        calcul("Calcul", "Q1 = 28, Q3 = 46. Borne haute des valeurs aberrantes (règle 1,5 × IQR) ?", 73, "46 + 1,5 × 18 = 73."),
        trou("Syntaxe", "Complète pour le premier quartile :", ["quantile"], "", code='q1 = clients["age"].____(0.25)'),
        vf("Concept", "Une valeur aberrante statistiquement est forcément une erreur à supprimer.", False,
           "Rare ne veut pas dire faux. Un âge de 212 est impossible ; un âge de 95 est possible."),
        qcm("Concept", "Pourquoi regarder toute la distribution et pas seulement le max ?",
            ["Une colonne peut contenir plusieurs anomalies de natures différentes", "Pour aller plus vite", "Le max est toujours faux", "describe ne donne pas le max"], 0,
            "Ex. : un âge négatif ET un âge à 212."),
        qcm("Syntaxe", "Que fait `pd.cut(age, bins=[0, 30, 45, 120])` ?", ["Découpe les âges en tranches", "Supprime les âges", "Trie", "Calcule les quartiles"], 0,
            "Binning : transforme une variable continue en catégories."),
        qcm("Syntaxe", "Remplacer « livrée » par 1 et « annulée » par 0 :", ['commandes["statut"].map({"livrée": 1, "annulée": 0})', 'commandes["statut"].replace(1, 0)', 'commandes.cut("statut")', 'commandes["statut"].astype(int)'], 0,
            "`map` applique un dictionnaire de correspondance."),
        qcm("Syntaxe", "Que fait `.apply(lambda prix: round(prix * 1.2, 2))` ?", ["Applique le calcul TTC à chaque valeur", "Trie les prix", "Filtre les prix", "Renvoie un seul nombre"], 0,
            "lambda = petite fonction anonyme. Ici `round(df['prix'] * 1.2, 2)` vectorisé ferait pareil."),
        qcm("Décision", "Âge = 212. Décision la plus défendable ?", ["Le remplacer par NaN (inconnu) et l'écrire", "Le remplacer par 21", "Supprimer le client", "Le garder"], 0,
            "On ne devine pas l'âge réel ; on ne perd pas le client et ses commandes pour autant."),
        qcm("Syntaxe", "Corrélation entre deux colonnes :", ['df["a"].corr(df["b"])', 'df.correlation("a", "b")', 'corr(a, b)', 'df["a"].cov()'], 0, "Notion « utile »."),
        qcm("Syntaxe", "Graphique rapide depuis une Series :", ['serie.plot(kind="bar")', 'plt.serie()', 'serie.chart()', 'serie.bar_label()'], 0, "df.plot, notion « utile »."),
        assoc("Méthode", "Associe chaque étape à une commande :", [("Regarder", "info()"), ("Compter", "isna().sum()"), ("Corriger", "drop_duplicates()"), ("Agréger", "groupby().sum()")],
              "Une commande type par étape."),
        vf("Méthode", "On peut traiter les valeurs aberrantes avant de compter les doublons.", False,
           "L'ordre a une logique : un doublon fausse les quartiles, une jointure peut révéler de nouvelles anomalies."),
    ],
    exercices=[
        exo_python("La règle de l'IQR",
                   "Sur l'âge des clients : calcule `q1`, `q3`, `iqr`, `borne_basse`, `borne_haute`, puis `ids_aberrants` (liste des client_id hors bornes).",
                   charger("clients") + "\nq1 = \nq3 = \niqr = \nborne_basse = \nborne_haute = \nids_aberrants = ",
                   charger("clients") + "\nq1 = clients[\"age\"].quantile(0.25)\nq3 = clients[\"age\"].quantile(0.75)\niqr = q3 - q1\nborne_basse = q1 - 1.5 * iqr\nborne_haute = q3 + 1.5 * iqr\naberrants = clients[(clients[\"age\"] < borne_basse) | (clients[\"age\"] > borne_haute)]\nids_aberrants = list(aberrants[\"client_id\"])",
                   variables=["q1", "q3", "iqr", "borne_basse", "borne_haute", "ids_aberrants"],
                   indices=["quantile(0.25) / quantile(0.75).", "Masque avec | (ou), chaque condition entre parenthèses.", "list(df['client_id'])."],
                   explication="Bornes 5,5 et 65,5 : les clients 4 (212 ans) et 8 (−4 ans) sortent. Mais la règle ne distingue pas l'impossible du rare : un client de 70 ans serait aussi signalé alors qu'il est plausible. D'où : regarder toute la distribution et décider au cas par cas.",
                   notion="quantile, IQR"),
        exo_python("Impossible → inconnu",
                   "Dans `clients`, remplace par NaN les âges hors de [0 ; 120], puis crée `nb_ages_inconnus`.",
                   "import numpy as np\n" + charger("clients") + "\n\nnb_ages_inconnus = clients[\"age\"].isna().sum()",
                   "import numpy as np\n" + charger("clients") + "\nclients.loc[~clients[\"age\"].between(0, 120), \"age\"] = np.nan\nnb_ages_inconnus = clients[\"age\"].isna().sum()",
                   variables=["clients", "nb_ages_inconnus"],
                   indices=["Masque : ~clients['age'].between(0, 120).", "clients.loc[masque, 'age'] = np.nan."],
                   explication="3 âges inconnus : le vide d'origine + 212 + −4. Le client et ses commandes restent dans l'analyse.", notion="traiter les aberrantes"),
        exo_python("Tranches d'âge",
                   "Après avoir neutralisé les âges impossibles, crée `clients['tranche']` avec `pd.cut` (bins 0, 30, 45, 120 ; labels `≤ 30`, `31-45`, `> 45`) et `repartition` (effectif par tranche).",
                   "import numpy as np\n" + charger("clients") + "clients.loc[~clients[\"age\"].between(0, 120), \"age\"] = np.nan\n\n\nrepartition = ",
                   "import numpy as np\n" + charger("clients") + "clients.loc[~clients[\"age\"].between(0, 120), \"age\"] = np.nan\n\nclients[\"tranche\"] = pd.cut(clients[\"age\"], bins=[0, 30, 45, 120], labels=[\"≤ 30\", \"31-45\", \"> 45\"])\nrepartition = clients[\"tranche\"].value_counts()",
                   variables=["repartition"], indices=["pd.cut(colonne, bins=[...], labels=[...]).", "value_counts()."], notion="pd.cut"),
        exo_python("map et apply",
                   "Crée `commandes['livree']` (1 si livrée, 0 sinon) avec `map`, `nb_livrees`, et `produits['prix_ttc']` (prix × 1,2 arrondi à 2 décimales) avec `apply`.",
                   charger("commandes", "produits") + "\n\nnb_livrees = \n",
                   charger("commandes", "produits") + "\ncommandes[\"livree\"] = commandes[\"statut\"].map({\"livrée\": 1, \"annulée\": 0})\nnb_livrees = commandes[\"livree\"].sum()\nproduits[\"prix_ttc\"] = produits[\"prix_unitaire\"].apply(lambda prix: round(prix * 1.2, 2))",
                   variables=["nb_livrees", "produits"], controle=controle_contient(".map(", ".apply("),
                   indices=["map({ancienne: nouvelle, ...}).", "apply(lambda prix: ...)."], notion="map, apply, lambda"),
        exo_python("La chaîne complète",
                   "De bout en bout : charge les 3 tables ; supprime le doublon d'événement (client + date) ; garde les commandes livrées ; joins lignes, commandes et produits ; exclus quantités ≤ 0 et prix ≤ 0 ; crée `ca_par_categorie` trié décroissant.",
                   charger("commandes", "lignes_commande", "produits") + "\n# 3-5. doublons et corrections\n\n# 6. joindre\n\n# 8. valeurs impossibles\n\n# 9. agréger\nca_par_categorie = ",
                   charger("commandes", "lignes_commande", "produits") + "\n# 3-5. doublons et corrections\ncommandes = commandes.drop_duplicates(subset=[\"client_id\", \"date_commande\"], keep=\"first\")\ncommandes = commandes[commandes[\"statut\"] == \"livrée\"]\n\n# 6. joindre\ndetail = pd.merge(lignes_commande, commandes, on=\"commande_id\", how=\"inner\")\ndetail = pd.merge(detail, produits, on=\"produit_id\", how=\"left\")\n\n# 8. valeurs impossibles\ndetail = detail[(detail[\"quantite\"] > 0) & (detail[\"prix_unitaire\"] > 0)]\n\n# 9. agréger\ndetail[\"montant\"] = detail[\"quantite\"] * detail[\"prix_unitaire\"]\nca_par_categorie = detail.groupby(\"categorie\")[\"montant\"].sum().sort_values(ascending=False)",
                   variables=["ca_par_categorie"], ordre=True,
                   indices=["drop_duplicates(subset=[...]).", "Filtre statut == 'livrée'.", "inner avec commandes (pour ne garder que les livrées), left avec produits.",
                            "Masque (quantite > 0) & (prix_unitaire > 0), puis groupby."],
                   explication="Informatique 1 497 €, Mobilier 423 €, Papeterie 171,50 €. Compare au CA « brut » de l'exercice merge : l'écart vient des anomalies retirées.",
                   notion="chaîne complète"),
        exo_python("Corrélation",
                   "Sur `magasins`, crée `correlation_surface_ca` (corrélation entre surface_m2 et ca_k, arrondie à 2 décimales).",
                   charger("magasins") + "\ncorrelation_surface_ca = ",
                   charger("magasins") + "\ncorrelation_surface_ca = round(magasins[\"surface_m2\"].corr(magasins[\"ca_k\"]), 2)",
                   variables=["correlation_surface_ca"], indices=["serie_a.corr(serie_b), puis round(..., 2)."], notion="corr"),
    ],
)

MODULE = {
    "id": "pandas", "numero": 3, "titre": "pandas", "icone": "🐼",
    "description": "Charger, regarder, compter, décider, corriger, joindre, agréger.",
    "chapitres": [pd1, pd2, pd3, pd4, pd5],
}
