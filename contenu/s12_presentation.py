from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_texte

M, U = "a maitriser", "utile"

pres1 = chapitre_v2(
    "pres1", "La présentation et l'oral",
    "Suivre le template, une idée par diapo, se placer en personne qui propose",
    notions=[("suivre le plan imposé, ne supprimer aucune rubrique", M), ("une diapositive porte une idée", M), ("des phrases courtes", M),
             ("chaque chiffre affiché doit pouvoir être expliqué", M), ("une capture du rétroplanning plutôt qu'un texte", M),
             ("se placer en personne qui propose", M), ("le plan pour présenter un projet à une direction", M), ("l'oral : durée, voix, caméra", M)],
    fiche="""
### Les diapositives
- Le **plan est imposé** par le template : on le suit, on **ne supprime aucune rubrique**
- **Une diapositive = une idée** ; des **phrases courtes**, pas de paragraphes
- **Chaque chiffre affiché** doit pouvoir être expliqué (d'où il vient, comment il est calculé)
- Le rétroplanning : une **capture** du calendrier, pas un texte qui le décrit
- On se place en **personne qui propose** (« Je recommande… »), pas qui demande une autorisation (« Est-ce qu'on pourrait… ? »)

### Le plan qui marche devant une direction
1. le **problème** ou l'opportunité
2. la **solution** recommandée
3. les **bénéfices** attendus
4. les **ressources** nécessaires
5. les **risques** et les contraintes
6. les **prochaines étapes**

### L'oral
- Respecter la durée **à la minute** ; s'être **chronométré** au moins une fois en conditions réelles
- S'appuyer sur ses diapositives, **ne rien produire de neuf**
- Parler assez fort, pas trop vite, **regarder la caméra**
- Prévoir sa **pièce d'identité** si elle est demandée
- Vérifier que la **bulle de caméra** ne recouvre pas le contenu des diapositives
""",
    quizz=[
        qcm("Diapos", "Une rubrique du template ne te semble pas pertinente. Que fais-tu ?", ["Je la garde et je la remplis, même brièvement", "Je la supprime", "Je la fusionne avec une autre", "Je la mets en annexe cachée"], 0, "On ne supprime aucune rubrique."),
        qcm("Diapos", "Combien d'idées par diapositive ?", ["Une", "Trois", "Autant que possible", "Aucune, que des chiffres"], 0, ""),
        vf("Diapos", "Il est acceptable d'afficher un chiffre qu'on ne sait pas expliquer s'il est impressionnant.", False, "Chaque chiffre affiché doit pouvoir être expliqué."),
        qcm("Diapos", "Comment présenter le rétroplanning ?", ["Une capture du calendrier", "Un paragraphe descriptif", "Une liste de dates en texte", "Oralement seulement"], 0, ""),
        qcm("Posture", "Quelle formulation adopter ?", ["« Je recommande de déployer le modèle sur la région Nord en mars »", "« Est-ce qu'on pourrait éventuellement essayer ? »", "« Je ne sais pas si c'est possible »", "« À vous de voir »"], 0, "Personne qui propose."),
        ordre("Plan", "Remets dans l'ordre le plan pour une direction :", ["Le problème ou l'opportunité", "La solution recommandée", "Les bénéfices attendus", "Les ressources nécessaires", "Les risques et contraintes", "Les prochaines étapes"], ""),
        qcm("Oral", "La durée annoncée est de 10 minutes. Objectif ?", ["Tenir 10 minutes à la minute", "Faire 15 minutes pour tout dire", "Faire 5 minutes", "Peu importe"], 0, ""),
        qcm("Oral", "Comment se préparer à la durée ?", ["Se chronométrer au moins une fois en conditions réelles", "Improviser", "Lire ses notes", "Supprimer des rubriques"], 0, ""),
        qcm("Oral", "Pendant l'oral, un juré pose une question. Tu…", ["T'appuies sur tes diapositives et ce que tu as produit", "Ouvres un nouveau notebook pour calculer en direct", "Inventes un chiffre", "Changes de sujet"], 0, "Ne rien produire de neuf."),
        qcm("Oral", "Vérification technique avant de commencer :", ["La bulle de caméra ne cache pas le contenu des diapositives", "La couleur du fond d'écran", "Le volume de la musique", "La taille du fichier"], 0, ""),
        qcm("Oral", "Où regarder pendant une présentation en visio ?", ["La caméra", "Ses notes", "Le plafond", "Son second écran"], 0, ""),
        qcm("Diapos", "Quel style de texte ?", ["Des phrases courtes", "Des paragraphes complets", "Des citations longues", "Le code complet"], 0, ""),
        vf("Oral", "Il faut prévoir sa pièce d'identité si elle est demandée.", True, ""),
        assoc("Plan", "Associe :", [("Bénéfices", "Ce que l'entreprise y gagne"), ("Ressources", "Ce qu'il faut (personnes, outils, budget)"),
                                     ("Risques", "Ce qui peut mal tourner et comment on le limite"), ("Prochaines étapes", "Ce qu'on fait dès demain")], ""),
        qcm("Diapos", "Un graphique sur une diapo doit…", ["Porter un titre-message et des chiffres explicables", "Être le plus coloré possible", "Être un camembert", "Ne pas avoir de titre"], 0, ""),
    ],
    exercices=[
        exo_texte("Le plan en 6 diapositives",
                  "Rédige le titre et une phrase courte pour chacune des 6 diapositives d'une présentation à la direction : « Recommandation de produits sur la boutique ».",
                  "1. Problème : 70 % des visiteurs quittent une fiche produit sans rien ajouter au panier.\n2. Solution : afficher 4 produits similaires sur chaque fiche, calculés par ressemblance.\n3. Bénéfices : +5 à 10 % de panier moyen attendus, mesurés par un test A/B.\n4. Ressources : 1 data analyst et 1 data engineer, 6 semaines ; un modèle préentraîné ; BigQuery.\n5. Risques : enfermement sur les best-sellers (part réservée à la nouveauté) ; produits nouveaux sans historique (recommandation par contenu).\n6. Prochaines étapes : test A/B sur 50 % du trafic en mars, décision de généralisation en avril.",
                  ["6 rubriques dans l'ordre", "Une idée par diapo, phrases courtes", "Chiffres explicables", "Posture de proposition", "Risques avec mesures"],
                  notion="plan direction"),
        exo_texte("Réécrire en personne qui propose",
                  "Réécris ces phrases : (a) « On pourrait peut-être essayer un modèle si vous êtes d'accord ? » (b) « Je ne suis pas sûr que les données soient bonnes. » (c) « Il faudrait voir s'il y a du budget. »",
                  "(a) « Je recommande de tester un modèle de prédiction des désabonnements sur le trimestre prochain. »\n(b) « Les données contiennent 3 types d'anomalies que j'ai corrigées ; le CA présenté en tient compte. »\n(c) « Le projet nécessite 6 semaines d'un data analyst et d'un data engineer ; je propose de démarrer en mars. »",
                  ["Formulations affirmatives", "Recommandation explicite", "Chiffres ou faits à l'appui", "Plus aucune demande d'autorisation"],
                  notion="posture"),
    ],
)

rend1 = chapitre_v2(
    "rend1", "La forme des rendus",
    "Elle ne teste aucune compétence… et elle fait perdre des points",
    notions=[("nommer ses fichiers exactement comme demandé, à la casse près", M), ("copier un notebook fourni dans son Drive avant d'y travailler", M),
             ("répondre dans les emplacements prévus", M), ("lire tout l'énoncé avant de commencer", M), ("partager en lecture à toute personne disposant du lien", M),
             ("vérifier chaque lien en navigation privée", M), ("coller une URL publique, jamais un nom de fichier", M),
             ("une capture d'écran entière, toutes les lignes lisibles", M), ("vérifier qu'aucun livrable ne manque", M)],
    fiche="""
### La check-list avant de rendre
- [ ] J'ai **lu tout l'énoncé** avant de commencer
- [ ] J'ai **copié le notebook fourni dans mon Drive** avant d'y travailler (Fichier → Enregistrer une copie dans Drive)
- [ ] J'ai répondu **dans les emplacements prévus**
- [ ] Mes fichiers sont **nommés exactement comme demandé, à la casse près** (`Dashboard_Ventes.pdf` ≠ `dashboard_ventes.pdf`)
- [ ] Chaque fichier est **partagé en lecture à toute personne disposant du lien**
- [ ] J'ai collé des **URL publiques**, jamais un nom de fichier
- [ ] J'ai **ouvert chaque lien dans une fenêtre de navigation privée**
- [ ] Mes captures sont **entières**, toutes les lignes **lisibles**
- [ ] **Aucun livrable ne manque** (je recoche la liste de l'énoncé)

> **Un lien non partagé est un rendu absent.** C'est la première chose à vérifier.
""",
    quizz=[
        qcm("Rendu", "Première chose à vérifier avant de rendre ?", ["Que chaque lien est partagé et s'ouvre en navigation privée", "La police", "La couleur du dashboard", "Le nombre de diapositives"], 0, "Un lien non partagé est un rendu absent."),
        qcm("Rendu", "L'énoncé demande `Analyse_Boutique.ipynb`. Tu rends `analyse_boutique.ipynb`. Conséquence ?", ["Risque de perte de points : la casse fait partie du nom", "Aucune", "C'est mieux en minuscules", "Le fichier est refusé par Python"], 0, ""),
        qcm("Rendu", "On te fournit un notebook Colab. Premier geste ?", ["Enregistrer une copie dans son Drive avant d'y travailler", "Travailler directement dedans", "Le télécharger en PDF", "Le renommer"], 0, ""),
        qcm("Rendu", "Que coller dans le formulaire de rendu ?", ["L'URL publique du fichier", "Le nom du fichier", "Une capture du Drive", "Le chemin local C:\\..."], 0, ""),
        qcm("Rendu", "Quel niveau de partage ?", ["Toute personne disposant du lien, en lecture", "Restreint", "Modification pour tous", "Seulement moi"], 0, ""),
        qcm("Rendu", "Pourquoi la navigation privée ?", ["Pour voir le lien comme un correcteur non connecté à ton compte", "Pour la vitesse", "Pour masquer son identité", "Par habitude"], 0, ""),
        qcm("Rendu", "Une capture d'écran de requête doit être…", ["Entière, toutes les lignes lisibles", "Recadrée sur le résultat", "En basse résolution", "Prise au téléphone"], 0, ""),
        qcm("Rendu", "Quand lire tout l'énoncé ?", ["Avant de commencer", "À la fin", "Seulement la première question", "Jamais"], 0, ""),
        qcm("Rendu", "Où écrire tes réponses dans le notebook fourni ?", ["Dans les emplacements prévus", "À la fin du notebook", "Dans un nouveau fichier", "Dans les commentaires du Drive"], 0, ""),
        vf("Rendu", "La forme des rendus teste une compétence technique.", False, "Elle ne teste aucune compétence… mais fait perdre des points."),
        ordre("Rendu", "Remets dans l'ordre :", ["Lire tout l'énoncé", "Copier le notebook dans son Drive", "Répondre dans les emplacements prévus", "Nommer les fichiers exactement", "Partager en lecture avec le lien", "Tester les liens en navigation privée", "Vérifier qu'aucun livrable ne manque"], ""),
        qcm("Rendu", "Tu as 4 livrables demandés. Avant d'envoyer :", ["Recocher la liste de l'énoncé un par un", "Envoyer ce qui est prêt", "Envoyer le plus important", "Envoyer un zip sans vérifier"], 0, ""),
        qcm("Rendu", "Un correcteur obtient « Vous avez besoin d'une autorisation ». Que s'est-il passé ?", ["Le fichier n'était pas partagé avec le lien", "Le correcteur s'est trompé", "Le fichier est trop gros", "Le navigateur est ancien"], 0, ""),
        vf("Rendu", "Coller « dashboard.pdf » dans le rendu suffit si le fichier est sur mon Drive.", False, "Il faut l'URL publique."),
        assoc("Rendu", "Associe chaque erreur à sa prévention :", [("Lien inaccessible", "Test en navigation privée"), ("Nom de fichier faux", "Copier le nom exact de l'énoncé"),
                                                                   ("Capture illisible", "Capture entière, zoom adapté"), ("Livrable oublié", "Recocher la liste de l'énoncé")], ""),
    ],
    exercices=[
        exo_texte("Ma check-list de rendu",
                  "Écris TA check-list de rendu (à imprimer et coller à côté de ton écran le jour J), dans l'ordre où tu la suivras.",
                  "Avant de commencer\n☐ Lire tout l'énoncé, lister les livrables et leurs noms exacts\n☐ Copier le notebook fourni dans mon Drive\nPendant\n☐ Répondre dans les emplacements prévus\n☐ Captures entières et lisibles\nAvant d'envoyer\n☐ Noms de fichiers identiques à l'énoncé (casse comprise)\n☐ Partage : tous les utilisateurs disposant du lien, lecteur\n☐ URL collées (jamais un nom de fichier)\n☐ Chaque lien ouvert en navigation privée\n☐ Tous les livrables présents (recochés un par un)",
                  ["Lecture complète de l'énoncé", "Copie du notebook", "Nommage exact", "Partage par lien en lecture", "Test en navigation privée", "Vérification des livrables"],
                  notion="check-list"),
    ],
)

MODULE = {
    "id": "presentation", "numero": 12, "titre": "Présentation, oral et rendus", "icone": "🎤",
    "description": "Plan direction, posture, oral chronométré, forme des rendus.",
    "chapitres": [pres1, rend1],
}
