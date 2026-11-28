from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_sql, exo_texte
from execution import controle_contient, controles, controle_commentaire

M, U = "a maitriser", "utile"

bq1 = chapitre_v2(
    "bq1", "Les gestes BigQuery",
    "Se connecter, trouver les tables, exécuter, rendre une capture lisible",
    notions=[("se connecter avec son compte Google", M), ("ouvrir un projet partagé en lecture", M),
             ("repérer les tables d'un dataset", M), ("créer un dataset", M), ("respecter la casse exacte d'un nom", M),
             ("exécuter une requête et lire le résultat", M), ("une capture d'écran lisible d'une requête entière", M),
             ("voir le schéma et l'aperçu d'une table", U), ("l'estimation du coût d'une requête", U), ("les requêtes programmées", U)],
    hors_programme=["les vues, le partitionnement", "charger un fichier dans BigQuery", "le client Python, l'API, IAM"],
    fiche="""
### La hiérarchie
**Projet** (facturation, droits) → **dataset** (conteneur de tables) → **table**.
Nom complet : `` `projet.dataset.table` `` entre accents graves (obligatoires dès qu'il y a un tiret : `mon-projet`).

### Les gestes, dans l'ordre
1. Console BigQuery → se connecter avec son **compte Google**
2. **Ouvrir le projet partagé** (lecture seule) : « Ajouter » → épingler un projet par son nom / ID
3. Dans l'explorateur : déplier le projet → le **dataset** → repérer les **tables**
4. Cliquer une table : onglet **Schéma** (colonnes, types) et **Aperçu** (gratuit, ne consomme pas de requête)
5. Écrire la requête → regarder l'**estimation** en haut à droite (« Cette requête traitera X Mo ») → **Exécuter**
6. Lire le résultat (onglet Résultats, nombre de lignes)
7. **Créer un dataset** dans *son* projet (on ne peut pas écrire dans le projet partagé en lecture)

### Pièges qui font perdre des points
- **La casse** : `Lignes_Commande` ≠ `lignes_commande`. Copier le nom depuis l'explorateur.
- **La capture d'écran** : la requête **entière** et le résultat **lisibles** (zoom, panneau agrandi, pas de ligne coupée).
- Écrire dans un projet partagé en lecture → « Access Denied » : créer son dataset dans son propre projet.

### Utile
Requêtes **programmées** : relancer une requête automatiquement (chaque jour à 6 h…) pour rafraîchir une table.
""",
    quizz=[
        ordre("Concept", "Remets la hiérarchie BigQuery du plus large au plus précis :", ["Projet", "Dataset", "Table", "Colonne"],
              "D'où le nom complet `projet.dataset.table`."),
        qcm("Syntaxe", "Comment écrire le nom complet d'une table dont le projet s'appelle `wild-certif` ?",
            ["`wild-certif.boutique.clients`", "wild-certif.boutique.clients", "[wild-certif].[boutique].[clients]", "boutique/clients"], 0,
            "Les accents graves sont obligatoires avec un tiret dans le nom du projet."),
        vf("Piège", "Dans BigQuery, `boutique.Clients` et `boutique.clients` désignent la même table.", False,
           "Les noms de tables (et de datasets) sont sensibles à la casse. Copie le nom exact depuis l'explorateur."),
        qcm("Geste", "Où vois-tu les colonnes et leurs types sans exécuter de requête ?", ["Onglet Schéma de la table", "Historique des requêtes", "Requêtes programmées", "IAM"], 0,
            "Schéma = structure ; Aperçu = premières lignes, sans coût."),
        qcm("Geste", "Tu reçois un projet partagé en **lecture**. Où créer ta table de résultats ?",
            ["Dans un dataset de ton propre projet", "Dans le dataset partagé", "Dans un fichier CSV local", "Nulle part"], 0,
            "En lecture seule, toute écriture est refusée (Access Denied)."),
        qcm("Geste", "À quoi sert l'indication « Cette requête traitera 1,2 Go » ?",
            ["Estimer le coût avant d'exécuter : BigQuery facture au volume lu", "Donner la taille du résultat", "Indiquer la durée", "Rien"], 0,
            "Notion « utile » : moins de colonnes lues = requête moins chère."),
        vf("Coût", "Ajouter `LIMIT 10` à un `SELECT *` réduit le volume facturé.", False,
           "La table est lue entièrement. Pour regarder les données gratuitement : l'onglet Aperçu."),
        qcm("Rendu", "Qu'attend-on d'une capture d'écran de requête ?",
            ["La requête entière et le résultat, toutes les lignes lisibles", "Seulement le résultat", "Seulement la première ligne de la requête", "Une photo de l'écran au téléphone"], 0,
            "Une capture illisible ou coupée = un rendu incomplet."),
        trou("Syntaxe", "Complète pour créer un dataset nommé `analyse` en SQL :", ["SCHEMA"],
             "Dans BigQuery, un dataset est un « schema ». On peut aussi le créer via l'interface (⋮ → Créer un ensemble de données).",
             code="CREATE ____ analyse;", lang="sql"),
        qcm("Geste", "Où repérer les tables d'un dataset ?", ["Dans l'explorateur, en dépliant le projet puis le dataset", "Dans l'historique", "Dans les paramètres", "Dans IAM"], 0,
            "L'explorateur (panneau de gauche) liste projets, datasets et tables."),
        qcm("Concept", "À quoi sert une requête programmée ?",
            ["Relancer automatiquement une requête (par ex. chaque nuit) pour tenir une table à jour", "Accélérer une requête", "Partager un dataset", "Créer un graphique"], 0,
            "Notion « utile », qui revient aussi dans le module Collecte et automatisation."),
        vf("Programme", "Le partitionnement, les vues et l'API Python de BigQuery sont à réviser.", False, "Classés « inutile » dans le référentiel."),
        qcm("Débogage", "Erreur : « Not found: Table wild-certif:boutique.Commandes ». Cause la plus probable ?",
            ["La casse du nom de table (commandes en minuscules)", "Le projet n'existe pas", "Il manque un GROUP BY", "La requête est trop chère"], 0,
            "Vérifie le nom exact dans l'explorateur."),
        ordre("Geste", "Remets dans l'ordre :",
              ["Se connecter avec son compte Google", "Ouvrir (épingler) le projet partagé", "Repérer le dataset et ses tables",
               "Consulter schéma et aperçu", "Écrire la requête et vérifier l'estimation", "Exécuter et lire le résultat", "Faire une capture lisible"],
              "Le parcours type d'une question de certification."),
        assoc("Geste", "Associe :",
              [("Schéma", "Colonnes et types"), ("Aperçu", "Premières lignes, gratuit"), ("Estimation", "Volume qui sera lu"), ("Résultats", "Le tableau renvoyé par la requête")],
              "Les onglets à connaître."),
    ],
    exercices=[
        exo_sql("Nom complet et casse exacte",
                "Le projet s'appelle `wild-certif`. Écris la requête qui compte les lignes de `lignes_commande` en utilisant le **nom complet** de la table (projet.dataset.table) : colonne `nb_lignes`.",
                "SELECT COUNT(*) AS nb_lignes\nFROM ...",
                "SELECT COUNT(*) AS nb_lignes\nFROM `wild-certif.boutique.lignes_commande`;",
                indices=["Projet, dataset, table séparés par des points.", "Le tiret impose les accents graves autour du nom complet."],
                controle=controle_contient("`wild-certif.boutique.lignes_commande`", message="nom complet entre accents graves, casse exacte"),
                notion="nom complet, casse"),
        exo_sql("Mon dataset de travail",
                "Crée le dataset `travail`, puis la table `travail.clients_lyon` (client_id, nom) des clients de Lyon. Termine par un SELECT de cette table. Commente chaque étape.",
                "-- \nCREATE SCHEMA travail;\n\n-- \n\n-- \nSELECT * FROM travail.clients_lyon;",
                "-- Dataset de travail dans mon projet\nCREATE SCHEMA travail;\n\n-- Clients de Lyon\nCREATE OR REPLACE TABLE travail.clients_lyon AS\nSELECT client_id, nom\nFROM boutique.clients\nWHERE ville = 'Lyon';\n\n-- Vérification\nSELECT * FROM travail.clients_lyon;",
                indices=["CREATE OR REPLACE TABLE ... AS SELECT ...", "Un commentaire `--` au-dessus de chaque bloc."],
                table="travail.clients_lyon", controle=controle_commentaire, notion="créer un dataset"),
        exo_texte("Décrire le parcours dans la console",
                  "On te donne l'ID d'un projet partagé en lecture (`wild-certif`). Décris, étape par étape, comment tu arrives à exécuter une requête sur la table `commandes` et à produire la capture demandée.",
                  "1. Ouvrir la console BigQuery et me connecter avec mon compte Google\n2. Ajouter / épingler le projet `wild-certif` (Ajouter → Projet par nom)\n3. Déplier le projet, puis le dataset `boutique`, repérer `commandes` (casse exacte)\n4. Onglets Schéma et Aperçu pour comprendre les colonnes\n5. Nouvelle requête : nom complet entre accents graves, vérifier l'estimation\n6. Exécuter, lire le nombre de lignes du résultat\n7. Capture : requête entière + résultat lisibles (agrandir le panneau, zoom)",
                  ["Connexion avec le compte Google", "Épingler / ouvrir le projet partagé", "Repérer dataset et table avec la casse exacte",
                   "Schéma ou aperçu consultés", "Estimation regardée avant d'exécuter", "Capture avec la requête entière ET le résultat lisibles"],
                  indices=["Pense à l'ordre : accès → navigation → compréhension → exécution → preuve."], notion="gestes BigQuery"),
    ],
)

MODULE = {
    "id": "bigquery", "numero": 2, "titre": "BigQuery", "icone": "☁️",
    "description": "Projet, dataset, table, casse, estimation, capture lisible.",
    "chapitres": [bq1],
}
