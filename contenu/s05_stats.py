from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_python, exo_texte
from execution import controle_contient

M, U = "a maitriser", "utile"
URL = "https://data.carnet-data.fr/boutique/"

st1 = chapitre_v2(
    "st1", "Décrire une distribution",
    "Moyenne, médiane, mode, écart-type, quartiles, loi normale",
    notions=[("la moyenne, la médiane, le mode", M), ("l'écart-type", M), ("les quartiles, l'écart interquartile", M),
             ("la distribution normale", M), ("la variance, l'étendue", U)],
    hors_programme=["l'intervalle de confiance"],
    fiche="""
### Les définitions à savoir **redire** (elles se confondent facilement)
| Notion | Définition |
|---|---|
| **Moyenne** | somme des valeurs divisée par leur nombre ; sensible aux valeurs extrêmes |
| **Médiane** | valeur qui partage la série triée en deux moitiés égales ; robuste |
| **Mode** | valeur (ou modalité) la plus fréquente ; seule utilisable pour une variable qualitative |
| **Écart-type** | dispersion moyenne des valeurs autour de la moyenne, dans l'unité des données |
| **Variance** | carré de l'écart-type |
| **Étendue** | max − min |
| **Quartiles** | Q1 (25 %), Q2 = médiane, Q3 (75 %) ; **IQR = Q3 − Q1** = dispersion de la moitié centrale |

### La distribution normale (courbe en cloche)
- Symétrique : moyenne = médiane = mode
- ~**68 %** des valeurs à ± 1 écart-type de la moyenne, ~**95 %** à ± 2 écarts-types, ~99,7 % à ± 3
- Hypothèse du test de Student (raisonnable dès ~30 observations par groupe)

```python
serie.mean(), serie.median(), serie.mode()[0]
serie.std(), serie.var(), serie.max() - serie.min()
serie.quantile([0.25, 0.5, 0.75])
```
""",
    quizz=[
        qcm("Définition", "La médiane est…", ["La valeur qui partage la série triée en deux moitiés égales", "La valeur la plus fréquente", "La somme divisée par le nombre", "L'écart entre max et min"], 0, ""),
        qcm("Définition", "Le mode est…", ["La valeur la plus fréquente", "La valeur centrale", "La moyenne des extrêmes", "La dispersion"], 0, "Seul indicateur de tendance pour une variable qualitative (ville, statut)."),
        qcm("Définition", "L'écart-type mesure…", ["La dispersion des valeurs autour de la moyenne", "La valeur centrale", "Le nombre de valeurs", "Le lien entre deux variables"], 0, "Exprimé dans l'unité des données."),
        calcul("Calcul", "Valeurs : 2, 4, 4, 5, 15. Moyenne ?", 6, "30 / 5 = 6."),
        calcul("Calcul", "Valeurs : 2, 4, 4, 5, 15. Médiane ?", 4, "3e valeur des 5 triées.", tolerance=0),
        calcul("Calcul", "Valeurs : 2, 4, 4, 5, 15. Mode ?", 4, "4 apparaît deux fois.", tolerance=0),
        calcul("Calcul", "Valeurs : 2, 4, 4, 5, 15. Étendue ?", 13, "15 − 2.", tolerance=0),
        calcul("Calcul", "Écart-type = 3. Variance ?", 9, "Variance = écart-type².", tolerance=0),
        qcm("Concept", "Revenus : moyenne 3 100 €, médiane 1 900 €. Quel indicateur décrit le revenu « typique » ?", ["La médiane", "La moyenne", "Le max", "La variance"], 0, "Quelques hauts revenus tirent la moyenne."),
        calcul("Calcul", "Q1 = 40, Q3 = 62. Écart interquartile ?", 22, "", tolerance=0),
        qcm("Loi normale", "Dans une distribution normale, quelle part des valeurs se trouve à ± 1 écart-type de la moyenne ?", ["Environ 68 %", "Environ 95 %", "50 %", "99,7 %"], 0, "68 – 95 – 99,7."),
        qcm("Loi normale", "Paniers ~ normale de moyenne 50 € et d'écart-type 10 €. Dans quel intervalle se trouvent ~95 % des paniers ?", ["30 € – 70 €", "40 € – 60 €", "45 € – 55 €", "0 € – 100 €"], 0, "± 2 écarts-types."),
        vf("Loi normale", "Dans une distribution normale, moyenne, médiane et mode sont égaux.", True, "Elle est symétrique."),
        assoc("Définition", "Associe :", [("Moyenne", "Somme / effectif"), ("Médiane", "Partage la série en deux"), ("Mode", "Valeur la plus fréquente"), ("Écart-type", "Dispersion autour de la moyenne")],
              "Les définitions qui se confondent."),
        vf("Programme", "L'intervalle de confiance est à réviser.", False, "Classé « inutile »."),
    ],
    exercices=[
        exo_python("Tendance centrale",
                   "Sur `paniers` : `panier_moyen`, `panier_median`. Sur `clients` : `ville_modale` (la ville la plus fréquente).",
                   "import pandas as pd\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\nclients = pd.read_csv(\"" + URL + "clients.csv\")\n\npanier_moyen = \npanier_median = \nville_modale = ",
                   "import pandas as pd\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\nclients = pd.read_csv(\"" + URL + "clients.csv\")\n\npanier_moyen = paniers[\"panier\"].mean()\npanier_median = paniers[\"panier\"].median()\nville_modale = clients[\"ville\"].mode()[0]",
                   variables=["panier_moyen", "panier_median", "ville_modale"],
                   indices=["mean(), median().", "mode() renvoie une Series (il peut y avoir plusieurs modes) : prends [0]."], notion="moyenne, médiane, mode"),
        exo_python("Dispersion",
                   "Sur les délais de livraison (`delais`, colonne delai) : `ecart_type`, `variance`, `etendue`.",
                   "import pandas as pd\n\ndelais = pd.read_csv(\"" + URL + "delais.csv\")\n\necart_type = \nvariance = \netendue = ",
                   "import pandas as pd\n\ndelais = pd.read_csv(\"" + URL + "delais.csv\")\n\necart_type = delais[\"delai\"].std()\nvariance = delais[\"delai\"].var()\netendue = delais[\"delai\"].max() - delais[\"delai\"].min()",
                   variables=["ecart_type", "variance", "etendue"], indices=["std(), var(), max() − min()."], notion="écart-type, variance, étendue"),
        exo_python("Quartiles",
                   "Sur les paniers : `q1`, `q3`, `iqr`.",
                   "import pandas as pd\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\n\nq1 = \nq3 = \niqr = ",
                   "import pandas as pd\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\n\nq1 = paniers[\"panier\"].quantile(0.25)\nq3 = paniers[\"panier\"].quantile(0.75)\niqr = q3 - q1",
                   variables=["q1", "q3", "iqr"], indices=["quantile(0.25), quantile(0.75)."], notion="quartiles, IQR"),
        exo_python("La règle des 68 %",
                   "Vérifie la loi normale sur les paniers : `part_un_ecart_type` = proportion (en %) des paniers entre moyenne − écart-type et moyenne + écart-type.",
                   "import pandas as pd\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\nmoyenne = paniers[\"panier\"].mean()\necart_type = paniers[\"panier\"].std()\n\npart_un_ecart_type = ",
                   "import pandas as pd\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\nmoyenne = paniers[\"panier\"].mean()\necart_type = paniers[\"panier\"].std()\n\ndans_intervalle = paniers[\"panier\"].between(moyenne - ecart_type, moyenne + ecart_type)\npart_un_ecart_type = dans_intervalle.mean() * 100",
                   variables=["part_un_ecart_type"],
                   indices=["between(bas, haut) donne True/False.", "La moyenne de True/False = la proportion de True ; × 100."],
                   explication="On s'attend à ~68 % si la distribution est normale.", notion="distribution normale"),
    ],
)

st2 = chapitre_v2(
    "st2", "Corrélation et test de Student",
    "Hypothèse nulle, seuil, p-value : conclure proprement",
    notions=[("la corrélation", M), ("l'hypothèse nulle", M), ("le seuil de signification", M), ("la p-value", M),
             ("le test de Student, ou test t", M), ("scipy.stats.ttest_ind", U), ("corrélation n'est pas causalité", U)],
    hors_programme=["Pearson, Spearman", "les échantillons appariés", "le khi-deux, l'ANOVA", "l'intervalle de confiance"],
    fiche="""
### La corrélation
Coefficient entre **−1 et 1** qui mesure la force et le sens d'une relation **linéaire** entre deux variables.
`magasins["surface_m2"].corr(magasins["ca_k"])` · matrice : `df.corr(numeric_only=True)`.
**Corrélation n'est pas causalité** (variable cachée, causalité inverse, hasard).

### Le test de Student (test t) : deux moyennes sont-elles différentes ?
1. **Hypothèse nulle H0** : il n'y a pas de différence entre les moyennes des deux groupes
2. **Seuil de signification α**, fixé **à l'avance** : en général 5 % (0,05)
3. Calculer le test → **p-value** : probabilité d'observer un écart au moins aussi grand **si H0 était vraie**
4. Conclure : **p < α → on rejette H0** (différence significative) ; **p ≥ α → on ne rejette pas H0** (pas de preuve de différence — ce qui ne prouve pas l'égalité)

```python
from scipy import stats
ancienne = paniers.loc[paniers["version"] == "ancienne", "panier"]
nouvelle = paniers.loc[paniers["version"] == "nouvelle", "panier"]
resultat = stats.ttest_ind(ancienne, nouvelle)
resultat.statistic, resultat.pvalue
```
### La phrase de conclusion type
« Au seuil de 5 %, avec p = 0,000003, on rejette H0 : le panier moyen de la nouvelle page (58,5 €) est significativement supérieur à l'ancien (47,7 €). »
""",
    quizz=[
        qcm("Définition", "La corrélation mesure…", ["La force et le sens d'une relation linéaire entre deux variables", "La différence entre deux moyennes", "La dispersion", "La causalité"], 0, ""),
        qcm("Lecture", "r = −0,85 entre prix et volume vendu :", ["Relation négative forte", "Pas de relation", "Relation positive forte", "Le prix cause 85 % du volume"], 0, ""),
        vf("Concept", "Une corrélation forte prouve une causalité.", False, "Variable cachée, causalité inverse ou hasard."),
        qcm("Définition", "Que mesure un test de Student (test t) sur deux groupes ?", ["Si la différence entre leurs moyennes est statistiquement significative", "La corrélation", "La médiane", "La normalité"], 0, ""),
        qcm("Définition", "L'hypothèse nulle d'un test t comparant deux groupes :", ["Il n'y a pas de différence entre les deux moyennes", "Les moyennes sont différentes", "La p-value vaut 0", "Les groupes ont la même taille"], 0, ""),
        qcm("Définition", "La p-value est…", ["La probabilité d'observer un écart au moins aussi grand si H0 était vraie", "La probabilité que H0 soit vraie", "La taille de l'effet", "Le seuil"], 0,
            "Piège classique : ce n'est pas la probabilité que H0 soit vraie."),
        qcm("Concept", "Quand fixe-t-on le seuil de signification ?", ["À l'avance, avant de voir les résultats", "Après avoir vu la p-value", "Jamais", "Au hasard"], 0, "Sinon on ajuste la règle au résultat."),
        qcm("Conclure", "α = 0,05 et p = 0,003. Conclusion ?", ["On rejette H0 : différence significative", "On accepte H0", "On ne peut rien dire", "On change de seuil"], 0, ""),
        qcm("Conclure", "α = 0,05 et p = 0,30. Conclusion ?", ["On ne rejette pas H0 : pas de preuve de différence", "On rejette H0", "Les moyennes sont égales, c'est prouvé", "Le test est faux"], 0,
            "Ne pas rejeter H0 ne prouve pas l'égalité."),
        trou("Syntaxe", "Complète la fonction scipy du test t pour deux groupes indépendants :", ["ttest_ind"], "", code="from scipy import stats\nstats.____(groupe_a, groupe_b)"),
        calcul("Conclure", "α = 5 %. Une p-value de 0,04 conduit-elle à rejeter H0 ? (1 = oui, 0 = non)", 1, "0,04 < 0,05.", tolerance=0),
        vf("Concept", "Statistiquement significatif veut dire important pour l'entreprise.", False, "Il faut regarder la taille de l'effet en euros."),
        ordre("Méthode", "Remets la démarche du test dans l'ordre :", ["Formuler H0", "Fixer le seuil α", "Lancer le test (ttest_ind)", "Lire la p-value", "Comparer p à α et conclure en une phrase"], ""),
        assoc("Définition", "Associe :", [("H0", "Pas de différence"), ("α", "Seuil fixé à l'avance"), ("p-value", "Probabilité d'un écart au moins aussi grand sous H0"), ("p < α", "On rejette H0")], ""),
        vf("Programme", "Le khi-deux et l'ANOVA font partie du programme.", False, "Classés « inutile »."),
    ],
    exercices=[
        exo_python("Matrice de corrélation",
                   "Sur `magasins` : affiche la matrice de corrélation et crée `corr_employes_ca` (corrélation nb_employes / ca_k, arrondie à 2).",
                   "import pandas as pd\n\nmagasins = pd.read_csv(\"" + URL + "magasins.csv\")\n\ncorr_employes_ca = ",
                   "import pandas as pd\n\nmagasins = pd.read_csv(\"" + URL + "magasins.csv\")\nprint(magasins.corr(numeric_only=True).round(2))\ncorr_employes_ca = round(magasins[\"nb_employes\"].corr(magasins[\"ca_k\"]), 2)",
                   variables=["corr_employes_ca"], indices=["df.corr(numeric_only=True) pour la matrice.", "serie.corr(autre_serie)."], notion="corrélation"),
        exo_python("Le test A/B de la page produit",
                   "Le panier moyen a-t-il changé avec la nouvelle page ? Sépare les deux groupes, lance `ttest_ind`, crée `p_value` et `difference_significative` (booléen, seuil 5 %).",
                   "import pandas as pd\nfrom scipy import stats\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\nseuil = 0.05\n\nancienne = \nnouvelle = \n\np_value = \ndifference_significative = ",
                   "import pandas as pd\nfrom scipy import stats\n\npaniers = pd.read_csv(\"" + URL + "paniers.csv\")\nseuil = 0.05\n\nancienne = paniers.loc[paniers[\"version\"] == \"ancienne\", \"panier\"]\nnouvelle = paniers.loc[paniers[\"version\"] == \"nouvelle\", \"panier\"]\n\nresultat = stats.ttest_ind(ancienne, nouvelle)\np_value = resultat.pvalue\ndifference_significative = p_value < seuil",
                   variables=["p_value", "difference_significative"],
                   indices=["loc[condition, 'panier'] pour chaque groupe.", "stats.ttest_ind(a, b).pvalue.", "Comparer à seuil."],
                   explication="p ≈ 0,000003 < 0,05 : on rejette H0. La nouvelle page augmente le panier moyen (~47,7 € → ~58,5 €).", notion="ttest_ind"),
        exo_python("Deux transporteurs",
                   "Les délais moyens de Rapidex et Colivite sont-ils différents ? Même démarche : `p_value`, `difference_significative`.",
                   "import pandas as pd\nfrom scipy import stats\n\ndelais = pd.read_csv(\"" + URL + "delais.csv\")\nseuil = 0.05\n",
                   "import pandas as pd\nfrom scipy import stats\n\ndelais = pd.read_csv(\"" + URL + "delais.csv\")\nseuil = 0.05\n\nrapidex = delais.loc[delais[\"transporteur\"] == \"Rapidex\", \"delai\"]\ncolivite = delais.loc[delais[\"transporteur\"] == \"Colivite\", \"delai\"]\np_value = stats.ttest_ind(rapidex, colivite).pvalue\ndifference_significative = p_value < seuil",
                   variables=["p_value", "difference_significative"],
                   explication="p ≈ 0,30 ≥ 0,05 : on ne rejette pas H0. Pas de preuve d'une différence de délai — ce qui ne prouve pas qu'ils sont identiques.",
                   notion="ne pas rejeter H0"),
        exo_texte("Rédiger la conclusion d'un test",
                  "Rédige la conclusion du test A/B (p ≈ 0,000003, moyennes 47,7 € et 58,5 €, α = 5 %) comme tu l'écrirais dans un notebook rendu : H0, seuil, p-value, décision, phrase métier, une limite.",
                  "H0 : le panier moyen est le même avec l'ancienne et la nouvelle page.\nSeuil fixé à l'avance : 5 %.\nTest t pour échantillons indépendants : p ≈ 0,000003.\nComme p < 0,05, on rejette H0 : la différence est significative.\nEn clair : la nouvelle page est associée à un panier moyen supérieur d'environ 11 € (47,7 € → 58,5 €).\nLimite : 40 commandes par groupe ; vérifier que les deux périodes sont comparables (saison, promotions).",
                  ["H0 formulée", "Seuil cité et fixé à l'avance", "p-value citée", "Décision correcte (rejet de H0)", "Phrase compréhensible par le métier, avec l'effet en €", "Une limite"],
                  notion="conclure un test"),
    ],
)

MODULE = {
    "id": "stats", "numero": 5, "titre": "Les statistiques", "icone": "📐",
    "description": "Définitions à redire, loi normale, corrélation, test de Student.",
    "chapitres": [st1, st2],
}
