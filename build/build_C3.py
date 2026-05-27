#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C3_derivation.ipynb à partir de sources/C3_derivation_revision.md.

Même gabarit que build_C1.py. Conventions :
  - md(texte)            : cellule Markdown (LaTeX autorisé, $...$ et $$...$$)
  - code(src)            : cellule de code visible (scaffold « À COMPLÉTER »
                           ou visualisation) — DOIT s'exécuter sans erreur
  - code(src, hide=True) : cellule de code repliée (vérification complète)

Règles de fidélité : les énoncés, valeurs et solutions sont recopiés
fidèlement depuis le .md source ; aucun exercice inventé. Les cellules
« À COMPLÉTER » laissent les lignes-réponses en commentaire pour que le
notebook s'exécute proprement de bout en bout (test nbconvert).

Niveau 1ère : pas de ln/intégrale ; la notation « limite » est écrite
« tend vers ». Les calculs sont vérifiés symboliquement avec sympy.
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
md(r"""# 📐 C3 — Dérivation
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Calculer un **taux d'accroissement** et comprendre le **nombre dérivé** $f'(a)$.
- Connaître les **dérivées usuelles** ($x^n$, $\sqrt{x}$, $\frac{1}{x}$, $e^x$).
- Dériver une **somme**, un **produit**, un **quotient**, et une composée **affine** $g(ax+b)$.
- Déterminer l'**équation d'une tangente** : $y = f'(a)(x - a) + f(a)$.
- Trouver les points à **tangente horizontale** ($f'(x) = 0$) et étudier des **variations**.
- Utiliser la dérivée pour un problème concret (**optimisation**, vitesse).

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python (et SymPy)
servent uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Données utiles — Formules à connaître par cœur

**Tableau des dérivées usuelles**

| Fonction $f(x)$ | Dérivée $f'(x)$ | Validité |
|---|---|---|
| $k$ (constante) | $0$ | $\mathbb{R}$ |
| $x$ | $1$ | $\mathbb{R}$ |
| $x^n$ ($n \in \mathbb{N}^*$) | $n\,x^{n-1}$ | $\mathbb{R}$ |
| $\dfrac{1}{x}$ | $-\dfrac{1}{x^2}$ | $\mathbb{R}^*$ |
| $\dfrac{1}{x^n}$ | $-\dfrac{n}{x^{n+1}}$ | $\mathbb{R}^*$ |
| $\sqrt{x}$ | $\dfrac{1}{2\sqrt{x}}$ | $]0, +\infty[$ |
| $e^x$ | $e^x$ | $\mathbb{R}$ |

**Opérations sur les dérivées**

| Règle | Formule |
|---|---|
| Somme | $(u+v)' = u' + v'$ |
| Multiple | $(ku)' = k\,u'$ |
| Produit | $(uv)' = u'v + uv'$ |
| Quotient | $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ |
| Puissance | $(u^n)' = n\,u'\,u^{\,n-1}$ |

**Outils géométriques**

- Taux d'accroissement entre $a$ et $a+h$ : $\tau(h) = \dfrac{f(a+h) - f(a)}{h}$.
- Nombre dérivé : $f'(a)$ = pente de la tangente à $\mathcal{C}_f$ au point d'abscisse $a$.
- Équation de la tangente en $a$ : $y = f'(a)(x - a) + f(a)$.
- Interprétation physique : si $f(t)$ est une position, $f'(t)$ est la vitesse instantanée.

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
import sympy as sp                 # calcul symbolique : dérivation et vérification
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

# Variable symbolique réutilisée dans tout le notebook pour dériver avec SymPy
x = sp.symbols('x')

print("Environnement prêt ✓  (numpy, matplotlib, ipywidgets, sympy)")""")

# ---------------------------------------------------------------------------
# 3. VISUALISATIONS D'INTRODUCTION
# ---------------------------------------------------------------------------
md(r"""## 📊 Visualiser la dérivation

Avant les exercices, trois graphiques pour ancrer l'intuition :
le **nombre dérivé** comme pente de la tangente, l'évolution de cette pente
le long d'une courbe, et le lien entre le **signe de $f'$** et les
**variations de $f$** (extremums là où $f'$ s'annule).""")

md(r"""### 1. Le nombre dérivé est la pente de la tangente

Pour $f(x) = x^2$, on a $f'(a) = 2a$. La tangente au point d'abscisse $a$ a donc
pour pente $2a$ : plus on avance vers la droite, plus la tangente est « raide ».""")

code(r"""# Nombre dérivé : f(x) = x^2 et ses tangentes en x = 1, 2, 3
def f(x):
    return x**2
def fp(x):                      # f'(x) = 2x
    return 2*x

xs = np.linspace(-0.5, 4, 400)
fig, ax = plt.subplots()
ax.plot(xs, f(xs), color=BLEU, lw=2, label=r"$f(x) = x^2$")

couleurs = [ORANGE, VERT, ROUGE]
for a, c in zip([1, 2, 3], couleurs):
    # tangente en a : y = f'(a)(x - a) + f(a)
    pente = fp(a)
    y_tan = pente * (xs - a) + f(a)
    ax.plot(xs, y_tan, color=c, ls='--', lw=1.5)
    ax.scatter([a], [f(a)], color=c, s=60, zorder=5)
    ax.annotate(f"pente = f'({a}) = 2×{a} = {pente}",
                xy=(a, f(a)), xytext=(a - 1.4, f(a) + 2.2),
                color=c, fontsize=11,
                arrowprops=dict(arrowstyle="->", color=c))

ax.set_ylim(-1, 12)
ax.set_title(r"Nombre dérivé : la tangente en $a$ a pour pente $f'(a) = 2a$")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper left")
plt.show()""")

md(r"""### 2. La pente de la tangente change le long de la courbe

Pour $f(x) = x^3 - 3x$, traçons plusieurs tangentes : on voit la pente passer
du positif au négatif puis de nouveau au positif. Là où la tangente est
**horizontale**, on est sur un extremum local.""")

code(r"""# Tangentes le long de f(x) = x^3 - 3x  (f'(x) = 3x^2 - 3)
def g(x):
    return x**3 - 3*x
def gp(x):                      # g'(x) = 3x^2 - 3
    return 3*x**2 - 3

xs = np.linspace(-2.2, 2.2, 500)
fig, ax = plt.subplots()
ax.plot(xs, g(xs), color=BLEU, lw=2, label=r"$f(x) = x^3 - 3x$")

# 7 points répartis : on trace une petite tangente locale en chacun
points = np.linspace(-1.8, 1.8, 7)
for a in points:
    pente = gp(a)
    # segment de tangente centré sur a (longueur fixe pour rester lisible)
    seg = np.linspace(a - 0.45, a + 0.45, 2)
    y_tan = pente * (seg - a) + g(a)
    couleur = VERT if pente > 0 else (ROUGE if pente < 0 else ORANGE)
    ax.plot(seg, y_tan, color=couleur, lw=2)
    ax.scatter([a], [g(a)], color=couleur, s=35, zorder=5)

ax.set_title("Tangentes le long de $x^3 - 3x$ : vert = pente > 0, rouge = pente < 0")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper left")
plt.show()""")

md(r"""### 3. Lien entre $f$ et sa dérivée $f'$

À gauche la courbe de $f(x) = x^3 - 3x$, à droite celle de $f'(x) = 3x^2 - 3$.
Là où $f'(x) = 0$ (en $x = -1$ et $x = 1$), $f$ admet un **extremum** :
la tangente y est horizontale.""")

code(r"""# Comparaison f et f' côte à côte
xs = np.linspace(-2.2, 2.2, 500)
f_vals  = xs**3 - 3*xs          # f(x)  = x^3 - 3x
fp_vals = 3*xs**2 - 3           # f'(x) = 3x^2 - 3
racines = [-1, 1]               # solutions de f'(x) = 0

fig, (axL, axR) = plt.subplots(1, 2, figsize=(13, 5.2))

# --- gauche : f ---
axL.plot(xs, f_vals, color=BLEU, lw=2, label=r"$f(x) = x^3 - 3x$")
for a in racines:
    axL.scatter([a], [a**3 - 3*a], color=ROUGE, s=70, zorder=5)
    axL.axvline(a, color=ROUGE, ls=':', alpha=0.5)
axL.annotate("maximum local", xy=(-1, 2), xytext=(-2.1, 3.2), color=ROUGE,
             arrowprops=dict(arrowstyle="->", color=ROUGE))
axL.annotate("minimum local", xy=(1, -2), xytext=(0.1, -3.6), color=ROUGE,
             arrowprops=dict(arrowstyle="->", color=ROUGE))
axL.set_title(r"$f$ : extremums en $x = \pm 1$")
axL.set_xlabel("x"); axL.set_ylabel("y"); axL.legend(loc="upper left")

# --- droite : f' ---
axR.plot(xs, fp_vals, color=ORANGE, lw=2, label=r"$f'(x) = 3x^2 - 3$")
axR.axhline(0, color='gray', lw=1)
for a in racines:
    axR.scatter([a], [0], color=ROUGE, s=70, zorder=5)
    axR.axvline(a, color=ROUGE, ls=':', alpha=0.5)
axR.annotate(r"$f'=0$ en $x=\pm 1$", xy=(1, 0), xytext=(-0.9, 6),
             color=ROUGE, arrowprops=dict(arrowstyle="->", color=ROUGE))
axR.set_title(r"$f'$ : s'annule aux extremums de $f$")
axR.set_xlabel("x"); axR.set_ylabel("y"); axR.legend(loc="upper left")

plt.tight_layout()
plt.show()""")

md(r"""<details><summary>🐍 Vérification SymPy : dériver symboliquement</summary>

On peut demander à SymPy de dériver $x^3 - 3x$ et de résoudre $f'(x) = 0$
pour confirmer que les extremums sont bien en $x = \pm 1$.

</details>""")

code(r"""# 🔎 Vérification SymPy : f(x) = x^3 - 3x
fx = x**3 - 3*x
fpx = sp.diff(fx, x)            # dérivée symbolique
print("f(x)  =", fx)
print("f'(x) =", sp.expand(fpx))
print("f'(x) = 0  pour x =", sp.solve(fpx, x))   # -> [-1, 1]""", hide=True)

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Quelle est la dérivée de $x^3$ ? De $\sqrt{x}$ ? De $\dfrac{1}{x}$ ?</summary>

- $(x^3)' = 3x^2$ (règle $x^n \to n x^{n-1}$).
- $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ (valable pour $x > 0$).
- $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ (**attention au signe moins**).

</details>

<details><summary><b>Flashcard 2</b> — Quelle est la formule de la dérivée d'un produit $uv$ ?</summary>

$$(uv)' = u'v + uv'$$

(On dérive le premier en gardant le second, plus le premier en dérivant le second.)

</details>

<details><summary><b>Flashcard 3</b> — Quelle est l'équation de la tangente à $\mathcal{C}_f$ au point d'abscisse $a$ ?</summary>

$$y = f'(a)(x - a) + f(a)$$

$f'(a)$ est la **pente** ; $f(a)$ est la **hauteur** au point de contact.

</details>

<details><summary><b>Flashcard 4 (bonus)</b> — Formule du quotient et de la puissance $u^n$ ?</summary>

$$\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2} \qquad (u^n)' = n\,u'\,u^{\,n-1}$$

Pour le quotient, le numérateur est **$u'v - uv'$** (dans cet ordre). Pour $u^n$,
ne pas oublier le facteur $u'$ !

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
md(r"""### Exercice 1 — Dérivées usuelles ★
**Thème** : Application directe du tableau

Déterminer la dérivée de chacune des fonctions suivantes :
1. $f(x) = 3x^4 - 5x^2 + 2x - 7$
2. $g(x) = \sqrt{x} - \dfrac{1}{x} + 1$
3. $h(x) = 5x^3 - \dfrac{2}{x} + 4$
4. $k(x) = \dfrac{x^3}{4} - \dfrac{x^2}{3} + \dfrac{x}{2}$""")

code(r"""# À toi de jouer — dérive À LA MAIN d'abord, ce code sert à vérifier avec SymPy.
# Rappels : (x^n)' = n x^(n-1) ; (sqrt(x))' = 1/(2 sqrt(x)) ; (1/x)' = -1/x^2

# À COMPLÉTER : écris ta réponse pour f'(x), puis décommente pour comparer.
# f_prime_a_la_main = 12*x**3 - 10*x + 2
# print(sp.diff(3*x**4 - 5*x**2 + 2*x - 7, x))

print("Dérive les 4 fonctions à la main, puis ouvre la vérification.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f'(x) = 12x^3 - 10x + 2$.

**2.** $g(x) = x^{1/2} - x^{-1} + 1$. $g'(x) = \dfrac{1}{2\sqrt{x}} + \dfrac{1}{x^2}$. (Domaine : $x > 0$.)

**3.** $h'(x) = 15x^2 + \dfrac{2}{x^2}$.

**4.** $k'(x) = \dfrac{3x^2}{4} - \dfrac{2x}{3} + \dfrac{1}{2}$.

</details>""")

code(r"""# 🔎 Vérification SymPy
f1 = 3*x**4 - 5*x**2 + 2*x - 7
g1 = sp.sqrt(x) - 1/x + 1
h1 = 5*x**3 - 2/x + 4
k1 = x**3/4 - x**2/3 + x/2
print("f'(x) =", sp.diff(f1, x))
print("g'(x) =", sp.diff(g1, x), "  (=", sp.simplify(sp.diff(g1, x)), ")")
print("h'(x) =", sp.diff(h1, x))
print("k'(x) =", sp.diff(k1, x))""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Calcul d'un nombre dérivé ★
**Thème** : Évaluer $f'(a)$

Soit $f(x) = x^3 - 6x + 4$.

1. Calculer $f'(x)$.
2. Calculer $f'(0)$, $f'(1)$, $f'(2)$, $f'(-1)$.
3. Pour quelles valeurs de $x$ a-t-on $f'(x) = 0$ ? (Sans calculer $\sqrt{2}$ ni $\sqrt{3}$ avec précision — on donnera la forme exacte.)""")

code(r"""# Données
# f(x) = x^3 - 6x + 4  ->  f'(x) = 3x^2 - 6
# À COMPLÉTER :
# def fp(a): return 3*a**2 - 6
# print(fp(0), fp(1), fp(2), fp(-1))
# f'(x) = 0  <=>  3x^2 = 6  <=>  x^2 = 2  <=>  x = ±sqrt(2)
print("f(x) = x^3 - 6x + 4. Calcule f'(x) puis f'(0), f'(1), f'(2), f'(-1).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f'(x) = 3x^2 - 6$.

**2.** Évaluations :
- $f'(0) = -6$
- $f'(1) = 3 - 6 = -3$
- $f'(2) = 12 - 6 = 6$
- $f'(-1) = 3 - 6 = -3$

**3.** $f'(x) = 0 \iff 3x^2 = 6 \iff x^2 = 2 \iff x = \pm\sqrt{2}$.

**Les solutions sont $x = \sqrt{2}$ et $x = -\sqrt{2}$**.

</details>""")

code(r"""# 🔎 Vérification SymPy
f2 = x**3 - 6*x + 4
fp2 = sp.diff(f2, x)
print("f'(x) =", fp2)
for a in [0, 1, 2, -1]:
    print(f"  f'({a}) =", fp2.subs(x, a))
print("f'(x) = 0  pour x =", sp.solve(fp2, x), "  (soit ±sqrt(2))")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Dérivée d'un produit ★
**Thème** : Formule $(uv)' = u'v + uv'$

Calculer la dérivée des fonctions suivantes :
1. $f(x) = (2x + 1)(x^2 - 3)$
2. $g(x) = x^2 \cdot \sqrt{x}$ (on développera d'abord et on dérivera ensuite)
3. $h(x) = (x^2 + 1)(2x - 3)$""")

code(r"""# À COMPLÉTER — applique (uv)' = u'v + uv' (ou développe d'abord si c'est plus simple).
# 1. u = 2x+1, v = x^2-3  ->  u'=2, v'=2x
# 2. x^2 * sqrt(x) = x^(5/2)
# 3. u = x^2+1, v = 2x-3  ->  u'=2x, v'=2  (ou développe d'abord)
# print(sp.expand(sp.diff((2*x+1)*(x**2-3), x)))
print("Dérive les 3 produits à la main, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = (2x + 1)(x^2 - 3)$. On pose $u = 2x + 1$ et $v = x^2 - 3$, donc $u' = 2$ et $v' = 2x$.
$$f'(x) = u'v + uv' = 2(x^2 - 3) + (2x + 1)(2x) = 2x^2 - 6 + 4x^2 + 2x = 6x^2 + 2x - 6$$

**2.** $g(x) = x^2 \cdot \sqrt{x} = x^{2 + 1/2} = x^{5/2}$. Donc $g'(x) = \dfrac{5}{2} x^{3/2} = \dfrac{5}{2} x \sqrt{x}$.

**3.** $h(x) = (x^2 + 1)(2x - 3)$. $u = x^2 + 1$, $v = 2x - 3$, $u' = 2x$, $v' = 2$.
$$h'(x) = 2x(2x - 3) + (x^2 + 1)\times 2 = 4x^2 - 6x + 2x^2 + 2 = 6x^2 - 6x + 2$$

</details>""")

code(r"""# 🔎 Vérification SymPy
f3 = (2*x + 1)*(x**2 - 3)
g3 = x**2 * sp.sqrt(x)
h3 = (x**2 + 1)*(2*x - 3)
print("f'(x) =", sp.expand(sp.diff(f3, x)))
print("g'(x) =", sp.diff(g3, x), "  (= 5/2 * x^(3/2))")
print("h'(x) =", sp.expand(sp.diff(h3, x)))""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Dérivée d'un quotient ★★
**Thème** : Formule $(u/v)' = (u'v - uv')/v^2$

Calculer la dérivée des fonctions suivantes :
1. $f(x) = \dfrac{x}{x + 1}$ pour $x \neq -1$
2. $g(x) = \dfrac{2x - 1}{x^2 + 1}$ pour $x \in \mathbb{R}$
3. $h(x) = \dfrac{x^2 - 4}{x - 2}$ pour $x \neq 2$ (vérifier en simplifiant d'abord)""")

code(r"""# À COMPLÉTER — applique (u/v)' = (u'v - uv') / v^2  (ATTENTION à l'ordre u'v - uv').
# 1. u = x, v = x+1
# 2. u = 2x-1, v = x^2+1
# 3. simplifie d'abord : (x^2-4)/(x-2) = (x-2)(x+2)/(x-2) = x+2  ->  h'(x) = 1
# print(sp.simplify(sp.diff(x/(x+1), x)))
print("Dérive les 3 quotients à la main, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = \dfrac{x}{x+1}$. $u = x$, $v = x + 1$, $u' = 1$, $v' = 1$.
$$f'(x) = \dfrac{1 \times (x+1) - x \times 1}{(x+1)^2} = \dfrac{x + 1 - x}{(x+1)^2} = \dfrac{1}{(x+1)^2}$$

**2.** $g(x) = \dfrac{2x - 1}{x^2 + 1}$. $u = 2x - 1$, $v = x^2 + 1$, $u' = 2$, $v' = 2x$.
$$g'(x) = \dfrac{2(x^2 + 1) - (2x - 1)(2x)}{(x^2 + 1)^2} = \dfrac{2x^2 + 2 - 4x^2 + 2x}{(x^2 + 1)^2} = \dfrac{-2x^2 + 2x + 2}{(x^2 + 1)^2}$$

On peut factoriser au numérateur par $-2$ : $g'(x) = \dfrac{-2(x^2 - x - 1)}{(x^2 + 1)^2}$.

**3.** $h(x) = \dfrac{x^2 - 4}{x - 2} = \dfrac{(x-2)(x+2)}{x - 2} = x + 2$ pour $x \neq 2$. Donc $h'(x) = 1$.

(Si on applique la formule du quotient, on doit obtenir le même résultat — bon exercice de vérification.)

</details>""")

code(r"""# 🔎 Vérification SymPy
f4 = x/(x + 1)
g4 = (2*x - 1)/(x**2 + 1)
h4 = (x**2 - 4)/(x - 2)
print("f'(x) =", sp.simplify(sp.diff(f4, x)))
print("g'(x) =", sp.together(sp.diff(g4, x)))
print("h(x) simplifié =", sp.simplify(h4), " ->  h'(x) =", sp.diff(sp.simplify(h4), x))""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Composition affine et développement ★★
**Thème** : Dérivée de $g(ax+b)$ et dérivée après développement

Calculer la dérivée des fonctions suivantes :
1. $f(x) = (3x - 2)^4$ (composition affine : dérivée de $g(ax+b)$)
2. $g(x) = (x^2 + 1)^3$ (développer puis dériver)
3. $h(x) = (x^2 - x + 1)^2$ (développer puis dériver)""")

code(r"""# À COMPLÉTER :
# 1. (3x-2)^4 : composition AFFINE g(ax+b) avec g(t)=t^4, a=3 -> f' = a*g'(ax+b) = 3*4*(3x-2)^3
# 2. (x^2+1)^3 : développe (= x^6 + 3x^4 + 3x^2 + 1) puis dérive terme à terme
# 3. (x^2-x+1)^2 : développe (= x^4 - 2x^3 + 3x^2 - 2x + 1) puis dérive
# print(sp.expand(sp.diff((3*x-2)**4, x)))   # ou sous forme factorisée
print("Dérive les 3 fonctions à la main (composition affine / développement), puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = (3x - 2)^4$ est une composée **affine** $g(ax+b)$ avec $g(t) = t^4$, $a = 3$, $b = -2$. On applique $\big(g(ax+b)\big)' = a \cdot g'(ax+b)$ avec $g'(t) = 4t^3$ :
$$f'(x) = 3 \times 4(3x - 2)^3 = 12(3x - 2)^3$$

**2.** $g(x) = (x^2 + 1)^3$. On **développe** : $g(x) = x^6 + 3x^4 + 3x^2 + 1$, puis on dérive terme à terme :
$$g'(x) = 6x^5 + 12x^3 + 6x = 6x(x^2 + 1)^2$$

**3.** $h(x) = (x^2 - x + 1)^2$. On **développe** : $h(x) = x^4 - 2x^3 + 3x^2 - 2x + 1$, puis :
$$h'(x) = 4x^3 - 6x^2 + 6x - 2$$

</details>""")

code(r"""# 🔎 Vérification SymPy
f5 = (3*x - 2)**4
g5 = (x**2 + 1)**3
h5 = (x**2 - x + 1)**2
# on compare la forme développée des réponses à la main et de SymPy
print("f'(x) =", sp.factor(sp.diff(f5, x)), "  = 12 (3x-2)^3")
print("g'(x) =", sp.factor(sp.diff(g5, x)), "  = 6x (x^2+1)^2")
print("h'(x) =", sp.expand(sp.diff(h5, x)), "  = 4x^3 - 6x^2 + 6x - 2")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Calcul mixte ★★
**Thème** : Combinaison des règles

Calculer la dérivée des fonctions suivantes :
1. $f(x) = \dfrac{1}{x^2 + 1}$ pour $x \in \mathbb{R}$
2. $g(x) = \dfrac{x}{(x+1)^2}$ pour $x \neq -1$
3. $h(x) = (x + 1)^2 \cdot (x - 1)$ (faire au choix : produit ou développement)""")

code(r"""# À COMPLÉTER — mélange quotient / puissance / produit.
# 1. quotient avec u = 1, v = x^2+1  ->  f'(x) = -2x / (x^2+1)^2
# 2. quotient avec u = x, v = (x+1)^2  (penser à factoriser par (x+1) ensuite)
# 3. développe : (x+1)^2 (x-1) = x^3 + x^2 - x - 1
# print(sp.simplify(sp.diff(1/(x**2+1), x)))
print("Dérive les 3 fonctions mixtes à la main, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = \dfrac{1}{x^2 + 1}$. On peut l'écrire $(x^2 + 1)^{-1}$ ou utiliser la formule du quotient avec $u = 1$, $v = x^2 + 1$.
$$f'(x) = \dfrac{0 \times (x^2+1) - 1 \times 2x}{(x^2+1)^2} = \dfrac{-2x}{(x^2+1)^2}$$

**2.** $g(x) = \dfrac{x}{(x+1)^2}$. $u = x$, $v = (x+1)^2$, $u' = 1$, $v' = 2(x+1)$.
$$g'(x) = \dfrac{1 \times (x+1)^2 - x \times 2(x+1)}{(x+1)^4} = \dfrac{(x+1)[(x+1) - 2x]}{(x+1)^4} = \dfrac{1 - x}{(x+1)^3}$$

(Factorisation par $(x+1)$ pour simplifier.)

**3.** Choix 1 : développement. $h(x) = (x+1)^2(x-1) = (x^2 + 2x + 1)(x - 1) = x^3 - x^2 + 2x^2 - 2x + x - 1 = x^3 + x^2 - x - 1$.
Donc $h'(x) = 3x^2 + 2x - 1$.

Choix 2 : produit. $u = (x+1)^2$, $v = x-1$, $u' = 2(x+1)$, $v' = 1$.
$h'(x) = 2(x+1)(x-1) + (x+1)^2 = (x+1)[2(x-1) + (x+1)] = (x+1)(3x - 1) = 3x^2 + 2x - 1$ ✓

</details>""")

code(r"""# 🔎 Vérification SymPy
f6 = 1/(x**2 + 1)
g6 = x/(x + 1)**2
h6 = (x + 1)**2 * (x - 1)
print("f'(x) =", sp.simplify(sp.diff(f6, x)))
print("g'(x) =", sp.simplify(sp.diff(g6, x)), "  = (1 - x)/(x+1)^3")
print("h'(x) =", sp.expand(sp.diff(h6, x)), "  = 3x^2 + 2x - 1")
print("       factorisé :", sp.factor(sp.diff(h6, x)), " = (x+1)(3x-1)")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Équation de tangente ★★★
**Thème** : Construction de la tangente

Soit $f(x) = x^2 - 4x + 3$.

1. Calculer $f'(x)$.
2. Déterminer l'équation de la tangente $T_1$ à $\mathcal{C}_f$ au point d'abscisse $a = 1$.
3. Déterminer l'équation de la tangente $T_2$ au point d'abscisse $a = 2$. Qu'a-t-elle de particulier ?
4. Déterminer les abscisses des points de $\mathcal{C}_f$ où la tangente est parallèle à la droite $y = 2x + 1$.""")

code(r"""# Données
# f(x) = x^2 - 4x + 3  ->  f'(x) = 2x - 4
# Rappel équation de la tangente en a :  y = f'(a)(x - a) + f(a)
# À COMPLÉTER :
# def f(t):  return t**2 - 4*t + 3
# def fp(t): return 2*t - 4
# T1 : a = 1 -> pente fp(1), point (1, f(1))
# T2 : a = 2 -> pente fp(2) = 0 (tangente horizontale)
# parallèle à y = 2x+1 : résoudre f'(x) = 2
print("f(x) = x^2 - 4x + 3. Calcule f'(x) puis les tangentes en a=1 et a=2.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f'(x) = 2x - 4$.

**2.** Au point $a = 1$ : $f(1) = 1 - 4 + 3 = 0$, $f'(1) = 2 - 4 = -2$.
$$T_1 : y = -2(x - 1) + 0 = -2x + 2$$

**3.** Au point $a = 2$ : $f(2) = 4 - 8 + 3 = -1$, $f'(2) = 4 - 4 = 0$.
$$T_2 : y = 0 \times (x - 2) + (-1) = -1$$

C'est une **tangente horizontale**. Le point $(2, -1)$ est le sommet de la parabole (extremum).

**4.** La droite $y = 2x + 1$ a pour coefficient directeur 2. On cherche $x$ tel que $f'(x) = 2$ :
$$2x - 4 = 2 \iff x = 3$$

Au point d'abscisse 3, la tangente est parallèle à $y = 2x + 1$.

</details>""")

code(r"""# 🔎 Vérification SymPy + tracé des tangentes
f7 = x**2 - 4*x + 3
fp7 = sp.diff(f7, x)
print("f'(x) =", fp7)
for a in [1, 2]:
    pente = fp7.subs(x, a)
    hauteur = f7.subs(x, a)
    tangente = sp.expand(pente*(x - a) + hauteur)
    print(f"  Tangente en a={a} : y =", tangente, f"(pente {pente})")
print("Parallèle à y = 2x+1 : f'(x) = 2  pour x =", sp.solve(sp.Eq(fp7, 2), x))

# petit tracé
xs = np.linspace(-1, 5, 300)
plt.figure()
plt.plot(xs, xs**2 - 4*xs + 3, color=BLEU, lw=2, label=r"$f(x)=x^2-4x+3$")
plt.plot(xs, -2*xs + 2, color=ORANGE, ls='--', label=r"$T_1: y=-2x+2$")
plt.axhline(-1, color=VERT, ls='--', label=r"$T_2: y=-1$ (horizontale)")
plt.scatter([1, 2], [0, -1], color=ROUGE, s=55, zorder=5)
plt.title("Tangentes à la parabole en a = 1 et a = 2")
plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.show()""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Tangente : recherche du point ★★★
**Thème** : Trouver $a$ à partir de la tangente

Soit $f(x) = x^3 - 3x$. On note $\mathcal{C}_f$ sa courbe représentative.

1. Calculer $f'(x)$.
2. Déterminer les coordonnées des points de $\mathcal{C}_f$ où la tangente est horizontale.
3. Existe-t-il un point de $\mathcal{C}_f$ où la tangente a pour équation $y = 9x - 16$ ? Si oui, le déterminer.""")

code(r"""# Données
# f(x) = x^3 - 3x  ->  f'(x) = 3x^2 - 3 = 3(x-1)(x+1)
# À COMPLÉTER :
# tangente horizontale : f'(x) = 0  <=>  x = 1 ou x = -1
# tangente de pente 9 : résoudre f'(x) = 9  (puis vérifier l'ordonnée à l'origine)
# print(sp.solve(3*x**2 - 3, x))
print("f(x) = x^3 - 3x. Cherche les points à tangente horizontale, puis pente 9.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f'(x) = 3x^2 - 3 = 3(x^2 - 1) = 3(x - 1)(x + 1)$.

**2.** Tangente horizontale ⟺ $f'(x) = 0 \iff x = 1$ ou $x = -1$.
- $f(1) = 1 - 3 = -2$ → point $(1, -2)$
- $f(-1) = -1 + 3 = 2$ → point $(-1, 2)$

**3.** Si la tangente a pour équation $y = 9x - 16$, son coefficient directeur est 9. On cherche $x$ tel que $f'(x) = 9$ :
$$3x^2 - 3 = 9 \iff x^2 = 4 \iff x = 2 \text{ ou } x = -2$$

- Pour $x = 2$ : $f(2) = 8 - 6 = 2$. Tangente : $y = 9(x - 2) + 2 = 9x - 16$ ✓
- Pour $x = -2$ : $f(-2) = -8 + 6 = -2$. Tangente : $y = 9(x + 2) - 2 = 9x + 16$ ✗ (≠ équation demandée)

Le point cherché est **$(2, 2)$**.

</details>""")

code(r"""# 🔎 Vérification SymPy
f8 = x**3 - 3*x
fp8 = sp.diff(f8, x)
print("f'(x) =", sp.factor(fp8))
print("Tangente horizontale (f'(x)=0) en x =", sp.solve(fp8, x))
for a in sp.solve(fp8, x):
    print(f"   point ({a}, {f8.subs(x, a)})")
print("Pente 9 (f'(x)=9) en x =", sp.solve(sp.Eq(fp8, 9), x))
for a in sp.solve(sp.Eq(fp8, 9), x):
    tangente = sp.expand(fp8.subs(x, a)*(x - a) + f8.subs(x, a))
    print(f"   x={a} : f({a})={f8.subs(x, a)} ; tangente y =", tangente)
print("=> seule la tangente en x=2 vaut y = 9x - 16, donc le point (2, 2).")""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Application : optimisation avec dérivée ★★★★
**Thème** : Utiliser la dérivée pour un problème concret

Une entreprise produit $x$ centaines d'objets par jour, avec $0 \leq x \leq 8$. Le bénéfice (en milliers d'euros) est modélisé par :
$$B(x) = -x^3 + 12x^2 - 36x + 50$$

1. Calculer $B'(x)$ et factoriser le résultat.
2. Étudier le signe de $B'(x)$ sur $[0, 8]$.
3. En déduire le sens de variation de $B$ sur $[0, 8]$.
4. Quel est le nombre d'objets à produire pour maximiser le bénéfice ? Quel est le bénéfice maximal ?""")

code(r"""# Données
# B(x) = -x^3 + 12x^2 - 36x + 50  ->  B'(x) = -3x^2 + 24x - 36 = -3(x-2)(x-6)
# À COMPLÉTER :
# def B(t):  return -t**3 + 12*t**2 - 36*t + 50
# def Bp(t): return -3*t**2 + 24*t - 36
# racines de B'(x) = 0 : x = 2 et x = 6 ; compare B(0), B(6), B(8)
print("B(x) = -x^3 + 12x^2 - 36x + 50 sur [0, 8]. Étudie B'(x) et son signe.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $B'(x) = -3x^2 + 24x - 36 = -3(x^2 - 8x + 12) = -3(x - 2)(x - 6)$.

(Pour la factorisation : $\Delta = 64 - 48 = 16$, racines $x = 2$ et $x = 6$.)

**2.** Signe de $B'(x)$ sur $[0, 8]$ : facteur $-3 < 0$, le trinôme $(x-2)(x-6)$ est positif à l'extérieur de $[2, 6]$.

| $x$ | $0$ | | $2$ | | $6$ | | $8$ |
|-----|-----|---|-----|---|-----|---|-----|
| $-3$ | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ |
| $(x-2)(x-6)$ | $+$ | $+$ | $0$ | $-$ | $0$ | $+$ | $+$ |
| $B'(x)$ | $-$ | $-$ | $0$ | $+$ | $0$ | $-$ | $-$ |

**3.** Sens de variation :
- $B$ est **décroissante** sur $[0, 2]$
- $B$ est **croissante** sur $[2, 6]$
- $B$ est **décroissante** sur $[6, 8]$

**4.** Le maximum est atteint en $x = 6$ ou aux bornes du domaine. Comparons :
- $B(6) = -216 + 432 - 216 + 50 = 50$
- $B(0) = 50$
- $B(8) = -512 + 768 - 288 + 50 = 18$

Donc $B(6) = B(0) = 50$. Le maximum vaut **50 milliers d'euros**, atteint à $x = 0$ ou $x = 6$ (mais à $x = 0$, on ne produit rien — peu pertinent économiquement).

Production optimale : **600 objets** (= 6 centaines), pour un bénéfice maximal de **50 000 €**.

</details>""")

code(r"""# 🔎 Vérification SymPy + courbe du bénéfice
B = -x**3 + 12*x**2 - 36*x + 50
Bp = sp.diff(B, x)
print("B'(x) =", Bp, "  factorisé :", sp.factor(Bp))
print("B'(x) = 0  pour x =", sp.solve(Bp, x))
for a in [0, 6, 8]:
    print(f"   B({a}) =", B.subs(x, a))

xs = np.linspace(0, 8, 300)
plt.figure()
plt.plot(xs, -xs**3 + 12*xs**2 - 36*xs + 50, color=BLEU, lw=2, label=r"$B(x)$")
plt.scatter([6], [50], color=ROUGE, s=70, zorder=5, label="maximum (x=6, B=50)")
plt.axvline(2, color=ORANGE, ls=':'); plt.axvline(6, color=ORANGE, ls=':')
plt.title("Bénéfice : décroît, croît, décroît ; max 50 (milliers €) à x = 6")
plt.xlabel("x (centaines d'objets)"); plt.ylabel("B(x) (milliers €)")
plt.legend(); plt.show()""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Étude complète avec dérivée

Soit $f(x) = \dfrac{x^2 + 1}{x}$ définie sur $\mathbb{R}^*$. On note $\mathcal{C}_f$ sa courbe.

**Partie A — Calcul de la dérivée**

1. Justifier que $f(x) = x + \dfrac{1}{x}$.
2. En déduire $f'(x)$ pour $x \neq 0$.
3. Factoriser $f'(x)$ sous la forme $\dfrac{(x-1)(x+1)}{x^2}$.

**Partie B — Tangentes remarquables**

4. Déterminer les coordonnées des points de $\mathcal{C}_f$ où la tangente est horizontale.
5. Déterminer l'équation de la tangente $T$ au point d'abscisse $a = 2$.

**Partie C — Interprétation**

6. Sur quel intervalle la fonction est-elle croissante ? Décroissante ? (Justifier avec le signe de $f'$.)
7. La fonction $f$ admet-elle un extremum global sur $]0, +\infty[$ ? Si oui, lequel ?""")

code(r"""# Données
# f(x) = (x^2 + 1)/x = x + 1/x  sur R*
# À COMPLÉTER :
# f'(x) = 1 - 1/x^2 = (x^2 - 1)/x^2 = (x-1)(x+1)/x^2
# tangente horizontale : f'(x) = 0  <=>  x = 1 ou x = -1
# tangente en a = 2 : pente f'(2) = 3/4, point (2, 5/2)
print("f(x) = (x^2+1)/x = x + 1/x. Calcule f'(x), factorise, puis étudie variations.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $f(x) = \dfrac{x^2 + 1}{x} = \dfrac{x^2}{x} + \dfrac{1}{x} = x + \dfrac{1}{x}$ pour $x \neq 0$.

**2.** $f'(x) = 1 - \dfrac{1}{x^2} = \dfrac{x^2 - 1}{x^2}$.

**3.** Factorisation : $x^2 - 1 = (x - 1)(x + 1)$. Donc :
$$f'(x) = \dfrac{(x - 1)(x + 1)}{x^2}$$

**Partie B**

**4.** Tangente horizontale ⟺ $f'(x) = 0 \iff (x-1)(x+1) = 0 \iff x = 1$ ou $x = -1$.
- $f(1) = 1 + 1 = 2$ → point $(1, 2)$
- $f(-1) = -1 - 1 = -2$ → point $(-1, -2)$

**5.** En $a = 2$ : $f(2) = 2 + \dfrac{1}{2} = \dfrac{5}{2}$. $f'(2) = \dfrac{(2-1)(2+1)}{4} = \dfrac{3}{4}$.
$$T : y = \dfrac{3}{4}(x - 2) + \dfrac{5}{2} = \dfrac{3}{4}x - \dfrac{3}{2} + \dfrac{5}{2} = \dfrac{3}{4}x + 1$$

**Partie C**

**6.** Signe de $f'(x) = \dfrac{(x-1)(x+1)}{x^2}$. Le dénominateur $x^2 > 0$ pour $x \neq 0$, donc le signe est celui de $(x-1)(x+1)$.

| $x$ | $-\infty$ | | $-1$ | | $0$ | | $1$ | | $+\infty$ |
|-----|-----------|---|------|---|-----|---|-----|---|-----------|
| $(x-1)(x+1)$ | | $+$ | $0$ | $-$ | $-$ | $-$ | $0$ | $+$ | |
| $f'(x)$ | | $+$ | $0$ | $-$ | $\|$ | $-$ | $0$ | $+$ | |

- $f$ est **croissante** sur $]-\infty, -1]$ et sur $[1, +\infty[$
- $f$ est **décroissante** sur $[-1, 0[$ et sur $]0, 1]$

**7.** Sur $]0, +\infty[$ : $f$ est décroissante sur $]0, 1]$ puis croissante sur $[1, +\infty[$. Donc $f$ admet un **minimum global** sur $]0, +\infty[$ en $x = 1$, valant $f(1) = 2$.

</details>""")

code(r"""# 🔎 Vérification SymPy
f10 = (x**2 + 1)/x
print("f(x) simplifié =", sp.simplify(f10), "  (= x + 1/x)")
fp10 = sp.diff(f10, x)
print("f'(x) =", sp.together(fp10), "  factorisé :", sp.factor(fp10))
print("Tangente horizontale (f'(x)=0) en x =", sp.solve(sp.numer(sp.together(fp10)), x))
for a in [1, -1]:
    print(f"   point ({a}, {sp.simplify(f10.subs(x, a))})")
a = 2
T = sp.expand(fp10.subs(x, a)*(x - a) + f10.subs(x, a))
print(f"Tangente en a=2 : y =", sp.nsimplify(T), "  (= 3/4 x + 1)")
print("Sur ]0, +oo[ : minimum global en x=1, f(1) =", f10.subs(x, 1))""", hide=True)

# ---------------------------------------------------------------------------
# 6. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C3 = [
    {"q": r"La dérivée de $f(x) = x^3 + 2x - 5$ est :",
     "options": {"a": "$3x^2 + 2$", "b": "$3x^2 + 2x$", "c": "$x^2 + 2$", "d": "$3x^2 - 5$"},
     "correct": "a", "explication": r"$(x^3)' = 3x^2$, $(2x)' = 2$, $(-5)' = 0$."},
    {"q": r"La dérivée de $f(x) = \dfrac{1}{x}$ est :",
     "options": {"a": r"$\dfrac{1}{x^2}$", "b": r"$-\dfrac{1}{x^2}$", "c": r"$\ln(x)$", "d": r"$-\dfrac{1}{x}$"},
     "correct": "b", "explication": r"Règle classique, attention au signe $-$."},
    {"q": r"La valeur de $f'(4)$ pour $f(x) = \sqrt{x}$ est (on donne $f'(x) = \dfrac{1}{2\sqrt{x}}$) :",
     "options": {"a": r"$\dfrac{1}{2}$", "b": "$2$", "c": r"$\dfrac{1}{4}$", "d": r"$\dfrac{1}{8}$"},
     "correct": "c", "explication": r"$f'(4) = \dfrac{1}{2\sqrt{4}} = \dfrac{1}{4}$."},
    {"q": r"Soit $f(x) = (2x + 1)(x - 3)$. Alors $f'(x) =$ :",
     "options": {"a": "$4x - 5$", "b": "$2$", "c": "$2(x - 3)$", "d": "$2x - 3$"},
     "correct": "a", "explication": r"Développer puis dériver : $2x^2 - 5x - 3 \to 4x - 5$."},
    {"q": r"L'équation de la tangente à la courbe de $f(x) = x^2$ au point d'abscisse $1$ est :",
     "options": {"a": "$y = 2x$", "b": "$y = 2x - 1$", "c": "$y = x + 1$", "d": "$y = 2x + 1$"},
     "correct": "b", "explication": r"$f(1) = 1$, $f'(1) = 2$. Tangente : $y = 2(x-1) + 1 = 2x - 1$."},
    {"q": r"Si $f'(x) = 3(x - 1)^2$, alors la tangente est horizontale en :",
     "options": {"a": "$x = 0$ et $x = 1$", "b": "$x = 1$ uniquement", "c": "$x = 3$", "d": "aucune valeur"},
     "correct": "b", "explication": r"Tangente horizontale $\iff f'(x) = 0 \iff (x-1)^2 = 0 \iff x = 1$."},
    {"q": r"La dérivée de $f(x) = (x^2 + 1)^3$ est :",
     "options": {"a": "$3(x^2 + 1)^2$", "b": "$6x(x^2 + 1)^2$",
                 "c": "$6x(x^2 + 1)^3$", "d": "$(2x)^3$"},
     "correct": "b", "explication": r"En développant $(x^2+1)^3 = x^6+3x^4+3x^2+1$ (ou par la règle du produit) : $f'(x) = 6x^5+12x^3+6x = 6x(x^2+1)^2$. L'option a) oublie le facteur $2x$, l'option c) oublie d'abaisser l'exposant."},
    {"q": r"Soit $f(x) = \dfrac{x}{x + 1}$. Alors $f'(x) =$ :",
     "options": {"a": r"$\dfrac{1}{(x + 1)^2}$", "b": r"$\dfrac{1}{x + 1}$",
                 "c": r"$\dfrac{x}{(x + 1)^2}$", "d": r"$\dfrac{-1}{(x + 1)^2}$"},
     "correct": "a", "explication": r"Formule quotient : $\dfrac{1 \times (x+1) - x \times 1}{(x+1)^2} = \dfrac{1}{(x+1)^2}$."},
    {"q": r"Si $f'(2) = 0$, alors :",
     "options": {"a": r"$f$ admet nécessairement un extremum en $2$",
                 "b": r"$f$ admet un extremum en $2$ uniquement si $f'$ change de signe en $2$",
                 "c": r"$f$ est constante au voisinage de $2$", "d": r"$f(2) = 0$"},
     "correct": "b", "explication": r"$f'(a) = 0$ est nécessaire mais pas suffisant pour un extremum (ex : $f(x) = x^3$ en 0)."},
    {"q": r"La dérivée de $f(x) = (2x - 1)^3$ est :",
     "options": {"a": r"$3(2x - 1)^2$", "b": r"$6(2x - 1)^2$", "c": r"$2(2x - 1)^2$", "d": r"$6(2x - 1)^3$"},
     "correct": "b", "explication": r"Composée affine $g(ax+b)$ : $f'(x) = a \cdot g'(ax+b) = 2 \times 3(2x-1)^2 = 6(2x-1)^2$."},
]

quiz_interactif(questions_C3, titre="C3 — Dérivation : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Confondre $f$ et $f'$** : $f'(a)$ est un **nombre** (la pente), $f(a)$ est aussi un nombre (la hauteur). Ne pas confondre dans l'équation de la tangente : $y = f'(a)(x-a) + f(a)$.
2. **Dérivée d'une constante** : $(5)' = 0$, pas $5$ ! Toute constante a une dérivée nulle.
3. **Dérivée d'un quotient — ordre du numérateur** : c'est **$u'v - uv'$** (toujours dans cet ordre), pas $uv' - u'v$.
4. **Oubli du facteur $a$ dans $(g(ax+b))'$** : la dérivée est $a \cdot g'(ax+b)$. Ex. : $\big((3x-2)^4\big)' = 3 \times 4(3x-2)^3$, pas $4(3x-2)^3$.
5. **Dérivée de $1/x$** : c'est $-1/x^2$, **avec le signe moins**. Erreur très fréquente.
6. **Tangente horizontale ≠ extremum systématique** : si $f'(a) = 0$, il faut vérifier le **changement de signe** de $f'$ autour de $a$. Sinon il n'y a pas d'extremum (ex. $x^3$ en $0$ : tangente horizontale mais $f$ reste croissante).
7. **Domaine de définition de $f$ et de $f'$** : ils peuvent différer (ex. $f(x) = \sqrt{x}$ définie sur $[0, +\infty[$ mais $f'$ seulement sur $]0, +\infty[$).
8. **Oubli de simplifier** : après calcul, toujours essayer de factoriser $f'(x)$ (notamment pour l'étude de signe). Ex. : factoriser par $(x+1)$ ou un terme commun.
9. **Notation $f'(a)$ vs $f'(x)$** : $f'(a)$ est un nombre (évaluation), $f'(x)$ est une fonction. Bien distinguer.

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Calculer un taux d'accroissement entre deux points",
    "Connaître par cœur les dérivées des fonctions usuelles (x^n, sqrt(x), 1/x, e^x)",
    "Calculer la dérivée d'une somme, d'un produit, d'un quotient",
    "Calculer la dérivée d'une composée affine g(ax+b) (ex. (3x-2)^4)",
    "Déterminer l'équation de la tangente en un point : y = f'(a)(x-a) + f(a)",
    "Déterminer les abscisses des points où la tangente est horizontale (f'(x) = 0)",
    "Vérifier si une droite donnée est tangente à une courbe",
    "Interpréter f'(a) dans un contexte (vitesse, optimisation, bénéfice marginal)",
    "Étudier les variations d'une fonction grâce au signe de f'",
], titre="C3 — Dérivation : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : **C4 — Étude de fonctions** (qui réutilise toute la dérivation).*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C3_derivation.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
