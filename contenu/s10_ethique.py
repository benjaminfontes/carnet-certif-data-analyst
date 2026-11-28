from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_texte

M, U = "a maitriser", "utile"

eth1 = chapitre_v2(
    "eth1", "Éthique, environnement, défis et veille",
    "Chaque risque avec une mesure concrète en face",
    notions=[("les risques éthiques d'un projet IA", M), ("une mesure concrète face à chaque risque", M),
             ("coût de l'entraînement vs de l'inférence", M), ("électricité et eau des centres de données", M),
             ("fabrication du matériel et obsolescence", M), ("sobriété numérique", M), ("mix électrique et région d'hébergement", M),
             ("deux défis de l'IA et du Big Data, préparés", M), ("deux sources de veille, avec la raison de leur fiabilité", M)],
    fiche="""
C'est la partie **la plus souvent vide** d'une présentation, et elle porte des points.

### Les risques éthiques… et une mesure en face (c'est la mesure qui est évaluée)
| Risque | Mesure concrète |
|---|---|
| **Biais** des données d'entraînement → discrimination | auditer les performances par groupe (âge, sexe, région), rééquilibrer, retirer les variables sensibles et leurs proxys |
| **Opacité** de la décision | modèle explicable (arbre, régression) ou explication par décision ; droit à une explication humaine |
| **Enfermement** (ne mettre en avant que ce qui marche déjà) | réserver une part de recommandations à la nouveauté / diversité |
| **Manipulation** | pas de techniques d'urgence artificielle ; règles validées par le métier |
| **Consentement / surveillance** | finalité limitée, consentement, pas de suivi au-delà du nécessaire |
| **Dépendance** à un modèle / fournisseur | solution réversible, formats ouverts, plan de sortie |
| **Propriété intellectuelle** des données d'entraînement | vérifier les licences, n'utiliser que des données autorisées |
| **Impact sur les métiers** | associer les équipes, former, l'IA assiste et l'humain décide |

Les risques **sociaux** sont des risques éthiques : pas de rubrique à part.

### L'environnement
- **Entraînement** (coût ponctuel, très élevé pour les grands modèles) vs **inférence** (coût à chaque utilisation, qui se cumule)
- Électricité **et eau** (refroidissement) des centres de données
- **Fabrication** du matériel et son **obsolescence** (souvent l'essentiel de l'empreinte)
- **Sobriété** : le plus petit modèle qui suffit, réutiliser un modèle préentraîné, limiter les recalculs
- **Mix électrique** : choisir une **région d'hébergement** à électricité bas carbone

### Les défis de l'IA et du Big Data — en préparer **deux**, pas toute la liste
Coût énergétique · qualité et disponibilité des données · régulation (AI Act, RGPD) · explicabilité · biais · pénurie de compétences · dépendance aux clouds · hallucinations · impact sur l'emploi · explosion des données non structurées.

### La veille
**Deux sources**, avec leur **nom exact** et **la raison qui les rend fiables** (c'est la raison qui est évaluée). Ne pas citer une source qu'on ne consulte pas.
Exemples : le site de la **CNIL** (autorité officielle, textes et recommandations à jour) ; le blog **Towards Data Science** (articles de praticiens, relus, avec code reproductible) ; la documentation **scikit-learn** (référence officielle, maintenue par les développeurs).
""",
    quizz=[
        qcm("Éthique", "Qu'est-ce qui est évalué dans la partie risques éthiques ?", ["La mesure concrète proposée face à chaque risque", "La longueur de la liste", "Le vocabulaire", "Le nombre de risques"], 0, "Une liste ne suffit pas."),
        qcm("Éthique", "Un modèle de recrutement entraîné sur 10 ans d'embauches majoritairement masculines défavorise les candidates. Quel risque ?", ["Biais des données et discrimination", "Opacité", "Dépendance fournisseur", "Propriété intellectuelle"], 0, ""),
        qcm("Mesure", "Mesure concrète contre ce biais ?", ["Comparer les performances et taux de sélection par sexe, corriger les données et retirer les variables-proxys", "Ne rien dire", "Ajouter plus de données identiques", "Changer de couleur de dashboard"], 0, ""),
        qcm("Éthique", "Un système qui ne recommande que les best-sellers, qui deviennent encore plus vendus :", ["Enfermement", "Manipulation", "Opacité", "Surveillance"], 0, ""),
        qcm("Mesure", "Mesure contre l'enfermement ?", ["Réserver une part des recommandations à la nouveauté et à la diversité", "Supprimer les best-sellers", "Arrêter de recommander", "Augmenter les prix"], 0, ""),
        vf("Éthique", "Les risques sociaux (impact sur les métiers) forment une rubrique séparée des risques éthiques.", False, "Ce sont des risques éthiques."),
        qcm("Environnement", "Différence entraînement / inférence ?", ["Entraînement : coût ponctuel pour créer le modèle ; inférence : coût à chaque utilisation, qui se cumule", "Aucune", "L'inférence n'a pas de coût", "L'entraînement se répète à chaque requête"], 0, ""),
        qcm("Environnement", "Pourquoi l'eau est-elle un enjeu des centres de données ?", ["Elle sert à refroidir les serveurs", "Pour nettoyer les écrans", "Elle n'en est pas un", "Pour produire l'électricité sur place"], 0, ""),
        qcm("Environnement", "Le choix d'une région d'hébergement agit sur…", ["Le mix électrique, donc les émissions liées à l'électricité consommée", "Le prix uniquement", "La qualité des données", "Le RGPD uniquement"], 0, ""),
        qcm("Environnement", "Un geste de sobriété numérique dans un projet data :", ["Réutiliser un modèle préentraîné et choisir le plus petit modèle qui suffit", "Réentraîner chaque nuit un grand modèle", "Garder toutes les données brutes indéfiniment", "Dupliquer les tables"], 0, ""),
        qcm("Environnement", "Souvent la plus grosse part de l'empreinte du numérique :", ["La fabrication du matériel", "L'affichage des dashboards", "Les emails", "Les graphiques"], 0, ""),
        qcm("Défis", "Combien de défis de l'IA et du Big Data faut-il préparer ?", ["Deux, solidement", "Toute la liste", "Un seul", "Aucun"], 0, ""),
        qcm("Veille", "Qu'est-ce qui est évalué quand on cite une source de veille ?", ["La raison qui la rend fiable", "Son nom seulement", "Le nombre d'abonnés", "Sa date de création"], 0, "Et on ne cite pas une source qu'on ne consulte pas."),
        assoc("Éthique", "Associe chaque risque à une mesure :", [("Opacité", "Modèle explicable ou explication par décision"), ("Dépendance fournisseur", "Formats ouverts et plan de sortie"),
                                                                  ("Propriété intellectuelle", "Vérifier les licences des données"), ("Impact sur les métiers", "Associer et former les équipes")], ""),
        qcm("Défis", "Les hallucinations des modèles génératifs sont…", ["Des réponses plausibles mais fausses, présentées avec assurance", "Des bugs d'affichage", "Des données manquantes", "Des biais de genre uniquement"], 0, ""),
    ],
    exercices=[
        exo_texte("Trois risques, trois mesures",
                  "Projet : un modèle prédit les clients susceptibles de se désabonner, et le service client leur propose une remise. Identifie 3 risques éthiques et, pour chacun, une mesure concrète.",
                  "1. Biais : le modèle peut cibler surtout certaines régions ou tranches d'âge (données historiques déséquilibrées) → mesurer précision et rappel par région et tranche d'âge avant mise en service, corriger si écart.\n2. Opacité : le conseiller ne sait pas pourquoi un client est signalé → afficher les 3 facteurs principaux de chaque score (réclamations, ancienneté…), décision finale humaine.\n3. Manipulation / équité : les clients fidèles non signalés n'ont jamais de remise → règle d'équité validée par le métier (offre aussi proposée aux clients fidèles selon un budget défini).\n(Autre possible : consentement / surveillance → n'utiliser que les données de commande, pas de suivi de navigation non consenti.)",
                  ["3 risques nommés et adaptés au projet", "Une mesure concrète pour CHAQUE risque", "Mesures vérifiables (qui, quoi, quand)", "Pas de généralités"],
                  notion="risques et mesures"),
        exo_texte("Empreinte environnementale du projet",
                  "Pour le projet de recommandation de produits (embeddings + plus proches voisins), décris son empreinte (entraînement / inférence) et propose 3 mesures de sobriété.",
                  "Entraînement : aucun, on réutilise un modèle préentraîné → coût évité.\nInférence : calcul des embeddings une fois par produit (pas à chaque visite) + recherche des voisins à chaque affichage → c'est le coût récurrent.\nMesures :\n1. Pré-calculer les recommandations chaque nuit et les mettre en cache au lieu de les recalculer à chaque visite.\n2. Choisir un petit modèle d'embedding suffisant plutôt que le plus grand.\n3. Héberger dans une région à électricité bas carbone (ex. France, Suède) et supprimer les données brutes inutiles.",
                  ["Distinction entraînement / inférence appliquée au projet", "3 mesures concrètes", "Région / mix électrique ou matériel évoqués"],
                  notion="environnement"),
        exo_texte("Ma veille",
                  "Cite les 2 sources de veille que tu consultes réellement, avec leur nom exact et la raison qui les rend fiables. Puis prépare 2 défis de l'IA et du Big Data en 2 phrases chacun.",
                  "Exemple de réponse (à remplacer par TES sources) :\n- CNIL (cnil.fr) : autorité administrative officielle ; recommandations à jour sur le RGPD et l'IA.\n- Documentation scikit-learn : référence officielle maintenue par les développeurs de la librairie, exemples reproductibles.\nDéfis :\n1. Qualité et disponibilité des données : un modèle ne vaut que ses données ; dans la boutique, doublons et valeurs impossibles faussaient le CA.\n2. Régulation (AI Act, RGPD) : les systèmes d'IA sont classés par niveau de risque, avec des obligations de transparence et de documentation.",
                  ["2 sources réellement consultées", "Nom exact", "Raison de fiabilité (c'est elle qui est notée)", "2 défis expliqués et illustrés"],
                  notion="veille et défis"),
    ],
)

MODULE = {
    "id": "ethique", "numero": 10, "titre": "Éthique et environnement", "icone": "🌱",
    "description": "Risques + mesures, entraînement vs inférence, défis, veille.",
    "chapitres": [eth1],
}
