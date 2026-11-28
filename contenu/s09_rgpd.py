from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_texte

M, U = "a maitriser", "utile"

rgpd1 = chapitre_v2(
    "rgpd1", "Le RGPD : trancher sur une situation",
    "Conforme ou non ? Nettoyage et collecte de données personnelles",
    notions=[("la base légale : consentement, contrat, intérêt légitime", M), ("le consentement explicite et préalable", M),
             ("la minimisation", M), ("la finalité déclarée", M), ("la durée de conservation", M),
             ("l'anonymisation, et la différence avec la pseudonymisation", M), ("les droits des personnes", M),
             ("l'information des personnes concernées", M), ("la sécurité : chiffrement, accès", U), ("le registre des traitements", U),
             ("l'analyse d'impact, l'AIPD", U), ("le rôle du DPO", U), ("les sous-traitants, les transferts hors UE", U), ("l'AI Act", U)],
    hors_programme=["les sanctions et leur montant", "le détail des articles"],
    fiche="""
Ce qui est évalué : **savoir trancher** sur une situation (conforme ou non, et pourquoi). Les deux cas les plus fréquents : **nettoyer une base** contenant des données personnelles, et **collecter** ces données.

### Les principes
| Principe | En une phrase |
|---|---|
| **Base légale** | tout traitement repose sur une base : **consentement**, **contrat** (nécessaire à la commande), **intérêt légitime** (raisonnable et attendu)… |
| **Consentement** | **explicite et préalable** : case non pré-cochée, avant la collecte, aussi facile à retirer qu'à donner |
| **Finalité** | les données servent au but **déclaré**, pas à un autre |
| **Minimisation** | ne collecter / garder que ce qui est **nécessaire** à cette finalité |
| **Durée de conservation** | limitée et définie, puis suppression ou anonymisation |
| **Information** | les personnes savent qui traite quoi, pourquoi, combien de temps, et leurs droits |
| **Droits** | accès, rectification, effacement, opposition, limitation, portabilité |

### Anonymisation vs pseudonymisation
- **Pseudonymisation** : on remplace le nom par un identifiant, mais on **peut** ré-identifier (avec une table de correspondance) → **toujours des données personnelles**, RGPD applicable
- **Anonymisation** : ré-identification **impossible**, de façon irréversible → sort du RGPD

### En nettoyage de base
Supprimer les colonnes inutiles à l'analyse (minimisation), pseudonymiser les identifiants, restreindre les accès, ne pas exporter sur un poste personnel, respecter la durée de conservation.
""",
    quizz=[
        qcm("Situation", "Le formulaire d'inscription à la newsletter a une case « J'accepte de recevoir les offres » **pré-cochée**. Conforme ?", ["Non : le consentement doit être un acte positif explicite", "Oui", "Oui si la case est en gras", "Oui pour les clients existants"], 0, ""),
        qcm("Situation", "Pour analyser les ventes par ville, tu gardes nom, prénom, email et téléphone des clients dans la table d'analyse. Conforme ?", ["Non : minimisation — seules la ville et un identifiant sont utiles", "Oui", "Oui si la table est dans BigQuery", "Oui si c'est temporaire"], 0, ""),
        qcm("Situation", "Les emails collectés pour la livraison sont utilisés pour une campagne publicitaire d'un partenaire. Conforme ?", ["Non : changement de finalité sans base légale ni information", "Oui, l'email est déjà collecté", "Oui si c'est un partenaire français", "Oui pendant un an"], 0, ""),
        qcm("Concept", "Remplacer le nom par un identifiant client, en gardant la table de correspondance :", ["Pseudonymisation : le RGPD s'applique toujours", "Anonymisation : hors RGPD", "Chiffrement", "Minimisation"], 0, ""),
        qcm("Concept", "Une donnée vraiment anonymisée…", ["Ne permet plus de ré-identifier la personne, de façon irréversible", "Est chiffrée", "Est pseudonymisée", "Reste soumise au RGPD"], 0, ""),
        qcm("Base légale", "Utiliser l'adresse pour livrer la commande repose sur…", ["Le contrat (nécessaire à l'exécution de la commande)", "Le consentement", "L'intérêt légitime d'un partenaire", "Aucune base"], 0, ""),
        qcm("Base légale", "Analyser les commandes pour améliorer le catalogue peut reposer sur…", ["L'intérêt légitime, si c'est raisonnable et attendu par les clients", "Rien", "Le contrat uniquement", "Une sanction"], 0, ""),
        qcm("Droits", "Un client demande la suppression de ses données. De quel droit s'agit-il ?", ["Le droit à l'effacement", "Le droit d'accès", "La portabilité", "La rectification"], 0, ""),
        assoc("Droits", "Associe :", [("Accès", "Obtenir une copie de ses données"), ("Rectification", "Corriger une donnée inexacte"), ("Opposition", "Refuser un traitement (ex. prospection)"), ("Portabilité", "Récupérer ses données dans un format réutilisable")], ""),
        qcm("Conservation", "Les données de prospects inactifs depuis 8 ans sont conservées « au cas où ». Conforme ?", ["Non : durée de conservation limitée et définie", "Oui", "Oui si elles sont chiffrées", "Oui si personne n'y accède"], 0, "La CNIL recommande en général 3 ans après le dernier contact pour la prospection."),
        qcm("Situation", "Tu exportes la base clients complète sur ta clé USB personnelle pour travailler chez toi. Conforme ?", ["Non : sécurité et contrôle des accès", "Oui si la clé est neuve", "Oui si c'est rapide", "Oui le week-end"], 0, ""),
        qcm("Rôles", "Le DPO (délégué à la protection des données) :", ["Conseille et contrôle la conformité, point de contact de la CNIL", "Développe les modèles", "Signe les contrats commerciaux", "Fait le ménage dans les bases"], 0, "Notion « utile »."),
        qcm("Information", "Que doit savoir une personne dont on collecte les données ?", ["Qui traite, pourquoi, combien de temps, ses droits et comment les exercer", "Rien", "Seulement le nom de l'entreprise", "Le code source"], 0, ""),
        vf("Programme", "Il faut connaître le montant des sanctions et le numéro des articles.", False, "Classés « inutile » : ce qui compte est de trancher une situation."),
        qcm("Concept", "L'AI Act est…", ["Le règlement européen qui encadre les systèmes d'IA selon leur niveau de risque", "Une loi française sur les cookies", "Un outil de chiffrement", "Une norme graphique"], 0, "Notion « utile »."),
    ],
    exercices=[
        exo_texte("Nettoyer une base clients en conformité",
                  "On te confie un export de la base clients (nom, prénom, email, téléphone, adresse, date de naissance, historique d'achats) pour analyser le comportement d'achat par tranche d'âge et par ville. Que fais-tu, avant et pendant le nettoyage, pour être conforme ?",
                  "Finalité : analyse du comportement d'achat (déclarée).\nMinimisation : je ne garde que identifiant client, ville, tranche d'âge (calculée puis date de naissance supprimée) et historique d'achats ; je supprime nom, prénom, email, téléphone, adresse.\nPseudonymisation : client_id remplacé par un identifiant technique ; la table de correspondance reste chez le métier.\nSécurité : travail dans l'espace partagé de l'entreprise (BigQuery), accès restreints, pas d'export sur poste personnel.\nConservation : table d'analyse supprimée à la fin du projet.\nC'est toujours une donnée personnelle (pseudonymisée) : le RGPD s'applique.",
                  ["Finalité rappelée", "Minimisation : colonnes inutiles supprimées", "Pseudonymisation (et pas « anonymisation »)", "Sécurité / accès", "Durée de conservation"],
                  notion="nettoyage conforme"),
        exo_texte("Une collecte conforme",
                  "La boutique veut ajouter au formulaire de commande une case pour recevoir des offres personnalisées par email. Décris ce qu'il faut pour que ce soit conforme.",
                  "Base légale : consentement (la prospection n'est pas nécessaire à la commande).\nConsentement explicite et préalable : case NON pré-cochée, libellé clair, distinct des CGV.\nInformation : finalité (offres personnalisées), durée de conservation, droits et lien de désinscription.\nRetrait : désinscription en un clic dans chaque email.\nMinimisation : on ne demande pas de données supplémentaires inutiles.\nPreuve : on conserve la date et le contexte du consentement.",
                  ["Consentement comme base légale", "Case non pré-cochée", "Information des personnes", "Retrait aussi simple que le consentement", "Minimisation"],
                  notion="collecte conforme"),
        exo_texte("Conforme ou non ?",
                  "Tranche et justifie en une ligne chacun : (a) un fichier de 3 ans d'avis clients avec nom et prénom sert à entraîner un modèle de sentiment ; (b) on remplace les emails par un hash et on supprime la table de correspondance ; (c) on garde les tickets de caisse 10 ans pour la comptabilité ; (d) on croise la base clients avec des profils de réseaux sociaux trouvés en ligne.",
                  "(a) Non en l'état : nom/prénom inutiles au modèle → minimisation (les supprimer) et vérifier que les clients ont été informés de cette finalité.\n(b) Attention : un hash d'email peut être retrouvé (on peut hacher des listes d'emails) → c'est plutôt une pseudonymisation, RGPD applicable.\n(c) Conforme : obligation légale comptable (10 ans) = base légale, durée définie.\n(d) Non : finalité non déclarée, pas d'information des personnes, pas de base légale.",
                  ["(a) minimisation / information", "(b) pseudonymisation et non anonymisation", "(c) conforme, obligation légale", "(d) non conforme, finalité et information"],
                  notion="trancher des situations"),
    ],
)

MODULE = {
    "id": "rgpd", "numero": 9, "titre": "Le RGPD", "icone": "🔐",
    "description": "Base légale, consentement, minimisation, pseudonymisation : trancher.",
    "chapitres": [rgpd1],
}
