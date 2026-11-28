from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_texte

M, U = "a maitriser", "utile"

proj1 = chapitre_v2(
    "proj1", "Gestion de projet, équipe et feedback",
    "Agile, rituels, rôles, méthode DESC, prévenir et traiter un conflit",
    notions=[("une méthode : agile, Scrum, Kanban", M), ("les rituels : sprint, point quotidien, revue, rétrospective", M),
             ("un outil : Notion, Jira, Trello", M), ("backlog priorisé, définition de terminé, jalons datés", M),
             ("l'équipe : data analyst, data engineer, data scientist, ingénieur ML, métier, DPO", M),
             ("les ressources : calcul, stockage, entrepôt, dépôt Git, outil de visualisation", M),
             ("le feedback : méthode DESC (ou SBI)", M), ("prévenir un conflit ≠ le traiter", M)],
    fiche="""
### Méthode et rituels
- **Agile** : livrer par petites itérations, s'adapter aux retours
- **Scrum** : **sprints** de 1 à 4 semaines ; rituels : **planification**, **point quotidien** (15 min), **revue** (on montre ce qui est fait), **rétrospective** (on améliore la façon de travailler)
- **Kanban** : tableau À faire / En cours / Terminé, limite du travail en cours
- Outils : **Notion**, **Jira**, **Trello**

### Organisation
- **Backlog priorisé** : la liste des tâches classées par valeur
- **Définition de terminé** : les critères partagés pour dire qu'une tâche est finie (ex. « requête commentée, testée, documentée, relue »)
- **Jalons datés** + **rétroplanning** (calendrier, avec capture)

### L'équipe d'un projet data
| Rôle | Apporte |
|---|---|
| Data analyst | analyses, indicateurs, dashboards, restitution |
| Data engineer | collecte, pipelines, entrepôt, automatisation |
| Data scientist | modèles, expérimentation |
| Ingénieur ML | mise en production et suivi des modèles |
| Personne du métier | le besoin, la validation, le sens des données |
| DPO | conformité RGPD |

Ressources : du calcul, du stockage, un entrepôt, un dépôt Git, un outil de visualisation.

### Feedback : la méthode DESC
**D**écrire le fait (objectif) · **E**xprimer l'effet (sur moi, sur le projet) · **S**pécifier la demande · **C**onséquence positive si c'est fait.

### Conflits : deux questions distinctes
- **Prévenir** : rituels, rôles définis, décisions écrites, définition de terminé
- **Traiter** une fois là : entretien factuel (DESC), écouter les deux positions, revenir à l'objectif, décider (et écrire la décision)
Préparer une **situation réelle de projet data** : désaccord sur un choix technique ; tension qualité vs date de livraison.
""",
    quizz=[
        assoc("Rituels", "Associe chaque rituel Scrum à son objectif :", [("Point quotidien", "Synchroniser l'équipe et lever les blocages (15 min)"), ("Revue", "Montrer ce qui a été produit pendant le sprint"),
                                                                         ("Rétrospective", "Améliorer la façon de travailler"), ("Planification", "Choisir le contenu du sprint")], ""),
        qcm("Méthode", "Kanban repose sur…", ["Un tableau de flux (à faire / en cours / terminé) et une limite du travail en cours", "Des sprints obligatoires de 2 semaines", "Un chef de projet unique", "Un diagramme de Gantt"], 0, ""),
        qcm("Organisation", "La « définition de terminé » :", ["Les critères partagés pour considérer une tâche comme finie", "La date de fin du projet", "Le dernier sprint", "Le budget"], 0, ""),
        qcm("Organisation", "Un backlog priorisé est…", ["La liste des tâches classées par valeur / urgence", "L'historique des bugs", "Le planning des congés", "Un rapport final"], 0, ""),
        qcm("Rôles", "Qui construit et automatise les pipelines de données ?", ["Le data engineer", "Le data analyst", "Le DPO", "La personne du métier"], 0, ""),
        qcm("Rôles", "Qui garantit la conformité RGPD ?", ["Le DPO", "Le data scientist", "L'ingénieur ML", "Le data analyst seul"], 0, ""),
        qcm("Rôles", "Pourquoi une personne du métier dans l'équipe ?", ["Elle porte le besoin, valide les résultats et donne le sens des données", "Pour coder", "Pour la sécurité", "Elle n'est pas nécessaire"], 0, ""),
        ordre("DESC", "Remets la méthode DESC dans l'ordre :", ["Décrire le fait", "Exprimer l'effet", "Spécifier la demande", "Dire la conséquence"], ""),
        qcm("DESC", "Quelle phrase est un bon « D » (décrire) ?", ["« Les deux dernières requêtes livrées n'étaient pas commentées »", "« Tu es négligent »", "« Tu fais toujours n'importe quoi »", "« Ça ne va pas du tout »"], 0, "Un fait observable, pas un jugement."),
        qcm("Conflit", "Rituels, rôles définis et décisions écrites relèvent de…", ["La prévention du conflit", "Le traitement du conflit", "La rétrospective uniquement", "Rien"], 0, ""),
        vf("Conflit", "Prévenir un conflit et le traiter une fois qu'il est là sont la même chose.", False, "Deux questions distinctes, les deux doivent être traitées."),
        qcm("Conflit", "Situation typique à préparer pour un projet data :", ["Tension entre la qualité d'un résultat et la date de livraison", "Une généralité sur la communication", "Un conflit de voisinage", "Le choix de la couleur du logo"], 0, ""),
        qcm("Outils", "Quel outil pour un tableau Kanban simple ?", ["Trello (ou Notion, Jira)", "BigQuery", "matplotlib", "scikit-learn"], 0, ""),
        qcm("Ressources", "Une ressource indispensable pour versionner le code d'un projet data :", ["Un dépôt Git", "Un camembert", "Un PDF", "Un tableur"], 0, ""),
        qcm("DESC", "SBI est…", ["Une méthode de feedback proche : Situation, Behaviour (comportement), Impact", "Un outil Scrum", "Un modèle ML", "Une norme RGPD"], 0, ""),
    ],
    exercices=[
        exo_texte("Un feedback en DESC",
                  "Un collègue data engineer livre régulièrement des tables sans prévenir quand le schéma change, ce qui casse ton dashboard. Rédige ton feedback avec la méthode DESC (4 phrases).",
                  "D — Les deux dernières mises à jour de la table commandes ont renommé des colonnes sans annonce préalable.\nE — Le dashboard des ventes a affiché des erreurs lundi matin pendant le comité, et j'ai passé deux heures à corriger.\nS — Peux-tu annoncer les changements de schéma dans le canal de l'équipe au moins un jour avant, et les noter dans le dictionnaire de données ?\nC — On évitera les dashboards cassés devant la direction, et je pourrai adapter les requêtes à l'avance.",
                  ["D : fait observable, sans jugement", "E : effet concret sur le projet", "S : demande précise et réalisable", "C : conséquence positive"],
                  notion="DESC"),
        exo_texte("Prévenir puis traiter un conflit",
                  "Le data scientist veut deux semaines de plus pour améliorer le modèle ; le responsable métier veut une livraison vendredi. (1) Comment ce conflit aurait-il pu être prévenu ? (2) Comment le traites-tu maintenant ?",
                  "(1) Prévenir : définition de terminé écrite dès le départ (« rappel ≥ 70 % sur le test »), jalons datés validés par le métier, revue de sprint régulière pour voir l'avancement, décisions consignées.\n(2) Traiter : réunir les deux personnes, faire exposer les faits (performance actuelle, enjeu de la date), revenir à l'objectif métier, proposer un compromis (livrer vendredi une version 1 qui atteint le seuil minimal + amélioration planifiée au sprint suivant), écrire la décision et la partager.",
                  ["Partie prévention distincte", "Mesures de prévention concrètes (DoD, jalons, rituels, décisions écrites)", "Partie traitement factuelle", "Compromis décidé et écrit", "Contexte data réaliste"],
                  notion="conflit"),
        exo_texte("Organiser le projet",
                  "Pour un projet de 6 semaines « dashboard ventes + modèle de désabonnement », propose : la méthode, les rituels, l'outil, l'équipe (rôles), 5 éléments du backlog priorisé, et une définition de terminé.",
                  "Méthode : Scrum, 3 sprints de 2 semaines. Rituels : planification, point quotidien 15 min, revue et rétrospective à chaque fin de sprint. Outil : Notion (backlog + rétroplanning en calendrier).\nÉquipe : data analyst (dashboard), data engineer (pipeline BigQuery), data scientist (modèle), personne du métier (validation), DPO (conformité).\nBacklog priorisé : 1. contrôle qualité des données ; 2. table d'analyse ventes ; 3. dashboard Looker (scores + barres) ; 4. modèle de désabonnement v1 ; 5. recommandations et restitution.\nDéfinition de terminé : code versionné sur Git, requêtes commentées, contrôles qualité passés, relu par un pair, validé par le métier.",
                  ["Méthode + rituels cohérents", "Outil nommé", "Rôles adaptés", "Backlog priorisé", "Définition de terminé vérifiable"],
                  notion="organisation"),
    ],
)

MODULE = {
    "id": "projet", "numero": 11, "titre": "Gestion de projet et équipe", "icone": "🤝",
    "description": "Scrum, Kanban, rituels, rôles, DESC, conflits.",
    "chapitres": [proj1],
}
