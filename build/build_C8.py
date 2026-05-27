#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C8_geometrie_reperee.ipynb à partir de sources/C8_geometrie_reperee_revision.md.

Calqué sur le GABARIT build_C1.py. Conventions :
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
md(r"""# 📐 C8 — Géométrie repérée
### Préparation Épreuve Anticipée Maths — 12 juin 2026
#### Équations de droites et de cercles

**Objectifs du chapitre**
- Déterminer l'équation cartésienne ou réduite d'une droite (point + vecteur directeur, ou deux points).
- Lire un vecteur directeur $(-b, a)$ et un vecteur normal $(a, b)$ depuis $ax + by + c = 0$.
- Démontrer que deux droites sont parallèles (directeurs colinéaires) ou perpendiculaires.
- Donner l'équation d'un cercle à partir de son centre et de son rayon, et reconnaître un cercle écrit sous forme développée (complétion du carré).
- Déterminer la position relative et les points d'intersection d'une droite et d'un cercle.

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python servent
uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Formules à connaître par cœur

| Notion | Expression |
|---|---|
| Équation cartésienne d'une droite | $ax + by + c = 0$ avec $(a, b) \neq (0, 0)$ |
| Vecteur **normal** à $ax+by+c=0$ | $\vec{n}(a, b)$ |
| Vecteur **directeur** de $ax+by+c=0$ | $\vec{u}(-b, a)$ |
| Équation réduite ($b \neq 0$) | $y = mx + p$ avec $m = -\dfrac{a}{b}$ et $p = -\dfrac{c}{b}$ |
| Droite verticale | $x = k$ (pas de coefficient directeur) |
| Parallélisme | directeurs colinéaires : $x y' - y x' = 0$ |
| Perpendicularité (repère orthonormé) | $m \times m' = -1$, ou un directeur de l'une = normal de l'autre |
| Équation d'un cercle | $(x - \alpha)^2 + (y - \beta)^2 = R^2$, centre $\Omega(\alpha, \beta)$, rayon $R$ |
| Forme développée | $x^2 + y^2 + ax + by + c = 0$ : cercle ssi $\dfrac{a^2 + b^2}{4} - c > 0$ |
| Distance entre deux points | $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$ |

</div>
""")

# ---------------------------------------------------------------------------
# 2. SETUP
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
# 3. VISUALISATIONS D'INTRODUCTION
# ---------------------------------------------------------------------------
md(r"""## 📊 Visualiser la géométrie repérée

Trois outils interactifs pour ancrer l'intuition : une **droite** $ax + by + c = 0$
avec ses vecteurs directeur $(-b, a)$ et normal $(a, b)$, un **cercle** de centre
$\Omega(\alpha, \beta)$ et rayon $R$, puis l'**intersection droite/cercle** (2, 1 ou 0 points).

> Astuce d'affichage : pour que les angles droits et les cercles ne soient pas
> déformés, on règle l'échelle des axes avec `ax.set_aspect('equal')`.""")

# ---- Viz 1 : droite ax + by + c = 0 ----
md(r"""### 🎚️ Visualisation 1 — Droite $ax + by + c = 0$
Déplace les curseurs $a$, $b$, $c$. On trace la droite, son **vecteur directeur**
$\vec{u}(-b, a)$ (en orange) et son **vecteur normal** $\vec{n}(a, b)$ (en rouge).
Le cas $b = 0$ (droite **verticale** $x = -c/a$) est géré sans planter.""")

code(r"""def trace_droite(a=2.0, b=3.0, c=-6.0):
    # On garde a et b non tous les deux nuls (sinon ce n'est pas une droite).
    if a == 0 and b == 0:
        print("a et b ne peuvent pas être nuls tous les deux : (a,b) ≠ (0,0).")
        return

    fig, ax = plt.subplots()
    L = 8  # demi-fenêtre

    if b != 0:
        # Cas général : y = (-a/b) x - c/b  (on récrit ax + by + c = 0)
        xs = np.array([-L, L])
        ys = (-a * xs - c) / b
        ax.plot(xs, ys, color=BLEU, lw=2, label=f"${a:g}x + {b:g}y + {c:g} = 0$")
    else:
        # b = 0 : droite VERTICALE  ax + c = 0  =>  x = -c/a
        xv = -c / a
        ax.axvline(xv, color=BLEU, lw=2, label=f"droite verticale $x = {xv:g}$")

    # Vecteurs tracés depuis un point de la droite (ici proche de l'origine projetée)
    # Point de base : projeté de l'origine sur la droite -> (a, b) * (-c) / (a^2 + b^2)
    denom = a**2 + b**2
    x0, y0 = -c * a / denom, -c * b / denom
    # Vecteur directeur (-b, a) en orange
    ax.quiver(x0, y0, -b, a, angles='xy', scale_units='xy', scale=1,
              color=ORANGE, width=0.008, label=fr"directeur $\vec u(-b,a)=({-b:g},{a:g})$")
    # Vecteur normal (a, b) en rouge
    ax.quiver(x0, y0, a, b, angles='xy', scale_units='xy', scale=1,
              color=ROUGE, width=0.008, label=fr"normal $\vec n(a,b)=({a:g},{b:g})$")

    ax.scatter([x0], [y0], color='black', zorder=5)
    ax.set_xlim(-L, L); ax.set_ylim(-L, L)
    ax.axhline(0, color='gray', lw=0.6); ax.axvline(0, color='gray', lw=0.6)
    ax.set_aspect('equal')          # repère orthonormé : indispensable !
    ax.set_title("Droite, vecteur directeur (-b, a) et vecteur normal (a, b)")
    ax.legend(loc='upper left', fontsize=9)
    plt.show()

widgets.interact(
    trace_droite,
    a=widgets.FloatSlider(min=-5, max=5, step=1, value=2, description="a"),
    b=widgets.FloatSlider(min=-5, max=5, step=1, value=3, description="b"),
    c=widgets.FloatSlider(min=-8, max=8, step=1, value=-6, description="c"),
);""")

# ---- Viz 2 : cercle ----
md(r"""### 🎚️ Visualisation 2 — Cercle de centre $\Omega(\alpha, \beta)$ et rayon $R$
Curseurs $\alpha$, $\beta$, $R$. **Bonus** : la cellule suivante montre la
**complétion du carré** qui fait passer de la forme développée
$x^2 + y^2 + \alpha' x + \beta' y + \gamma = 0$ à la forme $(x-\alpha)^2 + (y-\beta)^2 = R^2$.""")

code(r"""def trace_cercle(alpha=2.0, beta=-1.0, R=3.0):
    theta = np.linspace(0, 2*np.pi, 200)
    x = alpha + R * np.cos(theta)
    y = beta + R * np.sin(theta)
    fig, ax = plt.subplots()
    ax.plot(x, y, color=BLEU, lw=2,
            label=fr"$(x-{alpha:g})^2 + (y-{beta:g})^2 = {R**2:g}$")
    ax.scatter([alpha], [beta], color=ROUGE, zorder=5, label=fr"centre $\Omega({alpha:g}, {beta:g})$")
    # On dessine un rayon pour visualiser R
    ax.plot([alpha, alpha + R], [beta, beta], color=ORANGE, lw=2, label=f"rayon R = {R:g}")
    ax.axhline(0, color='gray', lw=0.6); ax.axvline(0, color='gray', lw=0.6)
    ax.set_aspect('equal')          # un cercle doit rester rond !
    ax.set_title(f"Cercle de centre ({alpha:g}, {beta:g}) et rayon {R:g}")
    ax.legend(loc='upper left', fontsize=9)
    plt.show()

widgets.interact(
    trace_cercle,
    alpha=widgets.FloatSlider(min=-5, max=5, step=1, value=2, description="α (centre x)"),
    beta=widgets.FloatSlider(min=-5, max=5, step=1, value=-1, description="β (centre y)"),
    R=widgets.FloatSlider(min=0.5, max=5, step=0.5, value=3, description="R (rayon)"),
);""")

md(r"""#### 🔧 Bonus — Complétion du carré (forme développée → forme canonique)
Une équation $x^2 + y^2 + a x + b y + c = 0$ se réécrit, en complétant les carrés,
sous la forme $(x - \alpha)^2 + (y - \beta)^2 = R^2$ avec
$$\alpha = -\dfrac{a}{2}, \qquad \beta = -\dfrac{b}{2}, \qquad R^2 = \dfrac{a^2 + b^2}{4} - c.$$
La fonction ci-dessous applique ce calcul et indique s'il s'agit d'un cercle,
d'un point unique ($R^2 = 0$) ou de l'ensemble vide ($R^2 < 0$).""")

code(r"""def completion_du_carre(a, b, c):
    # x^2 + a x = (x + a/2)^2 - (a/2)^2   ;   idem en y
    alpha = -a / 2
    beta = -b / 2
    R2 = (a**2 + b**2) / 4 - c     # = (a/2)^2 + (b/2)^2 - c
    print(f"x² + y² + {a}x + {b}y + {c} = 0")
    print(f"  => (x - ({alpha}))² + (y - ({beta}))² = {R2}")
    if R2 > 0:
        print(f"  Cercle : centre ({alpha}, {beta}), rayon R = {R2**0.5:.4g}")
    elif R2 == 0:
        print(f"  Point unique : ({alpha}, {beta})")
    else:
        print("  Ensemble vide (R² < 0).")
    return alpha, beta, R2

# Exemple de l'Exercice 7 : x² + y² - 4x + 6y - 12 = 0
completion_du_carre(-4, 6, -12)""")

# ---- Viz 3 : intersection droite/cercle ----
md(r"""### 🎚️ Visualisation 3 — Intersection droite / cercle (3 cas)
Selon la distance du centre à la droite comparée au rayon, la droite **coupe** le
cercle en **2 points** (sécante), le **touche** en **1 point** (tangente) ou ne le
rencontre **pas** (0 point). Joue avec $c$ pour traverser les trois cas.""")

code(r"""def intersection_droite_cercle(a, b, c, x0, y0, r):
    # Points d'intersection entre la droite a·x + b·y + c = 0
    # et le cercle de centre (x0, y0) et rayon r.
    #
    # Méthode : on substitue l'équation de la droite dans celle du cercle,
    # ce qui donne une équation du 2nd degré. Renvoie la liste des points
    # (0, 1 ou 2 points), avec gestion des droites verticales (b = 0).
    pts = []
    if b != 0:
        # y = (-a x - c) / b. On substitue dans (x-x0)^2 + (y-y0)^2 = r^2.
        # (x-x0)^2 + ((-a x - c)/b - y0)^2 - r^2 = 0
        # On développe en A x^2 + B x + C = 0.
        A = 1 + (a / b) ** 2
        B = -2 * x0 + 2 * (a / b) * (c / b + y0)
        C = x0**2 + (c / b + y0) ** 2 - r**2
    else:
        # b = 0 : droite verticale x = -c/a. y libre.
        # (x_v - x0)^2 + (y - y0)^2 = r^2  ->  équation du 2nd degré en y.
        xv = -c / a
        A = 1
        B = -2 * y0
        C = (xv - x0) ** 2 + y0**2 - r**2

    disc = B**2 - 4 * A * C      # discriminant
    if disc < -1e-9:
        return []                # 0 point : la droite ne coupe pas le cercle
    elif abs(disc) <= 1e-9:
        racine = -B / (2 * A)    # 1 point : tangente
        if b != 0:
            x = racine; y = (-a * x - c) / b
        else:
            x = -c / a; y = racine
        return [(x, y)]
    else:
        sq = disc ** 0.5
        for t in ((-B - sq) / (2 * A), (-B + sq) / (2 * A)):  # 2 points
            if b != 0:
                x = t; y = (-a * x - c) / b
            else:
                x = -c / a; y = t
            pts.append((x, y))
        return pts


def trace_intersection(c=-7.0):
    # Cercle fixe : centre O(0,0), rayon 5. Droite : x + y + c = 0 (a=1, b=1).
    a, b = 1.0, 1.0
    x0, y0, r = 0.0, 0.0, 5.0
    points = intersection_droite_cercle(a, b, c, x0, y0, r)

    theta = np.linspace(0, 2*np.pi, 200)
    fig, ax = plt.subplots()
    ax.plot(x0 + r*np.cos(theta), y0 + r*np.sin(theta), color=BLEU, lw=2,
            label="cercle : $x^2 + y^2 = 25$")
    xs = np.array([-9, 9]); ys = (-a*xs - c) / b
    ax.plot(xs, ys, color=VERT, lw=2, label=f"droite : $x + y + {c:g} = 0$")
    if points:
        px = [p[0] for p in points]; py = [p[1] for p in points]
        ax.scatter(px, py, color=ROUGE, s=80, zorder=5,
                   label=f"{len(points)} point(s) d'intersection")
    titre = {0: "0 point (la droite ne coupe pas le cercle)",
             1: "1 point (droite TANGENTE)",
             2: "2 points (droite SÉCANTE)"}[len(points)]
    ax.set_xlim(-9, 9); ax.set_ylim(-9, 9)
    ax.axhline(0, color='gray', lw=0.6); ax.axvline(0, color='gray', lw=0.6)
    ax.set_aspect('equal')
    ax.set_title("Intersection droite / cercle — " + titre)
    ax.legend(loc='upper left', fontsize=9)
    plt.show()

widgets.interact(
    trace_intersection,
    c=widgets.FloatSlider(min=-9, max=9, step=0.5, value=-7, description="c"),
);""")

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Quelle est l'équation d'une droite passant par $A$ et de vecteur directeur $\vec{u}$ ?</summary>

Un point $M(x, y)$ appartient à la droite ssi $\overrightarrow{AM}$ est **colinéaire** à $\vec{u}$, soit
$$\det(\overrightarrow{AM}, \vec{u}) = 0.$$
En pratique, avec $A(x_A, y_A)$ et $\vec{u}(u_1, u_2)$ : $(x - x_A)\,u_2 - (y - y_A)\,u_1 = 0$, ce qui donne une équation cartésienne $ax + by + c = 0$.

</details>

<details><summary><b>Flashcard 2</b> — Quel est le vecteur normal à $2x + 3y - 6 = 0$ ?</summary>

Pour $ax + by + c = 0$, le vecteur **normal** est $\vec{n}(a, b)$.
Ici $\vec{n}(2, 3)$. (Le vecteur directeur serait $\vec{u}(-3, 2)$.)

</details>

<details><summary><b>Flashcard 3</b> — Quelle est l'équation d'un cercle de centre $(2, -1)$ et de rayon 3 ?</summary>

$$(x - 2)^2 + (y + 1)^2 = 9$$
(forme $(x - \alpha)^2 + (y - \beta)^2 = R^2$ avec $\alpha = 2$, $\beta = -1$, $R = 3$).

</details>

<details><summary><b>Flashcard 4</b> — Comment passe-t-on de $ax + by + c = 0$ à l'équation réduite ?</summary>

Si $b \neq 0$ : $y = -\dfrac{a}{b}\,x - \dfrac{c}{b}$, donc coefficient directeur $m = -\dfrac{a}{b}$ et ordonnée à l'origine $p = -\dfrac{c}{b}$.
Si $b = 0$, la droite est **verticale** $x = -\dfrac{c}{a}$ : pas d'équation réduite.

</details>
""")

# ---------------------------------------------------------------------------
# 5. EXERCICES
# ---------------------------------------------------------------------------
md(r"""---
## Phases 2 à 5 — Exercices progressifs

Pour chaque exercice : **(1)** lis l'énoncé, **(2)** cherche à la main, **(3)**
utilise la cellule de code pour t'aider, **(4)** ouvre la solution, **(5)**
exécute la cellule de vérification (repliée) pour comparer.""")

# ---- Exercice 1 ----
md(r"""### Exercice 1 — Équation d'une droite ★
**Thème** : Forme cartésienne et réduite

Donner l'équation **cartésienne** et l'équation **réduite** de la droite $d$ passant par $A(2, 3)$ et de vecteur directeur $\vec{u}(1, -2)$.""")

code(r"""# À toi de jouer — calcule À LA MAIN d'abord, ce code sert à vérifier.
# Données :
A = (2, 3)
u = (1, -2)
# Méthode : M(x,y) ∈ d  <=>  AM colinéaire à u  <=>  (x - xA)*u2 - (y - yA)*u1 = 0
# À COMPLÉTER :
# a, b = u[1], -u[0]          # coefficients de l'équation a x + b y + c = 0
# c = -(a*A[0] + b*A[1])      # car A appartient à la droite
# print("Cartésienne :", a, "x +", b, "y +", c, "= 0")
print("Données : A =", A, ", u =", u)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Méthode** : un point $M(x, y)$ appartient à $d$ ssi $\overrightarrow{AM}$ est colinéaire à $\vec{u}$.

$\overrightarrow{AM}(x - 2, y - 3)$. Colinéarité : $(x - 2) \times (-2) - (y - 3) \times 1 = 0$, soit $-2x + 4 - y + 3 = 0$, ou encore :
$$d : 2x + y - 7 = 0 \text{ (cartésienne)}$$

Forme réduite : $y = -2x + 7$.

</details>""")

code(r"""# 🔎 Vérification
A = (2, 3); u = (1, -2)
a, b = u[1], -u[0]                 # (-b, a) directeur => a x + b y + c = 0 avec (a,b)=(u2,-u1)
c = -(a*A[0] + b*A[1])
print(f"Cartésienne : {a}x + {b}y + ({c}) = 0   <=>  2x + y - 7 = 0")
print(f"Réduite : y = {-a/b:g}x + {-c/b:g}   <=>  y = -2x + 7")
print("A sur d ? ", a*A[0] + b*A[1] + c == 0)""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Droite par deux points ★
**Thème** : Construire une équation

On considère les points $A(-1, 2)$ et $B(3, 4)$.

1. Donner les coordonnées du vecteur $\overrightarrow{AB}$.
2. Donner l'équation réduite de la droite $(AB)$.
3. Vérifier qu'elle passe bien par $A$ et $B$.""")

code(r"""# Données
A = (-1, 2); B = (3, 4)
# À COMPLÉTER :
# AB = (B[0]-A[0], B[1]-A[1])
# m  = (B[1]-A[1]) / (B[0]-A[0])     # coefficient directeur
# p  = A[1] - m*A[0]                 # car A appartient à la droite
print("Données : A =", A, ", B =", B)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\overrightarrow{AB}(3 - (-1), 4 - 2) = \overrightarrow{AB}(4, 2)$.

**2.** Coefficient directeur : $m = \dfrac{y_B - y_A}{x_B - x_A} = \dfrac{4 - 2}{3 - (-1)} = \dfrac{2}{4} = \dfrac{1}{2}$.

Pour trouver $p$ : la droite passe par $A(-1, 2)$, donc $2 = \dfrac{1}{2} \times (-1) + p$, soit $p = 2 + \dfrac{1}{2} = \dfrac{5}{2}$.

$(AB) : y = \dfrac{1}{2} x + \dfrac{5}{2}$.

**3.** Vérification : $A(-1, 2)$ : $\dfrac{1}{2}(-1) + \dfrac{5}{2} = -\dfrac{1}{2} + \dfrac{5}{2} = 2$ ✓. $B(3, 4)$ : $\dfrac{1}{2}(3) + \dfrac{5}{2} = \dfrac{3}{2} + \dfrac{5}{2} = 4$ ✓.

</details>""")

code(r"""# 🔎 Vérification (fractions exactes)
A = (-1, 2); B = (3, 4)
AB = (B[0]-A[0], B[1]-A[1])
m = Fraction(B[1]-A[1], B[0]-A[0])
p = A[1] - m*A[0]
print("AB =", AB)
print(f"m = {m}  |  p = {p}   ->  (AB) : y = {m} x + {p}")
print("Passe par A ?", m*A[0] + p == A[1], " | par B ?", m*B[0] + p == B[1])""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Vecteurs directeur et normal ★★
**Thème** : Lire les vecteurs depuis l'équation

On donne les droites :
- $d_1 : 3x - 2y + 4 = 0$
- $d_2 : y = -\dfrac{1}{2} x + 3$
- $d_3 : x = 5$

Pour chaque droite, donner :
1. Un vecteur directeur.
2. Un vecteur normal (si défini).
3. Le coefficient directeur (si défini).""")

code(r"""# Rappel : pour a x + b y + c = 0,  directeur = (-b, a),  normal = (a, b),  m = -a/b.
# d1 : 3x - 2y + 4 = 0   -> a=3, b=-2
# d2 : y = -1/2 x + 3     -> récris en x + 2y - 6 = 0  (a=1, b=2)
# d3 : x = 5              -> verticale : directeur (0,1), normal (1,0), pas de m
# À COMPLÉTER : déduis les vecteurs ci-dessous.
print("Récris d2 sous forme cartésienne, puis applique (-b, a) et (a, b).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Vecteurs directeurs (rappel : pour $ax + by + c = 0$, $\vec{u}(-b, a)$) :
- $d_1$ : $a = 3$, $b = -2$ → $\vec{u}_1(2, 3)$.
- $d_2$ : forme réduite $y = mx + p$, donc vecteur directeur $\vec{u}_2(1, m) = \vec{u}_2(1, -\frac{1}{2})$ (ou multiple, ex. $(2, -1)$).
- $d_3$ : verticale, donc $\vec{u}_3(0, 1)$.

**2.** Vecteurs normaux :
- $d_1$ : $\vec{n}_1(3, -2)$.
- $d_2$ : on récrit comme $x + 2y - 6 = 0$, donc $\vec{n}_2(1, 2)$.
- $d_3$ : $x = 5 \iff x - 5 = 0$, donc $\vec{n}_3(1, 0)$.

**3.** Coefficients directeurs :
- $d_1$ : $m_1 = -\dfrac{3}{-2} = \dfrac{3}{2}$.
- $d_2$ : $m_2 = -\dfrac{1}{2}$.
- $d_3$ : pas défini (droite verticale).

</details>""")

code(r"""# 🔎 Vérification
# d1 : 3x - 2y + 4 = 0
a1, b1 = 3, -2
print(f"d1 : directeur (-b, a) = ({-b1}, {a1}) = (2, 3) | normal (a, b) = ({a1}, {b1}) | m = {Fraction(-a1, b1)}")
# d2 : x + 2y - 6 = 0
a2, b2 = 1, 2
print(f"d2 : directeur ({-b2}, {a2}) = (-2, 1) ~ (1, -1/2) | normal ({a2}, {b2}) | m = {Fraction(-a2, b2)}")
# d3 : x = 5 (verticale)
print("d3 : directeur (0, 1) | normal (1, 0) | m non défini (verticale)")""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Parallélisme ★★
**Thème** : Tester la colinéarité de directeurs

On donne les droites :
- $d_1 : 2x + 3y - 1 = 0$
- $d_2 : 4x + 6y + 5 = 0$
- $d_3 : -x + \dfrac{3}{2} y + 7 = 0$

1. Donner un vecteur directeur de chacune.
2. Lesquelles sont parallèles ?""")

code(r"""# Directeur de a x + b y + c = 0 : (-b, a).  Colinéarité de (x,y) et (x',y') : x*y' - y*x' = 0.
# d1 : 2x + 3y - 1 = 0  -> u1 = (-3, 2)
# d2 : 4x + 6y + 5 = 0  -> u2 = (-6, 4)
# d3 : -x + 3/2 y + 7=0 -> u3 = (-3/2, -1)  (ou (3, 2) en multipliant par -2)
# À COMPLÉTER : teste les colinéarités deux à deux avec le déterminant.
print("Calcule les déterminants u1∧u2, u1∧u3 : un déterminant nul => parallèles.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Vecteurs directeurs :
- $d_1 : 2x + 3y - 1 = 0$ → $\vec{u}_1(-3, 2)$.
- $d_2 : 4x + 6y + 5 = 0$ → $\vec{u}_2(-6, 4)$.
- $d_3 : -x + \dfrac{3}{2}y + 7 = 0$ → $\vec{u}_3\left(-\dfrac{3}{2}, -1\right)$, ou en multipliant par $-2$ : $\vec{u}_3'(3, 2)$.

**2.** Test de colinéarité ($x y' - y x' = 0$) :
- $\vec{u}_1(-3, 2)$ et $\vec{u}_2(-6, 4)$ : $(-3)(4) - (2)(-6) = -12 + 12 = 0$ → **colinéaires**. Donc $d_1 // d_2$.
- $\vec{u}_1(-3, 2)$ et $\vec{u}_3'(3, 2)$ : $(-3)(2) - (2)(3) = -6 - 6 = -12 \neq 0$ → non colinéaires. $d_1$ et $d_3$ pas parallèles.

**Conclusion : $d_1$ et $d_2$ sont parallèles** (en fait elles ont la même direction). On peut vérifier : $4x + 6y + 5 = 2(2x + 3y) + 5 = 0 \iff 2x + 3y = -\dfrac{5}{2}$, ce qui est une droite parallèle à $d_1$ mais distincte.

</details>""")

code(r"""# 🔎 Vérification
def det(u, v):
    return u[0]*v[1] - u[1]*v[0]
u1 = (-3, 2)            # d1 : 2x+3y-1=0
u2 = (-6, 4)            # d2 : 4x+6y+5=0
u3 = (3, 2)             # d3 : -x+3/2 y+7=0  multiplié par -2
print("u1 ∧ u2 =", det(u1, u2), "-> 0 : d1 // d2")
print("u1 ∧ u3 =", det(u1, u3), "-> ≠ 0 : d1 et d3 non parallèles")""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Perpendicularité ★★
**Thème** : Démontrer l'orthogonalité

On considère $d_1 : 2x - y + 3 = 0$ et un point $A(1, 4)$.

1. Donner un vecteur normal à $d_1$.
2. Donner l'équation cartésienne de la droite $d_2$ perpendiculaire à $d_1$ passant par $A$.
3. Trouver le point d'intersection de $d_1$ et $d_2$ (projection orthogonale de $A$ sur $d_1$).""")

code(r"""# Données
A = (1, 4)
# d1 : 2x - y + 3 = 0  -> normal n1 = (2, -1), directeur u1 = (1, 2)
# d2 perpendiculaire à d1 : son DIRECTEUR est n1 = (2, -1) ; il passe par A.
# À COMPLÉTER :
# d2 : équation cartésienne  (utilise (x-1) + 2(y-4) = 0  ->  x + 2y - 9 = 0)
# Intersection : résous le système { 2x - y + 3 = 0 ; x + 2y - 9 = 0 }
print("Données : d1 : 2x - y + 3 = 0, A =", A)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $d_1 : 2x - y + 3 = 0$. Vecteur normal : $\vec{n}_1(2, -1)$.

**2.** $d_2 \perp d_1$ signifie que $d_2$ a pour vecteur directeur $\vec{n}_1(2, -1)$. Ou équivalent : $d_2$ a pour vecteur normal $\vec{u}_1(1, 2)$ (le directeur de $d_1$, rappel : $(-b, a)$ avec $a = 2$, $b = -1$).

Méthode 1 : utiliser $\vec{u}_2(2, -1)$ et le point $A(1, 4)$. Équation : $-(-1)(x - 1) + 2(y - 4) = 0 \iff (x - 1) + 2(y - 4) = 0 \iff x + 2y - 9 = 0$.

Donc $d_2 : x + 2y - 9 = 0$.

**3.** Intersection : résoudre le système
$$\begin{cases} 2x - y + 3 = 0 \\ x + 2y - 9 = 0 \end{cases}$$

De la 2ème : $x = 9 - 2y$. Substituer dans la 1ère : $2(9 - 2y) - y + 3 = 0 \iff 18 - 4y - y + 3 = 0 \iff -5y = -21 \iff y = \dfrac{21}{5}$.

Puis $x = 9 - 2 \times \dfrac{21}{5} = 9 - \dfrac{42}{5} = \dfrac{45 - 42}{5} = \dfrac{3}{5}$.

**Point d'intersection : $\left(\dfrac{3}{5}, \dfrac{21}{5}\right)$**.

</details>""")

code(r"""# 🔎 Vérification
# Système : 2x - y = -3  ;  x + 2y = 9
# x = 9 - 2y ; 2(9-2y) - y = -3 -> 18 - 5y = -3 -> y = 21/5 ; x = 9 - 42/5 = 3/5
y = Fraction(21, 5)
x = 9 - 2*y
print("d2 : x + 2y - 9 = 0")
print(f"Intersection (projeté de A sur d1) : ({x}, {y})")
print("Vérif d1 : 2x - y + 3 =", 2*x - y + 3, "| d2 : x + 2y - 9 =", x + 2*y - 9)""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Équation d'un cercle ★★
**Thème** : Forme canonique d'un cercle

Donner l'équation cartésienne du cercle dans chacun des cas :
1. Centre $\Omega(2, -1)$, rayon $R = 3$.
2. Centre $\Omega(0, 0)$, rayon $R = 5$.
3. Diamètre $[AB]$ avec $A(1, 2)$ et $B(5, 6)$.

(Indication pour le 3 : le centre est le milieu de $[AB]$, le rayon est $\dfrac{AB}{2}$.)""")

code(r"""# Forme : (x - α)² + (y - β)² = R².
# 1) Ω(2, -1), R=3  -> (x-2)² + (y+1)² = 9
# 2) Ω(0, 0), R=5   -> x² + y² = 25
# 3) Diamètre [AB] : centre = milieu de [AB], R = AB/2.
A = (1, 2); B = (5, 6)
# À COMPLÉTER :
# centre = ((A[0]+B[0])/2, (A[1]+B[1])/2)
# AB = ((B[0]-A[0])**2 + (B[1]-A[1])**2) ** 0.5 ; R = AB/2 ; R2 = R**2
print("Cas 3 : A =", A, ", B =", B, "-> centre = milieu, R = AB/2.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $(x - 2)^2 + (y + 1)^2 = 9$.

**2.** $x^2 + y^2 = 25$.

**3.** Centre = milieu de $[AB]$ : $\Omega\left(\dfrac{1+5}{2}, \dfrac{2+6}{2}\right) = \Omega(3, 4)$.

$AB = \sqrt{(5-1)^2 + (6-2)^2} = \sqrt{16 + 16} = \sqrt{32} = 4\sqrt{2}$. Rayon : $R = \dfrac{AB}{2} = 2\sqrt{2}$.

Équation : $(x - 3)^2 + (y - 4)^2 = 8$.

</details>""")

code(r"""# 🔎 Vérification
print("1) (x-2)² + (y+1)² = 9")
print("2) x² + y² = 25")
A = (1, 2); B = (5, 6)
centre = (Fraction(A[0]+B[0], 2), Fraction(A[1]+B[1], 2))
AB2 = (B[0]-A[0])**2 + (B[1]-A[1])**2          # = 32
R2 = Fraction(AB2, 4)                          # (AB/2)² = AB²/4 = 8
print(f"3) centre {tuple(str(v) for v in centre)} = (3, 4) | AB = √{AB2} = 4√2 | R² = {R2}")
print("   (x-3)² + (y-4)² = 8")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Reconnaître un cercle ★★★
**Thème** : Complétion du carré

On donne l'équation : $x^2 + y^2 - 4x + 6y - 12 = 0$.

1. Regrouper les termes en $x$ et compléter le carré : $x^2 - 4x = (x - 2)^2 - 4$.
2. Regrouper les termes en $y$ et compléter le carré.
3. Réécrire l'équation sous la forme $(x - \alpha)^2 + (y - \beta)^2 = R^2$.
4. En déduire le centre et le rayon du cercle.""")

code(r"""# Équation : x² + y² - 4x + 6y - 12 = 0   (a=-4, b=6, c=-12)
# x² - 4x = (x-2)² - 4 ; y² + 6y = (y+3)² - 9
# À COMPLÉTER : réutilise completion_du_carre(a, b, c) définie plus haut.
# completion_du_carre(-4, 6, -12)
print("Complète les carrés en x puis en y, ou appelle completion_du_carre(-4, 6, -12).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $x^2 - 4x = (x - 2)^2 - 4$.

**2.** $y^2 + 6y = (y + 3)^2 - 9$.

**3.** Reprise de l'équation initiale :
$$(x - 2)^2 - 4 + (y + 3)^2 - 9 - 12 = 0 \iff (x - 2)^2 + (y + 3)^2 = 25$$

**4.** Centre $\Omega(2, -3)$, rayon $R = 5$.

</details>""")

code(r"""# 🔎 Vérification (via la complétion du carré définie plus haut)
alpha, beta, R2 = completion_du_carre(-4, 6, -12)
print(f"-> Centre ({alpha}, {beta}) = (2, -3), rayon R = {R2**0.5:g} = 5")""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Cercle ou ensemble vide ? ★★★
**Thème** : Tester si une équation représente un cercle

Pour chacune des équations suivantes, déterminer si elle représente un cercle, un point unique, ou l'ensemble vide. Si c'est un cercle, donner son centre et son rayon.

1. $x^2 + y^2 + 2x - 4y + 1 = 0$
2. $x^2 + y^2 - 2x + 6y + 10 = 0$
3. $x^2 + y^2 + 4x - 2y + 8 = 0$""")

code(r"""# Pour x² + y² + a x + b y + c = 0 : R² = (a² + b²)/4 - c.
#   R² > 0 : cercle  |  R² = 0 : point  |  R² < 0 : ensemble vide.
# 1) a=2, b=-4, c=1   2) a=-2, b=6, c=10   3) a=4, b=-2, c=8
# À COMPLÉTER : applique completion_du_carre aux trois cas.
print("Calcule R² = (a² + b²)/4 - c pour chaque équation, puis conclus.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $x^2 + 2x + y^2 - 4y + 1 = 0 \iff (x+1)^2 - 1 + (y-2)^2 - 4 + 1 = 0 \iff (x+1)^2 + (y-2)^2 = 4$.

**Cercle** de centre $(-1, 2)$ et rayon $2$.

**2.** $x^2 - 2x + y^2 + 6y + 10 = 0 \iff (x-1)^2 - 1 + (y+3)^2 - 9 + 10 = 0 \iff (x-1)^2 + (y+3)^2 = 0$.

Comme une somme de carrés est nulle ssi chaque carré est nul : $x = 1$ et $y = -3$. **Point unique $(1, -3)$**, pas un cercle.

**3.** $x^2 + 4x + y^2 - 2y + 8 = 0 \iff (x+2)^2 - 4 + (y-1)^2 - 1 + 8 = 0 \iff (x+2)^2 + (y-1)^2 = -3$.

Une somme de carrés est toujours $\geq 0$, jamais négative. **Ensemble vide**.

</details>""")

code(r"""# 🔎 Vérification
print("1)"); completion_du_carre(2, -4, 1)     # cercle (-1, 2), R=2
print("2)"); completion_du_carre(-2, 6, 10)    # point (1, -3)
print("3)"); completion_du_carre(4, -2, 8)     # ensemble vide""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Intersection droite-cercle ★★★★
**Thème** : Résolution d'un système

On donne le cercle $\mathcal{C} : x^2 + y^2 = 25$ (centre $O$, rayon 5) et la droite $d : x + y = 7$.

1. Donner les coordonnées du centre et le rayon de $\mathcal{C}$.
2. Exprimer $y$ en fonction de $x$ depuis l'équation de $d$, et substituer dans celle du cercle.
3. Résoudre l'équation obtenue en $x$ (équation du second degré).
4. En déduire les coordonnées des éventuels points d'intersection.""")

code(r"""# Cercle : x² + y² = 25 (centre O(0,0), R=5). Droite d : x + y = 7  <=> x + y - 7 = 0.
# Substitution : y = 7 - x  =>  x² + (7-x)² = 25  =>  2x² - 14x + 24 = 0  =>  x² - 7x + 12 = 0.
# À COMPLÉTER : tu peux aussi tester la fonction intersection_droite_cercle.
# intersection_droite_cercle(a=1, b=1, c=-7, x0=0, y0=0, r=5)
print("Substitue y = 7 - x dans x² + y² = 25 et résous le 2nd degré.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Centre $O(0, 0)$, rayon $R = 5$.

**2.** De $d$ : $y = 7 - x$. Substitution dans $\mathcal{C}$ :
$$x^2 + (7 - x)^2 = 25 \iff x^2 + 49 - 14x + x^2 = 25 \iff 2x^2 - 14x + 24 = 0 \iff x^2 - 7x + 12 = 0$$

**3.** $\Delta = 49 - 48 = 1$, $\sqrt{\Delta} = 1$. Racines : $x_1 = \dfrac{7 - 1}{2} = 3$, $x_2 = \dfrac{7 + 1}{2} = 4$.

**4.** Pour $x = 3$ : $y = 7 - 3 = 4$ → point $A(3, 4)$.
Pour $x = 4$ : $y = 7 - 4 = 3$ → point $B(4, 3)$.

Vérification : $3^2 + 4^2 = 9 + 16 = 25$ ✓, $4^2 + 3^2 = 16 + 9 = 25$ ✓.

**Points d'intersection : $A(3, 4)$ et $B(4, 3)$**.

</details>""")

code(r"""# 🔎 Vérification (avec la fonction définie dans la viz 3)
pts = intersection_droite_cercle(a=1, b=1, c=-7, x0=0, y0=0, r=5)
print("Nombre de points :", len(pts))
for (x, y) in pts:
    print(f"  point ({x:g}, {y:g}) | sur le cercle ? x²+y² = {x**2 + y**2:g} (=25)")
print("=> A(3, 4) et B(4, 3)")""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Géométrie repérée complète

Dans un repère orthonormé, on considère les points :
- $A(2, 1)$
- $B(6, 3)$
- $C(4, 5)$

**Partie A — Droites**

1. Donner l'équation cartésienne de la droite $(AB)$.
2. Donner l'équation de la médiatrice $\Delta$ du segment $[AB]$. (Indication : passe par le milieu de $[AB]$ et est perpendiculaire à $(AB)$.)

**Partie B — Cercle circonscrit**

3. Donner l'équation de la médiatrice de $[BC]$.
4. Déterminer le centre $\Omega$ du cercle circonscrit au triangle $ABC$ (intersection des deux médiatrices).
5. Calculer le rayon $R$ du cercle circonscrit (distance $\Omega A$).
6. Donner l'équation cartésienne du cercle circonscrit.""")

code(r"""# Données
A = (2, 1); B = (6, 3); C = (4, 5)
# AB = (4, 2). (AB) : normal (1, -2)  ->  (x-2) - 2(y-1) = 0  ->  x - 2y = 0.
# Médiatrice Δ de [AB] : passe par M(4,2), perpendiculaire à (AB) ->  2x + y - 10 = 0.
# Médiatrice de [BC] : BC = (-2, 2), milieu (5, 4)  ->  -x + y + 1 = 0  (y = x - 1).
# Centre Ω = intersection des deux médiatrices ; R = ΩA.
# À COMPLÉTER : résous le système puis calcule R² = (xΩ - xA)² + (yΩ - yA)².
print("Données : A =", A, ", B =", B, ", C =", C)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $\overrightarrow{AB}(4, 2)$. Vecteur normal : $\vec{n}(2, -4)$, ou plus simple $\vec{n}(1, -2)$.

Équation : $1 \cdot (x - 2) - 2 \cdot (y - 1) = 0 \iff x - 2y = 0$.

**$(AB) : x - 2y = 0$**.

**2.** Milieu de $[AB]$ : $M\left(\dfrac{2+6}{2}, \dfrac{1+3}{2}\right) = M(4, 2)$.

$\Delta$ passe par $M$ et est perpendiculaire à $(AB)$, donc directeur $\vec{n}(1, -2)$ (normal à $(AB)$).

L'équation : $\Delta$ a pour normal $\vec{u}_{AB}(4, 2)$ (ou $(2, 1)$). Équation : $2(x - 4) + 1(y - 2) = 0 \iff 2x + y - 10 = 0$.

**$\Delta : 2x + y - 10 = 0$**.

**Partie B**

**3.** $\overrightarrow{BC}(-2, 2)$. Milieu de $[BC]$ : $M'\left(\dfrac{6+4}{2}, \dfrac{3+5}{2}\right) = M'(5, 4)$.

Médiatrice de $[BC]$ : passe par $M'$, normal $\overrightarrow{BC}(-2, 2)$. Équation : $-2(x - 5) + 2(y - 4) = 0 \iff -2x + 2y + 2 = 0 \iff -x + y + 1 = 0$.

**Médiatrice de $[BC]$ : $-x + y + 1 = 0$** (ou $y = x - 1$).

**4.** Intersection avec $\Delta$ :
$$\begin{cases} 2x + y - 10 = 0 \\ y = x - 1 \end{cases}$$

Substitution : $2x + (x - 1) - 10 = 0 \iff 3x = 11 \iff x = \dfrac{11}{3}$.

$y = \dfrac{11}{3} - 1 = \dfrac{8}{3}$.

**$\Omega\left(\dfrac{11}{3}, \dfrac{8}{3}\right)$**.

**5.** $R = \Omega A = \sqrt{\left(\dfrac{11}{3} - 2\right)^2 + \left(\dfrac{8}{3} - 1\right)^2} = \sqrt{\left(\dfrac{5}{3}\right)^2 + \left(\dfrac{5}{3}\right)^2} = \sqrt{2 \times \dfrac{25}{9}} = \dfrac{5\sqrt{2}}{3}$.

**$R = \dfrac{5\sqrt{2}}{3}$**.

**6.** Équation du cercle circonscrit :
$$\left(x - \dfrac{11}{3}\right)^2 + \left(y - \dfrac{8}{3}\right)^2 = \dfrac{50}{9}$$

</details>""")

code(r"""# 🔎 Vérification (fractions exactes)
A = (2, 1); B = (6, 3); C = (4, 5)
# Centre Ω : système { 2x + y - 10 = 0 ; y = x - 1 }
x = Fraction(11, 3)
y = x - 1                                # = 8/3
print(f"(AB) : x - 2y = 0  |  Δ : 2x + y - 10 = 0  |  médiatrice [BC] : -x + y + 1 = 0")
print(f"Centre Ω = ({x}, {y})")
R2 = (x - A[0])**2 + (y - A[1])**2       # = 50/9
print(f"R² = ΩA² = {R2}  ->  R = 5√2/3")
# Ω équidistant de A, B, C ?
for nom, P in [("A", A), ("B", B), ("C", C)]:
    d2 = (x - P[0])**2 + (y - P[1])**2
    print(f"  Ω{nom}² = {d2}")
print("Cercle : (x - 11/3)² + (y - 8/3)² = 50/9")""", hide=True)

# ---------------------------------------------------------------------------
# 6. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C8 = [
    {"q": r"Pour une droite d'équation cartésienne $ax + by + c = 0$ avec $a, b$ non tous nuls, un vecteur directeur est :",
     "options": {"a": r"$(a, b)$", "b": r"$(-b, a)$", "c": r"$(b, a)$", "d": r"$(-a, -b)$"},
     "correct": "b", "explication": r"Un vecteur directeur de $ax + by + c = 0$ est $(-b, a)$."},
    {"q": r"Pour la même droite, un vecteur normal est :",
     "options": {"a": r"$(a, b)$", "b": r"$(-b, a)$", "c": r"$(b, -a)$", "d": r"$(0, 0)$"},
     "correct": "a", "explication": r"Un vecteur normal est $(a, b)$, perpendiculaire au directeur."},
    {"q": r"L'équation $(x - 2)^2 + (y + 3)^2 = 16$ représente un cercle de :",
     "options": {"a": r"centre $(2, -3)$ et rayon $4$", "b": r"centre $(-2, 3)$ et rayon $4$",
                 "c": r"centre $(2, -3)$ et rayon $16$", "d": r"centre $(2, 3)$ et rayon $4$"},
     "correct": "a", "explication": r"Équation type $(x - x_\Omega)^2 + (y - y_\Omega)^2 = r^2$, $\Omega = (2, -3)$, $r = 4$."},
    {"q": r"L'équation réduite de la droite $2x - 3y + 6 = 0$ est :",
     "options": {"a": r"$y = \dfrac{2}{3}x + 2$", "b": r"$y = \dfrac{2}{3}x - 2$",
                 "c": r"$y = -\dfrac{2}{3}x + 2$", "d": r"$y = 2x + 6$"},
     "correct": "a", "explication": r"$-3y = -2x - 6 \iff y = \dfrac{2}{3}x + 2$."},
    {"q": r"La droite passant par $A(1, 2)$ et de vecteur directeur $(3, 4)$ a pour équation cartésienne :",
     "options": {"a": r"$4x - 3y + 2 = 0$", "b": r"$3x + 4y - 11 = 0$",
                 "c": r"$4x - 3y - 2 = 0$", "d": r"$3x - 4y + 5 = 0$"},
     "correct": "a", "explication": r"Normal à $(3, 4)$ : $(4, -3)$. $4(x - 1) - 3(y - 2) = 0 \iff 4x - 3y + 2 = 0$. Vérif : $4(1) - 3(2) + 2 = 0$ ✓."},
    {"q": r"La distance entre les points $A(1, 1)$ et $B(4, 5)$ vaut :",
     "options": {"a": r"$3$", "b": r"$4$", "c": r"$5$", "d": r"$\sqrt{7}$"},
     "correct": "c", "explication": r"$\sqrt{(4-1)^2 + (5-1)^2} = \sqrt{9 + 16} = \sqrt{25} = 5$."},
    {"q": r"Le cercle de centre $O(0, 0)$ et rayon $5$ a pour équation :",
     "options": {"a": r"$x^2 + y^2 = 5$", "b": r"$x^2 + y^2 = 25$",
                 "c": r"$(x - 5)^2 + y^2 = 25$", "d": r"$x + y = 5$"},
     "correct": "b", "explication": r"$x^2 + y^2 = r^2 = 25$."},
    {"q": r"Le point $M(3, 1)$ par rapport au cercle d'équation $x^2 + y^2 = 9$ est :",
     "options": {"a": r"à l'intérieur du cercle", "b": r"sur le cercle",
                 "c": r"à l'extérieur du cercle", "d": r"on ne peut pas conclure"},
     "correct": "c", "explication": r"$3^2 + 1^2 = 10 > 9$ → à l'extérieur."},
    {"q": r"Deux droites sont parallèles si et seulement si leurs vecteurs directeurs sont :",
     "options": {"a": r"orthogonaux", "b": r"colinéaires",
                 "c": r"opposés", "d": r"de norme égale"},
     "correct": "b", "explication": r"Caractérisation du parallélisme : directeurs colinéaires."},
    {"q": r"La droite d'équation $y = 2x + 3$ a pour coefficient directeur (pente) :",
     "options": {"a": r"$2$", "b": r"$3$", "c": r"$-2$", "d": r"$\dfrac{1}{2}$"},
     "correct": "a", "explication": r"Forme $y = mx + p$, $m = 2$ est la pente."},
]

quiz_interactif(questions_C8, titre="C8 — Géométrie repérée : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Confusion vecteur directeur ↔ vecteur normal** : pour $ax + by + c = 0$, le **normal** est $(a, b)$, le **directeur** est $(-b, a)$ (ou $(b, -a)$). Ne pas inverser.
2. **Droite verticale** : équation $x = k$, pas de coefficient directeur (il faudrait diviser par 0). Bien la traiter à part.
3. **Coefficient directeur depuis l'équation cartésienne** : $m = -\dfrac{a}{b}$ pour $ax + by + c = 0$. Attention au signe.
4. **Forme développée d'un cercle qui n'en est pas un** : toujours faire la complétion du carré pour vérifier. Si le résultat est $\ldots = $ nombre négatif → pas un cercle (ensemble vide). Si $\ldots = 0$ → un point unique. Si $\ldots = R^2 > 0$ → cercle.
5. **Confondre milieu et centre** : pour un cercle de diamètre $[AB]$, le centre est le milieu (pas $A$ ou $B$), et le rayon est $\dfrac{AB}{2}$.
6. **Perpendicularité — produit $-1$** : ne marche que dans un repère orthonormé, et avec les coefficients directeurs $m \times m' = -1$. Sinon utiliser produit scalaire ou vecteur normal.
7. **Médiatrice — point ET direction** : la médiatrice de $[AB]$ passe par le milieu de $[AB]$ et est perpendiculaire à $(AB)$. Ne pas oublier l'un des deux.
8. **Intersection droite-cercle** : si $\Delta < 0$ dans l'équation du 2nd degré obtenue, la droite ne coupe pas le cercle.

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Déterminer l'équation cartésienne ou réduite d'une droite (point + vecteur directeur)",
    "Déterminer l'équation d'une droite passant par deux points",
    "Lire un vecteur directeur (-b, a) et un vecteur normal (a, b) depuis a x + b y + c = 0",
    "Démontrer que deux droites sont parallèles (directeurs colinéaires)",
    "Démontrer que deux droites sont perpendiculaires et trouver leur intersection",
    "Donner l'équation cartésienne d'un cercle à partir du centre et du rayon",
    "Reconnaître un cercle sous forme développée par complétion du carré (centre, rayon)",
    "Distinguer cercle / point unique / ensemble vide selon le signe de R²",
    "Déterminer la position relative et l'intersection d'une droite et d'un cercle",
], titre="C8 — Géométrie repérée : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Ce chapitre s'appuie sur le **produit scalaire (C7)** et la **forme canonique (C2)**.*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C8_geometrie_reperee.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
