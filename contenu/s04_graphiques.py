from matplotlib.colors import to_rgb
from matplotlib.patches import Patch
import colorsys

from moteur import qcm, vf, trou, calcul, ordre, assoc, ouvert, chapitre_v2, exo_python, exo_texte
from execution import controle_graphique, controles, axes_de, controle_contient

M, U = "a maitriser", "utile"


def controle_pas_rouge_vert(execution, _corrige):
    teintes = []
    for axe in axes_de(execution):
        elements = list(axe.patches) + list(axe.get_lines())
        for element in elements:
            couleur = element.get_facecolor() if isinstance(element, Patch) else element.get_color()
            rouge, vert, bleu = to_rgb(couleur)
            teinte, _, saturation = colorsys.rgb_to_hls(rouge, vert, bleu)
            if saturation > 0.3:
                teintes.append(teinte * 360)
    rouge_present = any(t < 20 or t > 340 for t in teintes)
    vert_present = any(80 < t < 160 for t in teintes)
    return [(not (rouge_present and vert_present), "pas de couple rouge / vert (préférer bleu / orange)")]


def controle_deux_series(execution, _corrige):
    axes = axes_de(execution)
    if not axes:
        return [(False, "aucun graphique")]
    axe = axes[0]
    nb_series = len(axe.get_lines()) or len(axe.containers)
    return [(nb_series >= 2, "deux séries tracées")]


DONNEES_CA = 'ca_par_categorie = {"Informatique": 1497, "Mobilier": 423, "Papeterie": 171.5}\n'
DONNEES_TRIMESTRES = ('trimestres = ["T1", "T2", "T3", "T4"]\n'
                      'ca_2024 = [125, 149, 120, 182]\n'
                      'ca_2025 = [136, 161, 131, 198]\n')

gr1 = chapitre_v2(
    "gr1", "Matplotlib : les graphiques attendus",
    "Barres, étiquettes, titre, axes, légende, taille",
    notions=[("import matplotlib.pyplot as plt", M), ("plt.bar, plt.barh", M), ("figsize", M), ("title, xlabel, ylabel", M),
             ("legend", M), ("bar_label, les étiquettes de valeurs", M), ("plt.plot, plt.hist, plt.boxplot", U),
             ("plt.scatter", U), ("xticks avec rotation", U), ("tight_layout", U), ("seaborn, plotly", U)],
    hors_programme=["plt.pie (inutile, et à éviter)", "le texte alternatif d'une image"],
    fiche="""
### Le squelette à connaître par cœur
```python
import matplotlib.pyplot as plt

categories = ["Informatique", "Mobilier", "Papeterie"]
ca = [1497, 423, 171.5]

fig, ax = plt.subplots(figsize=(8, 4))
barres = ax.bar(categories, ca, color="#1f77b4")
ax.bar_label(barres, fmt="%.0f €")               # étiquettes de valeurs
ax.set_title("L'informatique fait 72 % du CA")
ax.set_xlabel("Catégorie")
ax.set_ylabel("CA (€)")
plt.xticks(rotation=45)                           # si les libellés se chevauchent
plt.tight_layout()                                # rien de coupé
plt.show()
```
Écriture « plt. » équivalente : `plt.figure(figsize=(8, 4))`, `plt.bar(...)`, `plt.title(...)`, `plt.xlabel(...)`, `plt.bar_label(barres)`.

### Choisir le graphique
| Besoin | Fonction |
|---|---|
| comparer des catégories | `bar` / `barh` (libellés longs) |
| évolution | `plot` (+ `legend()` dès 2 séries) |
| distribution | `hist`, `boxplot` |
| relation entre deux variables | `scatter` |

`plt.pie` : à éviter (référentiel : « inutile, et à éviter »).
""",
    quizz=[
        trou("Syntaxe", "Complète l'import standard :", ["pyplot"], "`import matplotlib.pyplot as plt`.", code="import matplotlib.____ as plt"),
        qcm("Syntaxe", "Quel paramètre fixe la taille de la figure ?", ["figsize=(8, 4)", "size=(8, 4)", "dimension=(8, 4)", "plt.size(8, 4)"], 0,
            "`plt.figure(figsize=(largeur, hauteur))` ou `plt.subplots(figsize=...)`, en pouces."),
        trou("Syntaxe", "Complète pour afficher la valeur au-dessus de chaque barre :", ["bar_label"], "Attendu de la certification et des normes d'accessibilité.",
             code="barres = ax.bar(categories, ca)\nax.____(barres)"),
        qcm("Syntaxe", "Quelle fonction trace des barres **horizontales** ?", ["barh", "hbar", "bar(horizontal=True)", "plot"], 0, "Idéal quand les libellés sont longs."),
        qcm("Syntaxe", "Comment nommer l'axe Y ?", ['plt.ylabel("CA (€)")', 'plt.yaxis("CA (€)")', 'plt.label_y("CA (€)")', 'plt.title_y("CA (€)")'], 0, "Avec l'unité."),
        qcm("Syntaxe", "Deux courbes sur le même graphique : que faut-il ajouter ?", ["Une légende (label=... puis legend())", "Un deuxième titre", "Rien", "Un camembert"], 0,
            "Chaque plot reçoit `label='2025'`, puis `plt.legend()`."),
        qcm("Syntaxe", "Les libellés de l'axe X se chevauchent. Solution ?", ["plt.xticks(rotation=45)", "plt.rotate()", "figsize=(1, 1)", "plt.legend()"], 0, "Ou passer en barh."),
        qcm("Syntaxe", "À quoi sert `plt.tight_layout()` ?", ["Ajuster les marges pour que rien ne soit coupé", "Resserrer les barres", "Supprimer la légende", "Trier les données"], 0, "Notion « utile »."),
        qcm("Choisir", "Pour la distribution des paniers :", ["plt.hist", "plt.bar", "plt.pie", "plt.legend"], 0, "L'histogramme montre la forme de la distribution."),
        qcm("Choisir", "Pour la relation entre surface et CA de 200 magasins :", ["plt.scatter", "plt.bar", "plt.pie", "plt.hist"], 0, "Nuage de points."),
        vf("Programme", "Le camembert (plt.pie) est un bon choix à la certification.", False, "« Inutile, et à éviter » : préférer des barres triées."),
        qcm("Syntaxe", "`barres = plt.bar(...)` : pourquoi stocker le résultat ?", ["Pour le passer à bar_label", "C'est obligatoire", "Pour changer la couleur du titre", "Pour la légende uniquement"], 0,
            "bar_label a besoin du conteneur des barres."),
        ordre("Méthode", "Remets dans l'ordre :", ["Créer la figure avec figsize", "Tracer (bar, plot…)", "Ajouter les étiquettes de valeurs", "Titre et noms d'axes", "Légende si 2 séries ou plus", "tight_layout puis show"],
              "Le squelette type."),
        assoc("Choisir", "Associe :", [("bar", "Comparer des catégories"), ("plot", "Montrer une évolution"), ("hist", "Montrer une distribution"), ("scatter", "Relation entre deux variables")],
              "Un graphique = une question."),
        qcm("Design", "Quel titre est le plus utile ?", ["« L'informatique fait 72 % du CA »", "« Graphique 1 »", "« CA par catégorie (données) »", "Pas de titre"], 0,
            "Un titre qui dit quoi retenir."),
    ],
    exercices=[
        exo_python("Barres complètes",
                   "Trace le CA par catégorie en **barres verticales** : `figsize=(8, 4)`, étiquettes de valeurs, titre, axes nommés.",
                   "import matplotlib.pyplot as plt\n" + DONNEES_CA + "\nfig, ax = plt.subplots(figsize=(8, 4))\n",
                   "import matplotlib.pyplot as plt\n" + DONNEES_CA + "\nfig, ax = plt.subplots(figsize=(8, 4))\nbarres = ax.bar(list(ca_par_categorie.keys()), list(ca_par_categorie.values()), color=\"#1f77b4\")\nax.bar_label(barres, fmt=\"%.0f €\")\nax.set_title(\"L'informatique porte l'essentiel du CA\")\nax.set_xlabel(\"Catégorie\")\nax.set_ylabel(\"CA (€)\")\nplt.tight_layout()\nplt.show()",
                   controle=controle_graphique(etiquettes=True, taille=(8.0, 4.0)),
                   indices=["`barres = ax.bar(x, y)` avec x = les clés, y = les valeurs du dictionnaire.", "`ax.bar_label(barres)`.", "`ax.set_title`, `ax.set_xlabel`, `ax.set_ylabel`."],
                   notion="bar, bar_label, figsize"),
        exo_python("Barres horizontales triées",
                   "Trace la quantité vendue par produit en **barres horizontales**, de la plus grande (en haut) à la plus petite, avec étiquettes, titre et axes nommés.",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\nquantites = pd.Series({\"Carnet A5\": 19, \"Stylos (lot de 10)\": 6, \"Lampe LED\": 6, \"Clavier mécanique\": 5,\n                       \"Écran 27 pouces\": 4, \"Chaise de bureau\": 3, \"Souris sans fil\": 3})\n",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\nquantites = pd.Series({\"Carnet A5\": 19, \"Stylos (lot de 10)\": 6, \"Lampe LED\": 6, \"Clavier mécanique\": 5,\n                       \"Écran 27 pouces\": 4, \"Chaise de bureau\": 3, \"Souris sans fil\": 3})\nquantites_triees = quantites.sort_values()\n\nfig, ax = plt.subplots(figsize=(8, 4))\nbarres = ax.barh(quantites_triees.index, quantites_triees.values, color=\"#1f77b4\")\nax.bar_label(barres)\nax.set_title(\"Le carnet A5 est le produit le plus vendu\")\nax.set_xlabel(\"Quantité vendue\")\nax.set_ylabel(\"Produit\")\nplt.tight_layout()\nplt.show()",
                   controle=controle_graphique(etiquettes=True),
                   indices=["sort_values() croissant : barh dessine de bas en haut, la plus grande barre finit en haut.", "ax.barh(index, valeurs)."],
                   notion="barh"),
        exo_python("Deux courbes et une légende",
                   "Trace le CA mensuel 2024 et 2025 (`ventes_mensuelles`) : deux courbes avec **marqueurs différents**, une légende, titre, axes nommés, libellés de mois tournés de 45°.",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\nventes = pd.read_csv(\"https://data.carnet-data.fr/boutique/ventes_mensuelles.csv\")\n",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\nventes = pd.read_csv(\"https://data.carnet-data.fr/boutique/ventes_mensuelles.csv\")\n\nfig, ax = plt.subplots(figsize=(9, 4))\nax.plot(ventes[\"mois\"], ventes[\"ca_2024\"], marker=\"o\", linestyle=\"--\", color=\"#ff7f0e\", label=\"2024\")\nax.plot(ventes[\"mois\"], ventes[\"ca_2025\"], marker=\"s\", linestyle=\"-\", color=\"#1f77b4\", label=\"2025\")\nax.set_title(\"2025 au-dessus de 2024 chaque mois\")\nax.set_xlabel(\"Mois\")\nax.set_ylabel(\"CA (k€)\")\nax.legend()\nplt.xticks(rotation=45)\nplt.tight_layout()\nplt.show()",
                   controle=controles(controle_graphique(legende=True, hachures=True), controle_deux_series),
                   indices=["Un `ax.plot(..., label='2024', marker='o')` par année.", "`ax.legend()` après les deux plot.", "`plt.xticks(rotation=45)`."],
                   notion="plot, legend, xticks"),
        exo_python("Distribution des paniers",
                   "Trace l'**histogramme** des paniers (`paniers.csv`, colonne panier), 12 classes, titre et axes nommés.",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\npaniers = pd.read_csv(\"https://data.carnet-data.fr/boutique/paniers.csv\")\n",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\npaniers = pd.read_csv(\"https://data.carnet-data.fr/boutique/paniers.csv\")\n\nfig, ax = plt.subplots(figsize=(8, 4))\nax.hist(paniers[\"panier\"], bins=12, color=\"#1f77b4\", edgecolor=\"white\")\nax.set_title(\"La plupart des paniers sont entre 40 et 65 €\")\nax.set_xlabel(\"Panier (€)\")\nax.set_ylabel(\"Nombre de commandes\")\nplt.tight_layout()\nplt.show()",
                   controle=controles(controle_graphique(), controle_contient("hist")),
                   indices=["ax.hist(colonne, bins=12)."], notion="hist"),
    ],
)

gr2 = chapitre_v2(
    "gr2", "Un graphique accessible (WCAG)",
    "Les cinq points, et le test en noir et blanc",
    notions=[("1. des étiquettes de valeurs", M), ("2. des couleurs qui se distinguent en noir et blanc (bleu / orange)", M),
             ("3. un deuxième canal : hachures, marqueurs, styles de trait", M), ("4. un axe qui part de zéro dès qu'il y a des barres", M),
             ("5. un titre, des axes nommés, une légende dès deux séries", M)],
    hors_programme=["le texte alternatif d'une image"],
    fiche="""
### Les cinq points
1. **Étiquettes de valeurs** : `ax.bar_label(barres)`
2. **Couleurs distinguables en noir et blanc** : **bleu et orange** plutôt que rouge et vert (daltonisme, impression N&B)
3. **Un deuxième canal** en plus de la couleur : hachures (`hatch="//"`), marqueurs (`marker="o"`, `"s"`), styles de trait (`"-"`, `"--"`)
4. **Axe à zéro** dès qu'il y a des barres : `ax.set_ylim(0, ...)` (ne jamais tronquer)
5. **Titre, axes nommés, légende** dès deux séries

```python
import numpy as np
positions = np.arange(len(trimestres))
largeur = 0.38
b1 = ax.bar(positions - largeur / 2, ca_2024, largeur, label="2024", color="#ff7f0e", hatch="//", edgecolor="black")
b2 = ax.bar(positions + largeur / 2, ca_2025, largeur, label="2025", color="#1f77b4", edgecolor="black")
ax.bar_label(b1); ax.bar_label(b2)
ax.set_xticks(positions, trimestres)
ax.set_ylim(0, max(ca_2025) * 1.15)
ax.legend()
```
### Le test avant de rendre
Une capture en **noir et blanc** : si on ne distingue plus les séries, ça ne passe pas.
""",
    quizz=[
        qcm("WCAG", "Quel couple de couleurs privilégier pour deux séries ?", ["Bleu et orange", "Rouge et vert", "Vert et marron", "Rose et rouge"], 0,
            "Rouge/vert est indistinguable pour une partie des daltoniens et en noir et blanc."),
        qcm("WCAG", "Qu'est-ce qu'un « deuxième canal » ?", ["Un moyen de distinguer les séries autre que la couleur : hachures, marqueurs, styles de trait", "Un deuxième axe Y", "Un deuxième graphique", "Une deuxième couleur"], 0,
            "Si la couleur disparaît, la série reste identifiable."),
        trou("Syntaxe", "Complète pour hachurer les barres :", ["hatch"], "", code='ax.bar(x, y, ____="//", edgecolor="black")'),
        vf("WCAG", "Un graphique en barres peut avoir un axe Y qui commence à 100 pour mieux montrer les écarts.", False,
           "La longueur de la barre représente la valeur : l'axe part de zéro dès qu'il y a des barres."),
        qcm("WCAG", "Quel test faire avant de rendre un graphique ?", ["Le regarder en noir et blanc", "L'agrandir", "Changer de police", "Le transformer en camembert"], 0,
            "Si on ne distingue plus les séries en N&B, il ne passe pas."),
        qcm("WCAG", "Quand la légende est-elle obligatoire ?", ["Dès qu'il y a deux séries", "Jamais", "Seulement en camembert", "Toujours, même pour une seule série"], 0,
            "Point 5."),
        ordre("WCAG", "Retrouve les 5 points (ordre du référentiel) :",
              ["Étiquettes de valeurs", "Couleurs distinguables en N&B (bleu/orange)", "Deuxième canal (hachures, marqueurs, traits)", "Axe à zéro pour les barres", "Titre, axes nommés, légende"],
              "À réciter."),
        qcm("Syntaxe", "Comment forcer l'axe Y à partir de zéro ?", ["ax.set_ylim(0, valeur_max)", "ax.zero()", "plt.axis(0)", "ax.set_ylabel(0)"], 0, ""),
        qcm("Syntaxe", "Deux courbes, distinguables sans couleur :", ['linestyle="-" pour l\'une, "--" pour l\'autre, et des marqueurs différents', "Deux rouges différents", "Deux épaisseurs identiques", "Rien à faire"], 0,
            "Styles de trait + marqueurs."),
        vf("Programme", "Le texte alternatif d'une image est évalué.", False, "Classé « inutile » dans le référentiel."),
        qcm("WCAG", "Pourquoi des étiquettes de valeurs ?", ["Lire la valeur exacte sans dépendre de la perception des longueurs ou des couleurs", "Décorer", "Remplacer le titre", "Remplacer l'axe"], 0, "Point 1."),
        qcm("Syntaxe", "Barres groupées 2024 / 2025 : comment décaler les deux séries ?", ["positions − largeur/2 et positions + largeur/2", "Deux figures", "stacked=True", "rotation=45"], 0,
            "Avec `np.arange(len(categories))`."),
        assoc("WCAG", "Associe chaque problème à sa correction :", [("Rouge et vert", "Bleu et orange"), ("Axe qui commence à 40", "set_ylim(0, ...)"),
                                                                     ("Deux séries sans légende", "label=... puis legend()"), ("Séries indistinctes en N&B", "Hachures ou marqueurs")],
              "Corriger un graphique non conforme."),
        calcul("WCAG", "Un graphique a : titre, axes nommés, légende, couleurs bleu/orange. Combien des 5 points manque-t-il au minimum si rien d'autre n'est fait (barres, axe à zéro par défaut) ?", 2,
               "Il manque les étiquettes de valeurs et le deuxième canal.", tolerance=0),
        qcm("WCAG", "Ton graphique passe-t-il si, en noir et blanc, les deux séries ont le même gris ?", ["Non : ajouter hachures ou marqueurs", "Oui, la légende suffit", "Oui, si le titre est clair", "Oui en couleur, donc oui"], 0, ""),
    ],
    exercices=[
        exo_python("Barres groupées conformes",
                   "Trace le CA 2024 et 2025 par trimestre en **barres groupées** respectant les **5 points** : étiquettes, bleu/orange, hachures sur une série, axe à zéro, titre + axes + légende.",
                   "import matplotlib.pyplot as plt\nimport numpy as np\n" + DONNEES_TRIMESTRES + "\npositions = np.arange(len(trimestres))\nlargeur = 0.38\nfig, ax = plt.subplots(figsize=(8, 4))\n",
                   "import matplotlib.pyplot as plt\nimport numpy as np\n" + DONNEES_TRIMESTRES + "\npositions = np.arange(len(trimestres))\nlargeur = 0.38\nfig, ax = plt.subplots(figsize=(8, 4))\nbarres_2024 = ax.bar(positions - largeur / 2, ca_2024, largeur, label=\"2024\", color=\"#ff7f0e\", hatch=\"//\", edgecolor=\"black\")\nbarres_2025 = ax.bar(positions + largeur / 2, ca_2025, largeur, label=\"2025\", color=\"#1f77b4\", edgecolor=\"black\")\nax.bar_label(barres_2024)\nax.bar_label(barres_2025)\nax.set_xticks(positions, trimestres)\nax.set_ylim(0, max(ca_2025) * 1.15)\nax.set_title(\"Le CA 2025 dépasse 2024 chaque trimestre\")\nax.set_xlabel(\"Trimestre\")\nax.set_ylabel(\"CA (k€)\")\nax.legend()\nplt.tight_layout()\nplt.show()",
                   controle=controles(controle_graphique(etiquettes=True, legende=True, depart_zero=True, hachures=True), controle_pas_rouge_vert),
                   indices=["Deux ax.bar décalés de ± largeur/2, chacun avec label=.", "hatch='//' sur l'une des séries.", "bar_label sur chaque série, set_ylim(0, ...), legend()."],
                   notion="5 points WCAG"),
        exo_python("Courbes lisibles en noir et blanc",
                   "Trace les CA mensuels 2024 et 2025 avec : bleu/orange, **styles de trait différents**, **marqueurs différents**, titre, axes, légende.",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\nventes = pd.read_csv(\"https://data.carnet-data.fr/boutique/ventes_mensuelles.csv\")\nfig, ax = plt.subplots(figsize=(9, 4))\n",
                   "import matplotlib.pyplot as plt\nimport pandas as pd\n\nventes = pd.read_csv(\"https://data.carnet-data.fr/boutique/ventes_mensuelles.csv\")\nfig, ax = plt.subplots(figsize=(9, 4))\nax.plot(ventes[\"mois\"], ventes[\"ca_2024\"], color=\"#ff7f0e\", linestyle=\"--\", marker=\"o\", label=\"2024\")\nax.plot(ventes[\"mois\"], ventes[\"ca_2025\"], color=\"#1f77b4\", linestyle=\"-\", marker=\"s\", label=\"2025\")\nax.set_title(\"Même saisonnalité, 2025 plus haut\")\nax.set_xlabel(\"Mois\")\nax.set_ylabel(\"CA (k€)\")\nax.legend()\nplt.tight_layout()\nplt.show()",
                   controle=controles(controle_graphique(legende=True, hachures=True), controle_pas_rouge_vert, controle_deux_series),
                   indices=["linestyle='--' et '-'.", "marker='o' et 's'."], notion="deuxième canal"),
        exo_python("Réparer un graphique non conforme",
                   "Ce graphique enfreint presque toutes les règles. Corrige-le pour qu'il respecte les 5 points.",
                   "import matplotlib.pyplot as plt\nimport numpy as np\n" + DONNEES_TRIMESTRES + "\npositions = np.arange(len(trimestres))\nfig, ax = plt.subplots()\nax.bar(positions - 0.2, ca_2024, 0.4, color=\"red\")\nax.bar(positions + 0.2, ca_2025, 0.4, color=\"green\")\nax.set_ylim(100, 210)\nax.set_xticks(positions, trimestres)\nplt.show()",
                   "import matplotlib.pyplot as plt\nimport numpy as np\n" + DONNEES_TRIMESTRES + "\npositions = np.arange(len(trimestres))\nfig, ax = plt.subplots(figsize=(8, 4))\nbarres_2024 = ax.bar(positions - 0.2, ca_2024, 0.4, color=\"#ff7f0e\", hatch=\"//\", edgecolor=\"black\", label=\"2024\")\nbarres_2025 = ax.bar(positions + 0.2, ca_2025, 0.4, color=\"#1f77b4\", edgecolor=\"black\", label=\"2025\")\nax.bar_label(barres_2024)\nax.bar_label(barres_2025)\nax.set_ylim(0, 230)\nax.set_xticks(positions, trimestres)\nax.set_title(\"CA trimestriel : 2025 au-dessus de 2024\")\nax.set_xlabel(\"Trimestre\")\nax.set_ylabel(\"CA (k€)\")\nax.legend()\nplt.tight_layout()\nplt.show()",
                   controle=controles(controle_graphique(etiquettes=True, legende=True, depart_zero=True, hachures=True), controle_pas_rouge_vert),
                   indices=["Liste d'abord les 5 manquements avant de toucher au code.", "Couleurs, hachures, bar_label, set_ylim(0, ...), titre/axes/légende."],
                   notion="corriger un graphique"),
        exo_texte("Le test en noir et blanc",
                  "Un collègue te montre un graphique en courbes : 3 séries (rouge, vert, orange clair), traits continus identiques, pas de légende (les noms sont dans le texte du rapport), titre « Évolution ». Liste les problèmes et ce que tu corriges.",
                  "1. Rouge / vert : indistinguables (daltonisme, N&B) → bleu, orange, gris foncé\n2. Aucun deuxième canal → styles de trait (-, --, :) et marqueurs (o, s, ^)\n3. Pas de légende alors qu'il y a 3 séries → label=... + legend()\n4. Titre vague → titre-message (« Le canal web dépasse le magasin depuis mars »)\n5. Vérifier axes nommés + unité, et étiquettes des valeurs clés\nTest final : capture en noir et blanc, les 3 séries doivent rester distinctes.",
                  ["Problème rouge/vert identifié", "Deuxième canal proposé (traits ou marqueurs)", "Légende ajoutée", "Titre-message", "Test noir et blanc mentionné"],
                  notion="test N&B"),
    ],
)

MODULE = {
    "id": "graphiques", "numero": 4, "titre": "Les graphiques", "icone": "📊",
    "description": "Matplotlib attendu et graphique accessible (5 points WCAG).",
    "chapitres": [gr1, gr2],
}
