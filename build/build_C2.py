#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C2_second_degre.ipynb à partir de sources/C2_second_degre_revision.md.

Construit sur le GABARIT DE RÉFÉRENCE build_C1.py. Conventions identiques :
  - md(texte)            : cellule Markdown (LaTeX autorisé, $...$ et $$...$$)
  - code(src)            : cellule de code visible (scaffold « À COMPLÉTER »
                           ou visualisation) — DOIT s'exécuter sans erreur
  - code(src, hide=True) : cellule de code repliée (vérification complète)

Règles de fidélité : les énoncés, valeurs et solutions sont recopiés
fidèlement depuis le .md source ; aucun exercice inventé. Les cellules
« À COMPLÉTER » laissent les lignes-réponses en commentaire pour que le
notebook s'exécute proprement de bout en bout (test nbconvert).
"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []


def md(texte):
    cells.append(nbf.v4.new_markdown_cell(texte))


def code(src, hide=False):
    c = nbf.v4.new_code_cell(src)
    if hide:
        c.metadata["jupyter"] = {"source_hidden": True}
    cells.append(c)


# ---------------------------------------------------------------------------
# 1. EN-TÊTE
# ---------------------------------------------------------------------------
md(r"""# 📐 C2 — Second degré
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Calculer le discriminant $\Delta$ et déterminer le nombre de racines.
- Résoudre une équation du second degré $ax^2 + bx + c = 0$.
- Factoriser un trinôme et déterminer sa forme canonique.
- Étudier le signe d'un trinôme (tableau de signes) et résoudre une inéquation.
- Identifier le sommet de la parabole et modéliser un problème d'optimisation.

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python servent
uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Formules à connaître par cœur

| Formule | Expression |
|---|---|
| Discriminant | $\Delta = b^2 - 4ac$ |
| Racines ($\Delta > 0$) | $x_{1,2} = \dfrac{-b \pm \sqrt{\Delta}}{2a}$ |
| Racine double ($\Delta = 0$) | $x_0 = -\dfrac{b}{2a}$ |
| Sommet de la parabole | $\alpha = -\dfrac{b}{2a}$, $\beta = f(\alpha)$ |
| Forme canonique | $f(x) = a(x - \alpha)^2 + \beta$ |
| Forme factorisée | $a(x - x_1)(x - x_2)$ |
| Somme / produit des racines | $x_1 + x_2 = -\dfrac{b}{a}$, $x_1 x_2 = \dfrac{c}{a}$ |

**Carrés à connaître par cœur** : $1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225$.

</div>
""")

# ---------------------------------------------------------------------------
# 2. SETUP (recopié de build_C1.py)
# ---------------------------------------------------------------------------
code(r"""%matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown, HTML
import ipywidgets as widgets
from fractions import Fraction
import sys, os

# Permet d'importer outils_revision.py (placé à la racine du dépôt)
sys.path.insert(0, os.getcwd())
from outils_revision import quiz_interactif, checklist

# Style commun à tous les chapitres
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['figure.dpi'] = 110
plt.rcParams['font.size'] = 12

# Palette sobre et cohérente : bleu marine, orange, vert forêt, rouge sombre
BLEU, ORANGE, VERT, ROUGE = '#1f3b73', '#e67e22', '#1e8449', '#922b21'

print("Environnement prêt ✓  (numpy, matplotlib, ipywidgets)")""")

# ---------------------------------------------------------------------------
# 3. OUTIL CENTRAL : etudie_trinome(a, b, c)
# ---------------------------------------------------------------------------
md(r"""## 🛠️ Un outil pour tout le chapitre : `etudie_trinome(a, b, c)`

La fonction ci-dessous fait **l'étude complète** d'un trinôme $f(x) = ax^2 + bx + c$ :
discriminant, racines, sommet, forme canonique et tableau de signes. Tu pourras
l'appeler à la fin de chaque exercice pour **vérifier** ton travail à la main.

> Rappel : elle ne remplace pas le calcul à la main pour l'épreuve. C'est un
> contrôleur, pas une calculatrice à brandir le jour J.""")

code(r"""def etudie_trinome(a, b, c):
    # Étude complète du trinôme f(x) = a x^2 + b x + c (avec a != 0).
    # Affiche : Delta, les racines, le sommet, la forme canonique,
    # et le tableau de signes en texte lisible.
    if a == 0:
        print("a doit être différent de 0 (sinon ce n'est pas un trinôme).")
        return

    # 1) Discriminant
    Delta = b**2 - 4*a*c
    print(f"f(x) = {a}x² + {b}x + {c}")
    print(f"Δ = b² - 4ac = {b}² - 4×{a}×{c} = {Delta}")

    # 2) Sommet (toujours défini : α = -b/2a, β = f(α))
    alpha = -b / (2*a)
    beta = a*alpha**2 + b*alpha + c
    print(f"Sommet S(α, β) = ({alpha:g}, {beta:g})   [axe de symétrie : x = {alpha:g}]")

    # 3) Forme canonique : f(x) = a (x - α)² + β
    print(f"Forme canonique : f(x) = {a}·(x - ({alpha:g}))² + ({beta:g})")

    # 4) Racines + forme factorisée selon le signe de Δ
    if Delta > 0:
        rac = np.sqrt(Delta)
        x1 = (-b - rac) / (2*a)
        x2 = (-b + rac) / (2*a)
        xmin, xmax = sorted([x1, x2])
        print(f"Δ > 0 : deux racines  x1 = {x1:g}  et  x2 = {x2:g}")
        print(f"Forme factorisée : f(x) = {a}·(x - {xmin:g})·(x - {xmax:g})")
        # 5) Tableau de signes
        signe_ext = "+" if a > 0 else "-"     # à l'extérieur : signe de a
        signe_int = "-" if a > 0 else "+"     # entre les racines : signe contraire
        print("Tableau de signes :")
        print(f"   x      -∞ ......... {xmin:g} ......... {xmax:g} ......... +∞")
        print(f"   f(x)       {signe_ext}       0       {signe_int}       0       {signe_ext}")
    elif Delta == 0:
        x0 = -b / (2*a)
        print(f"Δ = 0 : racine double  x0 = {x0:g}")
        print(f"Forme factorisée : f(x) = {a}·(x - {x0:g})²")
        signe = "+" if a > 0 else "-"
        print("Tableau de signes :")
        print(f"   x      -∞ ......... {x0:g} ......... +∞")
        print(f"   f(x)       {signe}       0       {signe}   (s'annule juste en x0)")
    else:
        print("Δ < 0 : aucune racine réelle.")
        signe = "strictement positif" if a > 0 else "strictement négatif"
        print(f"Tableau de signes : f(x) est {signe} sur ℝ tout entier (signe de a).")

# Démonstration sur f(x) = x² - 5x + 6 (Δ > 0)
etudie_trinome(1, -5, 6)""")

# ---------------------------------------------------------------------------
# 4. VISUALISATIONS D'INTRODUCTION
# ---------------------------------------------------------------------------
md(r"""## 📊 Visualiser le rôle du discriminant

Trois paraboles côte à côte montrent les **trois cas** selon le signe de $\Delta$ :
deux racines ($\Delta > 0$), une racine double ($\Delta = 0$), aucune racine
($\Delta < 0$). Le sommet est marqué sur chacune.""")

code(r"""# Trois paraboles : Δ > 0, Δ = 0, Δ < 0
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

def trace_parabole(ax, a, b, c, titre):
    x = np.linspace(-2, 6, 400)
    y = a*x**2 + b*x + c
    ax.plot(x, y, color=BLEU, lw=2)
    ax.axhline(0, color='gray', lw=0.8)
    # sommet
    alpha = -b/(2*a); beta = a*alpha**2 + b*alpha + c
    ax.plot(alpha, beta, 'o', color=ROUGE, ms=8)
    ax.annotate(f"sommet\n({alpha:g}, {beta:g})", (alpha, beta),
                textcoords="offset points", xytext=(8, 8), color=ROUGE, fontsize=9)
    # racines éventuelles
    Delta = b**2 - 4*a*c
    if Delta > 0:
        r = np.sqrt(Delta)
        for xr in [(-b - r)/(2*a), (-b + r)/(2*a)]:
            ax.plot(xr, 0, 's', color=ORANGE, ms=7)
            ax.annotate(f"{xr:g}", (xr, 0), textcoords="offset points",
                        xytext=(0, -16), color=ORANGE, ha='center', fontsize=9)
    elif Delta == 0:
        xr = -b/(2*a)
        ax.plot(xr, 0, 's', color=ORANGE, ms=7)
        ax.annotate(f"racine double\n{xr:g}", (xr, 0), textcoords="offset points",
                    xytext=(0, -28), color=ORANGE, ha='center', fontsize=9)
    ax.set_title(titre); ax.set_xlabel("x"); ax.set_ylabel("f(x)")

trace_parabole(axes[0], 1, -4, 3,  r"$\Delta>0$ : 2 racines ($x^2-4x+3$)")
trace_parabole(axes[1], 1, -4, 4,  r"$\Delta=0$ : racine double ($x^2-4x+4$)")
trace_parabole(axes[2], 1, -4, 6,  r"$\Delta<0$ : aucune racine ($x^2-4x+6$)")
plt.tight_layout()
plt.show()""")

md(r"""### 🎚️ Parabole interactive
Déplace les curseurs $a$, $b$, $c$ : le tracé, les racines et le sommet se mettent
à jour. (Le cas $a = 0$ et le cas $\Delta < 0$ sont gérés sans plantage.)""")

code(r"""def montre_parabole(a=1.0, b=-2.0, c=-3.0):
    if a == 0:
        print("a = 0 : ce n'est plus une parabole (droite). Choisis a ≠ 0.")
        return
    x = np.linspace(-8, 8, 400)
    y = a*x**2 + b*x + c
    plt.figure()
    plt.plot(x, y, color=BLEU, lw=2, label=f"$f(x)={a:g}x^2+{b:g}x+{c:g}$")
    plt.axhline(0, color='gray', lw=0.8)
    # sommet (toujours défini)
    alpha = -b/(2*a); beta = a*alpha**2 + b*alpha + c
    plt.plot(alpha, beta, 'o', color=ROUGE, ms=9, label=f"sommet ({alpha:.2g}, {beta:.2g})")
    # racines selon Δ
    Delta = b**2 - 4*a*c
    if Delta > 0:
        r = np.sqrt(Delta)
        x1, x2 = (-b - r)/(2*a), (-b + r)/(2*a)
        plt.plot([x1, x2], [0, 0], 's', color=ORANGE, ms=8,
                 label=f"racines : {x1:.2g} ; {x2:.2g}")
        titre = f"Δ = {Delta:.2g} > 0 : deux racines"
    elif Delta == 0:
        x0 = -b/(2*a)
        plt.plot(x0, 0, 's', color=ORANGE, ms=8, label=f"racine double : {x0:.2g}")
        titre = f"Δ = 0 : racine double"
    else:
        titre = f"Δ = {Delta:.2g} < 0 : aucune racine réelle"
    plt.title(titre)
    plt.xlabel("x"); plt.ylabel("f(x)"); plt.legend(loc="best")
    plt.ylim(-30, 30)
    plt.show()

widgets.interact(
    montre_parabole,
    a=widgets.FloatSlider(min=-3, max=3, step=0.5, value=1, description="a"),
    b=widgets.FloatSlider(min=-8, max=8, step=1, value=-2, description="b"),
    c=widgets.FloatSlider(min=-10, max=10, step=1, value=-3, description="c"),
);""")

# ---------------------------------------------------------------------------
# 5. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Que vaut $(x - 3)^2$ développé ?</summary>

$$(x - 3)^2 = x^2 - 6x + 9$$
(Identité $(a-b)^2 = a^2 - 2ab + b^2$.)

</details>

<details><summary><b>Flashcard 2</b> — Comment résout-on $x^2 = 25$ ?</summary>

$$x^2 = 25 \iff x = 5 \text{ ou } x = -5$$
On n'oublie **pas** la solution négative : $\sqrt{x^2} = |x|$.

</details>

<details><summary><b>Flashcard 3</b> — Quel est le signe de $-2x + 6$ selon les valeurs de $x$ ?</summary>

$-2x + 6 = 0 \iff x = 3$. Coefficient directeur $-2 < 0$ : la fonction est **décroissante**.
Donc $-2x + 6 > 0$ pour $x < 3$ et $-2x + 6 < 0$ pour $x > 3$.

</details>

<details><summary><b>Flashcard 4</b> — Les identités remarquables (prérequis) ?</summary>

$$(a+b)^2 = a^2 + 2ab + b^2 \qquad (a-b)^2 = a^2 - 2ab + b^2 \qquad a^2 - b^2 = (a-b)(a+b)$$

</details>

<details><summary><b>Flashcard 5</b> — Que vaut le discriminant $\Delta$, et que dit son signe ?</summary>

$\Delta = b^2 - 4ac$. Si $\Delta > 0$ : deux racines ; si $\Delta = 0$ : une racine double ;
si $\Delta < 0$ : aucune racine réelle.

</details>
""")

# ---------------------------------------------------------------------------
# 6. EXERCICES
# ---------------------------------------------------------------------------
md(r"""---
## Phases 2 à 5 — Exercices progressifs

Pour chaque exercice : **(1)** lis l'énoncé, **(2)** cherche à la main, **(3)**
utilise la cellule de code pour t'aider, **(4)** ouvre la solution, **(5)**
exécute la cellule de vérification (repliée) pour comparer.""")

# ---- Exercice 1 ----
md(r"""### Exercice 1 — Discriminant et racines ★
**Thème** : Application directe

Résoudre les équations suivantes :
1. $x^2 - 5x + 6 = 0$
2. $2x^2 - 7x + 3 = 0$
3. $x^2 - 4x + 4 = 0$
4. $x^2 + x + 1 = 0$""")

code(r"""# À toi de jouer — calcule À LA MAIN d'abord (Δ = b² - 4ac), ce code sert à vérifier.
# Pour chaque équation : repère a, b, c, calcule Δ, puis applique la formule des racines.

# À COMPLÉTER : pour la 1re équation, a=1, b=-5, c=6
# Delta = (-5)**2 - 4*1*6
# print("Δ =", Delta)
# Puis tu peux appeler l'outil du chapitre : etudie_trinome(1, -5, 6)

print("Cherche d'abord à la main, puis décommente / utilise etudie_trinome(a, b, c).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $x^2 - 5x + 6 = 0$ : $a = 1$, $b = -5$, $c = 6$.
$\Delta = 25 - 24 = 1 > 0$. Deux racines :
$$x_1 = \dfrac{5 - 1}{2} = 2, \quad x_2 = \dfrac{5 + 1}{2} = 3$$
**Solutions : $\{2, 3\}$**.

**2.** $2x^2 - 7x + 3 = 0$ : $a = 2$, $b = -7$, $c = 3$.
$\Delta = 49 - 24 = 25 > 0$, $\sqrt{\Delta} = 5$.
$$x_1 = \dfrac{7 - 5}{4} = \dfrac{1}{2}, \quad x_2 = \dfrac{7 + 5}{4} = 3$$
**Solutions : $\{\frac{1}{2}, 3\}$**.

**3.** $x^2 - 4x + 4 = 0$ : on reconnaît $(x-2)^2 = 0$, ou $\Delta = 16 - 16 = 0$. **Racine double : $x_0 = 2$**.

**4.** $x^2 + x + 1 = 0$ : $\Delta = 1 - 4 = -3 < 0$. **Pas de solution réelle**.

</details>""")

code(r"""# 🔎 Vérification
for nom, (a, b, c) in [("x²-5x+6", (1, -5, 6)),
                       ("2x²-7x+3", (2, -7, 3)),
                       ("x²-4x+4", (1, -4, 4)),
                       ("x²+x+1", (1, 1, 1))]:
    Delta = b**2 - 4*a*c
    if Delta > 0:
        r = np.sqrt(Delta)
        x1, x2 = (-b - r)/(2*a), (-b + r)/(2*a)
        print(f"{nom:10s} Δ={Delta:>3} > 0 -> racines {x1:g} et {x2:g}")
    elif Delta == 0:
        print(f"{nom:10s} Δ={Delta:>3} = 0 -> racine double {-b/(2*a):g}")
    else:
        print(f"{nom:10s} Δ={Delta:>3} < 0 -> aucune racine réelle")""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Factorisation ★
**Thème** : Forme factorisée à partir des racines

1. Vérifier que $x = 2$ et $x = -3$ sont racines de $x^2 + x - 6 = 0$.
2. En déduire la factorisation de $x^2 + x - 6$.
3. Factoriser $2x^2 - x - 1$ après avoir résolu l'équation associée.""")

code(r"""# À COMPLÉTER : pour vérifier qu'une valeur est racine, on remplace x dans le trinôme.
def trinome1(x): return x**2 + x - 6
# print("f(2) =", trinome1(2))     # doit valoir 0 si 2 est racine
# print("f(-3) =", trinome1(-3))   # doit valoir 0 si -3 est racine

# Pour la 3) : résous 2x² - x - 1 = 0 (Δ = 1 + 8 = 9) puis factorise.
print("Teste si 2 et -3 annulent x²+x-6, puis résous 2x²-x-1=0 à la main.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Pour $x = 2$ : $4 + 2 - 6 = 0$ ✓. Pour $x = -3$ : $9 - 3 - 6 = 0$ ✓.

**2.** Factorisation : $x^2 + x - 6 = (x - 2)(x + 3)$.

Vérification par développement : $(x-2)(x+3) = x^2 + 3x - 2x - 6 = x^2 + x - 6$ ✓.

**3.** Pour $2x^2 - x - 1 = 0$ : $\Delta = 1 + 8 = 9$, $\sqrt{\Delta} = 3$.
$$x_1 = \dfrac{1 - 3}{4} = -\dfrac{1}{2}, \quad x_2 = \dfrac{1 + 3}{4} = 1$$
Factorisation : $2x^2 - x - 1 = 2\left(x + \dfrac{1}{2}\right)(x - 1) = (2x + 1)(x - 1)$.

</details>""")

code(r"""# 🔎 Vérification
print("f(2) =", 2**2 + 2 - 6, "| f(-3) =", (-3)**2 + (-3) - 6, "-> les deux sont racines")
print("Donc x²+x-6 = (x-2)(x+3)")
# 2x² - x - 1 = 0
a, b, c = 2, -1, -1
r = np.sqrt(b**2 - 4*a*c)
x1, x2 = (-b - r)/(2*a), (-b + r)/(2*a)
print(f"2x²-x-1 : racines {Fraction(x1).limit_denominator()} et {Fraction(x2).limit_denominator()}"
      f"  ->  (2x+1)(x-1)")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Forme canonique ★★
**Thème** : Passage entre les formes

Soit $f(x) = x^2 - 6x + 5$.

1. Déterminer la forme canonique de $f$ (méthode : utiliser $\alpha = -\dfrac{b}{2a}$, puis $\beta = f(\alpha)$).
2. Résoudre $f(x) = 0$ et en déduire la forme factorisée.
3. Vérifier que les trois formes (développée, canonique, factorisée) donnent la même valeur pour $f(0)$.
4. Quelles sont les coordonnées du sommet de la parabole représentant $f$ ?""")

code(r"""# Données
a, b, c = 1, -6, 5
# À COMPLÉTER :
# alpha = -b / (2*a)
# beta  = a*alpha**2 + b*alpha + c
# Forme canonique : f(x) = a (x - alpha)² + beta
# Sommet : S(alpha, beta)
print("Données : a =", a, ", b =", b, ", c =", c)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\alpha = -\dfrac{-6}{2 \times 1} = 3$. $\beta = f(3) = 9 - 18 + 5 = -4$.
**Forme canonique** : $f(x) = (x - 3)^2 - 4$.

**2.** $\Delta = 36 - 20 = 16$, $\sqrt{\Delta} = 4$. Racines : $x_1 = \dfrac{6 - 4}{2} = 1$, $x_2 = \dfrac{6 + 4}{2} = 5$.
**Forme factorisée** : $f(x) = (x - 1)(x - 5)$.

**3.** Vérification pour $f(0)$ :
- Développée : $0 - 0 + 5 = 5$
- Canonique : $(0 - 3)^2 - 4 = 9 - 4 = 5$
- Factorisée : $(0 - 1)(0 - 5) = (-1)(-5) = 5$ ✓

**4.** Sommet : $S(3, -4)$.

</details>""")

code(r"""# 🔎 Vérification
a, b, c = 1, -6, 5
alpha = -b/(2*a); beta = a*alpha**2 + b*alpha + c
print(f"Forme canonique : f(x) = (x - {alpha:g})² + ({beta:g})  ->  (x-3)² - 4")
print(f"Sommet S = ({alpha:g}, {beta:g})")
print("f(0) : développée =", c,
      "| canonique =", a*(0-alpha)**2 + beta,
      "| factorisée =", (0-1)*(0-5))""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Reconnaître depuis le graphique ★★
**Thème** : Lecture graphique d'une parabole

La parabole $\mathcal{P}$ représente une fonction $f(x) = ax^2 + bx + c$. On lit :
- $\mathcal{P}$ passe par les points $A(-1, 0)$ et $B(3, 0)$
- $\mathcal{P}$ admet un sommet $S(1, -8)$

1. Donner les racines de $f$. En déduire $f(x)$ sous forme factorisée (en fonction du coefficient $a$).
2. Utiliser les coordonnées du sommet pour trouver $a$.
3. Donner $f(x)$ sous forme développée.
4. La parabole est-elle "ouverte vers le haut" ou "vers le bas" ? Justifier.""")

code(r"""# À COMPLÉTER : A(-1,0) et B(3,0) sont sur l'axe des x => -1 et 3 sont les racines.
# Forme factorisée : f(x) = a (x + 1)(x - 3).  Le sommet S(1, -8) donne f(1) = -8.
# a * (1 + 1) * (1 - 3) = -8   =>   trouve a.
print("Racines lues : -1 et 3. Utilise f(1) = -8 pour trouver a.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Les points $A(-1, 0)$ et $B(3, 0)$ sont sur la parabole et ont une ordonnée nulle, donc $-1$ et $3$ sont les racines de $f$. Forme factorisée :
$$f(x) = a(x + 1)(x - 3)$$

**2.** Le sommet est $S(1, -8)$, donc $f(1) = -8$ :
$$a(1 + 1)(1 - 3) = -8 \iff a \times 2 \times (-2) = -8 \iff -4a = -8 \iff a = 2$$

**3.** $f(x) = 2(x + 1)(x - 3) = 2(x^2 - 3x + x - 3) = 2(x^2 - 2x - 3) = 2x^2 - 4x - 6$.

**4.** $a = 2 > 0$, donc la parabole est **ouverte vers le haut** (∪).

</details>""")

code(r"""# 🔎 Vérification
# f(x) = a (x+1)(x-3), avec f(1) = -8
a = -8 / ((1 + 1) * (1 - 3))
print("a =", a)
# développement : 2(x+1)(x-3) = 2x² - 4x - 6
print("f(x) = 2(x+1)(x-3) = 2x² - 4x - 6")
print("a =", a, "> 0  ->  parabole ouverte vers le haut")""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Signe d'un trinôme ★★
**Thème** : Tableau de signes

Étudier le signe de $f(x) = -2x^2 + 4x + 6$ sur $\mathbb{R}$.

1. Calculer $\Delta$ et déterminer les racines de $f$.
2. Donner la factorisation de $f(x)$.
3. Dresser le tableau de signes de $f(x)$ sur $\mathbb{R}$.
4. En déduire les valeurs de $x$ pour lesquelles $f(x) \geq 0$.""")

code(r"""# Données
a, b, c = -2, 4, 6
# À COMPLÉTER : Delta = b² - 4ac, puis racines.
# Attention : a = -2 < 0 -> trinôme POSITIF entre les racines.
# Tu peux aussi appeler : etudie_trinome(-2, 4, 6)
print("Données : a =", a, ", b =", b, ", c =", c, " (a < 0 !)")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = -2x^2 + 4x + 6$ : $a = -2$, $b = 4$, $c = 6$.
$\Delta = 16 + 48 = 64$, $\sqrt{\Delta} = 8$.
$$x_1 = \dfrac{-4 - 8}{-4} = 3, \quad x_2 = \dfrac{-4 + 8}{-4} = -1$$

**2.** $f(x) = -2(x - 3)(x - (-1)) = -2(x - 3)(x + 1)$.

**3.** Tableau de signes ($a = -2 < 0$, donc $f$ est positive entre les racines) :

| $x$ | $-\infty$ |  | $-1$ |  | $3$ |  | $+\infty$ |
|-----|-----------|---|------|---|-----|---|-----------|
| $f(x)$ |  | $-$ | $0$ | $+$ | $0$ | $-$ |  |

**4.** $f(x) \geq 0$ pour $x \in [-1, 3]$.

</details>""")

code(r"""# 🔎 Vérification
etudie_trinome(-2, 4, 6)
print("--> f(x) ≥ 0 sur l'intervalle [-1, 3]")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Inéquation du second degré ★★
**Thème** : Résolution d'une inéquation

Résoudre les inéquations suivantes :
1. $x^2 - 3x - 4 \leq 0$
2. $-x^2 + 4 > 0$
3. $x^2 + 2x + 5 > 0$
4. $2x^2 \geq 3x + 5$ (on se ramènera à une inéquation classique)""")

code(r"""# À COMPLÉTER : pour chaque inéquation, ramène tout d'un côté (= comparer à 0),
# trouve les racines, puis applique la règle du signe de a.
# 1) x²-3x-4 ≤ 0  : a=1, racines -1 et 4  ->  trinôme négatif ENTRE les racines.
# 4) 2x² ≥ 3x+5  <=>  2x²-3x-5 ≥ 0
print("Ramène chaque inéquation à 'trinôme (>,<,≥,≤) 0' puis étudie le signe.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $x^2 - 3x - 4 \leq 0$. Racines : $\Delta = 9 + 16 = 25$, $\sqrt{\Delta} = 5$. $x_1 = -1$, $x_2 = 4$.
$a = 1 > 0$, trinôme positif à l'extérieur des racines, négatif à l'intérieur.
**Solution : $[-1, 4]$**.

**2.** $-x^2 + 4 > 0 \iff x^2 < 4 \iff |x| < 2$.
**Solution : $]-2, 2[$**.

**3.** $x^2 + 2x + 5 > 0$ : $\Delta = 4 - 20 = -16 < 0$. Comme $a = 1 > 0$, $f(x) > 0$ pour tout $x$.
**Solution : $\mathbb{R}$**.

**4.** $2x^2 \geq 3x + 5 \iff 2x^2 - 3x - 5 \geq 0$. $\Delta = 9 + 40 = 49$, $\sqrt{\Delta} = 7$. $x_1 = \dfrac{3 - 7}{4} = -1$, $x_2 = \dfrac{3 + 7}{4} = \dfrac{5}{2}$.
$a = 2 > 0$, trinôme positif à l'extérieur.
**Solution : $]-\infty, -1] \cup \left[\dfrac{5}{2}, +\infty\right[$**.

</details>""")

code(r"""# 🔎 Vérification
print("1) x²-3x-4 ≤ 0 : racines -1 et 4, a>0 -> négatif entre  ->  S = [-1, 4]")
print("2) -x²+4 > 0  <=>  x² < 4  ->  S = ]-2, 2[")
d3 = 2**2 - 4*1*5
print(f"3) x²+2x+5 > 0 : Δ = {d3} < 0 et a>0 -> toujours positif  ->  S = ℝ")
a, b, c = 2, -3, -5
r = np.sqrt(b**2 - 4*a*c)
print(f"4) 2x²-3x-5 ≥ 0 : racines {(-b-r)/(2*a):g} et {(-b+r)/(2*a):g}, a>0"
      f"  ->  S = ]-∞, -1] ∪ [5/2, +∞[")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Somme et produit des racines ★★★
**Thème** : Relations coefficients-racines

Soit l'équation $x^2 - 7x + 12 = 0$.

1. Sans calculer $\Delta$, déterminer la somme et le produit des racines.
2. En déduire deux entiers solutions de cette équation (chercher deux nombres dont la somme est 7 et le produit 12).
3. Application : trouver deux nombres dont la somme est 10 et le produit 21. (Indiquer l'équation à résoudre puis la résoudre.)""")

code(r"""# À COMPLÉTER : pour x² - 7x + 12, on a a=1, b=-7, c=12.
# Somme des racines = -b/a ; produit = c/a.
# somme = -(-7)/1 ; produit = 12/1
# Cherche deux entiers de somme 7 et produit 12 (table de multiplication !).
print("Somme = -b/a, Produit = c/a. Cherche deux entiers correspondants.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Somme : $-\dfrac{-7}{1} = 7$. Produit : $\dfrac{12}{1} = 12$.

**2.** On cherche deux nombres dont la somme est 7 et le produit 12 : ce sont **3 et 4** (vérification : $3 + 4 = 7$ et $3 \times 4 = 12$).

Les solutions de $x^2 - 7x + 12 = 0$ sont donc $\{3, 4\}$.

**3.** On cherche deux nombres de somme 10 et produit 21. Ils sont solutions de :
$$x^2 - 10x + 21 = 0$$
$\Delta = 100 - 84 = 16$, $\sqrt{\Delta} = 4$. $x_1 = \dfrac{10 - 4}{2} = 3$, $x_2 = \dfrac{10 + 4}{2} = 7$.
**Les deux nombres sont 3 et 7.**

</details>""")

code(r"""# 🔎 Vérification
a, b, c = 1, -7, 12
print(f"x²-7x+12 : somme = {-b/a:g}, produit = {c/a:g}  ->  3 et 4 (3+4=7, 3×4=12)")
# Application : somme 10, produit 21  ->  x² - 10x + 21 = 0
a, b, c = 1, -10, 21
r = np.sqrt(b**2 - 4*a*c)
print(f"x²-10x+21 = 0 : racines {(-b-r)/(2*a):g} et {(-b+r)/(2*a):g}  ->  3 et 7")""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Optimisation ★★★
**Thème** : Problème d'optimisation géométrique

On dispose d'une corde de 20 m pour clôturer un rectangle. On note $x$ la longueur d'un côté (en mètres).

1. Exprimer la largeur du rectangle en fonction de $x$.
2. Exprimer l'aire $A(x)$ du rectangle en fonction de $x$.
3. Donner le domaine de définition de $A$ (valeurs admissibles de $x$).
4. Étudier le sens de variation de $A$ et en déduire les dimensions du rectangle d'aire maximale. Préciser cette aire.""")

code(r"""# À COMPLÉTER : périmètre 20 => longueur + largeur = 10 => largeur = 10 - x.
# A(x) = x * (10 - x) = -x² + 10x.
# Le maximum d'un trinôme avec a < 0 est atteint au sommet : alpha = -b/(2a).
def aire(x): return x * (10 - x)
# alpha = -10 / (2*-1)   # abscisse du sommet
# print("aire max en x =", alpha, "->", aire(alpha))
print("largeur = 10 - x ; A(x) = x(10 - x) = -x² + 10x. Cherche le sommet.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Périmètre = $2(\text{longueur} + \text{largeur}) = 20$, donc $\text{longueur} + \text{largeur} = 10$. Si la longueur est $x$, la largeur est $10 - x$.

**2.** $A(x) = x(10 - x) = 10x - x^2 = -x^2 + 10x$.

**3.** Pour que les deux dimensions soient positives : $0 < x < 10$. Domaine : $]0, 10[$.

**4.** $A(x) = -x^2 + 10x$. Forme canonique : $\alpha = -\dfrac{10}{-2} = 5$, $\beta = A(5) = -25 + 50 = 25$.
$A(x) = -(x - 5)^2 + 25$.

Comme $a = -1 < 0$, $A$ admet un **maximum** en $x = 5$, valant $A(5) = 25$.

Le rectangle d'aire maximale est donc un **carré de côté 5 m**, d'aire **25 m²**.

</details>""")

code(r"""# 🔎 Vérification
a, b = -1, 10
alpha = -b/(2*a)
print(f"A(x) = -x² + 10x = -(x - {alpha:g})² + {alpha*(10-alpha):g}")
print(f"Maximum en x = {alpha:g}  ->  aire = {alpha*(10-alpha):g} m² (carré de côté 5 m)")""", hide=True)

# ---- Viz optimisation ----
code(r"""# Aire du rectangle de périmètre 20 en fonction de x (sommet = aire maximale)
x = np.linspace(0, 10, 300)
A = x * (10 - x)
plt.figure()
plt.plot(x, A, color=BLEU, lw=2, label=r"$A(x) = -x^2 + 10x$")
plt.plot(5, 25, 'o', color=ROUGE, ms=9, label="aire max : (5, 25)")
plt.axvline(5, color=ORANGE, ls=':')
plt.title("Aire maximale d'un rectangle de périmètre 20 m : carré de côté 5 m")
plt.xlabel("longueur x (m)"); plt.ylabel("aire A(x) (m²)"); plt.legend()
plt.show()""")

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Trinôme paramétré ★★★★
**Thème** : Étude selon un paramètre

Soit $f_m(x) = x^2 + (m-2)x + 1$ où $m$ est un paramètre réel.

1. Calculer $\Delta(m)$ en fonction de $m$.
2. Pour quelles valeurs de $m$ l'équation $f_m(x) = 0$ admet-elle :
   - deux racines distinctes ?
   - une racine double ?
   - aucune racine réelle ?
3. Dans le cas $m = 4$, donner les racines de $f_4(x) = 0$.""")

code(r"""# À COMPLÉTER : ici a=1, b=(m-2), c=1.
# Δ(m) = (m-2)² - 4×1×1 = (m-2)² - 4.
# On résout (m-2)² = 4  ->  m-2 = ±2  ->  m = 0 ou m = 4 (valeurs charnières).
def Delta_m(m): return (m - 2)**2 - 4
# print([(m, Delta_m(m)) for m in [-1, 0, 2, 4, 5]])
print("Δ(m) = (m-2)² - 4. Étudie son signe selon m (valeurs charnières m=0 et m=4).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\Delta(m) = (m-2)^2 - 4 \times 1 \times 1 = (m-2)^2 - 4$.

**2.** Étude du signe de $\Delta(m) = (m-2)^2 - 4$.
On résout $(m-2)^2 = 4 \iff m - 2 = \pm 2 \iff m = 4$ ou $m = 0$.

- $\Delta(m) > 0 \iff (m-2)^2 > 4 \iff m < 0$ ou $m > 4$ → **deux racines distinctes**
- $\Delta(m) = 0 \iff m = 0$ ou $m = 4$ → **racine double**
- $\Delta(m) < 0 \iff 0 < m < 4$ → **pas de racine réelle**

**3.** Pour $m = 4$ : $f_4(x) = x^2 + 2x + 1 = (x+1)^2$. Racine double **$x_0 = -1$**.

</details>""")

code(r"""# 🔎 Vérification
def Delta_m(m): return (m - 2)**2 - 4
for m in [-1, 0, 2, 4, 5]:
    d = Delta_m(m)
    cas = "2 racines" if d > 0 else ("racine double" if d == 0 else "aucune racine")
    print(f"m = {m:>2} : Δ(m) = {d:>3}  ->  {cas}")
print("Cas m=4 : x² + 2x + 1 = (x+1)²  ->  racine double x0 = -1")""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Trajectoire d'un projectile

Un ballon est lancé depuis une hauteur de 2 m. Sa hauteur (en mètres) après $t$ secondes est modélisée par :
$$h(t) = -5t^2 + 10t + 2$$

**Partie A — Étude du mouvement**

1. À quelle hauteur le ballon est-il lancé ? (Calculer $h(0)$.)
2. Calculer $h(1)$ et $h(2)$. Quelle est la hauteur du ballon à ces instants ?

**Partie B — Hauteur maximale**

3. Mettre $h(t)$ sous forme canonique.
4. En déduire la hauteur maximale atteinte par le ballon et l'instant où elle est atteinte.

**Partie C — Quand le ballon touche le sol**

5. Résoudre $h(t) = 0$ pour déterminer à quel instant le ballon touche le sol. (On donne $\sqrt{35} \approx 5{,}92$, car $\sqrt{36} = 6$.)
6. Pendant combien de temps le ballon est-il à une hauteur supérieure à 5 m ? (On résoudra $h(t) > 5$ ; on donne $\sqrt{10} \approx 3{,}16$.)""")

code(r"""# À COMPLÉTER : h(t) = -5t² + 10t + 2.
def h(t): return -5*t**2 + 10*t + 2
# print("h(0) =", h(0), "| h(1) =", h(1), "| h(2) =", h(2))
# Forme canonique : alpha = -10/(2*-5) ; beta = h(alpha)
# h(t)=0 : 5t² - 10t - 2 = 0, Δ = 100 + 40 = 140 (√140 = 2√35, √35 ≈ 5,92)
print("Calcule h(0), h(1), h(2), puis le sommet, puis résous h(t)=0 et h(t)>5.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $h(0) = 2$. Le ballon est lancé d'une hauteur de **2 m**.

**2.** $h(1) = -5 + 10 + 2 = 7$ m. $h(2) = -20 + 20 + 2 = 2$ m.

**Partie B**

**3.** $h(t) = -5t^2 + 10t + 2$. $\alpha = -\dfrac{10}{-10} = 1$, $\beta = h(1) = 7$.
**Forme canonique** : $h(t) = -5(t - 1)^2 + 7$.

**4.** Comme $a = -5 < 0$, $h$ admet un **maximum** en $t = 1$, valant **7 m**.

Le ballon atteint sa hauteur maximale de **7 m** à l'instant $t = 1$ s.

**Partie C**

**5.** $h(t) = 0 \iff -5t^2 + 10t + 2 = 0 \iff 5t^2 - 10t - 2 = 0$.
$\Delta = 100 + 40 = 140$. $\sqrt{140} = \sqrt{4 \times 35} = 2\sqrt{35}$.
$$t = \dfrac{10 \pm 2\sqrt{35}}{10} = \dfrac{5 \pm \sqrt{35}}{5} = 1 \pm \dfrac{\sqrt{35}}{5}$$

Seule la solution positive a un sens physique. Avec $\sqrt{35} \approx 5{,}92$ (à connaître approximativement : $\sqrt{36} = 6$) :
$$t \approx 1 + \dfrac{5{,}92}{5} \approx 1 + 1{,}18 \approx 2{,}18 \text{ s}$$

Le ballon touche le sol à environ **2,2 s** après le lancer.

**6.** $h(t) > 5 \iff -5t^2 + 10t + 2 > 5 \iff -5t^2 + 10t - 3 > 0 \iff 5t^2 - 10t + 3 < 0$.
$\Delta = 100 - 60 = 40$, $\sqrt{40} = 2\sqrt{10}$.
$t_{1,2} = \dfrac{10 \pm 2\sqrt{10}}{10} = 1 \pm \dfrac{\sqrt{10}}{5}$

Avec $\sqrt{10} \approx 3{,}16$ : $t_1 \approx 1 - 0{,}63 \approx 0{,}37$ s et $t_2 \approx 1{,}63$ s.

Le ballon est au-dessus de 5 m pendant $t_2 - t_1 \approx 1{,}63 - 0{,}37 \approx 1{,}26$ s, soit environ **1,3 s**.

</details>""")

code(r"""# 🔎 Vérification
def h(t): return -5*t**2 + 10*t + 2
print(f"h(0) = {h(0):g} m | h(1) = {h(1):g} m | h(2) = {h(2):g} m")
print("Forme canonique : h(t) = -5(t - 1)² + 7  ->  max 7 m en t = 1 s")
# h(t) = 0  <=>  5t² - 10t - 2 = 0
r = np.sqrt(100 + 40)
t_sol = (10 + r) / 10
print(f"h(t)=0 : t ≈ {t_sol:.2f} s (≈ 2,2 s)  [solution positive]")
# h(t) > 5  <=>  5t² - 10t + 3 < 0
r2 = np.sqrt(100 - 60)
t1, t2 = (10 - r2)/10, (10 + r2)/10
print(f"h(t)>5 : entre t1 ≈ {t1:.2f} s et t2 ≈ {t2:.2f} s, soit ≈ {t2 - t1:.2f} s (≈ 1,3 s)")""", hide=True)

# ---- Viz projectile ----
md(r"""#### 📈 Trajectoire du ballon
La courbe $h(t)$ avec la **hauteur maximale**, l'**instant de chute** ($h = 0$) et
la plage où le ballon est **au-dessus de 5 m** (zone surlignée).""")

code(r"""# Trajectoire : h(t) = -5t² + 10t + 2
r_sol = np.sqrt(140)
t_chute = (10 + r_sol) / 10              # instant où h = 0 (solution positive)
t = np.linspace(0, t_chute, 400)
hauteur = -5*t**2 + 10*t + 2

# Bornes de la plage h > 5
r5 = np.sqrt(40)
t1, t2 = (10 - r5)/10, (10 + r5)/10

plt.figure()
plt.plot(t, hauteur, color=BLEU, lw=2, label=r"$h(t) = -5t^2 + 10t + 2$")
# hauteur max
plt.plot(1, 7, 'o', color=ROUGE, ms=9)
plt.annotate("hauteur max : 7 m\nà t = 1 s", (1, 7),
             textcoords="offset points", xytext=(10, -5), color=ROUGE)
# temps de chute (h = 0)
plt.plot(t_chute, 0, 's', color=VERT, ms=8)
plt.annotate(f"touche le sol\nt ≈ {t_chute:.2f} s", (t_chute, 0),
             textcoords="offset points", xytext=(-20, 12), color=VERT)
# plage h > 5 surlignée
plt.axhline(5, color=ORANGE, ls='--', label="seuil : 5 m")
mask = (t >= t1) & (t <= t2)
plt.fill_between(t[mask], 5, hauteur[mask], color=ORANGE, alpha=0.3,
                 label=f"h > 5 m (≈ {t2 - t1:.2f} s)")
plt.title("Trajectoire du ballon")
plt.xlabel("temps t (s)"); plt.ylabel("hauteur h (m)"); plt.legend(loc="lower center")
plt.show()""")

# ---------------------------------------------------------------------------
# 7. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C2 = [
    {"q": r"Le discriminant de $x^2 - 4x + 3$ vaut :",
     "options": {"a": "$-4$", "b": "$4$", "c": "$16$", "d": "$28$"},
     "correct": "b", "explication": r"$\Delta = 16 - 12 = 4$."},
    {"q": r"Les solutions de $x^2 - 5x + 6 = 0$ sont :",
     "options": {"a": "$-2$ et $-3$", "b": "$1$ et $6$", "c": "$2$ et $3$", "d": "$-2$ et $3$"},
     "correct": "c", "explication": r"$\Delta = 1$, $x = \dfrac{5 \pm 1}{2}$."},
    {"q": r"Une factorisation de $x^2 - 9$ est :",
     "options": {"a": "$(x - 9)(x + 1)$", "b": "$(x - 3)(x + 3)$",
                 "c": "$(x - 3)^2$", "d": "$x(x - 9)$"},
     "correct": "b", "explication": r"$a^2 - b^2 = (a-b)(a+b)$."},
    {"q": r"La forme canonique de $x^2 - 6x + 5$ est :",
     "options": {"a": "$(x - 3)^2 + 5$", "b": "$(x - 3)^2 - 4$",
                 "c": "$(x + 3)^2 - 4$", "d": "$(x - 6)^2 + 5$"},
     "correct": "b", "explication": r"$\alpha = 3$, $\beta = f(3) = 9 - 18 + 5 = -4$."},
    {"q": r"Le signe du trinôme $-x^2 + 4$ sur $\mathbb{R}$ est :",
     "options": {"a": "toujours positif", "b": "toujours négatif",
                 "c": "positif sur $]-2, 2[$, négatif ailleurs",
                 "d": "négatif sur $]-2, 2[$, positif ailleurs"},
     "correct": "c", "explication": r"$a = -1 < 0$, trinôme positif entre les racines $\pm 2$."},
    {"q": r"L'ensemble des solutions de $x^2 < 16$ est :",
     "options": {"a": "$]-\infty, 4[$", "b": "$]4, +\infty[$",
                 "c": "$]-4, 4[$", "d": "$]-\infty, -4[ \cup ]4, +\infty[$"},
     "correct": "c", "explication": r"$|x| < 4$."},
    {"q": r"Le sommet de la parabole $y = x^2 - 4x + 3$ a pour coordonnées :",
     "options": {"a": "$(2, -1)$", "b": "$(-2, 15)$", "c": "$(2, 3)$", "d": "$(4, 3)$"},
     "correct": "a", "explication": r"$\alpha = -\dfrac{-4}{2} = 2$, $f(2) = -1$."},
    {"q": r"L'équation $2x^2 + bx + 8 = 0$ admet une racine double lorsque $b$ vaut :",
     "options": {"a": "$4$ uniquement", "b": "$8$ uniquement",
                 "c": "$\pm 4$", "d": "$\pm 8$"},
     "correct": "d", "explication": r"$\Delta = b^2 - 64 = 0 \iff b = \pm 8$."},
    {"q": r"La fonction $f(x) = -2(x - 3)^2 + 7$ admet :",
     "options": {"a": "un minimum en $x = 3$, valant $7$",
                 "b": "un maximum en $x = 3$, valant $7$",
                 "c": "un minimum en $x = -3$, valant $7$",
                 "d": "un maximum en $x = -3$, valant $-7$"},
     "correct": "b", "explication": r"$a = -2 < 0$ → parabole ouverte vers le bas → maximum."},
    {"q": r"Si $\Delta < 0$ et $a > 0$, alors le trinôme $ax^2 + bx + c$ est :",
     "options": {"a": "toujours strictement positif", "b": "toujours strictement négatif",
                 "c": "nul exactement une fois", "d": "tantôt positif, tantôt négatif"},
     "correct": "a", "explication": r"Trinôme sans racine et $a > 0$ → toujours du signe de $a$."},
]

quiz_interactif(questions_C2, titre="C2 — Second degré : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 8. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Oubli du signe de $a$** dans le tableau de signes : $a > 0$ donne $+, -, +$ ; $a < 0$ donne $-, +, -$. Toujours regarder $a$ d'abord.
2. **Discriminant mal calculé** : $\Delta = b^2 - 4ac$ — attention au signe de $c$ et au signe de $a$ (ne pas oublier le facteur 4).
3. **Confondre racine et coordonnée du sommet** : les racines sont les valeurs de $x$ où $f(x) = 0$ ; le sommet a pour abscisse $\alpha = -\dfrac{b}{2a}$ (et c'est aussi le **milieu** des deux racines si elles existent).
4. **Forme canonique signe oublié** : si $a < 0$, ne pas oublier de garder le facteur $a$ devant : $f(x) = a(x - \alpha)^2 + \beta$.
5. **Inéquation et changement de signe** : multiplier par un nombre négatif change le sens de l'inégalité. À l'examen sans calculatrice, préférer rééquilibrer pour avoir $a > 0$.
6. **Cas $\Delta < 0$ avec inéquation** : si $\Delta < 0$ et $a > 0$, le trinôme est **toujours strictement positif**. Donc $f(x) > 0$ a pour solution $\mathbb{R}$ et $f(x) < 0$ n'a pas de solution.
7. **Racine double et factorisation** : si $\Delta = 0$, $f(x) = a(x - x_0)^2$ (avec un seul facteur, pas deux).
8. **Identités remarquables oubliées** : $a^2 - b^2 = (a-b)(a+b)$ permet souvent une factorisation sans passer par le discriminant. Par exemple $x^2 - 9 = (x-3)(x+3)$ se factorise directement.

</div>
""")

# ---------------------------------------------------------------------------
# 9. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Calculer le discriminant et déterminer le nombre de racines",
    "Résoudre une équation du second degré ax² + bx + c = 0",
    "Factoriser un trinôme du second degré quand Δ ≥ 0",
    "Déterminer la forme canonique d'un trinôme",
    "Étudier le signe d'un trinôme (tableau de signes)",
    "Résoudre une inéquation du second degré",
    "Identifier les coordonnées du sommet de la parabole",
    "Modéliser une situation par une fonction du second degré (optimisation)",
], titre="C2 — Second degré : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : **C3 — Dérivation** (transversal).*""")

# ---------------------------------------------------------------------------
# ASSEMBLAGE
# ---------------------------------------------------------------------------
nb["cells"] = cells
nb["metadata"]["kernelspec"] = {
    "display_name": "Python 3",
    "language": "python",
    "name": "python3",
}
nb["metadata"]["language_info"] = {"name": "python"}

import os
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C2_second_degre.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
