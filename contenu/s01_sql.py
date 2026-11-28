from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_sql
from execution import controle_commentaire, controle_contient, controles

M, U = "a maitriser", "utile"

# ===========================================================================
# 1. SQL
# ===========================================================================

sql1 = chapitre_v2(
    "sql1", "SELECT, WHERE et valeurs manquantes",
    "Choisir des colonnes, filtrer des lignes, lire un résultat",
    notions=[("SELECT, FROM", M), ("alias de table et de colonne, AS", M), ("WHERE", M),
             ("=, <>, <, >, <=, >=", M), ("AND, OR, NOT", M), ("IS NULL, IS NOT NULL", M),
             ("les commentaires, --", M), ("BETWEEN", U), ("IN, NOT IN", U), ("LIKE", U),
             ("ORDER BY, LIMIT", U), ("DISTINCT", U)],
    hors_programme=["INSERT, UPDATE, DELETE, DROP"],
    fiche="""
### Ossature d'une requête
```sql
-- Clients lyonnais sans email, triés par nom
SELECT c.client_id, c.nom AS nom_client
FROM boutique.clients AS c
WHERE c.ville = 'Lyon'
  AND c.email IS NULL
ORDER BY c.nom
LIMIT 10;
```
Ordre d'exécution : `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`.

### Filtrer
| Besoin | Écriture |
|---|---|
| différent de | `statut <> 'annulée'` |
| plage (bornes incluses) | `date_commande BETWEEN '2025-03-01' AND '2025-04-30'` |
| liste | `ville IN ('Lyon', 'Paris')` / `NOT IN (...)` |
| motif | `email LIKE '%@%'` (`%` = n'importe quoi) |
| manquant | `email IS NULL` — **jamais** `= NULL` |
| combiner | `(a OR b) AND c` : parenthèses, car AND passe avant OR |

### Lire le résultat
`DISTINCT` (valeurs uniques), `ORDER BY ... DESC`, `LIMIT n`.

### Commenter
Une requête de contrôle **se commente** : `-- ce que fait la requête`.
""",
    quizz=[
        ordre("Syntaxe", "Remets les clauses dans leur ordre d'**écriture** :",
              ["SELECT", "FROM", "WHERE", "GROUP BY", "HAVING", "ORDER BY", "LIMIT"],
              "L'ossature de toute requête."),
        ordre("Concept", "Remets les clauses dans leur ordre d'**exécution** :",
              ["FROM", "WHERE", "GROUP BY", "HAVING", "SELECT", "ORDER BY", "LIMIT"],
              "D'où : un alias créé dans le SELECT n'est pas connu du WHERE, mais l'est de l'ORDER BY."),
        vf("Piège", "`WHERE email = NULL` renvoie les clients sans email.", False,
           "Rien n'est égal à NULL. On écrit `WHERE email IS NULL`."),
        trou("Syntaxe", "Complète pour garder les clients **dont l'email est renseigné** :", ["IS NOT NULL"],
             "`IS NOT NULL` : la valeur existe.", code="SELECT * FROM boutique.clients\nWHERE email ____;", lang="sql"),
        trou("Syntaxe", "Complète l'opérateur « différent de » :", ["<>", "!="],
             "`<>` est la forme standard (BigQuery accepte aussi `!=`).",
             code="SELECT * FROM boutique.commandes\nWHERE statut ____ 'annulée';", lang="sql"),
        qcm("Piège", "Que filtre réellement cette requête ?",
            ["Toutes les commandes de Lyon + celles de Paris supérieures à 100", "Lyon et Paris au-dessus de 100",
             "Seulement Paris", "Erreur de syntaxe"], 0,
            "`AND` passe avant `OR`. Il faut `(ville = 'Lyon' OR ville = 'Paris') AND montant > 100`.",
            code="WHERE ville = 'Lyon' OR ville = 'Paris' AND montant > 100", lang="sql"),
        qcm("Syntaxe", "Quels emails retient `WHERE email LIKE '%@mail.fr'` ?",
            ["Ceux qui finissent par @mail.fr", "Ceux qui commencent par @mail.fr", "Ceux qui valent exactement @mail.fr", "Ceux sans @"], 0,
            "`%` remplace n'importe quelle suite de caractères. Ici, avant @mail.fr."),
        vf("Syntaxe", "`BETWEEN 10 AND 20` inclut 10 et 20.", True, "Les deux bornes sont incluses."),
        qcm("Syntaxe", "Comment renommer la colonne `nom` en `nom_client` dans le résultat ?",
            ["SELECT nom AS nom_client", "SELECT nom_client = nom", "SELECT RENAME nom nom_client", "SELECT nom TO nom_client"], 0,
            "`AS` crée un alias de colonne ; `FROM boutique.clients AS c` un alias de table."),
        qcm("Débogage", "Pourquoi cette requête échoue ?",
            ["Le WHERE s'exécute avant le SELECT : l'alias montant_ttc n'existe pas encore", "Il manque un GROUP BY",
             "On ne peut pas multiplier en SQL", "Il faut des guillemets autour de 100"], 0,
            "Répète l'expression dans le WHERE, ou passe par une CTE.",
            code="SELECT prix_unitaire * 1.2 AS montant_ttc\nFROM boutique.produits\nWHERE montant_ttc > 100;", lang="sql"),
        trou("Syntaxe", "Comment commence un commentaire sur une ligne en SQL ?", ["--"],
             "Une requête de contrôle se commente : c'est attendu à la certification."),
        qcm("Concept", "Que renvoie `SELECT DISTINCT ville FROM boutique.clients` ?",
            ["La liste des villes, chacune une seule fois", "Le nombre de villes", "Toutes les lignes", "Une erreur"], 0,
            "`DISTINCT` supprime les doublons du résultat."),
        calcul("Prédire la sortie", "Prix des produits : 89, 29, 249, 189, 39, 6.5, 8, -59. Combien de lignes renvoie `WHERE prix_unitaire BETWEEN 20 AND 100` ?", 3,
               "89, 29 et 39.", tolerance=0),
        qcm("Concept", "Sans `ORDER BY`, que valent les lignes renvoyées par `LIMIT 5` ?",
            ["5 lignes quelconques, dans un ordre non garanti", "Les 5 premières lignes insérées, toujours", "Les 5 plus grandes valeurs", "Les 5 dernières"], 0,
            "LIMIT sans ORDER BY donne un échantillon arbitraire : bien pour explorer, pas pour un « top »."),
        assoc("Syntaxe", "Associe chaque besoin à son écriture :",
              [("Une liste de valeurs", "IN"), ("Une plage de valeurs", "BETWEEN"), ("Un motif de texte", "LIKE"), ("Une valeur manquante", "IS NULL")],
              "Quatre filtres « utiles » du référentiel."),
    ],
    exercices=[
        exo_sql("Clients lyonnais",
                "Affiche `nom`, `prenom` et `ville` des clients habitant **Lyon**, triés par nom (ordre alphabétique).",
                "SELECT ...\nFROM boutique.clients\n",
                "SELECT nom, prenom, ville\nFROM boutique.clients\nWHERE ville = 'Lyon'\nORDER BY nom;",
                indices=["Le filtre porte sur une colonne texte : la valeur s'écrit entre apostrophes.", "Le tri se fait avec `ORDER BY nom`."],
                ordre=True, notion="WHERE, ORDER BY"),
        exo_sql("Emails manquants",
                "Liste `client_id` et `nom` des clients **sans email**.",
                "SELECT client_id, nom\nFROM boutique.clients\n",
                "SELECT client_id, nom\nFROM boutique.clients\nWHERE email IS NULL;",
                indices=["Un vide n'est égal à rien, pas même à un autre vide.", "Utilise `IS NULL`."],
                explication="3 clients. Un email manquant n'est pas forcément une erreur : le client a pu refuser de le donner.",
                notion="IS NULL"),
        exo_sql("Commandes du printemps",
                "Commandes passées **du 1er mars au 30 avril 2025 inclus**, **non annulées**. Affiche `commande_id`, `date_commande`, `statut`.",
                "SELECT commande_id, date_commande, statut\nFROM boutique.commandes\nWHERE ...",
                "SELECT commande_id, date_commande, statut\nFROM boutique.commandes\nWHERE date_commande BETWEEN '2025-03-01' AND '2025-04-30'\n  AND statut <> 'annulée';",
                indices=["Deux conditions reliées par `AND`.", "Pour la plage : `BETWEEN 'aaaa-mm-jj' AND 'aaaa-mm-jj'`.", "« Différent de » : `<>`."],
                notion="BETWEEN, <>"),
        exo_sql("Produits chers en informatique ou mobilier",
                "Produits des catégories **Informatique** ou **Mobilier** dont le prix dépasse **50 €** : `nom_produit`, `categorie`, `prix_unitaire`.",
                "SELECT nom_produit, categorie, prix_unitaire\nFROM boutique.produits\nWHERE ...",
                "SELECT nom_produit, categorie, prix_unitaire\nFROM boutique.produits\nWHERE categorie IN ('Informatique', 'Mobilier')\n  AND prix_unitaire > 50;",
                indices=["`IN ('...', '...')` évite deux OR (et le piège des parenthèses)."],
                notion="IN"),
        exo_sql("Villes desservies",
                "Liste les **villes** où la boutique a des clients, chacune **une seule fois**, par ordre alphabétique.",
                "SELECT ...\nFROM boutique.clients\n",
                "SELECT DISTINCT ville\nFROM boutique.clients\nORDER BY ville;",
                indices=["Un mot-clé juste après SELECT supprime les doublons."], ordre=True, notion="DISTINCT"),
        exo_sql("Top 3 commenté",
                "Les **3 produits les plus chers** (`nom_produit`, `prix_unitaire`). La requête doit commencer par **un commentaire** `--` qui dit ce qu'elle fait.",
                "-- \nSELECT nom_produit, prix_unitaire\nFROM boutique.produits\n",
                "-- Les 3 produits les plus chers du catalogue\nSELECT nom_produit, prix_unitaire\nFROM boutique.produits\nORDER BY prix_unitaire DESC\nLIMIT 3;",
                indices=["Trier du plus cher au moins cher : `DESC`.", "Garder 3 lignes : `LIMIT 3`."],
                ordre=True, controle=controle_commentaire, notion="ORDER BY, LIMIT, --"),
    ],
)

sql2 = chapitre_v2(
    "sql2", "Agréger : COUNT, SUM, GROUP BY, HAVING",
    "Compter, sommer, résumer par catégorie",
    notions=[("COUNT(*)", M), ("COUNT(colonne)", M), ("COUNT(DISTINCT colonne)", M), ("SUM, AVG", M),
             ("MIN, MAX", M), ("GROUP BY", M), ("GROUP BY sur plusieurs colonnes", M), ("HAVING", M), ("ROUND", U)],
    hors_programme=["fonctions fenêtre, OVER, PARTITION BY", "ROW_NUMBER, RANK", "PIVOT, UNPIVOT"],
    fiche="""
### Trois façons de compter
| Écriture | Compte |
|---|---|
| `COUNT(*)` | les **lignes** |
| `COUNT(email)` | les valeurs **non nulles** |
| `COUNT(DISTINCT ville)` | les valeurs **uniques** |

`COUNT(*) - COUNT(email)` = nombre d'emails manquants.

### Agréger par catégorie
```sql
SELECT statut, COUNT(*) AS nb_commandes
FROM boutique.commandes
GROUP BY statut;

SELECT client_id, statut, COUNT(*) AS nb      -- plusieurs colonnes
FROM boutique.commandes
GROUP BY client_id, statut;
```
**Règle qui fait perdre des points** : le `GROUP BY` porte sur **toutes** les colonnes affichées qui ne sont pas agrégées.

### Filtrer après agrégation : HAVING
```sql
SELECT categorie, ROUND(AVG(prix_unitaire), 2) AS prix_moyen
FROM boutique.produits
GROUP BY categorie
HAVING AVG(prix_unitaire) > 20;
```
`WHERE` filtre les lignes **avant**, `HAVING` les groupes **après**.

### MIN / MAX : bornes et fraîcheur
`MAX(date_commande)` = date de la donnée la plus récente : la table est-elle à jour ?
""",
    quizz=[
        qcm("Concept", "La table clients a 12 lignes dont 3 sans email. Que vaut `COUNT(email)` ?", ["9", "12", "3", "NULL"], 0,
            "`COUNT(colonne)` ignore les NULL. `COUNT(*)` donnerait 12."),
        calcul("Calcul", "12 clients, `COUNT(email)` = 9. Combien d'emails manquants ?", 3,
               "`COUNT(*) - COUNT(email)` = 12 − 9 = 3.", tolerance=0),
        trou("Syntaxe", "Complète pour compter les villes **différentes** :", ["DISTINCT"], "Sans DISTINCT on compterait les lignes non nulles.",
             code="SELECT COUNT(____ ville) FROM boutique.clients;", lang="sql"),
        trou("Syntaxe", "Complète pour ne garder que les catégories dont le prix moyen dépasse 20 € :", ["HAVING"],
             "Condition sur un agrégat → HAVING.",
             code="SELECT categorie, AVG(prix_unitaire)\nFROM boutique.produits\nGROUP BY categorie\n____ AVG(prix_unitaire) > 20;", lang="sql"),
        qcm("Débogage", "Pourquoi cette requête est refusée ?",
            ["ville est affichée mais n'est ni agrégée ni dans le GROUP BY", "COUNT ne s'utilise pas avec statut", "Il manque ORDER BY", "Il faut HAVING"], 0,
            "Toutes les colonnes affichées non agrégées vont dans le GROUP BY : `GROUP BY ville, statut`.",
            code="SELECT ville, statut, COUNT(*)\nFROM commandes_clients\nGROUP BY statut;", lang="sql"),
        vf("Concept", "Le GROUP BY doit contenir toutes les colonnes du SELECT qui ne sont pas agrégées.", True,
           "C'est l'un des trois points qui font perdre des points selon le référentiel."),
        qcm("Concept", "WHERE ou HAVING : lequel filtre les groupes après le calcul de l'agrégat ?", ["HAVING", "WHERE", "Les deux", "Aucun"], 0,
            "WHERE filtre les lignes avant regroupement, HAVING les groupes après."),
        calcul("Piège", "Colonne age : 34, NULL, 52. Que vaut `AVG(age)` ?", 43,
               "AVG ignore les NULL : (34 + 52) / 2 = 43."),
        qcm("Cas métier", "À quoi sert `SELECT MAX(date_commande) FROM boutique.commandes` dans un contrôle ?",
            ["Vérifier la fraîcheur des données : jusqu'à quand la table est à jour", "Trouver la plus grosse commande", "Compter les commandes", "Trier les commandes"], 0,
            "MIN/MAX sur une date donnent les bornes de la période couverte."),
        calcul("Prédire la sortie", "Lignes : Lyon 2, Lyon 3, Paris 5, Lille 1. Combien de lignes renvoie `GROUP BY ville HAVING SUM(nb) > 3` ?", 2,
               "Lyon = 5, Paris = 5, Lille = 1 → Lyon et Paris.", tolerance=0),
        qcm("Syntaxe", "Comment afficher un prix moyen arrondi à 2 décimales ?",
            ["ROUND(AVG(prix_unitaire), 2)", "AVG(ROUND(prix_unitaire))", "ROUND(prix_unitaire, 2)", "AVG(prix_unitaire, 2)"], 0,
            "On arrondit le résultat de l'agrégat."),
        qcm("Syntaxe", "Nombre de commandes par client **et** par statut :",
            ["GROUP BY client_id, statut", "GROUP BY client_id AND statut", "GROUP BY (client_id + statut)", "Deux GROUP BY successifs"], 0,
            "On liste les colonnes séparées par des virgules."),
        assoc("Concept", "Associe chaque écriture à ce qu'elle compte :",
              [("COUNT(*)", "Les lignes"), ("COUNT(email)", "Les valeurs non nulles"), ("COUNT(DISTINCT email)", "Les valeurs uniques")],
              "Trois questions différentes, trois fonctions."),
        vf("Concept", "SUM et AVG ignorent les valeurs NULL.", True, "Comme COUNT(colonne). Seul COUNT(*) compte toutes les lignes."),
        qcm("Cas métier", "Combien de clients différents ont commandé ?",
            ["SELECT COUNT(DISTINCT client_id) FROM boutique.commandes", "SELECT COUNT(client_id) FROM boutique.commandes",
             "SELECT COUNT(*) FROM boutique.clients", "SELECT SUM(client_id) FROM boutique.commandes"], 0,
            "Un client avec 3 commandes ne compte qu'une fois avec DISTINCT."),
    ],
    exercices=[
        exo_sql("Profil de la table clients",
                "En **une seule ligne** : le nombre de clients (`nb_clients`), le nombre d'emails renseignés (`nb_emails`) et le nombre de villes différentes (`nb_villes`).",
                "SELECT\n    \nFROM boutique.clients;",
                "SELECT\n    COUNT(*)              AS nb_clients,\n    COUNT(email)          AS nb_emails,\n    COUNT(DISTINCT ville) AS nb_villes\nFROM boutique.clients;",
                indices=["Trois COUNT différents dans le même SELECT.", "Les lignes / les valeurs non nulles / les valeurs uniques."],
                notion="COUNT(*), COUNT(col), COUNT(DISTINCT)"),
        exo_sql("Commandes par statut",
                "Nombre de commandes par `statut` (colonnes `statut`, `nb_commandes`).",
                "SELECT statut, ...\nFROM boutique.commandes\n",
                "SELECT statut, COUNT(*) AS nb_commandes\nFROM boutique.commandes\nGROUP BY statut;",
                indices=["COUNT(*) + GROUP BY sur la colonne affichée."], notion="GROUP BY"),
        exo_sql("Fraîcheur des données",
                "Quelle période couvre la table commandes ? Affiche la date de la **première** (`premiere_commande`) et de la **dernière** commande (`derniere_commande`).",
                "SELECT\n    \nFROM boutique.commandes;",
                "SELECT\n    MIN(date_commande) AS premiere_commande,\n    MAX(date_commande) AS derniere_commande\nFROM boutique.commandes;",
                indices=["Les bornes d'une colonne : MIN et MAX."], notion="MIN, MAX"),
        exo_sql("Grosses commandes",
                "Pour chaque commande : le nombre de lignes (`nb_lignes`) et la quantité totale (`quantite_totale`). Ne garde que les commandes dont la quantité totale est **d'au moins 3**.",
                "SELECT commande_id, ...\nFROM boutique.lignes_commande\n",
                "SELECT\n    commande_id,\n    COUNT(*)      AS nb_lignes,\n    SUM(quantite) AS quantite_totale\nFROM boutique.lignes_commande\nGROUP BY commande_id\nHAVING SUM(quantite) >= 3;",
                indices=["On regroupe par commande.", "La condition porte sur un agrégat : ce n'est pas WHERE."],
                controle=controle_contient("HAVING"), notion="HAVING"),
        exo_sql("Commandes par client et par statut",
                "Nombre de commandes par `client_id` **et** par `statut`, en ignorant les commandes sans client. Trie par client.",
                "SELECT client_id, statut, ...\nFROM boutique.commandes\n",
                "SELECT client_id, statut, COUNT(*) AS nb_commandes\nFROM boutique.commandes\nWHERE client_id IS NOT NULL\nGROUP BY client_id, statut\nORDER BY client_id;",
                indices=["Deux colonnes affichées non agrégées → deux colonnes dans le GROUP BY.", "Le filtre sur les lignes vient avant le GROUP BY."],
                notion="GROUP BY multi-colonnes"),
        exo_sql("Prix moyen par catégorie",
                "Prix moyen **arrondi à 2 décimales** par catégorie (`categorie`, `prix_moyen`), seulement pour les catégories dont le prix moyen dépasse **20 €**.",
                "SELECT categorie, ...\nFROM boutique.produits\n",
                "SELECT categorie, ROUND(AVG(prix_unitaire), 2) AS prix_moyen\nFROM boutique.produits\nGROUP BY categorie\nHAVING AVG(prix_unitaire) > 20;",
                indices=["ROUND(AVG(...), 2).", "Filtre sur la moyenne → HAVING."],
                explication="Remarque : le prix moyen de l'informatique est faussé par le casque à −59 € : une valeur impossible qu'on traitera au chapitre contrôle qualité.",
                notion="AVG, ROUND, HAVING"),
    ],
)

sql3 = chapitre_v2(
    "sql3", "Jointures : relier deux, puis trois tables",
    "Dès qu'on demande un nom plutôt qu'un code, on joint",
    notions=[("JOIN, ou INNER JOIN", M), ("LEFT JOIN", M), ("ON", M), ("joindre trois tables", M), ("USING", U)],
    hors_programme=["RIGHT JOIN, FULL OUTER JOIN, CROSS JOIN", "auto-jointure"],
    fiche="""
### INNER JOIN vs LEFT JOIN
| Jointure | Garde |
|---|---|
| `JOIN` / `INNER JOIN` | les lignes qui se correspondent **des deux côtés** |
| `LEFT JOIN` | **toute** la table de gauche, NULL quand rien ne correspond |

```sql
SELECT co.commande_id, cl.nom, cl.prenom
FROM boutique.commandes AS co
JOIN boutique.clients   AS cl ON co.client_id = cl.client_id;

-- même nom de clé des deux côtés :
SELECT * FROM boutique.lignes_commande JOIN boutique.produits USING (produit_id);
```

### Trois tables (ou plus) : des JOIN à la suite
```sql
SELECT p.categorie, SUM(l.quantite) AS quantite_vendue
FROM boutique.lignes_commande AS l
JOIN boutique.produits  AS p  ON l.produit_id  = p.produit_id
JOIN boutique.commandes AS co ON l.commande_id = co.commande_id
WHERE co.statut = 'livrée'
GROUP BY p.categorie;
```
Partir de la table la plus détaillée (les lignes), puis enrichir.

### Pièges
- La question demande un **nom** (client, produit) → la jointure est **obligatoire**
- Clé absente ou NULL → la ligne disparaît d'un INNER JOIN : compare les nombres de lignes
- Colonne « ambiguous » → préfixer avec l'alias de table
""",
    quizz=[
        qcm("Concept", "Que garde un INNER JOIN entre commandes et clients ?",
            ["Les commandes dont le client existe dans la table clients", "Toutes les commandes", "Tous les clients", "Toutes les combinaisons"], 0,
            "Une commande dont le client_id est inconnu (ou vide) disparaît."),
        trou("Syntaxe", "Complète pour garder **tous les clients**, même sans commande :", ["LEFT JOIN", "LEFT OUTER JOIN"],
             "La table du FROM est la table de gauche.",
             code="SELECT cl.nom, co.commande_id\nFROM boutique.clients AS cl\n____ boutique.commandes AS co ON cl.client_id = co.client_id;", lang="sql"),
        calcul("Prédire la sortie", "Clients : A, B, C. Commandes : A (2), B (1). Combien de lignes avec `clients LEFT JOIN commandes` ?", 4,
               "A × 2 + B × 1 + C (avec NULL) = 4.", tolerance=0),
        calcul("Prédire la sortie", "Mêmes tables avec un `INNER JOIN`. Combien de lignes ?", 3, "C disparaît.", tolerance=0),
        trou("Syntaxe", "Quel mot-clé introduit la condition de jointure ?", ["ON"], "`JOIN table ON a.cle = b.cle`."),
        qcm("Syntaxe", "Quand peut-on écrire `USING (produit_id)` au lieu de `ON` ?",
            ["Quand la clé porte exactement le même nom dans les deux tables", "Toujours", "Seulement en LEFT JOIN", "Jamais en BigQuery"], 0,
            "`USING` est un raccourci de `ON l.produit_id = p.produit_id`."),
        qcm("Concept", "La question est : « Quel **client** a le plus commandé ? ». Que faut-il ?",
            ["Joindre commandes et clients pour afficher le nom", "Afficher le client_id suffit", "Un LEFT JOIN avec produits", "Une sous-requête obligatoire"], 0,
            "Un nom plutôt qu'un code → la jointure devient obligatoire. Un des trois points qui font perdre des points."),
        qcm("Syntaxe", "Comment joindre lignes_commande, produits et commandes ?",
            ["Deux JOIN à la suite, chacun avec sa condition ON", "Un seul JOIN avec trois tables", "JOIN ... AND JOIN", "Ce n'est pas possible"], 0,
            "`FROM l JOIN p ON ... JOIN co ON ...`."),
        qcm("Débogage", "Erreur « Column name client_id is ambiguous ». Correction ?",
            ["Préfixer : co.client_id ou cl.client_id", "Renommer la table", "Supprimer la jointure", "Ajouter DISTINCT"], 0,
            "La colonne existe dans les deux tables : on précise laquelle."),
        vf("Piège", "Une commande dont le client_id est NULL apparaît dans le résultat d'un INNER JOIN avec clients.", False,
           "NULL ne correspond à rien : la ligne est perdue. Avec LEFT JOIN depuis commandes, elle resterait."),
        qcm("Méthode", "De quelle table partir pour calculer un CA par catégorie ?",
            ["La plus détaillée : lignes_commande, puis enrichir avec produits", "produits", "clients", "Peu importe"], 0,
            "On part des faits (les lignes vendues) et on ajoute les descriptions."),
        qcm("Contrôle", "Avant jointure : 20 commandes. Après INNER JOIN avec clients : 18. Que fais-tu ?",
            ["Je cherche les 2 commandes perdues (client inconnu ou vide) et je décide quoi en faire", "Rien", "Je passe en CROSS JOIN", "Je supprime les 2 commandes de la base"], 0,
            "Comparer les nombres de lignes avant/après : réflexe de contrôle."),
        assoc("Concept", "Associe :",
              [("INNER JOIN", "Seulement ce qui correspond des deux côtés"), ("LEFT JOIN", "Toute la table de gauche"),
               ("ON", "La condition de jointure"), ("USING", "Raccourci quand la clé a le même nom")],
              "Les 4 notions de jointure du référentiel."),
        vf("Programme", "RIGHT JOIN, FULL OUTER JOIN et CROSS JOIN sont à réviser pour la certification.", False,
           "Le référentiel les classe « inutile ». Un RIGHT JOIN s'écrit de toute façon en LEFT JOIN en inversant les tables."),
        calcul("Prédire la sortie", "lignes_commande : 26 lignes, chaque produit_id existe dans produits. Combien de lignes après `lignes_commande JOIN produits` ?", 26,
               "Clé unique côté produits et toujours trouvée : autant de lignes qu'au départ.", tolerance=0),
    ],
    exercices=[
        exo_sql("Commandes avec le nom du client",
                "Affiche `commande_id`, `date_commande`, `nom`, `prenom` pour chaque commande dont le client est connu.",
                "SELECT ...\nFROM boutique.commandes AS co\nJOIN ...",
                "SELECT co.commande_id, co.date_commande, cl.nom, cl.prenom\nFROM boutique.commandes AS co\nJOIN boutique.clients AS cl ON co.client_id = cl.client_id;",
                indices=["Clé commune : client_id.", "Préfixe chaque colonne par l'alias de sa table."],
                explication="18 lignes sur 20 : la commande 1009 (client 99 inconnu) et la 1020 (client vide) disparaissent.",
                notion="JOIN ... ON"),
        exo_sql("Tous les clients, même sans commande",
                "Affiche `nom` et `commande_id` pour **tous** les clients (ceux sans commande apparaissent avec un vide).",
                "SELECT cl.nom, co.commande_id\nFROM boutique.clients AS cl\n",
                "SELECT cl.nom, co.commande_id\nFROM boutique.clients AS cl\nLEFT JOIN boutique.commandes AS co ON cl.client_id = co.client_id;",
                indices=["La table à garder en entier est dans le FROM.", "LEFT JOIN."],
                explication="Laurent et Garcia n'ont jamais commandé : commande_id est vide pour eux.", notion="LEFT JOIN"),
        exo_sql("Commandes par ville",
                "Nombre de commandes par `ville` du client (`ville`, `nb_commandes`).",
                "SELECT ...\nFROM boutique.commandes AS co\n",
                "SELECT cl.ville, COUNT(*) AS nb_commandes\nFROM boutique.commandes AS co\nJOIN boutique.clients AS cl ON co.client_id = cl.client_id\nGROUP BY cl.ville;",
                indices=["La ville est dans clients : jointure.", "Puis GROUP BY sur la ville."], notion="JOIN + GROUP BY"),
        exo_sql("Montant de chaque ligne",
                "Pour chaque ligne de commande : `ligne_id`, `nom_produit`, `quantite` et `montant` (= quantité × prix). Utilise **USING**.",
                "SELECT ...\nFROM boutique.lignes_commande\nJOIN boutique.produits USING (...)",
                "SELECT ligne_id, nom_produit, quantite, quantite * prix_unitaire AS montant\nFROM boutique.lignes_commande\nJOIN boutique.produits USING (produit_id);",
                indices=["La clé commune s'appelle pareil dans les deux tables."], controle=controle_contient("USING"), notion="USING"),
        exo_sql("Trois tables : quantité vendue par catégorie",
                "Quantité vendue (`quantite_vendue`) par `categorie`, **uniquement pour les commandes livrées**. Trois tables : lignes_commande, produits, commandes.",
                "SELECT p.categorie, ...\nFROM boutique.lignes_commande AS l\nJOIN ...\nJOIN ...",
                "SELECT p.categorie, SUM(l.quantite) AS quantite_vendue\nFROM boutique.lignes_commande AS l\nJOIN boutique.produits  AS p  ON l.produit_id  = p.produit_id\nJOIN boutique.commandes AS co ON l.commande_id = co.commande_id\nWHERE co.statut = 'livrée'\nGROUP BY p.categorie;",
                indices=["Le statut est dans commandes, la catégorie dans produits, la quantité dans lignes_commande.",
                         "Deux JOIN à la suite, chacun avec son ON.", "WHERE sur le statut, GROUP BY sur la catégorie."],
                notion="joindre trois tables"),
        exo_sql("Le produit le plus vendu",
                "Quel **produit** (son nom) a été le plus vendu en quantité, toutes commandes confondues ? Affiche `nom_produit` et `quantite_totale`, une seule ligne.",
                "SELECT ...\nFROM boutique.lignes_commande AS l\n",
                "SELECT p.nom_produit, SUM(l.quantite) AS quantite_totale\nFROM boutique.lignes_commande AS l\nJOIN boutique.produits AS p ON l.produit_id = p.produit_id\nGROUP BY p.nom_produit\nORDER BY quantite_totale DESC\nLIMIT 1;",
                indices=["On demande un nom : jointure obligatoire.", "GROUP BY, puis tri décroissant et LIMIT 1."],
                notion="nom plutôt que code"),
    ],
)

sql4 = chapitre_v2(
    "sql4", "Sous-requêtes, CTE et création de tables",
    "Comparer à un calcul, découper, enregistrer un résultat",
    notions=[("sous-requête dans le WHERE", M), ("CREATE TABLE AS SELECT", M), ("CREATE OR REPLACE TABLE", M),
             ("créer un dataset", M), ("sous-requête avec IN", U), ("WITH, les CTE", U)],
    hors_programme=["EXISTS, sous-requête corrélée", "UNION, INTERSECT, EXCEPT"],
    fiche="""
### Sous-requête dans le WHERE : comparer à un calcul fait sur la même table
```sql
SELECT nom_produit, prix_unitaire
FROM boutique.produits
WHERE prix_unitaire > (SELECT AVG(prix_unitaire) FROM boutique.produits);
```
### Sous-requête avec IN / NOT IN
```sql
SELECT client_id, nom FROM boutique.clients
WHERE client_id NOT IN (SELECT client_id FROM boutique.commandes
                        WHERE client_id IS NOT NULL);   -- sinon NOT IN ne renvoie rien !
```
### CTE : une sous-requête nommée, plus lisible
```sql
WITH ca_commande AS (
    SELECT l.commande_id, SUM(l.quantite * p.prix_unitaire) AS ca
    FROM boutique.lignes_commande AS l
    JOIN boutique.produits AS p USING (produit_id)
    GROUP BY l.commande_id
)
SELECT * FROM ca_commande WHERE ca > (SELECT AVG(ca) FROM ca_commande);
```
### Créer un dataset et une table (BigQuery)
```sql
CREATE SCHEMA analyse;                         -- un dataset = le conteneur des tables
CREATE OR REPLACE TABLE analyse.ca_categorie AS
SELECT p.categorie, SUM(l.quantite * p.prix_unitaire) AS ca
FROM boutique.lignes_commande AS l
JOIN boutique.produits AS p USING (produit_id)
GROUP BY p.categorie;
```
`CREATE OR REPLACE` : on peut relancer la requête sans erreur « table already exists ».
""",
    quizz=[
        qcm("Syntaxe", "Comment lister les produits plus chers que la moyenne ?",
            ["WHERE prix_unitaire > (SELECT AVG(prix_unitaire) FROM boutique.produits)", "WHERE prix_unitaire > AVG(prix_unitaire)",
             "HAVING prix_unitaire > AVG(prix_unitaire)", "WHERE prix_unitaire > AVERAGE"], 0,
            "Un agrégat ne va pas directement dans le WHERE : la sous-requête le calcule d'abord."),
        calcul("Prédire la sortie", "Prix : 10, 20, 30, 60. Combien de produits sont strictement au-dessus de la moyenne ?", 1,
               "Moyenne = 30 → seul 60.", tolerance=0),
        qcm("Piège", "`WHERE client_id NOT IN (SELECT client_id FROM commandes)` ne renvoie aucune ligne alors que 2 clients n'ont jamais commandé. Pourquoi ?",
            ["La sous-requête contient un client_id NULL : NOT IN devient « inconnu » pour toutes les lignes", "Bug", "NOT IN est interdit", "Il manque GROUP BY"], 0,
            "Ajoute `WHERE client_id IS NOT NULL` dans la sous-requête (ou passe par un LEFT JOIN ... IS NULL)."),
        trou("Syntaxe", "Quel mot-clé ouvre une CTE ?", ["WITH"], "`WITH nom AS ( ... ) SELECT ... FROM nom`."),
        vf("Syntaxe", "Plusieurs CTE s'écrivent avec un seul WITH, séparées par des virgules.", True, "`WITH a AS (...), b AS (...) SELECT ...`."),
        qcm("Concept", "Principal intérêt d'une CTE ?",
            ["Rendre une sous-requête lisible en lui donnant un nom", "Stocker définitivement les données", "Accélérer toutes les requêtes", "Remplacer les jointures"], 0,
            "Le référentiel la décrit comme « une sous-requête plus lisible »."),
        trou("BigQuery", "Complète pour créer la table, **même si elle existe déjà** :", ["OR REPLACE"],
             "Sinon, relancer la requête échoue : « Already Exists ».",
             code="CREATE ____ TABLE analyse.ca_categorie AS\nSELECT ...", lang="sql"),
        qcm("BigQuery", "Qu'est-ce qu'un dataset dans BigQuery ?",
            ["Le conteneur qui regroupe des tables, dans un projet", "Une table", "Une requête enregistrée", "Un fichier CSV"], 0,
            "Projet → dataset → table : `projet.dataset.table`."),
        qcm("Syntaxe", "Que fait `CREATE TABLE analyse.top AS SELECT ...` ?",
            ["Crée une table remplie avec le résultat du SELECT", "Crée une table vide", "Affiche le résultat sans rien créer", "Crée une vue"], 0,
            "On enregistre un résultat pour le réutiliser (dans Looker Studio par exemple)."),
        vf("Concept", "Une CTE crée une table permanente dans le dataset.", False, "Elle n'existe que pendant l'exécution de la requête."),
        qcm("Syntaxe", "Clients ayant au moins une commande livrée :",
            ["WHERE client_id IN (SELECT client_id FROM boutique.commandes WHERE statut = 'livrée')",
             "WHERE client_id = (SELECT client_id FROM boutique.commandes)", "WHERE statut = 'livrée'", "HAVING statut = 'livrée'"], 0,
            "La sous-requête renvoie une liste, IN teste l'appartenance. `=` planterait si plusieurs lignes."),
        ordre("Méthode", "Remets dans l'ordre la création d'une table d'analyse réutilisable :",
              ["Créer le dataset (une fois)", "Écrire et tester le SELECT", "Le précéder de CREATE OR REPLACE TABLE", "Vérifier la table créée (aperçu, nb de lignes)"],
              "On teste toujours le SELECT seul avant de l'enregistrer."),
        qcm("Débogage", "`WHERE prix_unitaire > (SELECT prix_unitaire FROM boutique.produits)` plante. Pourquoi ?",
            ["La sous-requête renvoie plusieurs valeurs alors qu'on compare à une seule", "Il manque un alias", "Les parenthèses sont interdites", "Il faut un JOIN"], 0,
            "Avec `>`, la sous-requête doit renvoyer une seule valeur (un agrégat par exemple)."),
        assoc("Concept", "Associe :",
              [("Sous-requête dans le WHERE", "Comparer à un calcul fait sur la même table"), ("CTE (WITH)", "Nommer une étape pour la lisibilité"),
               ("CREATE OR REPLACE TABLE", "Enregistrer un résultat, relançable sans erreur"), ("Dataset", "Le conteneur des tables")],
              "Quatre notions du chapitre."),
        vf("Programme", "EXISTS et les sous-requêtes corrélées sont à réviser.", False, "Classés « inutile » dans le référentiel."),
    ],
    exercices=[
        exo_sql("Plus chers que la moyenne",
                "Produits dont le prix est **supérieur au prix moyen** du catalogue : `nom_produit`, `prix_unitaire`.",
                "SELECT nom_produit, prix_unitaire\nFROM boutique.produits\nWHERE prix_unitaire > ( ... );",
                "SELECT nom_produit, prix_unitaire\nFROM boutique.produits\nWHERE prix_unitaire > (SELECT AVG(prix_unitaire) FROM boutique.produits);",
                indices=["La sous-requête calcule une seule valeur : la moyenne."], notion="sous-requête dans le WHERE"),
        exo_sql("Clients avec une commande livrée",
                "`client_id` et `nom` des clients ayant **au moins une commande livrée** (sous-requête avec IN).",
                "SELECT client_id, nom\nFROM boutique.clients\nWHERE client_id IN ( ... );",
                "SELECT client_id, nom\nFROM boutique.clients\nWHERE client_id IN (SELECT client_id FROM boutique.commandes WHERE statut = 'livrée');",
                indices=["La sous-requête renvoie la liste des client_id concernés."], notion="IN (sous-requête)"),
        exo_sql("Clients qui n'ont jamais commandé",
                "`client_id` et `nom` des clients **sans aucune commande**, avec `NOT IN`. Attention au piège.",
                "SELECT client_id, nom\nFROM boutique.clients\nWHERE client_id NOT IN ( ... );",
                "SELECT client_id, nom\nFROM boutique.clients\nWHERE client_id NOT IN (\n    SELECT client_id FROM boutique.commandes WHERE client_id IS NOT NULL\n);",
                indices=["Lance d'abord la version simple : le résultat est vide. Pourquoi ?", "La table commandes contient un client_id vide.",
                         "Exclus les NULL dans la sous-requête."],
                explication="Résultat : Laurent et Garcia. Un seul NULL dans la liste suffit à vider un NOT IN.", notion="NOT IN et NULL"),
        exo_sql("CTE : commandes au-dessus de la moyenne",
                "Avec une **CTE** `ca_commande` (commande_id, ca = Σ quantité × prix), liste les commandes dont le CA est **supérieur au CA moyen** par commande.",
                "WITH ca_commande AS (\n    \n)\nSELECT ...",
                "WITH ca_commande AS (\n    SELECT l.commande_id, SUM(l.quantite * p.prix_unitaire) AS ca\n    FROM boutique.lignes_commande AS l\n    JOIN boutique.produits AS p ON l.produit_id = p.produit_id\n    GROUP BY l.commande_id\n)\nSELECT commande_id, ca\nFROM ca_commande\nWHERE ca > (SELECT AVG(ca) FROM ca_commande);",
                indices=["Étape 1 (la CTE) : CA par commande = jointure lignes/produits + GROUP BY.", "Étape 2 : sous-requête sur la CTE pour la moyenne."],
                controle=controle_contient("WITH"), notion="WITH, CTE"),
        exo_sql("Créer un dataset et une table",
                "Crée le dataset `analyse`, puis la table `analyse.ca_par_categorie` (categorie, ca = Σ quantité × prix). Termine par `SELECT * FROM analyse.ca_par_categorie`.",
                "CREATE SCHEMA analyse;\n\nCREATE TABLE analyse.ca_par_categorie AS\n\n\nSELECT * FROM analyse.ca_par_categorie;",
                "CREATE SCHEMA analyse;\n\nCREATE TABLE analyse.ca_par_categorie AS\nSELECT p.categorie, SUM(l.quantite * p.prix_unitaire) AS ca\nFROM boutique.lignes_commande AS l\nJOIN boutique.produits AS p ON l.produit_id = p.produit_id\nGROUP BY p.categorie;\n\nSELECT * FROM analyse.ca_par_categorie;",
                indices=["Écris et teste d'abord le SELECT seul.", "Puis colle-le après `CREATE TABLE ... AS`."],
                table="analyse.ca_par_categorie", notion="CREATE TABLE AS SELECT, dataset"),
        exo_sql("Une table relançable",
                "Crée (ou remplace) `analyse.clients_actifs` : client_id, nom et nombre de commandes **livrées** (`nb_commandes`). Le script doit pouvoir être lancé deux fois de suite sans erreur : écris la création **deux fois** pour le prouver.",
                "CREATE SCHEMA analyse;\n\n-- 1re exécution\n\n-- 2e exécution (identique)\n\nSELECT * FROM analyse.clients_actifs;",
                "CREATE SCHEMA analyse;\n\nCREATE OR REPLACE TABLE analyse.clients_actifs AS\nSELECT cl.client_id, cl.nom, COUNT(*) AS nb_commandes\nFROM boutique.clients AS cl\nJOIN boutique.commandes AS co ON cl.client_id = co.client_id\nWHERE co.statut = 'livrée'\nGROUP BY cl.client_id, cl.nom;\n\nCREATE OR REPLACE TABLE analyse.clients_actifs AS\nSELECT cl.client_id, cl.nom, COUNT(*) AS nb_commandes\nFROM boutique.clients AS cl\nJOIN boutique.commandes AS co ON cl.client_id = co.client_id\nWHERE co.statut = 'livrée'\nGROUP BY cl.client_id, cl.nom;\n\nSELECT * FROM analyse.clients_actifs;",
                indices=["Avec un simple CREATE TABLE, la 2e création échoue.", "CREATE OR REPLACE TABLE.",
                         "GROUP BY sur client_id ET nom (les deux sont affichés)."],
                table="analyse.clients_actifs", notion="CREATE OR REPLACE TABLE"),
    ],
)

sql5 = chapitre_v2(
    "sql5", "Les requêtes de contrôle qualité",
    "Les 5 requêtes à savoir écrire, et les fonctions qui aident",
    notions=[("valeurs manquantes d'une colonne", M), ("doublons d'une table", M), ("valeurs impossibles", M),
             ("clés absentes de l'autre table", M), ("joindre plusieurs tables et agréger", M),
             ("COALESCE, IFNULL", U), ("CAST, SAFE_CAST", U), ("EXTRACT(YEAR FROM ...)", U),
             ("LENGTH, TRIM, LOWER, UPPER", U), ("REGEXP_CONTAINS", U)],
    hors_programme=["CASE WHEN (en SQL)", "INSERT, UPDATE, DELETE, DROP"],
    fiche="""
### Les cinq requêtes (et pas plus)
```sql
-- 1. Valeurs manquantes d'une colonne
SELECT COUNT(*) - COUNT(email) AS emails_manquants FROM boutique.clients;

-- 2. Doublons : même ÉVÉNEMENT enregistré deux fois (plusieurs colonnes)
SELECT client_id, date_commande, COUNT(*) AS nb
FROM boutique.commandes
GROUP BY client_id, date_commande
HAVING COUNT(*) > 1;

-- 3. Valeurs impossibles
SELECT client_id, age FROM boutique.clients WHERE age < 0 OR age > 120;

-- 4. Clés qui n'existent pas dans l'autre table
SELECT co.commande_id, co.client_id
FROM boutique.commandes AS co
LEFT JOIN boutique.clients AS cl ON co.client_id = cl.client_id
WHERE cl.client_id IS NULL AND co.client_id IS NOT NULL;

-- 5. Joindre plusieurs tables et agréger (voir chapitre jointures)
```
**Un doublon n'est pas toujours une clé répétée** : chaque commande a un id unique, mais deux commandes peuvent décrire le même achat.

### Fonctions utiles
| Fonction | Usage |
|---|---|
| `COALESCE(email, 'non renseigné')` / `IFNULL` | remplacer un NULL |
| `SAFE_CAST(x AS INT64)` | convertir, NULL si impossible |
| `EXTRACT(YEAR FROM date_commande)` | isoler l'année |
| `LENGTH`, `TRIM`, `LOWER`, `UPPER` | repérer un format invalide |
| `REGEXP_CONTAINS(email, r'^[^@]+@[^@]+\\.[a-z]{2,}$')` | valider un format |
""",
    quizz=[
        qcm("Contrôle", "Quelle requête compte les emails manquants ?",
            ["SELECT COUNT(*) - COUNT(email) FROM boutique.clients", "SELECT COUNT(email) FROM boutique.clients WHERE email = NULL",
             "SELECT SUM(email) FROM boutique.clients", "SELECT COUNT(DISTINCT email) FROM boutique.clients"], 0,
            "Toutes les lignes moins les valeurs non nulles. Ou : `WHERE email IS NULL` puis COUNT(*)."),
        vf("Contrôle", "Si une clé (commande_id) n'est jamais répétée, la table ne contient pas de doublon.", False,
           "Le même événement peut être enregistré deux fois avec deux identifiants différents : on cherche alors sur plusieurs colonnes."),
        qcm("Contrôle", "Comment repérer une même commande saisie deux fois avec deux numéros différents ?",
            ["GROUP BY client_id, date_commande (et montant) HAVING COUNT(*) > 1", "GROUP BY commande_id HAVING COUNT(*) > 1",
             "SELECT DISTINCT commande_id", "WHERE commande_id IS NULL"], 0,
            "On regroupe sur les colonnes qui décrivent l'événement."),
        trou("Contrôle", "Complète pour lister les âges impossibles :", ["OR"],
             "Inférieur à 0 OU supérieur à 120 : les deux ne peuvent pas être vrais en même temps, donc OR.",
             code="SELECT client_id, age FROM boutique.clients\nWHERE age < 0 ____ age > 120;", lang="sql"),
        qcm("Contrôle", "Comment trouver les commandes dont le client n'existe pas dans la table clients ?",
            ["LEFT JOIN clients puis WHERE cl.client_id IS NULL", "INNER JOIN clients", "WHERE client_id = 0", "COUNT(DISTINCT client_id)"], 0,
            "Le LEFT JOIN garde la commande ; l'absence de correspondance se lit à NULL côté clients."),
        vf("Contrôle", "Une commande dont le client_id est vide est une « clé orpheline » au même titre que le client 99 inconnu.", False,
           "Clé vide = valeur manquante (requête 1). Clé renseignée mais inconnue = clé orpheline (requête 4). On les distingue dans le rapport."),
        trou("Syntaxe", "Complète pour afficher « non renseigné » à la place d'un email vide :", ["COALESCE", "IFNULL"],
             "COALESCE renvoie la première valeur non nulle.",
             code="SELECT nom, ____(email, 'non renseigné') AS email\nFROM boutique.clients;", lang="sql"),
        qcm("BigQuery", "Que renvoie `SAFE_CAST('12,5' AS FLOAT64)` ?", ["NULL", "12.5", "12", "Une erreur"], 0,
            "SAFE_CAST renvoie NULL au lieu de faire échouer la requête. CAST, lui, planterait."),
        qcm("Syntaxe", "Comment isoler l'année d'une date ?", ["EXTRACT(YEAR FROM date_commande)", "YEAR.date_commande", "date_commande.year", "GET(YEAR, date_commande)"], 0,
            "EXTRACT(YEAR|MONTH|DAY FROM ...)."),
        qcm("Contrôle", "Quelle fonction aide à repérer un code postal qui n'a pas 5 caractères ?", ["LENGTH", "ROUND", "COUNT", "UPPER"], 0,
            "`WHERE LENGTH(TRIM(code_postal)) <> 5`."),
        qcm("Contrôle", "Que repère `WHERE NOT REGEXP_CONTAINS(email, r'@')` ?", ["Les emails sans arobase", "Les emails vides", "Les emails en double", "Les emails valides"], 0,
            "REGEXP_CONTAINS valide un format. Les NULL ne sont ni vrais ni faux : traite-les à part."),
        qcm("Contrôle", "« Pierre » et « pierre » comptent comme deux villes. Quelle fonction pour harmoniser la comparaison ?", ["LOWER (ou UPPER)", "TRIM seul", "ROUND", "CAST"], 0,
            "`LOWER(TRIM(ville))` : même casse, sans espaces parasites."),
        ordre("Méthode", "Remets dans l'ordre un contrôle qualité d'une table :",
              ["Compter les lignes", "Chercher les valeurs manquantes", "Chercher les doublons", "Chercher les valeurs impossibles",
               "Vérifier les clés avec les autres tables", "Commenter chaque requête et noter les décisions"],
              "Les cinq requêtes, commentées."),
        vf("Programme", "CASE WHEN en SQL est un attendu de la certification.", False,
           "Le référentiel le classe « inutile » en SQL (il est « utile » dans un champ calculé Looker Studio)."),
        assoc("Contrôle", "Associe chaque anomalie de la boutique à la requête qui la détecte :",
              [("3 clients sans email", "Valeurs manquantes"), ("Commandes 1017 et 1018 identiques", "Doublons sur plusieurs colonnes"),
               ("Âge de 212 ans", "Valeurs impossibles"), ("Commande du client 99", "Clé absente de l'autre table")],
              "Les données de la boutique contiennent un exemple de chaque."),
    ],
    exercices=[
        exo_sql("Requête 1 : les manquants",
                "En une ligne : nombre d'emails manquants (`emails_manquants`) et d'âges manquants (`ages_manquants`) dans clients.",
                "-- Valeurs manquantes de la table clients\nSELECT\n    \nFROM boutique.clients;",
                "-- Valeurs manquantes de la table clients\nSELECT\n    COUNT(*) - COUNT(email) AS emails_manquants,\n    COUNT(*) - COUNT(age)   AS ages_manquants\nFROM boutique.clients;",
                indices=["COUNT(*) compte tout, COUNT(colonne) seulement les valeurs présentes."], controle=controle_commentaire,
                notion="valeurs manquantes"),
        exo_sql("Requête 2 : le doublon caché",
                "Trouve les commandes enregistrées **deux fois** : même client et même date. Affiche `client_id`, `date_commande`, `nb`.",
                "-- Doublons d'événement dans commandes\nSELECT client_id, date_commande, COUNT(*) AS nb\nFROM boutique.commandes\n",
                "-- Doublons d'événement dans commandes\nSELECT client_id, date_commande, COUNT(*) AS nb\nFROM boutique.commandes\nGROUP BY client_id, date_commande\nHAVING COUNT(*) > 1;",
                indices=["Les commande_id sont tous différents : chercher sur commande_id ne trouvera rien.", "GROUP BY sur les deux colonnes, HAVING COUNT(*) > 1."],
                explication="Commandes 1017 et 1018 du client 2 le 03/06 : même contenu, deux numéros. Probable double clic à valider avec le métier.",
                controle=controle_commentaire, notion="doublons"),
        exo_sql("Requête 3 : les impossibles",
                "Liste les clients dont l'âge est **impossible** (négatif ou supérieur à 120) : `client_id`, `nom`, `age`.",
                "-- Âges impossibles\nSELECT client_id, nom, age\nFROM boutique.clients\n",
                "-- Âges impossibles\nSELECT client_id, nom, age\nFROM boutique.clients\nWHERE age < 0 OR age > 120;",
                indices=["Deux conditions incompatibles entre elles : OR."], controle=controle_commentaire, notion="valeurs impossibles"),
        exo_sql("Requête 4 : les clés orphelines",
                "Commandes dont le `client_id` est **renseigné mais n'existe pas** dans clients : `commande_id`, `client_id`.",
                "-- Clés client inconnues\nSELECT co.commande_id, co.client_id\nFROM boutique.commandes AS co\n",
                "-- Clés client inconnues\nSELECT co.commande_id, co.client_id\nFROM boutique.commandes AS co\nLEFT JOIN boutique.clients AS cl ON co.client_id = cl.client_id\nWHERE cl.client_id IS NULL\n  AND co.client_id IS NOT NULL;",
                indices=["LEFT JOIN depuis commandes.", "Pas de correspondance → la colonne côté clients est NULL.", "Exclus les commandes sans client (c'est un autre problème)."],
                controle=controle_commentaire, notion="clés orphelines"),
        exo_sql("Formats d'email invalides",
                "Emails **renseignés** qui ne respectent pas le format `texte@texte.domaine` : `client_id`, `email`. Utilise REGEXP_CONTAINS.",
                "SELECT client_id, email\nFROM boutique.clients\nWHERE ...",
                "SELECT client_id, email\nFROM boutique.clients\nWHERE email IS NOT NULL\n  AND NOT REGEXP_CONTAINS(email, r'^[^@]+@[^@]+\\.[a-z]{2,}$');",
                indices=["Motif possible : r'^[^@]+@[^@]+\\.[a-z]{2,}$'.", "NOT REGEXP_CONTAINS(...) pour garder ceux qui ne correspondent pas.",
                         "Écarte d'abord les NULL."], notion="REGEXP_CONTAINS"),
        exo_sql("Requête 5 : un CA fiable",
                "CA par catégorie (`categorie`, `ca`) en **excluant les anomalies** : commandes non livrées, quantités ≤ 0, prix ≤ 0. Trie par CA décroissant.",
                "-- CA par catégorie, hors anomalies\nSELECT p.categorie, ...\nFROM boutique.lignes_commande AS l\n",
                "-- CA par catégorie, hors anomalies\nSELECT p.categorie, SUM(l.quantite * p.prix_unitaire) AS ca\nFROM boutique.lignes_commande AS l\nJOIN boutique.produits  AS p  ON l.produit_id  = p.produit_id\nJOIN boutique.commandes AS co ON l.commande_id = co.commande_id\nWHERE co.statut = 'livrée'\n  AND l.quantite > 0\n  AND p.prix_unitaire > 0\nGROUP BY p.categorie\nORDER BY ca DESC;",
                indices=["Trois tables : lignes, produits, commandes.", "Trois conditions dans le WHERE.", "GROUP BY catégorie, ORDER BY ca DESC."],
                explication="Le doublon 1017/1018 est encore compté : pour l'exclure, il faudrait d'abord décider (avec le métier) lequel garder.",
                ordre=True, controle=controle_commentaire, notion="joindre et agréger proprement"),
    ],
)

MODULE = {
    "id": "sql", "numero": 1, "titre": "SQL", "icone": "🗄️",
    "description": "Filtrer, agréger, joindre 3 tables, sous-requêtes, créer des tables, contrôler la qualité.",
    "chapitres": [sql1, sql2, sql3, sql4, sql5],
}
