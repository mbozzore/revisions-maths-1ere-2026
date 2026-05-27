#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C4_etude_fonctions.ipynb à partir de sources/C4_etude_fonctions_revision.md.

Calqué sur le GABARIT build_C1.py. Conventions :
  - md(texte)            : cellule Markdown (LaTeX autorisé, $...$ et $$...$$)
  - code(src)            : cellule de code visible (scaffold « À COMPLÉTER »
                           ou visualisation) — DOIT s'exécuter sans erreur
  - code(src, hide=True) : cellule de code repliée (vérification complète)

Règles de fidélité : les énoncés, valeurs et solutions sont recopiés
fidèlement depuis le .md source ; aucun exercice inventé. Les cellules
« À COMPLÉTER » laissent les lignes-réponses en commentaire pour que le
notebook s'exécute proprement de bout en bout (test nbconvert).

Niveau 1ère : pas de ln, pas d'intégrale, pas de notation limite (on dit
« tend vers »).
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
md(r"""# 📐 C4 — Étude de fonctions
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Faire le lien entre le signe de $f'(x)$ et les variations de $f$.
- Reconnaître un extremum local (changement de signe de $f'$).
- Dresser un tableau de variations complet (signe de $f'$, flèches, valeurs).
- Déterminer les extremums locaux et globaux sur un intervalle.
- Résoudre un problème d'optimisation (volume, aire, coût) avec Python en appui.
- Étudier la position relative de deux courbes par le signe de $f(x) - g(x)$.

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python servent
uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Formules à connaître par cœur

| Notion | Règle |
|---|---|
| Dérivée et variations | si $f'(x) > 0$ sur $I$ : $f$ strictement **croissante** ; si $f'(x) < 0$ : strictement **décroissante** ; si $f' = 0$ : constante |
| Extremum local | $f'$ s'annule **en changeant de signe** en $a$ ($+ \to -$ : maximum ; $- \to +$ : minimum) |
| Extremum global sur $[a,b]$ | à chercher parmi les zéros de $f'$ **et** les bornes $a$ et $b$ |
| Dérivée d'un quotient | $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ |
| Dérivée de $\sqrt{x}$ | $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ |
| Tangente en $a$ | $T : y = f'(a)(x - a) + f(a)$ |
| Position relative | étudier le **signe de $f(x) - g(x)$** |

</div>
""")

# ---------------------------------------------------------------------------
# 2. SETUP  (recopié du gabarit build_C1.py + import sympy)
# ---------------------------------------------------------------------------
code(r"""%matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown, HTML
import ipywidgets as widgets
from fractions import Fraction
import sympy as sp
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

print("Environnement prêt ✓  (numpy, matplotlib, ipywidgets, sympy)")""")

# ---------------------------------------------------------------------------
# 2bis. OUTIL PYTHON DEMANDÉ : tableau_variations(f, intervalle)
# ---------------------------------------------------------------------------
md(r"""## 🛠️ Un outil : `tableau_variations(f, intervalle)`

Avant les exercices, on se dote d'une petite fonction Python qui, à partir
d'une fonction symbolique $f$ et d'un intervalle $[a, b]$ :
1. calcule la dérivée $f'$ (avec **sympy**),
2. trouve les **zéros** de $f'$ dans l'intervalle,
3. affiche un **tableau de variations** lisible (signe de $f'$, sens, valeurs).

⚠️ C'est un outil de **vérification** : à l'épreuve, le tableau se fait à la main.""")

code(r"""x = sp.symbols('x', real=True)

def tableau_variations(f, intervalle):
    # Affiche un tableau de variations lisible pour f sur [a, b].
    #   f          : expression sympy en la variable x.
    #   intervalle : couple (a, b) — bornes de l'intervalle d'étude.
    # La fonction calcule f' (sympy), trouve ses zéros dans [a, b], puis
    # affiche le signe de f' et le sens de variation entre chaque point
    # remarquable. Lecture façon « tableau de variations » du lycée.
    a, b = intervalle
    fp = sp.diff(f, x)                      # 1) dérivée symbolique f'
    fp = sp.simplify(fp)

    # 2) zéros de f' à l'intérieur de l'intervalle (solutions réelles)
    try:
        zeros = sp.solve(sp.Eq(fp, 0), x)
    except Exception:
        zeros = []
    zeros = [sp.nsimplify(z) for z in zeros if z.is_real]
    zeros = sorted(z for z in zeros if a <= float(z) <= b)

    # points remarquables = bornes + zéros de f'
    points = [sp.nsimplify(a)] + zeros + [sp.nsimplify(b)]

    print(f"f(x)  = {sp.simplify(f)}")
    print(f"f'(x) = {fp}")
    print(f"Étude sur [{a}, {b}]")
    print(f"Zéros de f' dans l'intervalle : "
          f"{[sp.nsimplify(z) for z in zeros] if zeros else 'aucun'}")
    print("-" * 56)

    # 3) signe de f' sur chaque sous-intervalle + sens de variation
    ligne_x, ligne_signe, ligne_var = [], [], []
    for i in range(len(points) - 1):
        g, d = float(points[i]), float(points[i + 1])
        milieu = (g + d) / 2
        val = float(fp.subs(x, milieu))
        signe = "+" if val > 0 else ("-" if val < 0 else "0")
        fleche = "↗" if val > 0 else ("↘" if val < 0 else "→")
        ligne_signe.append(f"  {signe}  ")
        ligne_var.append(f"  {fleche}  ")

    # valeurs de f aux points remarquables
    valeurs = [sp.nsimplify(sp.simplify(f.subs(x, p))) for p in points]
    print("x        : " + "   ".join(f"{sp.nsimplify(p)}" for p in points))
    print("f'(x)    :   " + "    ".join(ligne_signe))
    print("variation:   " + "    ".join(ligne_var))
    print("f(x)     : " + "   ".join(f"{v}" for v in valeurs))
    return fp, zeros""")

# ---------------------------------------------------------------------------
# 3. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Si $f'(x) > 0$ sur $[a, b]$, comment se comporte $f$ ?</summary>

$f$ est **strictement croissante** sur $[a, b]$.
(Si $f'(x) < 0$ : strictement décroissante ; si $f' = 0$ : constante.)

</details>

<details><summary><b>Flashcard 2</b> — Quelle condition pour un extremum local en $a$ ?</summary>

$f'$ doit **s'annuler en changeant de signe** en $a$.
- $f'$ passe de $+$ à $-$ : **maximum** local en $a$.
- $f'$ passe de $-$ à $+$ : **minimum** local en $a$.

(Si $f'(a) = 0$ sans changement de signe : pas d'extremum, simple tangente horizontale.)

</details>

<details><summary><b>Flashcard 3</b> — Sur $[0, 10]$, où chercher le maximum d'une fonction ?</summary>

Parmi les **points où $f'$ s'annule** dans $]0, 10[$ **ET** les **bornes** $0$ et $10$.
On compare les valeurs de $f$ en tous ces points.

</details>

<details><summary><b>Flashcard 4</b> — Comment comparer les positions de $\mathcal{C}_f$ et $\mathcal{C}_g$ ?</summary>

On étudie le **signe de $f(x) - g(x)$** :
- $f(x) - g(x) > 0$ : $\mathcal{C}_f$ est **au-dessus** de $\mathcal{C}_g$ ;
- $f(x) - g(x) < 0$ : $\mathcal{C}_f$ est **en-dessous** ;
- $f(x) - g(x) = 0$ : les courbes se **coupent**.

</details>
""")

# ---------------------------------------------------------------------------
# 4. EXERCICES
# ---------------------------------------------------------------------------
md(r"""---
## Phases 2 à 5 — Exercices progressifs

Pour chaque exercice : **(1)** lis l'énoncé, **(2)** cherche à la main, **(3)**
utilise la cellule de code pour t'aider, **(4)** ouvre la solution, **(5)**
exécute la cellule de vérification (repliée) pour comparer.""")

# ---- Exercice 1 ----
md(r"""### Exercice 1 — Tableau de variations basique ★
**Thème** : Application directe

Soit $f(x) = x^2 - 6x + 5$ définie sur $\mathbb{R}$.

1. Calculer $f'(x)$.
2. Étudier le signe de $f'(x)$.
3. Dresser le tableau de variations de $f$ sur $\mathbb{R}$ (sans les bornes infinies — donner juste l'extremum).
4. En déduire l'extremum de $f$ et préciser s'il s'agit d'un maximum ou minimum.""")

code(r"""# À toi de jouer — calcule À LA MAIN d'abord, ce code sert à vérifier.
# f(x) = x^2 - 6x + 5
# À COMPLÉTER :
# f'(x) = 2x - 6  ->  f'(x) = 0 pour x = ...
# Calcule la valeur de l'extremum f(3) = 3^2 - 6*3 + 5 = ...
# Indique si c'est un MINIMUM ou un MAXIMUM (parabole tournée vers le haut ?)
print("f(x) = x^2 - 6x + 5. Cherche f', son zéro, et la nature de l'extremum.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f'(x) = 2x - 6$.

**2.** $f'(x) = 0 \iff x = 3$. $f'(x) > 0$ pour $x > 3$ et $f'(x) < 0$ pour $x < 3$.

**3.** Tableau de variations :

| $x$ | $-\infty$ | | $3$ | | $+\infty$ |
|-----|-----------|---|-----|---|-----------|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | | ↘ | $-4$ | ↗ | |

Calcul : $f(3) = 9 - 18 + 5 = -4$.

**4.** $f$ admet un **minimum** en $x = 3$, valant $-4$.

</details>""")

code(r"""# 🔎 Vérification (sympy + outil tableau_variations sur un intervalle borné)
f1 = x**2 - 6*x + 5
fp = sp.diff(f1, x)
zeros = sp.solve(fp, x)
print("f'(x) =", fp, " | zéro :", zeros)
print("f(3) =", f1.subs(x, 3), "-> minimum (parabole tournée vers le haut)")
print()
tableau_variations(f1, (-2, 8))""", hide=True)

# ---- Viz Exercice 1 : tableau (annotations) + courbe ----
md(r"""#### 📊 Tableau de variations + courbe — Exercice 1
On affiche le **tableau** (en annotations texte) **au-dessus** de la courbe de $f$.""")

code(r"""# Tableau de variations dessiné en annotations, AU-DESSUS de la courbe
fig, (haut, bas) = plt.subplots(2, 1, figsize=(10, 7),
                                gridspec_kw={"height_ratios": [1, 3]})

# --- partie haute : tableau de variations façon "tableau" ---
haut.axis("off")
haut.set_xlim(0, 10); haut.set_ylim(0, 3)
# ligne des x
haut.text(0.3, 2.4, r"$x$", fontsize=13)
haut.text(2.0, 2.4, r"$-\infty$"); haut.text(5.0, 2.4, r"$3$"); haut.text(8.5, 2.4, r"$+\infty$")
# ligne du signe de f'
haut.text(0.3, 1.5, r"$f'(x)$", fontsize=13)
haut.text(3.4, 1.5, r"$-$", color=ROUGE, fontsize=15)
haut.text(5.2, 1.5, r"$0$", fontsize=13)
haut.text(6.8, 1.5, r"$+$", color=VERT, fontsize=15)
# ligne de f (flèches)
haut.text(0.3, 0.5, r"$f(x)$", fontsize=13)
haut.annotate("", xy=(5.0, 0.2), xytext=(3.0, 0.9),
              arrowprops=dict(arrowstyle="->", color=ROUGE, lw=2))   # ↘
haut.annotate("", xy=(8.0, 0.9), xytext=(5.3, 0.2),
              arrowprops=dict(arrowstyle="->", color=VERT, lw=2))    # ↗
haut.text(4.7, -0.1, r"$-4$", fontsize=12)
haut.set_title("Tableau de variations de $f(x) = x^2 - 6x + 5$")

# --- partie basse : courbe ---
xs = np.linspace(-1, 7, 400)
ys = xs**2 - 6*xs + 5
bas.plot(xs, ys, color=BLEU, lw=2, label=r"$f(x) = x^2 - 6x + 5$")
bas.scatter([3], [-4], color=ROUGE, zorder=5)
bas.annotate("minimum (3, -4)", xy=(3, -4), xytext=(3.4, -1.5),
             arrowprops=dict(arrowstyle="->", color=ROUGE))
bas.axhline(0, color="grey", lw=0.8); bas.axvline(0, color="grey", lw=0.8)
bas.set_xlabel("x"); bas.set_ylabel("f(x)"); bas.legend()
plt.tight_layout()
plt.show()""")

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Polynôme de degré 3 ★
**Thème** : Dérivée du second degré

Soit $g(x) = x^3 - 3x + 2$ définie sur $\mathbb{R}$.

1. Calculer $g'(x)$.
2. Étudier le signe de $g'(x)$ (factoriser ou utiliser le discriminant).
3. Dresser le tableau de variations de $g$ sur $\mathbb{R}$.
4. Donner les coordonnées des extremums locaux.""")

code(r"""# À COMPLÉTER — g(x) = x^3 - 3x + 2
# g'(x) = 3x^2 - 3 = 3(x^2 - 1) = 3(x - 1)(x + 1)
# Zéros de g' : x = ... et x = ...
# Calcule g(-1) et g(1) pour les extremums :
# g(-1) = (-1)^3 - 3*(-1) + 2 = ...
# g(1)  = 1 - 3 + 2 = ...
print("g(x) = x^3 - 3x + 2. Factorise g' puis trouve les extremums.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $g'(x) = 3x^2 - 3 = 3(x^2 - 1) = 3(x - 1)(x + 1)$.

**2.** $g'(x) = 0 \iff x = 1$ ou $x = -1$. Signe : $g'(x) > 0$ pour $x < -1$ ou $x > 1$, $g'(x) < 0$ pour $-1 < x < 1$.

**3.** Tableau de variations :

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $+\infty$ |
|-----|-----------|---|------|---|-----|---|-----------|
| $g'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $g(x)$ | | ↗ | $4$ | ↘ | $0$ | ↗ | |

Calculs : $g(-1) = -1 + 3 + 2 = 4$. $g(1) = 1 - 3 + 2 = 0$.

**4.** Extremums locaux :
- Maximum local en $x = -1$ : point $(-1, 4)$
- Minimum local en $x = 1$ : point $(1, 0)$

</details>""")

code(r"""# 🔎 Vérification
g = x**3 - 3*x + 2
gp = sp.factor(sp.diff(g, x))
print("g'(x) =", gp, " | zéros :", sp.solve(sp.diff(g, x), x))
print("g(-1) =", g.subs(x, -1), "(max local) | g(1) =", g.subs(x, 1), "(min local)")
print()
tableau_variations(g, (-2, 2))""", hide=True)

# ---- Viz Exercice 2 : tableau + courbe ----
md(r"""#### 📊 Tableau de variations + courbe — Exercice 2""")

code(r"""# Tableau (annotations) au-dessus de la courbe de g
fig, (haut, bas) = plt.subplots(2, 1, figsize=(10, 7.5),
                                gridspec_kw={"height_ratios": [1, 3]})
haut.axis("off"); haut.set_xlim(0, 10); haut.set_ylim(0, 3)
haut.text(0.3, 2.4, r"$x$", fontsize=13)
haut.text(1.6, 2.4, r"$-\infty$"); haut.text(4.2, 2.4, r"$-1$")
haut.text(6.0, 2.4, r"$1$"); haut.text(8.5, 2.4, r"$+\infty$")
haut.text(0.3, 1.5, r"$g'(x)$", fontsize=13)
haut.text(3.0, 1.5, r"$+$", color=VERT, fontsize=15); haut.text(4.4, 1.5, r"$0$")
haut.text(5.2, 1.5, r"$-$", color=ROUGE, fontsize=15); haut.text(6.2, 1.5, r"$0$")
haut.text(7.4, 1.5, r"$+$", color=VERT, fontsize=15)
haut.text(0.3, 0.5, r"$g(x)$", fontsize=13)
haut.annotate("", xy=(4.3, 1.0), xytext=(2.0, 0.2), arrowprops=dict(arrowstyle="->", color=VERT, lw=2))
haut.annotate("", xy=(6.0, 0.2), xytext=(4.6, 1.0), arrowprops=dict(arrowstyle="->", color=ROUGE, lw=2))
haut.annotate("", xy=(8.2, 1.0), xytext=(6.3, 0.2), arrowprops=dict(arrowstyle="->", color=VERT, lw=2))
haut.text(4.1, 1.1, r"$4$"); haut.text(5.9, -0.05, r"$0$")
haut.set_title("Tableau de variations de $g(x) = x^3 - 3x + 2$")

xs = np.linspace(-2.3, 2.3, 400)
ys = xs**3 - 3*xs + 2
bas.plot(xs, ys, color=BLEU, lw=2, label=r"$g(x) = x^3 - 3x + 2$")
bas.scatter([-1, 1], [4, 0], color=ROUGE, zorder=5)
bas.annotate("max local (-1, 4)", xy=(-1, 4), xytext=(-2.2, 5))
bas.annotate("min local (1, 0)", xy=(1, 0), xytext=(1.1, -1.5),
             arrowprops=dict(arrowstyle="->", color=ROUGE))
bas.axhline(0, color="grey", lw=0.8); bas.axvline(0, color="grey", lw=0.8)
bas.set_xlabel("x"); bas.set_ylabel("g(x)"); bas.legend()
plt.tight_layout()
plt.show()""")

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Étude avec quotient ★★
**Thème** : Dérivée d'un quotient + étude

Soit $f(x) = \dfrac{x^2 + 1}{x - 1}$ définie sur $\mathbb{R} \setminus \{1\}$.

1. Calculer $f'(x)$ et la simplifier.
2. Factoriser le numérateur de $f'(x)$ (forme $x^2 - 2x - 1$, utiliser le discriminant).
3. Étudier le signe de $f'(x)$ (attention : le dénominateur $(x-1)^2$ est positif).
4. Dresser le tableau de variations sur $]-\infty, 1[$ et $]1, +\infty[$ séparément.""")

code(r"""# À COMPLÉTER — f(x) = (x^2 + 1)/(x - 1)
# Quotient : f' = (u'v - u v') / v^2 avec u = x^2 + 1, v = x - 1
# u' = 2x, v' = 1  ->  numérateur = 2x(x-1) - (x^2+1) = x^2 - 2x - 1
# Discriminant de x^2 - 2x - 1 : Delta = 4 + 4 = 8  ->  racines 1 ± sqrt(2)
# Le dénominateur (x-1)^2 est > 0, donc le signe de f' = signe du numérateur.
print("f(x) = (x^2 + 1)/(x - 1). Dérive en quotient, étudie le signe du numérateur.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $u = x^2 + 1$, $v = x - 1$, $u' = 2x$, $v' = 1$.
$$f'(x) = \dfrac{2x(x - 1) - (x^2 + 1)}{(x-1)^2} = \dfrac{2x^2 - 2x - x^2 - 1}{(x-1)^2} = \dfrac{x^2 - 2x - 1}{(x-1)^2}$$

**2.** Pour $x^2 - 2x - 1 = 0$ : $\Delta = 4 + 4 = 8$, $\sqrt{8} = 2\sqrt{2}$. Racines : $x = 1 \pm \sqrt{2}$.

Donc $x^2 - 2x - 1 = (x - (1 + \sqrt{2}))(x - (1 - \sqrt{2}))$.

Avec $\sqrt{2} \approx 1{,}41$ : $1 - \sqrt{2} \approx -0{,}41$ et $1 + \sqrt{2} \approx 2{,}41$.

**3.** $(x-1)^2 > 0$ pour $x \neq 1$. Le signe de $f'(x)$ est celui du numérateur.

| $x$ | $-\infty$ | | $1-\sqrt{2}$ | | $1$ | | $1+\sqrt{2}$ | | $+\infty$ |
|-----|-----------|---|--------------|---|-----|---|--------------|---|-----------|
| Num | | $+$ | $0$ | $-$ | $-$ | $-$ | $0$ | $+$ | |
| Dén | | $+$ | $+$ | $+$ | $0$ | $+$ | $+$ | $+$ | |
| $f'(x)$ | | $+$ | $0$ | $-$ | $\|$ | $-$ | $0$ | $+$ | |

**4.** $f$ est croissante sur $]-\infty, 1-\sqrt{2}]$ et sur $[1+\sqrt{2}, +\infty[$, décroissante sur $[1-\sqrt{2}, 1[$ et sur $]1, 1+\sqrt{2}]$.

</details>""")

code(r"""# 🔎 Vérification
f3 = (x**2 + 1) / (x - 1)
fp = sp.simplify(sp.diff(f3, x))
print("f'(x) simplifiée =", fp)
num = sp.numer(sp.together(sp.diff(f3, x)))
print("numérateur =", sp.expand(num), " | zéros :", sp.solve(x**2 - 2*x - 1, x))
print("Racines décimales :", [round(float(z), 3) for z in sp.solve(x**2 - 2*x - 1, x)])
print("(x-1)^2 > 0 partout sauf en x = 1 (valeur interdite, double barre)")""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Avec racine carrée ★★
**Thème** : Étude sur un domaine restreint

Soit $h(x) = x - 2\sqrt{x}$ définie sur $[0, +\infty[$.

1. Calculer $h'(x)$ pour $x > 0$.
2. Mettre $h'(x)$ sous la forme $\dfrac{\sqrt{x} - 1}{\sqrt{x}}$.
3. Étudier le signe de $h'(x)$.
4. Dresser le tableau de variations de $h$ sur $[0, +\infty[$.
5. En déduire le minimum de $h$ et la valeur où il est atteint.""")

code(r"""# À COMPLÉTER — h(x) = x - 2*sqrt(x)  sur [0, +inf[
# Rappel : (sqrt(x))' = 1/(2*sqrt(x)), donc (2*sqrt(x))' = 1/sqrt(x)
# h'(x) = 1 - 1/sqrt(x) = (sqrt(x) - 1)/sqrt(x)  pour x > 0
# Signe : sqrt(x) > 0, donc signe de h' = signe de (sqrt(x) - 1)
# sqrt(x) - 1 > 0  <=>  x > 1
# Valeurs : h(0) = 0 ; h(1) = 1 - 2 = ...
print("h(x) = x - 2*sqrt(x). Le signe de h' suit celui de sqrt(x) - 1.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $h'(x) = 1 - 2 \times \dfrac{1}{2\sqrt{x}} = 1 - \dfrac{1}{\sqrt{x}}$ pour $x > 0$.

**2.** Mise au même dénominateur : $h'(x) = \dfrac{\sqrt{x}}{\sqrt{x}} - \dfrac{1}{\sqrt{x}} = \dfrac{\sqrt{x} - 1}{\sqrt{x}}$.

**3.** Comme $\sqrt{x} > 0$ pour $x > 0$, le signe de $h'(x)$ est celui de $\sqrt{x} - 1$.

$\sqrt{x} - 1 > 0 \iff \sqrt{x} > 1 \iff x > 1$.

Donc : $h'(x) < 0$ pour $0 < x < 1$, $h'(x) = 0$ pour $x = 1$, $h'(x) > 0$ pour $x > 1$.

**4.** Tableau :

| $x$ | $0$ | | $1$ | | $+\infty$ |
|-----|-----|---|-----|---|-----------|
| $h'(x)$ | | $-$ | $0$ | $+$ | |
| $h(x)$ | $0$ | ↘ | $-1$ | ↗ | |

Calculs : $h(0) = 0$. $h(1) = 1 - 2 = -1$.

**5.** $h$ admet un **minimum** en $x = 1$, valant $-1$.

</details>""")

code(r"""# 🔎 Vérification
h = x - 2*sp.sqrt(x)
hp = sp.simplify(sp.diff(h, x))
print("h'(x) =", hp, "= (sqrt(x) - 1)/sqrt(x)")
print("h(0) =", h.subs(x, 0), "| h(1) =", h.subs(x, 1), "-> minimum en x = 1, valant -1")
print()
tableau_variations(h, (sp.Rational(1, 100), 4))""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Étude graphique ★★
**Thème** : Lien $f \leftrightarrow f'$ par lecture

Sur un même graphique sont représentées les courbes d'une fonction $f$ et de sa dérivée $f'$. On lit :
- $f'$ est positive sur $]-\infty, -1[$, négative sur $]-1, 3[$, positive sur $]3, +\infty[$
- $f'(-1) = 0$ et $f'(3) = 0$
- $f(-1) = 4$ et $f(3) = -2$

1. Sur quels intervalles $f$ est-elle croissante ? Décroissante ?
2. Aux abscisses $-1$ et $3$, $f$ admet-elle des extremums ? Préciser leur nature.
3. Dresser le tableau de variations de $f$.""")

code(r"""# À COMPLÉTER — lecture graphique (aucun calcul, on RAISONNE sur le signe de f')
# f' > 0 sur ]-inf, -1[  -> f croissante
# f' < 0 sur ]-1, 3[     -> f décroissante
# f' > 0 sur ]3, +inf[   -> f croissante
# En x = -1 : f' passe de + à -  -> MAXIMUM local, f(-1) = 4
# En x = 3  : f' passe de - à +  -> MINIMUM local, f(3) = -2
print("Lecture du signe de f' : croissante, décroissante, croissante.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f$ croissante sur $]-\infty, -1]$ et sur $[3, +\infty[$ (car $f' \geq 0$). $f$ décroissante sur $[-1, 3]$.

**2.** En $x = -1$ : $f'$ passe de $+$ à $-$ → **maximum local**, valant $f(-1) = 4$.
En $x = 3$ : $f'$ passe de $-$ à $+$ → **minimum local**, valant $f(3) = -2$.

**3.** Tableau :

| $x$ | $-\infty$ | | $-1$ | | $3$ | | $+\infty$ |
|-----|-----------|---|------|---|-----|---|-----------|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | | ↗ | $4$ | ↘ | $-2$ | ↗ | |

</details>""")

code(r"""# 🔎 Vérification : on illustre AVEC UN EXEMPLE compatible avec les données
# Un f' qui s'annule en -1 et 3 et a le bon signe : f'(x) = (x+1)(x-3) (signe +,-,+)
# On reconstruit un f cohérent (les VALEURS f(-1)=4, f(3)=-2 sont celles de l'énoncé).
fp_ex = (x + 1) * (x - 3)
print("Exemple de f' compatible : f'(x) = (x+1)(x-3)")
print("signe sur ]-inf,-1[ :", "+" if float(fp_ex.subs(x, -2)) > 0 else "-")
print("signe sur ]-1, 3[   :", "+" if float(fp_ex.subs(x, 0)) > 0 else "-")
print("signe sur ]3, +inf[ :", "+" if float(fp_ex.subs(x, 4)) > 0 else "-")
print("=> max local en -1 (f=4), min local en 3 (f=-2)")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Optimisation : boîte ★★★
**Thème** : Problème classique

On découpe 4 carrés identiques de côté $x$ aux 4 coins d'une feuille carrée de côté 12 cm, puis on plie pour former une boîte ouverte (sans couvercle).

1. Exprimer le volume $V(x)$ de la boîte en fonction de $x$.
2. Donner le domaine de définition de $V$ (valeurs admissibles de $x$).
3. Calculer $V'(x)$ et étudier son signe sur le domaine.
4. En déduire la valeur de $x$ qui maximise le volume, ainsi que le volume maximal.""")

code(r"""# À COMPLÉTER — boîte : feuille carrée 12 cm, coins de côté x découpés
# Base = carré de côté (12 - 2x), hauteur = x
# V(x) = x * (12 - 2x)^2     développé : 4x^3 - 48x^2 + 144x
# Domaine : x > 0 et 12 - 2x > 0  <=>  0 < x < 6
# V'(x) = 12x^2 - 96x + 144 = 12(x^2 - 8x + 12) = 12(x - 2)(x - 6)
# Sur ]0, 6[ : V' > 0 pour x < 2, V' < 0 pour 2 < x < 6  -> maximum en x = 2
# V(2) = 2 * (12 - 4)^2 = 2 * 64 = ...
print("V(x) = x(12 - 2x)^2 sur ]0, 6[. Maximum recherché.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** La base de la boîte est un carré de côté $(12 - 2x)$, hauteur $x$. Volume :
$$V(x) = (12 - 2x)^2 \cdot x = x(12 - 2x)^2$$

**2.** Conditions : $x > 0$ et $12 - 2x > 0 \iff x < 6$. Domaine : $]0, 6[$.

**3.** Développons : $V(x) = x(144 - 48x + 4x^2) = 4x^3 - 48x^2 + 144x$.

$V'(x) = 12x^2 - 96x + 144 = 12(x^2 - 8x + 12)$.

Pour $x^2 - 8x + 12 = 0$ : $\Delta = 64 - 48 = 16$, $\sqrt{\Delta} = 4$. Racines : $x = 2$ ou $x = 6$.

Donc $V'(x) = 12(x - 2)(x - 6)$.

Sur $]0, 6[$ : $V'(x) > 0$ pour $x < 2$, $V'(x) < 0$ pour $2 < x < 6$.

**4.** Maximum en $x = 2$ : $V(2) = 4 \times 8 - 48 \times 4 + 144 \times 2 = 32 - 192 + 288 = 128$ cm³.

**La boîte de volume maximal a $x = 2$ cm de côté découpé, et volume 128 cm³.**

</details>""")

code(r"""# 🔎 Vérification
V = x * (12 - 2*x)**2
print("V(x) développé :", sp.expand(V))
Vp = sp.factor(sp.diff(V, x))
print("V'(x) =", Vp, " | zéros :", sp.solve(sp.diff(V, x), x))
print("V(2) =", V.subs(x, 2), "cm^3 (maximum)")
print()
tableau_variations(sp.expand(V), (sp.Rational(1, 100), sp.Rational(599, 100)))""", hide=True)

# ---- Viz Exercice 6 : courbe du volume + maximum mis en évidence ----
md(r"""#### 📊 Volume de la boîte $V(x) = x(12 - 2x)^2$ — maximum mis en évidence""")

code(r"""# Graphique du volume avec le maximum (point + annotation)
xs = np.linspace(0, 6, 400)
Vs = xs * (12 - 2*xs)**2

plt.figure()
plt.plot(xs, Vs, color=BLEU, lw=2, label=r"$V(x) = x(12 - 2x)^2$")
plt.scatter([2], [128], color=ROUGE, s=80, zorder=5)
plt.annotate("maximum : V(2) = 128 cm³",
             xy=(2, 128), xytext=(2.6, 100),
             arrowprops=dict(arrowstyle="->", color=ROUGE))
plt.axvline(2, color=ORANGE, ls=":", lw=1)
plt.title("Volume de la boîte : maximum atteint pour x = 2 cm")
plt.xlabel("x (côté découpé, cm)"); plt.ylabel("Volume (cm³)")
plt.legend()
plt.show()""")

# ---- Viz Exercice 6 bis : schéma 3D simple (optionnel mais testé) ----
md(r"""#### 📦 Schéma 3D de la boîte optimale (côté découpé $x = 2$ cm)
Un petit pavé pour visualiser : base $8 \times 8$, hauteur $2$ (volume $= 128$ cm³).""")

code(r"""# Schéma 3D simple de la boîte ouverte optimale (base 8 x 8, hauteur 2)
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 (active la projection 3D)
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

a, hauteur = 8.0, 2.0   # base 8x8, hauteur 2 (x = 2 cm découpé sur feuille 12 cm)

# sommets du pavé (boîte ouverte : on ne dessine pas le couvercle)
s = [(0, 0, 0), (a, 0, 0), (a, a, 0), (0, a, 0),
     (0, 0, hauteur), (a, 0, hauteur), (a, a, hauteur), (0, a, hauteur)]
faces = [
    [s[0], s[1], s[2], s[3]],          # fond
    [s[0], s[1], s[5], s[4]],          # parois
    [s[1], s[2], s[6], s[5]],
    [s[2], s[3], s[7], s[6]],
    [s[3], s[0], s[4], s[7]],
]

fig = plt.figure(figsize=(7, 6))
ax = fig.add_subplot(111, projection="3d")
ax.add_collection3d(Poly3DCollection(faces, facecolors="#aed6f1",
                                     edgecolors=BLEU, alpha=0.6))
ax.set_xlim(0, a); ax.set_ylim(0, a); ax.set_zlim(0, a)
ax.set_xlabel("8 cm"); ax.set_ylabel("8 cm"); ax.set_zlabel("hauteur 2 cm")
ax.set_title("Boîte optimale (ouverte) — volume 128 cm³")
plt.show()""")

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Optimisation : aire ★★★
**Thème** : Aire d'un rectangle inscrit

Un rectangle est inscrit dans le demi-disque de centre O et rayon 2 (un côté du rectangle est sur le diamètre). On note $x$ la demi-largeur du rectangle (avec $0 < x < 2$).

1. Exprimer la longueur du rectangle en fonction de $x$. (Indication : utiliser Pythagore.)
2. Exprimer son aire $A(x)$.
3. Pour simplifier, on étudie $A(x)^2$ (le maximum est atteint au même $x$). Calculer $f(x) = A(x)^2 = 4x^2(4 - x^2)$.
4. Calculer $f'(x)$ et résoudre $f'(x) = 0$ sur $]0, 2[$.
5. En déduire la valeur de $x$ qui maximise l'aire et l'aire maximale.""")

code(r"""# À COMPLÉTER — rectangle inscrit dans le demi-disque de rayon 2
# Pythagore : hauteur = sqrt(4 - x^2), largeur = 2x  ->  A(x) = 2x*sqrt(4 - x^2)
# On étudie f(x) = A(x)^2 = 4x^2(4 - x^2) = 16x^2 - 4x^4
# f'(x) = 32x - 16x^3 = 16x(2 - x^2)  ->  sur ]0,2[ s'annule pour x^2 = 2, x = sqrt(2)
# Aire max : A(sqrt(2)) = 2*sqrt(2)*sqrt(2) = ...
print("A(x) = 2x*sqrt(4 - x^2). On maximise via f = A^2 = 4x^2(4 - x^2).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Le rectangle a sa demi-largeur $x$ et sa hauteur déterminée par le cercle : $(x)^2 + (\text{hauteur})^2 = 2^2$, donc $\text{hauteur} = \sqrt{4 - x^2}$. La largeur totale est $2x$.

**2.** $A(x) = 2x \cdot \sqrt{4 - x^2}$.

**3.** $f(x) = A(x)^2 = 4x^2(4 - x^2) = 16x^2 - 4x^4$.

**4.** $f'(x) = 32x - 16x^3 = 16x(2 - x^2)$.

Sur $]0, 2[$ : $x > 0$, donc le signe est celui de $2 - x^2$. $f'(x) = 0 \iff x^2 = 2 \iff x = \sqrt{2}$ (car $x > 0$).

$f'(x) > 0$ pour $0 < x < \sqrt{2}$, $f'(x) < 0$ pour $\sqrt{2} < x < 2$.

**5.** Maximum en $x = \sqrt{2}$. Hauteur correspondante : $\sqrt{4 - 2} = \sqrt{2}$. Largeur : $2\sqrt{2}$. Aire :
$$A(\sqrt{2}) = 2\sqrt{2} \times \sqrt{2} = 2 \times 2 = 4$$

**L'aire maximale est 4** (unités²), atteinte pour $x = \sqrt{2}$ (rectangle de largeur $2\sqrt{2}$ et hauteur $\sqrt{2}$).

</details>""")

code(r"""# 🔎 Vérification
f7 = 4*x**2 * (4 - x**2)
fp = sp.factor(sp.diff(f7, x))
print("f(x) =", sp.expand(f7))
print("f'(x) =", fp, " | zéros dans ]0,2[ :",
      [z for z in sp.solve(sp.diff(f7, x), x) if z.is_real and 0 < float(z) < 2])
A = 2*x*sp.sqrt(4 - x**2)
print("Aire max A(sqrt(2)) =", sp.simplify(A.subs(x, sp.sqrt(2))))""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Optimisation : coût ★★★
**Thème** : Minimisation économique

Une entreprise produit $x$ unités d'un bien (en milliers, $0 \leq x \leq 5$). Son coût total (en milliers d'euros) est :
$$C(x) = x^3 - 6x^2 + 15x + 32$$

Le coût moyen par unité produite est $M(x) = \dfrac{C(x)}{x}$ pour $x > 0$.

1. Exprimer $M(x)$ de manière développée.
2. Calculer $M'(x)$ et le mettre sous la forme $\dfrac{2(x^3 - 3x^2 - 16)}{x^2}$.
3. Vérifier que $x^3 - 3x^2 - 16 = (x - 4)(x^2 + x + 4)$, puis étudier le signe de $M'(x)$ sur $]0, 5]$.
4. En déduire la production qui minimise le coût moyen et le coût moyen minimal.""")

code(r"""# À COMPLÉTER — coût moyen M(x) = C(x)/x avec C(x) = x^3 - 6x^2 + 15x + 32
# M(x)  = x^2 - 6x + 15 + 32/x
# M'(x) = 2x - 6 - 32/x^2 = (2x^3 - 6x^2 - 32)/x^2 = 2(x-4)(x^2+x+4)/x^2
# x^2 + x + 4 > 0 toujours (Δ = 1 - 16 < 0) : le signe de M'(x) est celui de (x - 4).
# Vérifie À LA MAIN que M'(4) = 8 - 6 - 32/16 = 0, puis conclus.
print("M(x) = x^2 - 6x + 15 + 32/x. Le signe de M'(x) est celui de (x - 4).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $M(x) = \dfrac{x^3 - 6x^2 + 15x + 32}{x} = x^2 - 6x + 15 + \dfrac{32}{x}$.

**2.** $M'(x) = 2x - 6 - \dfrac{32}{x^2} = \dfrac{2x^3 - 6x^2 - 32}{x^2} = \dfrac{2(x^3 - 3x^2 - 16)}{x^2}$.

**3.** Factorisation du numérateur : on vérifie en développant que
$$(x - 4)(x^2 + x + 4) = x^3 + x^2 + 4x - 4x^2 - 4x - 16 = x^3 - 3x^2 - 16.$$
Le trinôme $x^2 + x + 4$ a pour discriminant $\Delta = 1 - 16 = -15 < 0$ : il est **strictement positif** pour tout $x$. Comme $x^2 > 0$ sur $]0, 5]$, le signe de $M'(x)$ est **celui de $(x - 4)$** :
- $M'(x) < 0$ sur $]0,\ 4[$ → coût moyen **décroissant** ;
- $M'(4) = 0$ ;
- $M'(x) > 0$ sur $]4,\ 5]$ → coût moyen **croissant**.

Vérification mentale : $M'(4) = 2 \times 4 - 6 - \dfrac{32}{16} = 8 - 6 - 2 = 0$. ✓

**4.** $M$ admet donc un **minimum en $x = 4$**. Coût moyen minimal :
$$M(4) = 16 - 24 + 15 + \dfrac{32}{4} = 7 + 8 = 15.$$
La production qui minimise le coût moyen est $x = 4$ (soit **4000 unités**), pour un coût moyen minimal de **15 milliers d'euros par millier d'unités**, c'est-à-dire **15 € par unité**.

</details>""")

code(r"""# 🔎 Vérification
M = x**2 - 6*x + 15 + 32/x
print("M(x)  =", M)
print("M'(x) =", sp.simplify(sp.diff(M, x)), " = (2x^3 - 6x^2 - 32)/x^2")
print("Numérateur 2x^3 - 6x^2 - 32 factorisé :", sp.factor(2*x**3 - 6*x**2 - 32))
print("M'(4) =", sp.diff(M, x).subs(x, 4), "-> minimum en x = 4")
print(f"M(4)  = {M.subs(x, 4)}  ->  coût moyen minimal 15 €/unité (x = 4, soit 4000 unités)")""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Position relative ★★★★
**Thème** : Étude de signe d'une différence

Soit $f(x) = x^3$ et $g(x) = 3x - 2$. On note $h(x) = f(x) - g(x)$.

1. Calculer $h(x)$ et vérifier que $h(1) = 0$.
2. En déduire une factorisation de $h(x)$ par $(x - 1)$. (Effectuer la division ou poser $h(x) = (x-1)(x^2 + ax + b)$ et identifier.)
3. Étudier le signe de $h(x)$ sur $\mathbb{R}$.
4. En déduire la position relative des courbes de $f$ et $g$.""")

code(r"""# À COMPLÉTER — f(x) = x^3, g(x) = 3x - 2, h = f - g
# h(x) = x^3 - 3x + 2 ; vérifie h(1) = 1 - 3 + 2 = 0
# Factorisation : h(x) = (x - 1)(x^2 + x - 2) = (x - 1)(x - 1)(x + 2) = (x - 1)^2 (x + 2)
# Signe : (x-1)^2 >= 0 toujours, donc signe de h = signe de (x + 2)
#   h < 0 si x < -2 (Cf en-dessous de Cg) ; h >= 0 si x >= -2 (Cf au-dessus)
print("h(x) = x^3 - 3x + 2 = (x - 1)^2 (x + 2). Étudie son signe.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $h(x) = x^3 - 3x + 2$. Vérification : $h(1) = 1 - 3 + 2 = 0$ ✓.

**2.** $h(x) = (x - 1)(x^2 + ax + b)$. Développement : $x^3 + ax^2 + bx - x^2 - ax - b = x^3 + (a-1)x^2 + (b-a)x - b$.

Identification avec $x^3 + 0 \cdot x^2 - 3x + 2$ :
- $a - 1 = 0 \iff a = 1$
- $-b = 2 \iff b = -2$
- Vérification : $b - a = -2 - 1 = -3$ ✓

Donc $h(x) = (x - 1)(x^2 + x - 2)$.

Factorisation de $x^2 + x - 2$ : $\Delta = 1 + 8 = 9$, $\sqrt{\Delta} = 3$. Racines : $x_1 = \dfrac{-1 - 3}{2} = -2$, $x_2 = \dfrac{-1 + 3}{2} = 1$.

Donc $x^2 + x - 2 = (x - 1)(x + 2)$, et finalement :
$$h(x) = (x - 1)^2 (x + 2)$$

**3.** $(x-1)^2 \geq 0$ toujours, et nul ssi $x = 1$. Signe de $h(x)$ = signe de $(x + 2)$ (sauf en $x = 1$ où $h = 0$).
- $h(x) < 0$ pour $x < -2$
- $h(x) = 0$ pour $x = -2$ ou $x = 1$
- $h(x) > 0$ pour $-2 < x < 1$ ou $x > 1$ (et $x \neq 1$ → en fait inclut $x = 1$ comme valeur nulle)

Donc $h(x) \geq 0$ pour $x \geq -2$ et $h(x) < 0$ pour $x < -2$.

**4.** Position relative :
- Pour $x < -2$ : $f(x) < g(x)$ : $\mathcal{C}_f$ est **en-dessous** de $\mathcal{C}_g$.
- En $x = -2$ et $x = 1$ : intersection (en $x = 1$, contact tangentiel à cause du carré).
- Pour $x > -2$ : $f(x) \geq g(x)$ : $\mathcal{C}_f$ est **au-dessus** de $\mathcal{C}_g$ (sauf en $x = 1$).

</details>""")

code(r"""# 🔎 Vérification
h9 = x**3 - (3*x - 2)
print("h(x) =", sp.expand(h9), " | h(1) =", h9.subs(x, 1))
print("Factorisation :", sp.factor(h9))
print("Zéros (intersections) :", sp.solve(h9, x))
print("h(-3) =", h9.subs(x, -3), "< 0 -> Cf en-dessous pour x < -2")
print("h(0)  =", h9.subs(x, 0), "> 0 -> Cf au-dessus pour x > -2")""", hide=True)

# ---- Viz Exercice 9 : position relative des deux courbes + fill_between ----
md(r"""#### 📊 Position relative de $\mathcal{C}_f$ et $\mathcal{C}_g$ — coloration des zones
On colore la zone où $f > g$ (Cf au-dessus) et celle où $g > f$ (Cf en-dessous).""")

code(r"""# Position relative : f(x) = x^3 et g(x) = 3x - 2, avec fill_between
xs = np.linspace(-3, 2.2, 500)
fs = xs**3
gs = 3*xs - 2

plt.figure()
plt.plot(xs, fs, color=BLEU, lw=2, label=r"$\mathcal{C}_f : f(x) = x^3$")
plt.plot(xs, gs, color=ORANGE, lw=2, label=r"$\mathcal{C}_g : g(x) = 3x - 2$")

# zone où f > g (Cf au-dessus) en vert, où g > f (Cf en-dessous) en rouge
plt.fill_between(xs, fs, gs, where=(fs >= gs), color=VERT, alpha=0.20,
                 label=r"$f > g$ ($\mathcal{C}_f$ au-dessus)")
plt.fill_between(xs, fs, gs, where=(fs < gs), color=ROUGE, alpha=0.20,
                 label=r"$g > f$ ($\mathcal{C}_f$ en-dessous)")

# points d'intersection x = -2 et x = 1
for xi in (-2, 1):
    plt.scatter([xi], [xi**3], color="black", zorder=5)
plt.annotate("x = -2", xy=(-2, -8), xytext=(-2.9, -6))
plt.annotate("x = 1 (contact tangentiel)", xy=(1, 1), xytext=(-0.5, 6),
             arrowprops=dict(arrowstyle="->"))
plt.title(r"Position relative : signe de $h(x) = f(x) - g(x) = (x-1)^2(x+2)$")
plt.xlabel("x"); plt.ylabel("y"); plt.legend(fontsize=9)
plt.show()""")

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Étude complète + extremum + tangente

Soit $f(x) = \dfrac{1}{3}x^3 - x^2 + 2$ définie sur $\mathbb{R}$.

**Partie A — Variations**

1. Calculer $f'(x)$ et la factoriser.
2. Étudier le signe de $f'(x)$.
3. Dresser le tableau de variations de $f$ sur $[-1, 3]$.
4. En déduire les extremums locaux de $f$ sur cet intervalle. Préciser leur nature.

**Partie B — Tangente**

5. Déterminer l'équation de la tangente $T$ à $\mathcal{C}_f$ au point d'abscisse $a = 1$.
6. La tangente $T$ a-t-elle une particularité géométrique ? (Indication : étudier le signe de $f'(1)$.)

**Partie C — Étude globale**

7. Sur $[-1, 3]$, déterminer le maximum global et le minimum global de $f$. Préciser les valeurs et les abscisses.""")

code(r"""# À COMPLÉTER — f(x) = (1/3)x^3 - x^2 + 2 sur [-1, 3]
# Partie A : f'(x) = x^2 - 2x = x(x - 2)  ->  zéros x = 0 et x = 2
#   signe : + sur ]-inf,0[, - sur ]0,2[, + sur ]2,+inf[
#   f(-1) = -1/3 - 1 + 2 = 2/3 ; f(0) = 2 ; f(2) = 8/3 - 4 + 2 = 2/3 ; f(3) = 9 - 9 + 2 = 2
# Partie B : f(1) = 1/3 - 1 + 2 = 4/3 ; f'(1) = 1 - 2 = -1
#   T : y = f'(1)(x - 1) + f(1) = -x + 7/3
# Partie C : max global = 2 (en x = 0 et x = 3), min global = 2/3 (en x = -1 et x = 2)
print("f(x) = (1/3)x^3 - x^2 + 2. Étude complète sur [-1, 3] + tangente en x = 1.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $f'(x) = x^2 - 2x = x(x - 2)$.

**2.** $f'(x) = 0 \iff x = 0$ ou $x = 2$. Signe :

| $x$ | $-\infty$ | | $0$ | | $2$ | | $+\infty$ |
|-----|-----------|---|-----|---|-----|---|-----------|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |

**3.** Tableau de variations sur $[-1, 3]$ :

| $x$ | $-1$ | | $0$ | | $2$ | | $3$ |
|-----|------|---|-----|---|-----|---|-----|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $\frac{2}{3}$ | ↗ | $2$ | ↘ | $\frac{2}{3}$ | ↗ | $2$ |

Calculs :
- $f(-1) = -\dfrac{1}{3} - 1 + 2 = \dfrac{2}{3}$
- $f(0) = 2$
- $f(2) = \dfrac{8}{3} - 4 + 2 = \dfrac{8}{3} - 2 = \dfrac{2}{3}$
- $f(3) = 9 - 9 + 2 = 2$

**4.** Sur $[-1, 3]$ :
- Maximum local en $x = 0$ : valeur $2$
- Minimum local en $x = 2$ : valeur $\dfrac{2}{3}$

**Partie B**

**5.** $f(1) = \dfrac{1}{3} - 1 + 2 = \dfrac{4}{3}$. $f'(1) = 1 - 2 = -1$.

$T : y = -1 \cdot (x - 1) + \dfrac{4}{3} = -x + 1 + \dfrac{4}{3} = -x + \dfrac{7}{3}$.

**6.** $f'(1) = -1 \neq 0$, donc $T$ **n'est pas horizontale** : son coefficient directeur est $-1$. C'est cohérent avec le tableau de variations — $x = 1$ se situe dans l'intervalle de **décroissance** $]0, 2[$ (entre les abscisses $0$ et $2$ des deux extremums), donc la courbe descend au point d'abscisse 1.

**Partie C**

**7.** Sur $[-1, 3]$, valeurs aux points critiques : $f(-1) = \frac{2}{3}$, $f(0) = 2$, $f(2) = \frac{2}{3}$, $f(3) = 2$.

- **Maximum global** = $2$, atteint en $x = 0$ et $x = 3$
- **Minimum global** = $\dfrac{2}{3}$, atteint en $x = -1$ et $x = 2$

</details>""")

code(r"""# 🔎 Vérification
f10 = sp.Rational(1, 3)*x**3 - x**2 + 2
fp = sp.factor(sp.diff(f10, x))
print("f'(x) =", fp, " | zéros :", sp.solve(sp.diff(f10, x), x))
for a_ in (-1, 0, 2, 3):
    print(f"  f({a_}) = {sp.nsimplify(f10.subs(x, a_))}")
# tangente en a = 1
a_ = 1
T = sp.diff(f10, x).subs(x, a_)*(x - a_) + f10.subs(x, a_)
print("Tangente en x = 1 : y =", sp.simplify(T))
print("Max global = 2 (en x = 0 et x = 3) ; Min global = 2/3 (en x = -1 et x = 2)")""", hide=True)

# ---------------------------------------------------------------------------
# 5. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C4 = [
    {"q": r"Si $f'(x) > 0$ sur un intervalle $I$, alors sur $I$ la fonction $f$ est :",
     "options": {"a": "constante", "b": "strictement croissante",
                 "c": "strictement décroissante", "d": "ni croissante, ni décroissante"},
     "correct": "b", "explication": r"Théorème fondamental : $f' > 0 \Rightarrow f$ strictement croissante."},
    {"q": r"Si $f'$ est positive sur $]-\infty, 1]$ et négative sur $[1, +\infty[$, alors $f$ admet en $x = 1$ :",
     "options": {"a": "un minimum local", "b": "un maximum local",
                 "c": "un point d'inflexion", "d": "aucune particularité"},
     "correct": "b", "explication": r"$f'$ passe de $+$ à $-$ → maximum local."},
    {"q": r"Si $f'(a) = 0$ mais $f'$ ne change pas de signe en $a$, alors :",
     "options": {"a": "$f$ admet un minimum en $a$", "b": "$f$ admet un maximum en $a$",
                 "c": "$f$ n'admet pas d'extremum en $a$ (palier à tangente horizontale)",
                 "d": "$f$ n'est pas dérivable en $a$"},
     "correct": "c", "explication": r"Sans changement de signe de $f'$, pas d'extremum (ex : $x^3$ en 0, tangente horizontale mais $f$ reste croissante)."},
    {"q": r"Pour comparer les positions des courbes $\mathcal{C}_f$ et $\mathcal{C}_g$, il faut étudier :",
     "options": {"a": "le signe de $f(x)$", "b": "le signe de $g(x)$",
                 "c": "le signe de $f(x) - g(x)$", "d": "la dérivée de $f$"},
     "correct": "c", "explication": r"On étudie $f - g$ et son signe."},
    {"q": r"Soit $f(x) = x^3 - 3x$. La fonction admet :",
     "options": {"a": "un maximum local en $x = -1$ et un minimum local en $x = 1$",
                 "b": "un minimum local en $x = -1$ et un maximum local en $x = 1$",
                 "c": "un maximum global en $x = 0$", "d": "aucun extremum"},
     "correct": "a", "explication": r"$f'(x) = 3(x^2 - 1)$, signe $+,-,+$ → max local en $-1$, min local en $1$."},
    {"q": r"$f$ est strictement croissante sur $[2, 7]$. Le maximum de $f$ sur cet intervalle est atteint en :",
     "options": {"a": "$x = 2$", "b": "$x = 4{,}5$", "c": "$x = 7$", "d": "on ne peut pas conclure"},
     "correct": "c", "explication": r"$f$ croissante sur $[a, b]$ → maximum atteint en $b = 7$."},
    {"q": r"Si $f$ admet un minimum global en $c$ sur un intervalle ouvert et que $f$ est dérivable, alors :",
     "options": {"a": "$f'(c) > 0$", "b": "$f'(c) < 0$", "c": "$f'(c) = 0$", "d": "$f(c) = 0$"},
     "correct": "c", "explication": r"Extremum à l'intérieur d'un intervalle ouvert + $f$ dérivable → $f'(c) = 0$."},
    {"q": r"Sur $]0, +\infty[$, la fonction $f(x) = x + \dfrac{1}{x}$ admet un minimum en :",
     "options": {"a": "$x = 0$", "b": "$x = \dfrac{1}{2}$", "c": "$x = 1$", "d": "$x = 2$"},
     "correct": "c", "explication": r"$f'(x) = 1 - \dfrac{1}{x^2}$, s'annule en $x = 1$ avec changement de signe $-$ puis $+$."},
    {"q": r"Si $f'(x) = (x - 1)^2$, alors $f$ :",
     "options": {"a": "admet un minimum en $x = 1$", "b": "admet un maximum en $x = 1$",
                 "c": "est strictement croissante sur $\mathbb{R}$",
                 "d": "est strictement décroissante sur $\mathbb{R}$"},
     "correct": "c", "explication": r"$f'(x) \geq 0$ partout sans changement de signe → $f$ croissante sur $\mathbb{R}$."},
    {"q": r"$f$ est croissante sur $[0, 5]$, avec $f(0) = 2$ et $f(5) = 8$. Alors $f(3)$ appartient à :",
     "options": {"a": "$[0, 2]$", "b": "$[2, 8]$", "c": "$[8, +\infty[$",
                 "d": "$\mathbb{R}$ (impossible de conclure)"},
     "correct": "b", "explication": r"$f$ croissante : $f(0) \leq f(3) \leq f(5)$, soit $2 \leq f(3) \leq 8$."},
]

quiz_interactif(questions_C4, titre="C4 — Étude de fonctions : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 6. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Oublier de factoriser $f'(x)$** avant l'étude de signe : essentiel pour ne pas se tromper sur les racines.
2. **Confondre $f'(x) = 0$ et extremum** : il faut un **changement de signe** de $f'$ autour du point. Sinon ce n'est qu'un point à tangente horizontale.
3. **Oublier les bornes du domaine** dans la recherche d'un extremum global sur un intervalle fermé.
4. **Tableau de signes incomplet** : ne pas oublier les valeurs interdites (dénominateur nul) — mettre une double barre verticale `||` dans le tableau.
5. **Mauvaise traduction des problèmes d'optimisation** : prendre le temps de bien définir la variable et le domaine avant de dériver.
6. **Confusion extremum local / global** : un extremum local n'est pas forcément global. Sur un intervalle fermé, comparer avec les bornes.
7. **Erreur de signe dans la dérivée d'un quotient** : numérateur = $u'v - uv'$ (pas $uv' - u'v$).
8. **Oublier la justification finale** : "donc $f$ est croissante sur..." doit être écrit explicitement, ainsi que le lien avec le signe de $f'$.

</div>
""")

# ---------------------------------------------------------------------------
# 7. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Faire le lien entre le signe de f'(x) et le sens de variation de f",
    "Reconnaître un extremum local (changement de signe de f')",
    "Dresser un tableau de variations complet (signe de f', flèches, valeurs)",
    "Étudier le signe d'une expression polynomiale (factoriser au préalable)",
    "Dériver et étudier un quotient (sans oublier les valeurs interdites)",
    "Déterminer les extremums globaux sur un intervalle fermé (zéros de f' ET bornes)",
    "Résoudre un problème d'optimisation (volume, aire, coût)",
    "Étudier la position relative de deux courbes par le signe de f(x) - g(x)",
    "Déterminer l'équation d'une tangente : y = f'(a)(x - a) + f(a)",
], titre="C4 — Étude de fonctions : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Ce chapitre prolonge directement **C3 — Dérivation** : à réviser ensemble.*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C4_etude_fonctions.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
