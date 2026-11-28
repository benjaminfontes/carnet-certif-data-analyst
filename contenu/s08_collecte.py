from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_texte

M, U = "a maitriser", "utile"

col1 = chapitre_v2(
    "col1", "Collecter, stocker, automatiser, surveiller",
    "Rien à coder : savoir nommer et justifier",
    notions=[("collecter : script Python, requête SQL, API, connecteur", M), ("stocker : entrepôt, lac, base relationnelle, fichier", M),
             ("automatiser : requête programmée, tâche planifiée, GitHub Actions, Airflow / Prefect", M),
             ("surveiller : journalisation, alertes, contrôles qualité automatisés, table de rejet", M),
             ("fiabiliser : versionnement, tests, documentation, dictionnaire de données", M),
             ("décrire une source en 5 points", M), ("surveiller l'exécution ≠ surveiller la donnée", M), ("piloter : Notion ou tableur, rétroplanning", U)],
    fiche="""
### Les familles d'outils
| Famille | Outils |
|---|---|
| **Collecter** | un script Python, une requête SQL, une API, un connecteur |
| **Stocker** | un entrepôt de données (BigQuery), un lac de données, une base relationnelle, un simple fichier |
| **Automatiser** | une requête programmée, une tâche planifiée (cron), GitHub Actions, un orchestrateur (Airflow, Prefect) |
| **Surveiller** | la journalisation (logs), les alertes vers un canal d'équipe, les contrôles qualité automatisés, une **table de rejet** |
| **Fiabiliser** | le versionnement du code (Git), les tests, la documentation, un **dictionnaire de données** |
| **Piloter** | Notion ou un tableur, pour le **rétroplanning** (sous forme de calendrier, avec capture) |

### Décrire une source de données : les 5 points
1. son **format** (CSV, JSON, table SQL…)
2. la **structure** de ses fichiers ou tables
3. ses **principales variables**
4. sa **disponibilité** (où, qui y a accès, comment) ← souvent oublié
5. sa **fréquence de mise à jour** ← souvent oublié

### La distinction à avoir comprise
- **Surveiller l'exécution** : le traitement a-t-il tourné ? sans erreur ? à l'heure ? (logs, alerte si échec)
- **Surveiller la donnée** : ce qu'il a produit est-il juste ? (nb de lignes, manquants, doublons, valeurs impossibles, fraîcheur → table de rejet, alerte si anomalie)

Un traitement peut **réussir** techniquement et produire une donnée **fausse**.

### Entrepôt vs lac
- **Entrepôt** : données structurées, nettoyées, prêtes à requêter (SQL)
- **Lac** : données brutes de tous formats, stockées telles quelles
""",
    quizz=[
        assoc("Familles", "Associe chaque outil à sa famille :", [("API", "Collecter"), ("BigQuery", "Stocker"), ("Airflow", "Automatiser"), ("Table de rejet", "Surveiller"), ("Dictionnaire de données", "Fiabiliser")], ""),
        qcm("Familles", "GitHub Actions sert à…", ["Automatiser l'exécution d'un traitement (planifié ou à chaque modification)", "Stocker des données", "Faire des graphiques", "Anonymiser"], 0, ""),
        qcm("Concept", "Entrepôt de données vs lac de données ?", ["Entrepôt : structuré et prêt à requêter ; lac : brut, tous formats", "Identiques", "Le lac est plus petit", "L'entrepôt stocke des images"], 0, ""),
        ordre("Source", "Les 5 points pour décrire une source :", ["Format", "Structure des fichiers ou tables", "Principales variables", "Disponibilité", "Fréquence de mise à jour"], "Les deux derniers sont demandés nommément et souvent oubliés."),
        qcm("Source", "Quels sont les deux points les plus souvent oubliés ?", ["La disponibilité et la fréquence de mise à jour", "Le format et la structure", "Les variables et le format", "Le nom et la taille"], 0, ""),
        qcm("Surveillance", "« Le script de 6 h a planté » relève de…", ["La surveillance de l'exécution", "La surveillance de la donnée", "La fiabilisation", "La collecte"], 0, ""),
        qcm("Surveillance", "« Le fichier du jour contient 40 % de montants vides » relève de…", ["La surveillance de la donnée", "La surveillance de l'exécution", "Le pilotage", "Le stockage"], 0, ""),
        vf("Surveillance", "Si le traitement s'est exécuté sans erreur, la donnée produite est forcément correcte.", False, "C'est toute la distinction : exécution OK ≠ donnée OK."),
        qcm("Surveillance", "À quoi sert une table de rejet ?", ["Stocker les lignes écartées par les contrôles qualité, avec le motif, pour les analyser", "Supprimer les données", "Archiver les logs", "Stocker les mots de passe"], 0, ""),
        qcm("Surveillance", "Une alerte vers un canal d'équipe (Slack, Teams) sert à…", ["Prévenir vite quand un traitement échoue ou qu'un contrôle qualité détecte une anomalie", "Discuter du projet", "Remplacer les logs", "Stocker les données"], 0, ""),
        qcm("Fiabiliser", "Qu'est-ce qu'un dictionnaire de données ?", ["La description de chaque variable : nom, type, définition, source, règles", "Un fichier de traduction", "La liste des tables", "Un mot de passe"], 0, ""),
        qcm("Automatiser", "Rafraîchir chaque nuit une table BigQuery, le plus simple :", ["Une requête programmée", "Airflow obligatoirement", "Le faire à la main", "Un export PDF"], 0, "On choisit l'outil le plus simple qui suffit."),
        qcm("Automatiser", "Quand un orchestrateur (Airflow, Prefect) se justifie-t-il ?", ["Quand plusieurs traitements dépendent les uns des autres et doivent s'enchaîner", "Pour une seule requête", "Pour faire un graphique", "Jamais"], 0, ""),
        qcm("Pilotage", "Sous quelle forme est demandé le rétroplanning ?", ["Un calendrier, avec une capture", "Un paragraphe", "Un tableau de chiffres", "Un graphique circulaire"], 0, ""),
        vf("Concept", "Rien n'est à coder dans cette partie : il faut savoir nommer et justifier.", True, "Référentiel, section 8."),
    ],
    exercices=[
        exo_texte("Décrire une source en 5 points",
                  "Décris la source « export des commandes de la boutique » en 5 points.",
                  "1. Format : fichier CSV, séparateur virgule, encodage UTF-8\n2. Structure : une ligne par commande ; table liée lignes_commande (une ligne par produit commandé) via commande_id\n3. Variables principales : commande_id, client_id, date_commande, statut ; et dans les lignes : produit_id, quantite\n4. Disponibilité : déposé sur le Drive de l'équipe e-commerce, accès en lecture pour l'équipe data\n5. Fréquence de mise à jour : export automatique quotidien à 6 h (données de la veille)",
                  ["Format", "Structure", "Principales variables", "Disponibilité (où, qui, comment)", "Fréquence de mise à jour"],
                  notion="décrire une source"),
        exo_texte("Proposer une chaîne automatisée",
                  "La boutique veut un dashboard des ventes à jour chaque matin. Propose un outil par famille (collecter, stocker, automatiser, surveiller, fiabiliser), en justifiant chaque choix en une ligne.",
                  "Collecter : connecteur / script Python qui récupère l'export CSV quotidien (source unique, simple)\nStocker : entrepôt BigQuery, dataset boutique (requêtable en SQL, connecté à Looker Studio)\nAutomatiser : requête programmée BigQuery à 6 h 30 qui reconstruit la table d'analyse (pas besoin d'orchestrateur pour une seule étape)\nSurveiller : alerte e-mail/Slack si la requête échoue (exécution) + contrôles qualité (manquants, doublons, quantités ≤ 0) qui alimentent une table de rejet (donnée)\nFiabiliser : requêtes versionnées sur GitHub, dictionnaire de données des tables, documentation du traitement",
                  ["Un outil par famille", "Une justification par choix", "Surveillance de l'exécution ET de la donnée", "Choix proportionné (pas d'Airflow pour une seule requête)"],
                  notion="chaîne de traitement"),
        exo_texte("Exécution ou donnée ?",
                  "Classe chaque situation (exécution / donnée) et propose une surveillance : (a) la requête programmée n'a pas tourné dimanche ; (b) la table du jour a 0 ligne ; (c) 15 % des clients ont un âge négatif ; (d) le traitement a pris 3 h au lieu de 10 min.",
                  "(a) Exécution → log + alerte si le job n'a pas réussi à l'heure prévue\n(b) Donnée (le job a pu « réussir ») → contrôle du nombre de lignes, alerte si 0 ou variation anormale\n(c) Donnée → contrôle de valeurs impossibles, lignes envoyées en table de rejet\n(d) Exécution → suivi de la durée dans les logs, alerte au-delà d'un seuil",
                  ["(a) exécution", "(b) donnée", "(c) donnée", "(d) exécution", "Une surveillance concrète par cas"],
                  notion="surveiller exécution vs donnée"),
    ],
)

MODULE = {
    "id": "collecte", "numero": 8, "titre": "Collecte et automatisation", "icone": "⚙️",
    "description": "Familles d'outils, décrire une source, surveiller l'exécution et la donnée.",
    "chapitres": [col1],
}
