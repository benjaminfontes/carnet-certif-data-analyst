"""
Jeux de données des exercices.

Un univers unique : « la boutique », une petite boutique en ligne, avec des erreurs
volontaires (manquants, doublons, valeurs impossibles, clés orphelines) pour s'entraîner
aux contrôles de qualité demandés à la certification.

Tout est déterministe : mêmes données à chaque exécution.
"""

import numpy as np
import pandas as pd

URL_BASE = "https://data.carnet-data.fr/boutique/"

# ---------------------------------------------------------------------------
# Boutique : 4 tables reliées
# ---------------------------------------------------------------------------

_CLIENTS = [
    # client_id, nom, prenom, email, ville, age, date_inscription
    (1, "Martin", "Alice", "alice.martin@mail.fr", "Lyon", 34, "2024-01-15"),
    (2, "Bernard", "Hugo", None, "Paris", 41, "2024-02-03"),
    (3, "Petit", "Chloé", "chloe.petit@mail.fr", "Lyon", 29, "2024-02-20"),
    (4, "Durand", "Lucas", "lucas.durand@mail.fr", "Marseille", 212, "2024-03-11"),
    (5, "Leroy", "Emma", None, "Lyon", 52, "2024-03-30"),
    (6, "Moreau", "Nathan", "nathan.moreau.mail.fr", "Lille", 38, "2024-04-12"),
    (7, "Simon", "Léa", "lea.simon@mail.fr", "Paris", 23, "2024-05-05"),
    (8, "Laurent", "Tom", "tom.laurent@mail.fr", "Bordeaux", -4, "2024-05-28"),
    (9, "Michel", "Inès", "ines.michel@mail.fr", "Lyon", 45, "2024-06-17"),
    (10, "Garcia", "Paul", None, "Paris", None, "2024-07-01"),
    (11, "Roux", "Manon", "manon.roux@mail.fr", "Marseille", 31, "2024-08-09"),
    (12, "Fournier", "Jules", "jules.fournier@mail.fr", "Lille", 27, "2024-09-14"),
]

_PRODUITS = [
    # produit_id, nom_produit, categorie, prix_unitaire
    (1, "Clavier mécanique", "Informatique", 89.0),
    (2, "Souris sans fil", "Informatique", 29.0),
    (3, "Écran 27 pouces", "Informatique", 249.0),
    (4, "Chaise de bureau", "Mobilier", 189.0),
    (5, "Lampe LED", "Mobilier", 39.0),
    (6, "Carnet A5", "Papeterie", 6.5),
    (7, "Stylos (lot de 10)", "Papeterie", 8.0),
    (8, "Casque audio", "Informatique", -59.0),
]

_COMMANDES = [
    # commande_id, client_id, date_commande, statut
    (1001, 1, "2025-01-08", "livrée"),
    (1002, 3, "2025-01-15", "livrée"),
    (1003, 2, "2025-01-22", "livrée"),
    (1004, 5, "2025-02-03", "annulée"),
    (1005, 1, "2025-02-14", "livrée"),
    (1006, 7, "2025-02-20", "livrée"),
    (1007, 4, "2025-03-02", "livrée"),
    (1008, 9, "2025-03-09", "livrée"),
    (1009, 99, "2025-03-15", "livrée"),
    (1010, 3, "2025-03-28", "livrée"),
    (1011, 11, "2025-04-04", "livrée"),
    (1012, 6, "2025-04-11", "livrée"),
    (1013, 1, "2025-04-19", "livrée"),
    (1014, 12, "2025-05-02", "livrée"),
    (1015, 7, "2025-05-10", "annulée"),
    (1016, 9, "2025-05-21", "livrée"),
    (1017, 2, "2025-06-03", "livrée"),
    (1018, 2, "2025-06-03", "livrée"),
    (1019, 5, "2025-06-15", "livrée"),
    (1020, None, "2025-06-20", "livrée"),
]

_LIGNES = [
    # commande_id, produit_id, quantite
    (1001, 1, 1), (1001, 2, 2), (1002, 6, 5), (1002, 7, 2), (1003, 3, 1), (1004, 4, 1),
    (1005, 5, 2), (1005, 2, 1), (1006, 1, 1), (1007, 3, 2), (1008, 4, 1), (1008, 5, 1),
    (1009, 2, 1), (1010, 8, 1), (1011, 6, 10), (1012, 1, 1), (1012, 7, 3), (1013, 3, 1),
    (1014, 2, -2), (1015, 4, 1), (1016, 5, 3), (1017, 1, 1), (1018, 1, 1), (1019, 6, 4),
    (1019, 7, 1), (1020, 2, 1),
]


def table_clients():
    return pd.DataFrame(_CLIENTS, columns=["client_id", "nom", "prenom", "email", "ville", "age", "date_inscription"])


def table_produits():
    return pd.DataFrame(_PRODUITS, columns=["produit_id", "nom_produit", "categorie", "prix_unitaire"])


def table_commandes():
    commandes = pd.DataFrame(_COMMANDES, columns=["commande_id", "client_id", "date_commande", "statut"])
    commandes["client_id"] = commandes["client_id"].astype("float")  # comme après un read_csv avec un vide
    return commandes


def table_lignes():
    lignes = pd.DataFrame(_LIGNES, columns=["commande_id", "produit_id", "quantite"])
    lignes.insert(0, "ligne_id", range(1, len(lignes) + 1))
    return lignes

# ---------------------------------------------------------------------------
# Jeux complémentaires (graphiques, statistiques, machine learning)
# ---------------------------------------------------------------------------

def table_ventes_mensuelles():
    mois = ["Janv", "Févr", "Mars", "Avr", "Mai", "Juin", "Juil", "Août", "Sept", "Oct", "Nov", "Déc"]
    ca_2024 = [42, 38, 45, 47, 50, 52, 40, 31, 49, 53, 58, 71]
    ca_2025 = [46, 41, 49, 52, 55, 54, 44, 33, 54, 57, 63, 78]
    return pd.DataFrame({"mois": mois, "ca_2024": ca_2024, "ca_2025": ca_2025})


def table_paniers():
    """Test A/B : panier moyen (€) avant / après la refonte de la page produit."""
    generateur = np.random.default_rng(7)
    avant = np.round(generateur.normal(52, 11, 40), 2)
    apres = np.round(generateur.normal(58, 11, 40), 2)
    return pd.DataFrame({
        "version": ["ancienne"] * 40 + ["nouvelle"] * 40,
        "panier": np.concatenate([avant, apres]),
    })


def table_delais():
    """Délais de livraison (jours) de deux transporteurs, quasi identiques."""
    generateur = np.random.default_rng(11)
    return pd.DataFrame({
        "transporteur": ["Rapidex"] * 35 + ["Colivite"] * 35,
        "delai": np.concatenate([np.round(generateur.normal(3.1, 0.9, 35), 1),
                                 np.round(generateur.normal(3.2, 0.9, 35), 1)]),
    })


def table_abonnes():
    """Churn : 600 abonnés d'une box mensuelle, environ 12 % de désabonnements."""
    generateur = np.random.default_rng(42)
    taille = 600
    anciennete = generateur.integers(1, 48, taille)
    nb_commandes = np.clip(np.round(anciennete * generateur.uniform(0.3, 1.0, taille)), 1, None).astype(int)
    reclamations = generateur.poisson(0.6, taille)
    panier_moyen = np.round(generateur.normal(45, 12, taille), 2)
    formule = generateur.choice(["mensuelle", "annuelle"], taille, p=[0.7, 0.3])
    region = generateur.choice(["Nord", "Sud", "Est", "Ouest"], taille)
    score = (-2.6 - 0.05 * anciennete + 0.9 * reclamations + 0.6 * (formule == "mensuelle")
             + generateur.normal(0, 0.8, taille))
    desabonne = (score > np.quantile(score, 0.88)).astype(int)
    panier_avec_vides = panier_moyen.astype(float)
    panier_avec_vides[generateur.choice(taille, 30, replace=False)] = np.nan
    jours_depuis_resiliation = np.where(desabonne == 1, generateur.integers(1, 90, taille), np.nan)
    return pd.DataFrame({
        "anciennete_mois": anciennete, "nb_commandes": nb_commandes, "reclamations": reclamations,
        "panier_moyen": panier_avec_vides, "formule": formule, "region": region,
        "jours_depuis_resiliation": jours_depuis_resiliation, "desabonne": desabonne,
    })


def table_magasins():
    """Régression : CA annuel (k€) de 200 magasins selon la surface et l'équipe."""
    generateur = np.random.default_rng(3)
    taille = 200
    surface = generateur.integers(80, 900, taille)
    employes = np.clip(np.round(surface / 60 + generateur.normal(0, 2, taille)), 2, None).astype(int)
    centre_ville = generateur.choice([0, 1], taille, p=[0.6, 0.4])
    ca = np.round(120 + 1.1 * surface + 18 * employes + 140 * centre_ville + generateur.normal(0, 90, taille), 1)
    return pd.DataFrame({"surface_m2": surface, "nb_employes": employes, "centre_ville": centre_ville, "ca_k": ca})


# ---------------------------------------------------------------------------
# Accès
# ---------------------------------------------------------------------------

TABLES_BOUTIQUE = {
    "clients": table_clients, "produits": table_produits,
    "commandes": table_commandes, "lignes_commande": table_lignes,
}
AUTRES_TABLES = {
    "ventes_mensuelles": table_ventes_mensuelles, "paniers": table_paniers, "delais": table_delais,
    "abonnes": table_abonnes, "magasins": table_magasins,
}
URLS = {f"{URL_BASE}{nom}.csv": fabrique for nom, fabrique in {**TABLES_BOUTIQUE, **AUTRES_TABLES}.items()}

DESCRIPTION_DONNEES = f"""
**Base `boutique`** (aussi disponible en CSV : `{URL_BASE}<table>.csv`)

| table | colonnes |
|---|---|
| `clients` | client_id, nom, prenom, email, ville, age, date_inscription |
| `produits` | produit_id, nom_produit, categorie, prix_unitaire |
| `commandes` | commande_id, client_id, date_commande, statut |
| `lignes_commande` | ligne_id, commande_id, produit_id, quantite |

**Autres CSV** : `ventes_mensuelles`, `paniers`, `delais`, `abonnes`, `magasins` (même adresse).

Les données contiennent **volontairement** des erreurs : à toi de les trouver.
"""
