from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_python, exo_sql, exo_texte

M, U = "a maitriser", "utile"
URL = "https://data.carnet-data.fr/boutique/"

viz1 = chapitre_v2(
    "viz1", "Importer et relier les sources",
    "Looker Studio (outil imposé) et son équivalent Power BI",
    notions=[("copier un template dans son espace", M), ("ajouter une source de données", M), ("téléverser un fichier CSV", M),
             ("relier deux sources : combinaison (Looker) / relation (Power BI)", M), ("la clé qui sert à les relier", M),
             ("le type de jointure retenu", M), ("préparer un fichier unique en amont", U)],
    hors_programme=["connecter une base de données à l'outil"],
    fiche="""
### Le geste à ne pas découvrir le jour J
Les fichiers sont importés chacun de leur côté ; une analyse a besoin de deux d'entre eux. **Deux façons, il suffit d'en maîtriser une :**
1. **Les relier dans l'outil** : *combinaison* de données (Looker Studio) / *relation* dans le modèle (Power BI)
2. **Faire la jointure avant l'import** (pandas ou SQL) et n'importer qu'**une table complète**

### Looker Studio, pas à pas
1. Ouvrir le template fourni → **Créer une copie** (dans *son* espace)
2. **Ajouter des données** → connecteur **Importation de fichiers** → téléverser le CSV
3. Vérifier les types de champs (date, nombre, texte)
4. **Combiner les données** (Ressource → Gérer les combinaisons, ou depuis un graphique) :
   - table de gauche = la plus détaillée (lignes de commande)
   - **clé de jointure** : le champ commun (`produit_id`)
   - **type de jointure** : externe gauche (on garde toutes les lignes), interne, externe droite, externe complète, croisée
5. Utiliser la source combinée dans les graphiques

### Power BI : mêmes gestes
Obtenir les données → Texte/CSV → vue Modèle → glisser `produit_id` d'une table à l'autre → **relation 1 → plusieurs**, filtrage à sens unique.

### Ce qu'on doit pouvoir dire
« J'ai relié *lignes* et *produits* sur la clé **produit_id** avec une **jointure externe gauche** pour conserver toutes les lignes vendues. »
""",
    quizz=[
        qcm("Geste", "On te fournit un template Looker Studio. Premier geste ?", ["Créer une copie dans son espace", "Le modifier directement", "Le télécharger en PDF", "Le supprimer"], 0, "On ne travaille jamais dans l'original."),
        qcm("Geste", "Quel connecteur Looker Studio pour un fichier CSV ?", ["Importation de fichiers", "BigQuery", "Google Ads", "MySQL"], 0, ""),
        qcm("Concept", "Comment s'appelle le fait de relier deux sources dans Looker Studio ?", ["Une combinaison de données (blend)", "Une relation", "Une fusion de pages", "Un filtre"], 0, "Dans Power BI : une relation."),
        qcm("Concept", "Dans Power BI, relier deux tables importées se fait :", ["Dans la vue Modèle, par une relation", "Par un graphique", "Par un segment", "Par un export"], 0, ""),
        qcm("Concept", "Qu'est-ce que la clé de jointure ?", ["Le champ commun qui permet de faire correspondre les lignes des deux sources", "Le mot de passe", "La première colonne", "Un filtre de date"], 0, ""),
        qcm("Concept", "Tu veux garder toutes les lignes vendues, même si un produit est inconnu. Type de jointure ?", ["Externe gauche (lignes à gauche)", "Interne", "Croisée", "Externe droite"], 0, ""),
        qcm("Concept", "Deuxième façon de s'en sortir quand une analyse a besoin de deux fichiers ?", ["Faire la jointure avant l'import et importer une table complète", "Faire deux graphiques", "Copier-coller à la main", "Abandonner l'analyse"], 0, "Préparer un fichier unique en amont : notion « utile »."),
        vf("Concept", "Il faut maîtriser les deux façons (relier dans l'outil ET joindre avant l'import).", False, "Il suffit d'en maîtriser une, mais il faut l'avoir pratiquée avant le jour J."),
        qcm("Contrôle", "Après la combinaison, le CA total a doublé. Cause probable ?", ["La clé n'est pas unique dans une des sources : les lignes se multiplient", "Le thème", "Le format date", "Le filtre de période"], 0, ""),
        ordre("Geste", "Remets dans l'ordre :", ["Copier le template", "Ajouter une source (importation de fichiers)", "Téléverser le CSV", "Vérifier les types de champs", "Combiner avec l'autre source sur la clé", "Choisir le type de jointure", "Utiliser la source combinée dans un graphique"], ""),
        qcm("Concept", "Dans une relation Power BI Produits → Lignes, la cardinalité attendue est :", ["1 → plusieurs", "plusieurs → plusieurs", "1 → 1", "aucune"], 0, ""),
        vf("Programme", "Connecter une base de données à Looker Studio est attendu.", False, "Classé « inutile » : l'import de CSV suffit."),
        assoc("Concept", "Associe :", [("Combinaison", "Relier deux sources dans Looker Studio"), ("Relation", "Relier deux tables dans Power BI"),
                                       ("Clé de jointure", "Le champ commun"), ("Externe gauche", "Garder toute la table de gauche")], ""),
        qcm("Oral", "Quelle phrase justifie correctement ton choix ?", ["« J'ai relié lignes et produits sur produit_id en externe gauche pour garder toutes les ventes »", "« J'ai relié les fichiers »", "« Looker l'a fait tout seul »", "« J'ai pris la jointure par défaut »"], 0,
            "Clé + type de jointure + raison."),
        qcm("Geste", "Un champ date est reconnu comme texte après import. Que faire ?", ["Changer son type en Date dans la source", "Le supprimer", "Le laisser", "Le diviser par 1000"], 0, "Sinon YEAR / MONTH et le contrôle de période ne fonctionnent pas."),
    ],
    exercices=[
        exo_python("Préparer un fichier unique en amont",
                   "Plutôt que relier dans l'outil : crée `fichier_unique` = lignes_commande + produits (gauche) + commandes (gauche) + clients (gauche), avec une colonne `montant`. C'est le CSV que tu importerais dans Looker Studio.",
                   "import pandas as pd\n\nURL = \"" + URL + "\"\nlignes = pd.read_csv(URL + \"lignes_commande.csv\")\nproduits = pd.read_csv(URL + \"produits.csv\")\ncommandes = pd.read_csv(URL + \"commandes.csv\")\nclients = pd.read_csv(URL + \"clients.csv\")\n\nfichier_unique = \n\n# fichier_unique.to_csv(\"boutique_complete.csv\", index=False)",
                   "import pandas as pd\n\nURL = \"" + URL + "\"\nlignes = pd.read_csv(URL + \"lignes_commande.csv\")\nproduits = pd.read_csv(URL + \"produits.csv\")\ncommandes = pd.read_csv(URL + \"commandes.csv\")\nclients = pd.read_csv(URL + \"clients.csv\")\n\nfichier_unique = pd.merge(lignes, produits, on=\"produit_id\", how=\"left\")\nfichier_unique = pd.merge(fichier_unique, commandes, on=\"commande_id\", how=\"left\")\nfichier_unique = pd.merge(fichier_unique, clients, on=\"client_id\", how=\"left\")\nfichier_unique[\"montant\"] = fichier_unique[\"quantite\"] * fichier_unique[\"prix_unitaire\"]\n\n# fichier_unique.to_csv(\"boutique_complete.csv\", index=False)",
                   variables=["fichier_unique"],
                   indices=["Trois merge successifs en how='left', en partant des lignes.", "Vérifie : toujours 26 lignes à la fin."],
                   explication="26 lignes, comme la table de départ : aucune jointure n'a multiplié ni perdu de lignes.", notion="fichier unique"),
        exo_sql("Le même fichier unique en SQL",
                "Même table complète en SQL (BigQuery) : une ligne par ligne de commande avec nom du produit, catégorie, prix, date, statut, ville et `montant`. Garde toutes les lignes.",
                "SELECT ...\nFROM boutique.lignes_commande AS l\n",
                "SELECT\n    l.ligne_id, l.commande_id, p.nom_produit, p.categorie, p.prix_unitaire, l.quantite,\n    co.date_commande, co.statut, cl.ville,\n    l.quantite * p.prix_unitaire AS montant\nFROM boutique.lignes_commande AS l\nLEFT JOIN boutique.produits  AS p  ON l.produit_id  = p.produit_id\nLEFT JOIN boutique.commandes AS co ON l.commande_id = co.commande_id\nLEFT JOIN boutique.clients   AS cl ON co.client_id  = cl.client_id;",
                indices=["Trois LEFT JOIN depuis lignes_commande.", "Le client se rattache via la commande."], notion="jointure avant import"),
        exo_texte("Justifier une combinaison",
                  "Dans Looker Studio, tu as importé `lignes_commande.csv` et `produits.csv` séparément et tu veux un graphique du CA par catégorie. Décris la combinaison : table de gauche, clé, type de jointure, champ calculé, et ta phrase de justification.",
                  "Table de gauche : lignes_commande (la plus détaillée)\nTable de droite : produits\nClé : produit_id (des deux côtés)\nJointure : externe gauche, pour garder toutes les lignes vendues même si un produit manquait au catalogue\nChamp calculé dans la combinaison : montant = quantite * prix_unitaire, agrégé en SOMME\nGraphique : barres, dimension = categorie, métrique = SUM(montant)\nJustification : « J'ai combiné lignes et produits sur produit_id en externe gauche afin de ne perdre aucune vente. »",
                  ["Table de gauche = la plus détaillée", "Clé produit_id", "Type de jointure nommé ET justifié", "Champ calculé du montant", "Dimension / métrique correctes"],
                  notion="combinaison Looker"),
    ],
)

viz2 = chapitre_v2(
    "viz2", "Champs, indicateurs, dashboard et export",
    "Dimension, métrique, champ calculé, scorecard, PDF public",
    notions=[("dimension et métrique, la différence", M), ("changer l'agrégation d'un champ", M), ("le champ calculé", M),
             ("les fonctions YEAR, MONTH", M), ("SUM, COUNT, COUNT_DISTINCT, AVG", M), ("le score (scorecard) pour un KPI", M),
             ("le graphique en barres", M), ("exporter en PDF", M), ("déposer un PDF sur le Drive et le rendre public", M),
             ("le graphique en lignes, le tableau", U), ("le filtre et le contrôle de période", U), ("la mise en page, le thème, les couleurs", U),
             ("CASE WHEN dans un champ calculé", U)],
    hors_programme=["le graphique circulaire (inutile, et à éviter)"],
    fiche="""
### Dimension vs métrique
- **Dimension** : ce par quoi on découpe (catégorie, ville, mois) — texte ou date, en vert dans Looker
- **Métrique** : ce qu'on mesure, **agrégé** (somme du CA, nombre de commandes) — en bleu
- **Changer l'agrégation** : cliquer sur le champ → Somme, Moyenne, Nombre, Nombre distinct…

### Champs calculés (syntaxe Looker Studio)
```
CA                 = SUM(quantite * prix_unitaire)
Nb commandes       = COUNT_DISTINCT(commande_id)
Panier moyen       = SUM(quantite * prix_unitaire) / COUNT_DISTINCT(commande_id)
Année              = YEAR(date_commande)
Mois               = MONTH(date_commande)
Statut simplifié   = CASE WHEN statut = "livrée" THEN "Vendu" ELSE "Non vendu" END
```

### Composer le dashboard
1. **Indicateurs en haut** : des *scores* (scorecards) — CA, nb de commandes, panier moyen
2. **Graphiques en dessous** : barres (comparer), lignes (évolution), tableau (détail)
3. **Recommandations écrites** : un livrable, pas une décoration — elles **découlent de ce que montrent les graphiques**
4. Contrôle de période et filtres ; thème sobre ; **pas de graphique circulaire**

### Rendre
Fichier → **Télécharger → PDF** → déposer sur **Google Drive** → Partager : **« Tous les utilisateurs disposant du lien » en lecture** → coller l'**URL** dans le rendu → tester le lien en **navigation privée**.
""",
    quizz=[
        qcm("Concept", "Dans un graphique « CA par catégorie », catégorie est…", ["Une dimension", "Une métrique", "Un filtre obligatoire", "Un score"], 0, ""),
        qcm("Concept", "Et le CA ?", ["Une métrique", "Une dimension", "Un thème", "Une source"], 0, ""),
        qcm("Concept", "Différence dimension / métrique ?", ["La dimension découpe, la métrique mesure (agrégée)", "Aucune", "La métrique est toujours du texte", "La dimension est toujours un nombre"], 0, ""),
        qcm("Geste", "Le champ « quantité » s'affiche en moyenne au lieu de la somme. Que faire ?", ["Changer l'agrégation du champ en Somme", "Supprimer le champ", "Créer un filtre", "Exporter en PDF"], 0, ""),
        trou("Looker", "Complète le champ calculé du nombre de commandes distinctes :", ["COUNT_DISTINCT"], "", code="Nb commandes = ____(commande_id)", lang="text"),
        trou("Looker", "Complète le champ calculé de l'année :", ["YEAR"], "", code="Année = ____(date_commande)", lang="text"),
        qcm("Looker", "Champ calculé du panier moyen :", ["SUM(quantite * prix_unitaire) / COUNT_DISTINCT(commande_id)", "AVG(quantite)", "SUM(commande_id)", "COUNT(prix_unitaire)"], 0, "CA / nombre de commandes distinctes."),
        qcm("Visuel", "Quel élément pour afficher un KPI seul (ex. CA total) en haut du dashboard ?", ["Un score (scorecard)", "Un camembert", "Un tableau croisé", "Une carte géographique"], 0, ""),
        ordre("Composition", "Remets dans l'ordre la composition d'un dashboard :", ["Indicateurs (scores) en haut", "Graphiques en dessous", "Recommandations écrites"], "Indicateurs → preuves → recommandations."),
        vf("Composition", "Les recommandations écrites sont facultatives, c'est de la décoration.", False, "C'est un livrable ; elles doivent découler des graphiques."),
        qcm("Visuel", "Pour comparer le CA de 6 catégories :", ["Graphique en barres", "Graphique circulaire", "Score", "Jauge"], 0, "Circulaire : « inutile, et à éviter »."),
        ordre("Rendu", "Remets dans l'ordre le rendu du dashboard :", ["Exporter en PDF", "Déposer le PDF sur le Drive", "Partager : tous les utilisateurs disposant du lien, en lecture", "Copier l'URL", "Tester l'URL en navigation privée", "Coller l'URL dans le rendu"], ""),
        qcm("Rendu", "Pourquoi tester le lien en navigation privée ?", ["Pour voir ce que voit un correcteur non connecté à ton compte", "Pour accélérer", "Pour supprimer les cookies du dashboard", "Ce n'est pas utile"], 0, "Un lien non partagé est un rendu absent."),
        qcm("Looker", "Champ calculé qui regroupe les statuts :", ['CASE WHEN statut = "livrée" THEN "Vendu" ELSE "Non vendu" END', 'IF statut THEN "Vendu"', 'GROUP(statut)', 'COUNT(statut)'], 0, "CASE WHEN : « utile » dans un champ calculé (« inutile » en SQL)."),
        qcm("Interactivité", "À quoi sert un contrôle de période ?", ["Laisser le lecteur choisir la plage de dates affichée", "Changer le thème", "Exporter", "Créer une source"], 0, "Notion « utile »."),
    ],
    exercices=[
        exo_texte("Écrire les champs calculés",
                  "Avec la source combinée (lignes + produits + commandes), écris les champs calculés Looker Studio : CA, nombre de commandes, panier moyen, mois, et un champ « Type » (Vendu / Non vendu selon le statut). Précise dimension ou métrique pour chacun.",
                  "CA = SUM(quantite * prix_unitaire)                                  → métrique\nNb commandes = COUNT_DISTINCT(commande_id)                         → métrique\nPanier moyen = SUM(quantite * prix_unitaire) / COUNT_DISTINCT(commande_id) → métrique\nMois = MONTH(date_commande)                                         → dimension\nType = CASE WHEN statut = \"livrée\" THEN \"Vendu\" ELSE \"Non vendu\" END → dimension",
                  ["CA en SUM du produit quantité × prix", "COUNT_DISTINCT pour les commandes", "Panier moyen = CA / commandes distinctes", "MONTH pour le mois", "CASE WHEN correct", "Dimension / métrique bien attribuées"],
                  notion="champs calculés"),
        exo_texte("Maquetter le dashboard",
                  "Décris (zones, éléments, champs) le dashboard « Ventes S1 2025 » de la boutique, puis écris 2 recommandations qui découlent des graphiques (CA : Informatique 1 497 €, Mobilier 423 €, Papeterie 171,50 € ; 2 commandes annulées ; 1 doublon détecté).",
                  "Haut : 3 scores — CA (SUM montant), Nb commandes (COUNT_DISTINCT commande_id), Panier moyen. Contrôle de période à droite.\nMilieu : barres « CA par catégorie » (dimension categorie, métrique CA) ; lignes « CA par mois » (dimension MONTH(date)).\nBas : tableau des 5 meilleurs produits.\nRecommandations :\n1. L'informatique fait 72 % du CA : sécuriser les stocks claviers et écrans avant la rentrée.\n2. Une double saisie de commande a été détectée : ajouter un contrôle anti-doublon au paiement, sinon le CA est surestimé.",
                  ["Scores en haut", "Graphiques en dessous (barres au minimum)", "Dimension et métrique de chaque graphique", "Recommandations qui découlent des chiffres", "Pas de graphique circulaire"],
                  notion="composer un dashboard"),
        exo_texte("Rendre le PDF public",
                  "Liste précisément les gestes pour que le correcteur ouvre ton dashboard en PDF, et les deux vérifications finales.",
                  "1. Fichier → Télécharger → PDF (toutes les pages)\n2. Déposer le PDF dans mon Google Drive\n3. Clic droit → Partager → Accès général : « Tous les utilisateurs disposant du lien » → rôle Lecteur\n4. Copier le lien\n5. Coller l'URL (pas le nom du fichier) à l'emplacement prévu\nVérifications : ouvrir le lien dans une fenêtre de navigation privée ; vérifier que le fichier est nommé exactement comme demandé.",
                  ["Export PDF", "Dépôt sur le Drive", "Partage « tous avec le lien » en lecture", "URL collée, pas un nom de fichier", "Test en navigation privée"],
                  notion="export et partage"),
    ],
)

MODULE = {
    "id": "visualisation", "numero": 7, "titre": "Visualisation : Looker Studio / Power BI", "icone": "🧭",
    "description": "Importer des CSV, les relier, champs calculés, scores, dashboard, export PDF public.",
    "chapitres": [viz1, viz2],
}
