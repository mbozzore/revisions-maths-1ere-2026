#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C5_exponentielle.ipynb à partir de sources/C5_exponentielle_revision.md.

Suit EXACTEMENT le gabarit build_C1.py. Conventions :
  - md(texte)            : cellule Markdown (LaTeX autorisé, $...$ et $$...$$)
  - code(src)            : cellule de code visible (scaffold « À COMPLÉTER »
                           ou visualisation) — DOIT s'exécuter sans erreur
  - code(src, hide=True) : cellule de code repliée (vérification complète)

Règles de fidélité : les énoncés, valeurs et solutions sont recopiés
fidèlement depuis le .md source ; aucun exercice inventé. Les cellules
« À COMPLÉTER » laissent les lignes-réponses en commentaire pour que le
notebook s'exécute proprement de bout en bout (test nbconvert).

Niveau 1ère : pas de ln, pas d'intégrale, pas de notation "lim" (on écrit
« tend vers »). On utilise numpy.exp pour les vérifications numériques.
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
md(r"""# 📐 C5 — Fonction exponentielle
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Connaître la définition de $\exp$ : seule fonction dérivable telle que $f' = f$ et $f(0) = 1$.
- Maîtriser les propriétés algébriques : $e^{a+b} = e^a \cdot e^b$, $e^{-a} = \dfrac{1}{e^a}$, $(e^a)^n = e^{na}$.
- Dériver une fonction de la forme $A \cdot e^{kx}$ ou $e^{u(x)}$ (produit, quotient).
- Résoudre une équation ou inéquation exponentielle par injectivité / croissance stricte.
- Étudier les variations d'une fonction faisant intervenir l'exponentielle.
- Reconnaître une croissance / décroissance exponentielle dans un problème modélisé.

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
| Définition | $\exp$ : unique fonction dérivable avec $f' = f$ et $f(0) = 1$ |
| Notation / nombre $e$ | $\exp(x) = e^x$, avec $e = \exp(1) \approx 2{,}718$ |
| Valeurs particulières | $e^0 = 1$, $e^1 = e$, $e^{-1} = \dfrac{1}{e}$ |
| Dérivée | $(e^x)' = e^x$ |
| Signe | $e^x > 0$ pour tout $x \in \mathbb{R}$ |
| Produit | $e^{a+b} = e^a \cdot e^b$ |
| Inverse | $e^{-a} = \dfrac{1}{e^a}$ |
| Quotient | $e^{a-b} = \dfrac{e^a}{e^b}$ |
| Puissance | $(e^a)^n = e^{na}$ |
| Dérivée composée | $(e^u)' = u' \cdot e^u$, en particulier $(e^{ax+b})' = a\,e^{ax+b}$ |
| Variations | $\exp$ strictement croissante sur $\mathbb{R}$ |
| Comportement | $e^x$ tend vers $+\infty$ quand $x \to +\infty$ ; vers $0$ quand $x \to -\infty$ |
| Injectivité | $e^a = e^b \iff a = b$ ; $e^a < e^b \iff a < b$ |

</div>
""")

# ---------------------------------------------------------------------------
# 2. SETUP  (recopié de build_C1.py)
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
md(r"""## 📊 Visualiser la fonction exponentielle

Trois graphiques pour ancrer l'intuition : d'abord la **famille** $e^x$, $e^{2x}$,
$e^{-x}$ (toutes passent par le point $(0,\,1)$), puis la **comparaison** entre la
croissance exponentielle et la croissance polynomiale (l'exponentielle finit
toujours par l'emporter), enfin un **modèle de décroissance radioactive** interactif.""")

# --- Viz 1 : famille e^x, e^(2x), e^(-x), point commun (0,1) ---
code(r"""# Tracé de e^x, e^(2x), e^(-x) sur [-2, 2] : toutes passent par (0, 1)
x = np.linspace(-2, 2, 400)          # 400 points pour une courbe lisse

plt.figure()
plt.plot(x, np.exp(x),    color=BLEU,   lw=2, label=r"$e^{x}$")
plt.plot(x, np.exp(2*x),  color=ORANGE, lw=2, label=r"$e^{2x}$ (croît plus vite)")
plt.plot(x, np.exp(-x),   color=VERT,   lw=2, label=r"$e^{-x}$ (décroissante)")

# Mise en évidence du point commun (0, 1) : toutes les courbes y passent car e^0 = 1
plt.scatter([0], [1], color=ROUGE, s=90, zorder=5)
plt.annotate("point commun (0, 1)", xy=(0, 1), xytext=(0.4, 2.5),
             arrowprops=dict(arrowstyle="->", color=ROUGE), color=ROUGE)

plt.axhline(0, color='gray', lw=0.8)   # l'axe des abscisses : e^x > 0 reste au-dessus
plt.title(r"La famille $e^{x}$, $e^{2x}$, $e^{-x}$ — toutes passent par $(0,\,1)$")
plt.xlabel("x"); plt.ylabel("valeur"); plt.ylim(-0.5, 8); plt.legend()
plt.show()""")

# --- Viz 2 : exponentielle vs polynomiale ---
code(r"""# Comparaison croissance exponentielle vs polynomiale sur [0, 5]
# Visuel impactant : e^x finit par dépasser x^2 et x^3 (l'exponentielle l'emporte)
x = np.linspace(0, 5, 400)

plt.figure()
plt.plot(x, np.exp(x), color=ROUGE,  lw=2.5, label=r"$e^{x}$ (exponentielle)")
plt.plot(x, x**2,      color=BLEU,   lw=2,   label=r"$x^{2}$ (polynomiale)")
plt.plot(x, x**3,      color=ORANGE, lw=2,   label=r"$x^{3}$ (polynomiale)")
plt.title("L'exponentielle finit toujours par l'emporter sur les polynômes")
plt.xlabel("x"); plt.ylabel("valeur"); plt.legend()
plt.show()

# Pour bien voir l'écart final : valeurs en x = 5
print(f"En x = 5 :  e^5 ≈ {np.exp(5):.1f}   |   5^2 = {5**2}   |   5^3 = {5**3}")
print("=> e^x dépasse nettement x^2 et x^3 : la croissance exponentielle domine.")""")

# --- Viz 3 : décroissance radioactive interactive ---
md(r"""#### 🎚️ Modèle de décroissance radioactive $N(t) = N_0 \cdot e^{-\lambda t}$
Déplace le curseur sur $\lambda$ (constante de désintégration) : plus $\lambda$ est
grand, plus la décroissance est rapide. Le trait horizontal marque la moitié $N_0/2$.""")

code(r"""def montre_radioactivite(lam=0.3):
    N0 = 100.0                       # quantité initiale de noyaux (en %)
    t = np.linspace(0, 20, 400)      # temps de 0 à 20 (unités arbitraires)
    N = N0 * np.exp(-lam * t)        # loi de décroissance N(t) = N0 * e^(-lambda t)

    plt.figure()
    plt.plot(t, N, color=BLEU, lw=2.5, label=fr"$N(t) = 100\,e^{{-{lam:.2f}\,t}}$")
    plt.axhline(N0 / 2, color=ROUGE, ls='--', label=r"moitié $N_0/2 = 50$")
    plt.scatter([0], [N0], color=VERT, s=70, zorder=5, label=r"$N(0) = N_0 = 100$")
    plt.title(f"Décroissance radioactive (λ = {lam:.2f}) : plus λ est grand, plus c'est rapide")
    plt.xlabel("temps t"); plt.ylabel("quantité N(t)")
    plt.ylim(0, 105); plt.legend()
    plt.show()

widgets.interact(
    montre_radioactivite,
    lam=widgets.FloatSlider(min=0.05, max=1.0, step=0.05, value=0.3, description="λ"),
);""")

# --- Vérification numérique des propriétés algébriques ---
md(r"""#### 🔢 Vérification numérique des propriétés algébriques
Les trois propriétés clés, testées avec `numpy.exp` pour plusieurs valeurs de $a$ et $b$.""")

code(r"""# Vérification numérique des propriétés : e^(a+b) = e^a * e^b,
#                                          e^(-a) = 1/e^a,
#                                          (e^a)^n = e^(n*a)
# On teste sur plusieurs couples (a, b) et plusieurs exposants n.
print("Propriété 1 :  e^(a+b) = e^a * e^b")
for a, b in [(1, 2), (0.5, -1), (3, -2)]:
    g = np.exp(a + b)               # membre de gauche
    d = np.exp(a) * np.exp(b)       # membre de droite
    print(f"  a={a:>4}, b={b:>4} -> e^(a+b)={g:10.5f}   e^a*e^b={d:10.5f}   égal ? {np.isclose(g, d)}")

print("\nPropriété 2 :  e^(-a) = 1 / e^a")
for a in [1, 2, 0.5, -3]:
    g = np.exp(-a)
    d = 1 / np.exp(a)
    print(f"  a={a:>4}      -> e^(-a)={g:10.5f}    1/e^a={d:10.5f}    égal ? {np.isclose(g, d)}")

print("\nPropriété 3 :  (e^a)^n = e^(n*a)")
for a, n in [(1, 3), (2, 2), (0.5, 4)]:
    g = np.exp(a) ** n
    d = np.exp(n * a)
    print(f"  a={a:>4}, n={n:>4} -> (e^a)^n={g:10.5f}   e^(n*a)={d:10.5f}   égal ? {np.isclose(g, d)}")""")

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Que vaut $e^0$ ? $e^1$ ? $e^{-1}$ ?</summary>

- $e^0 = 1$
- $e^1 = e \approx 2{,}718$
- $e^{-1} = \dfrac{1}{e}$

</details>

<details><summary><b>Flashcard 2</b> — Quelle est la dérivée de $e^x$ ?</summary>

$$(e^x)' = e^x$$
La fonction exponentielle est **sa propre dérivée**.

</details>

<details><summary><b>Flashcard 3</b> — Quelle est la dérivée de $e^{3x+1}$ ?</summary>

$$(e^{3x+1})' = 3 \, e^{3x+1}$$
On applique $(e^u)' = u' \cdot e^u$ avec $u = 3x + 1$, donc $u' = 3$.

</details>

<details><summary><b>Flashcard 4</b> — Quel est le signe de $e^x$ pour tout $x$ ?</summary>

$e^x > 0$ pour **tout** réel $x$ : la fonction exponentielle est strictement positive.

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
md(r"""### Exercice 1 — Simplifications algébriques ★
**Thème** : Application des propriétés

Simplifier les expressions suivantes (les écrire sous la forme $e^a$ avec $a$ le plus simple possible) :
1. $e^3 \cdot e^{-1}$
2. $\dfrac{e^5}{e^2}$
3. $(e^2)^3$
4. $\dfrac{e^{2x}}{e^{-x}}$
5. $e^x \cdot e^{x+1} \cdot e^{-2x}$""")

code(r"""# À toi de jouer — additionne / soustrais les EXPOSANTS (à la main d'abord).
# Rappels : e^a * e^b = e^(a+b)  ;  e^a / e^b = e^(a-b)  ;  (e^a)^n = e^(n*a)
#
# À COMPLÉTER (donne l'exposant final de chaque expression) :
# 1.  3 + (-1)            = ...   -> e^2
# 2.  5 - 2              = ...   -> e^3
# 3.  2 * 3              = ...   -> e^6
# 4.  2x - (-x)          = ...   -> e^(3x)
# 5.  x + (x+1) + (-2x)  = ...   -> e^1 = e

print("Travaille les exposants à la main, puis vérifie avec la cellule repliée.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $e^3 \cdot e^{-1} = e^{3 + (-1)} = e^2$.

**2.** $\dfrac{e^5}{e^2} = e^{5 - 2} = e^3$.

**3.** $(e^2)^3 = e^{2 \times 3} = e^6$.

**4.** $\dfrac{e^{2x}}{e^{-x}} = e^{2x - (-x)} = e^{3x}$.

**5.** $e^x \cdot e^{x+1} \cdot e^{-2x} = e^{x + x + 1 - 2x} = e^1 = e$.

</details>""")

code(r"""# 🔎 Vérification (exposants numériques + test sur l'expression en x)
print("1. e^3 * e^-1   exposant =", 3 + (-1), " -> e^2")
print("2. e^5 / e^2    exposant =", 5 - 2,    " -> e^3")
print("3. (e^2)^3      exposant =", 2 * 3,    " -> e^6")

# Pour 4 et 5, on teste l'égalité numériquement avec une valeur de x au choix
x = 0.7
print(f"4. e^(2x)/e^(-x) = {np.exp(2*x)/np.exp(-x):.5f}   vs e^(3x) = {np.exp(3*x):.5f}",
      "-> égal ?", np.isclose(np.exp(2*x)/np.exp(-x), np.exp(3*x)))
print(f"5. e^x*e^(x+1)*e^(-2x) = {np.exp(x)*np.exp(x+1)*np.exp(-2*x):.5f}   vs e = {np.e:.5f}",
      "-> égal ?", np.isclose(np.exp(x)*np.exp(x+1)*np.exp(-2*x), np.e))""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Évaluation à partir de $e$ ★
**Thème** : Exprimer des nombres en fonction de $e$

Sachant que $e \approx 2{,}718$, exprimer les valeurs suivantes en fonction de $e$ (sans valeur numérique) :
1. $e^4$
2. $\dfrac{1}{e^3}$
3. $e \cdot e^{-2}$
4. $\dfrac{e^7}{e^4 \cdot e^2}$
5. $(e^{1/2})^2$""")

code(r"""# À COMPLÉTER — exprime chaque résultat sous la forme e^(exposant simple).
# Rappel : e = e^1 (l'exposant 1 est sous-entendu).
# 1.  e^4                       -> déjà simple
# 2.  1/e^3 = e^(-3)
# 3.  e * e^-2 = e^(1 + (-2))   -> e^(-1)
# 4.  e^7 / (e^4 * e^2) = e^(7 - 6)  -> e^1 = e
# 5.  (e^(1/2))^2 = e^((1/2)*2)      -> e^1 = e

print("Donne chaque réponse sous forme e^(...) ; vérifie ensuite.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $e^4$ (déjà sous cette forme).

**2.** $\dfrac{1}{e^3} = e^{-3}$.

**3.** $e \cdot e^{-2} = e^{1 - 2} = e^{-1} = \dfrac{1}{e}$.

**4.** $\dfrac{e^7}{e^4 \cdot e^2} = \dfrac{e^7}{e^6} = e^{7 - 6} = e$.

**5.** $(e^{1/2})^2 = e^{(1/2) \times 2} = e^1 = e$.

</details>""")

code(r"""# 🔎 Vérification numérique
print(f"1. e^4            = {np.exp(4):.5f}")
print(f"2. 1/e^3 = e^-3   : {1/np.exp(3):.5f} vs {np.exp(-3):.5f} -> {np.isclose(1/np.exp(3), np.exp(-3))}")
print(f"3. e*e^-2 = e^-1  : {np.e*np.exp(-2):.5f} vs {np.exp(-1):.5f} -> {np.isclose(np.e*np.exp(-2), np.exp(-1))}")
print(f"4. e^7/(e^4*e^2)=e: {np.exp(7)/(np.exp(4)*np.exp(2)):.5f} vs {np.e:.5f} -> {np.isclose(np.exp(7)/(np.exp(4)*np.exp(2)), np.e)}")
print(f"5. (e^0.5)^2 = e  : {(np.exp(0.5))**2:.5f} vs {np.e:.5f} -> {np.isclose((np.exp(0.5))**2, np.e)}")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Dérivées simples ★
**Thème** : Dériver $e^{ax+b}$

Calculer la dérivée des fonctions suivantes :
1. $f(x) = e^{3x}$
2. $g(x) = e^{-2x + 1}$
3. $h(x) = 4 e^{x/2}$
4. $k(x) = e^x + e^{-x}$""")

code(r"""# À COMPLÉTER — règle clé : (e^(ax+b))' = a * e^(ax+b). On multiplie par le coeff de x.
# 1. f' = 3 * e^(3x)
# 2. g' = -2 * e^(-2x+1)
# 3. h' = 4 * (1/2) * e^(x/2) = 2 * e^(x/2)
# 4. k' = e^x + (-1)*e^(-x) = e^x - e^(-x)

print("Dérive à la main (multiplie par le coefficient de x), puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f'(x) = 3 e^{3x}$.

**2.** $g'(x) = -2 \cdot e^{-2x + 1}$.

**3.** $h'(x) = 4 \times \dfrac{1}{2} \cdot e^{x/2} = 2 e^{x/2}$.

**4.** $k'(x) = e^x + (-1) e^{-x} = e^x - e^{-x}$.

</details>""")

code(r"""# 🔎 Vérification : dérivée approchée (taux d'accroissement) comparée à la formule
def derivee_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)   # dérivée centrée, très précise

x = 0.4
tests = [
    ("f(x)=e^(3x)",        lambda t: np.exp(3*t),          lambda t: 3*np.exp(3*t)),
    ("g(x)=e^(-2x+1)",     lambda t: np.exp(-2*t+1),       lambda t: -2*np.exp(-2*t+1)),
    ("h(x)=4 e^(x/2)",     lambda t: 4*np.exp(t/2),        lambda t: 2*np.exp(t/2)),
    ("k(x)=e^x+e^(-x)",    lambda t: np.exp(t)+np.exp(-t), lambda t: np.exp(t)-np.exp(-t)),
]
for nom, f, fp in tests:
    print(f"{nom:18s} f'_formule={fp(x):9.5f}   f'_numérique={derivee_num(f, x):9.5f}   ok ? {np.isclose(fp(x), derivee_num(f, x))}")""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Dérivée d'un produit avec exp ★★
**Thème** : Formule $(uv)'$ avec exponentielle

Calculer la dérivée des fonctions suivantes :
1. $f(x) = x \cdot e^x$
2. $g(x) = (x + 1) e^{-x}$
3. $h(x) = x^2 e^{2x}$ (factoriser le résultat)""")

code(r"""# À COMPLÉTER — formule du produit : (u*v)' = u'*v + u*v'.
# 1. u=x, v=e^x      : f' = 1*e^x + x*e^x = (1+x) e^x
# 2. u=x+1, v=e^-x   : g' = 1*e^-x + (x+1)*(-e^-x) = -x e^-x
# 3. u=x^2, v=e^(2x) : h' = 2x*e^(2x) + x^2*2 e^(2x) = 2x(1+x) e^(2x)

print("Pose u, v, u', v' puis applique (uv)' = u'v + uv'. Vérifie ensuite.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = x \cdot e^x$. $u = x$, $v = e^x$, $u' = 1$, $v' = e^x$.
$$f'(x) = 1 \cdot e^x + x \cdot e^x = e^x(1 + x) = (1 + x) e^x$$

**2.** $g(x) = (x + 1) e^{-x}$. $u = x + 1$, $v = e^{-x}$, $u' = 1$, $v' = -e^{-x}$.
$$g'(x) = e^{-x} + (x + 1)(-e^{-x}) = e^{-x}(1 - x - 1) = -x e^{-x}$$

**3.** $h(x) = x^2 e^{2x}$. $u = x^2$, $v = e^{2x}$, $u' = 2x$, $v' = 2 e^{2x}$.
$$h'(x) = 2x e^{2x} + x^2 \cdot 2 e^{2x} = 2x e^{2x}(1 + x) = 2x(1 + x) e^{2x}$$

</details>""")

code(r"""# 🔎 Vérification : dérivée numérique vs formule factorisée
def derivee_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

x = 0.6
tests = [
    ("f=x e^x",        lambda t: t*np.exp(t),         lambda t: (1+t)*np.exp(t)),
    ("g=(x+1) e^-x",   lambda t: (t+1)*np.exp(-t),    lambda t: -t*np.exp(-t)),
    ("h=x^2 e^(2x)",   lambda t: t**2*np.exp(2*t),    lambda t: 2*t*(1+t)*np.exp(2*t)),
]
for nom, f, fp in tests:
    print(f"{nom:16s} f'_formule={fp(x):10.5f}   f'_numérique={derivee_num(f, x):10.5f}   ok ? {np.isclose(fp(x), derivee_num(f, x))}")""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Dérivée d'un quotient avec exp ★★
**Thème** : Formule $(u/v)'$ avec exponentielle

Calculer la dérivée des fonctions suivantes :
1. $f(x) = \dfrac{e^x}{x}$ pour $x \neq 0$
2. $g(x) = \dfrac{e^x - 1}{e^x + 1}$ pour $x \in \mathbb{R}$""")

code(r"""# À COMPLÉTER — formule du quotient : (u/v)' = (u'*v - u*v') / v^2.
# 1. u=e^x, v=x        : f' = (e^x * x - e^x * 1) / x^2 = e^x(x-1)/x^2
# 2. u=e^x-1, v=e^x+1  : g' = (e^x(e^x+1) - (e^x-1)e^x) / (e^x+1)^2 = 2 e^x / (e^x+1)^2

print("Applique (u/v)' = (u'v - uv')/v^2, puis simplifie. Vérifie ensuite.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $f(x) = \dfrac{e^x}{x}$. $u = e^x$, $v = x$, $u' = e^x$, $v' = 1$.
$$f'(x) = \dfrac{e^x \cdot x - e^x \cdot 1}{x^2} = \dfrac{e^x(x - 1)}{x^2}$$

**2.** $g(x) = \dfrac{e^x - 1}{e^x + 1}$. $u = e^x - 1$, $v = e^x + 1$, $u' = e^x$, $v' = e^x$.
$$g'(x) = \dfrac{e^x(e^x + 1) - (e^x - 1) e^x}{(e^x + 1)^2} = \dfrac{e^x[(e^x + 1) - (e^x - 1)]}{(e^x + 1)^2} = \dfrac{e^x \cdot 2}{(e^x + 1)^2} = \dfrac{2 e^x}{(e^x + 1)^2}$$

</details>""")

code(r"""# 🔎 Vérification : dérivée numérique vs formule simplifiée
def derivee_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

x = 1.3
f  = lambda t: np.exp(t) / t
fp = lambda t: np.exp(t) * (t - 1) / t**2
g  = lambda t: (np.exp(t) - 1) / (np.exp(t) + 1)
gp = lambda t: 2 * np.exp(t) / (np.exp(t) + 1)**2
print(f"1. f=e^x/x          f'_formule={fp(x):10.5f}   f'_numérique={derivee_num(f, x):10.5f}   ok ? {np.isclose(fp(x), derivee_num(f, x))}")
print(f"2. g=(e^x-1)/(e^x+1) f'_formule={gp(x):10.5f}   f'_numérique={derivee_num(g, x):10.5f}   ok ? {np.isclose(gp(x), derivee_num(g, x))}")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Équations exponentielles ★★
**Thème** : Utiliser l'injectivité

Résoudre dans $\mathbb{R}$ :
1. $e^{2x - 1} = e^{x + 3}$
2. $e^{x^2} = e^{4}$
3. $e^x \cdot e^{2x - 3} = 1$ (utiliser $e^0 = 1$)
4. $\dfrac{e^{2x}}{e^{x+1}} = e$""")

code(r"""# À COMPLÉTER — injectivité : e^A = e^B  <=>  A = B (pas besoin de logarithme en 1ère !).
# 1. 2x-1 = x+3  =>  x = ...
# 2. x^2 = 4     =>  x = ...  (deux solutions !)
# 3. e^x * e^(2x-3) = e^(3x-3) = e^0  =>  3x-3 = 0  =>  x = ...
# 4. e^(2x)/e^(x+1) = e^(x-1) = e^1   =>  x-1 = 1   =>  x = ...

print("Ramène-toi à e^A = e^B puis identifie les exposants. Vérifie ensuite.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $e^{2x - 1} = e^{x + 3} \iff 2x - 1 = x + 3 \iff x = 4$. **Solution : $\{4\}$**.

**2.** $e^{x^2} = e^4 \iff x^2 = 4 \iff x = 2$ ou $x = -2$. **Solution : $\{-2, 2\}$**.

**3.** $e^x \cdot e^{2x - 3} = 1 \iff e^{3x - 3} = e^0 \iff 3x - 3 = 0 \iff x = 1$. **Solution : $\{1\}$**.

**4.** $\dfrac{e^{2x}}{e^{x+1}} = e \iff e^{2x - x - 1} = e^1 \iff e^{x - 1} = e^1 \iff x - 1 = 1 \iff x = 2$. **Solution : $\{2\}$**.

</details>""")

code(r"""# 🔎 Vérification : on injecte les solutions et on vérifie l'égalité
print("1. x=4   : e^(2*4-1)  =", round(np.exp(2*4-1), 4),  " | e^(4+3) =", round(np.exp(4+3), 4),
      "-> égal ?", np.isclose(np.exp(2*4-1), np.exp(4+3)))
for x in (2, -2):
    print(f"2. x={x:>2}  : e^(x^2)    =", round(np.exp(x**2), 4), " | e^4 =", round(np.exp(4), 4),
          "-> égal ?", np.isclose(np.exp(x**2), np.exp(4)))
x = 1
print("3. x=1   : e^x*e^(2x-3)=", round(np.exp(x)*np.exp(2*x-3), 4), " | 1 =", 1,
      "-> égal ?", np.isclose(np.exp(x)*np.exp(2*x-3), 1))
x = 2
print("4. x=2   : e^(2x)/e^(x+1)=", round(np.exp(2*x)/np.exp(x+1), 4), " | e =", round(np.e, 4),
      "-> égal ?", np.isclose(np.exp(2*x)/np.exp(x+1), np.e))""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Inéquations exponentielles ★★★
**Thème** : Croissance stricte

Résoudre dans $\mathbb{R}$ :
1. $e^{3x - 2} > e^{x + 4}$
2. $e^{x^2} \leq e^{2x + 3}$
3. $e^{-x} > 1$ (utiliser $1 = e^0$)
4. $e^{2x} \geq e^{-x}$""")

code(r"""# À COMPLÉTER — exp STRICTEMENT croissante : e^A > e^B <=> A > B (le sens est CONSERVÉ).
# 1. 3x-2 > x+4   =>  2x > 6   =>  x > ...
# 2. x^2 <= 2x+3  =>  x^2 - 2x - 3 <= 0  (trinôme : Delta=16, racines -1 et 3)  =>  x dans [...]
# 3. e^-x > e^0   =>  -x > 0   =>  x < ...
# 4. 2x >= -x     =>  3x >= 0  =>  x >= ...

print("Comme exp est croissante, garde le sens de l'inégalité sur les exposants. Vérifie ensuite.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $e^{3x - 2} > e^{x + 4}$. Comme $\exp$ est strictement croissante : $3x - 2 > x + 4 \iff 2x > 6 \iff x > 3$. **Solution : $]3, +\infty[$**.

**2.** $e^{x^2} \leq e^{2x + 3} \iff x^2 \leq 2x + 3 \iff x^2 - 2x - 3 \leq 0$. $\Delta = 4 + 12 = 16$, racines $-1$ et $3$. Trinôme positif à l'extérieur, négatif entre les racines. **Solution : $[-1, 3]$**.

**3.** $e^{-x} > 1 = e^0 \iff -x > 0 \iff x < 0$. **Solution : $]-\infty, 0[$**.

**4.** $e^{2x} \geq e^{-x} \iff 2x \geq -x \iff 3x \geq 0 \iff x \geq 0$. **Solution : $[0, +\infty[$**.

</details>""")

code(r"""# 🔎 Vérification : on teste un point DANS la solution et un point HORS de la solution
print("1. solution x > 3   : test x=4 ->", np.exp(3*4-2) > np.exp(4+4),
      "(attendu True) ; test x=2 ->", np.exp(3*2-2) > np.exp(2+4), "(attendu False)")
print("2. solution [-1, 3] : test x=0 ->", np.exp(0**2) <= np.exp(2*0+3),
      "(attendu True) ; test x=5 ->", np.exp(5**2) <= np.exp(2*5+3), "(attendu False)")
print("3. solution x < 0   : test x=-1 ->", np.exp(-(-1)) > 1,
      "(attendu True) ; test x=1 ->", np.exp(-(1)) > 1, "(attendu False)")
print("4. solution x >= 0  : test x=0 ->", np.exp(2*0) >= np.exp(-0),
      "(attendu True) ; test x=-1 ->", np.exp(2*(-1)) >= np.exp(-(-1)), "(attendu False)")""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Étude de variations ★★★
**Thème** : Tableau de variations

Soit $f(x) = (x - 2) e^x$ définie sur $\mathbb{R}$.

1. Calculer $f'(x)$ et factoriser le résultat.
2. Étudier le signe de $f'(x)$ (rappel : $e^x > 0$).
3. Dresser le tableau de variations de $f$ sur $\mathbb{R}$.
4. En déduire le minimum de $f$ et la valeur où il est atteint.""")

code(r"""# À COMPLÉTER — produit u=x-2, v=e^x.
# 1. f' = u'v + uv' = 1*e^x + (x-2)*e^x = e^x(1 + x - 2) = (x-1) e^x
# 2. e^x > 0 toujours => signe de f' = signe de (x-1)
#    f' < 0 si x < 1 ; f' = 0 si x = 1 ; f' > 0 si x > 1
# 3/4. minimum en x=1 : f(1) = (1-2)*e^1 = -e

print("Factorise f'(x), étudie le signe via (x-1), conclus sur le minimum. Vérifie ensuite.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $u = x - 2$, $v = e^x$, $u' = 1$, $v' = e^x$.
$$f'(x) = e^x + (x - 2) e^x = e^x(1 + x - 2) = (x - 1) e^x$$

**2.** $e^x > 0$ toujours, donc le signe de $f'(x)$ est celui de $(x - 1)$.
- $f'(x) < 0$ pour $x < 1$
- $f'(x) = 0$ pour $x = 1$
- $f'(x) > 0$ pour $x > 1$

**3.** Tableau de variations :

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|-----|-----------|---|-----|---|-----------|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | | ↘ | $-e$ | ↗ | |

Calcul de $f(1) = (1 - 2) e^1 = -e$.

**4.** Minimum global en $x = 1$, valant **$-e$** (environ $-2{,}72$).

</details>""")

code(r"""# 🔎 Vérification : f', son signe, et le minimum trouvé numériquement
def derivee_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

f  = lambda t: (t - 2) * np.exp(t)
fp = lambda t: (t - 1) * np.exp(t)
# Contrôle de la formule de la dérivée
x = 0.5
print(f"f'(0.5) formule = {fp(x):.5f}  vs numérique = {derivee_num(f, x):.5f}  ok ? {np.isclose(fp(x), derivee_num(f, x))}")
# Le minimum doit être atteint en x = 1, valeur -e
xs = np.linspace(-5, 5, 100001)
i = np.argmin(f(xs))
print(f"Minimum numérique : x ≈ {xs[i]:.4f}  (attendu 1)   f(x) ≈ {f(xs[i]):.5f}  (attendu -e = {-np.e:.5f})")""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Modélisation : décroissance radioactive ★★★★
**Thème** : Application en physique

La quantité $N(t)$ de noyaux radioactifs dans un échantillon est modélisée par :
$$N(t) = N_0 \cdot e^{-\lambda t}$$
où $N_0$ est la quantité initiale, $\lambda > 0$ est une constante (en s⁻¹) et $t$ le temps (en s).

1. Calculer $N(0)$. Que représente cette valeur ?
2. Calculer $N'(t)$ et montrer que $N'(t) = -\lambda N(t)$. Interpréter physiquement (vitesse de désintégration).
3. La **demi-vie** $T$ est le temps au bout duquel la quantité a diminué de moitié : $N(T) = \dfrac{N_0}{2}$. Exprimer $e^{-\lambda T} = \dfrac{1}{2}$.
4. **Question piège** : montrer que $\lambda T$ ne dépend pas de $N_0$ (la demi-vie est intrinsèque au matériau, pas à la quantité initiale).""")

code(r"""# À COMPLÉTER — N(t) = N0 * e^(-lambda*t).
# 1. N(0) = N0 * e^0 = N0 * 1 = N0  (quantité initiale)
# 2. N'(t) = N0 * (-lambda) * e^(-lambda t) = -lambda * N(t)
# 3. N(T) = N0/2  =>  N0 e^(-lambda T) = N0/2  =>  e^(-lambda T) = 1/2  (on divise par N0)
# 4. dans e^(-lambda T) = 1/2, N0 a disparu => lambda*T ne dépend que du matériau

# Vérification numérique (illustrative) avec N0 et lambda choisis :
N0 = 1000.0
lam = 0.2
print("N(0) =", N0 * np.exp(-lam * 0), "= N0 ?", np.isclose(N0*np.exp(0), N0))""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $N(0) = N_0 \cdot e^0 = N_0 \cdot 1 = N_0$. **C'est la quantité initiale de noyaux**.

**2.** $N'(t) = N_0 \cdot (-\lambda) \cdot e^{-\lambda t} = -\lambda \cdot N_0 e^{-\lambda t} = -\lambda N(t)$.

Interprétation : la vitesse de désintégration ($N'$ est négative car la quantité diminue) est proportionnelle au nombre de noyaux présents. C'est la loi de désintégration radioactive.

**3.** $N(T) = \dfrac{N_0}{2} \iff N_0 e^{-\lambda T} = \dfrac{N_0}{2} \iff e^{-\lambda T} = \dfrac{1}{2}$.

**4.** L'équation $e^{-\lambda T} = \dfrac{1}{2}$ ne contient plus $N_0$. Donc $\lambda T$ est une constante qui ne dépend que de la nature du matériau (via $\lambda$), pas de la quantité initiale.

(On verrait en Terminale que $-\lambda T = \ln(1/2) = -\ln 2$, donc $T = \dfrac{\ln 2}{\lambda}$.)

</details>""")

code(r"""# 🔎 Vérification : N'(t) = -lambda N(t) et la demi-vie ne dépend pas de N0
def derivee_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

lam = 0.2
N = lambda N0: (lambda t: N0 * np.exp(-lam * t))   # fabrique N(t) pour un N0 donné

# 1 et 2 : N(0) = N0 et N'(t) = -lambda N(t)
N0 = 1000.0
f = N(N0)
t = 3.0
print(f"N(0) = {f(0):.1f} (= N0 = {N0})")
print(f"N'(3) numérique = {derivee_num(f, t):.5f}   -lambda*N(3) = {-lam*f(t):.5f}   ok ? {np.isclose(derivee_num(f, t), -lam*f(t))}")

# 4 : la demi-vie T (où N(T) = N0/2) est la MÊME quelle que soit N0
def demi_vie(N0):
    ts = np.linspace(0, 50, 500001)
    vals = N0 * np.exp(-lam * ts)
    return ts[np.argmin(np.abs(vals - N0/2))]
print("Demi-vie pour N0=1000 :", round(demi_vie(1000), 3),
      "| pour N0=50 :", round(demi_vie(50), 3), "-> identique (indépendante de N0)")""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Étude complète

Soit $f(x) = (x^2 - 1) e^{-x}$ définie sur $\mathbb{R}$.

**Partie A — Dérivation**

1. Calculer $f'(x)$ et factoriser le résultat sous la forme $e^{-x} \cdot Q(x)$ où $Q$ est un polynôme du second degré.
2. Vérifier que $Q(x) = -x^2 + 2x + 1$.

**Partie B — Variations**

3. Calculer le discriminant de $Q(x) = 0$. (Indication : $\Delta = 4 + 4 = 8$, $\sqrt{8} = 2\sqrt{2}$.)
4. Donner les racines $\alpha$ et $\beta$ de $Q$ (avec $\alpha < \beta$).
5. Étudier le signe de $Q(x)$ sur $\mathbb{R}$. En déduire le signe de $f'(x)$.
6. Dresser le tableau de variations de $f$ sur $\mathbb{R}$.

**Partie C — Tangente et points particuliers**

7. Déterminer l'équation de la tangente $T$ à $\mathcal{C}_f$ au point d'abscisse 0.
8. Vérifier que $f(1) = 0$ et $f(-1) = 0$. Interpréter graphiquement.""")

code(r"""# À COMPLÉTER — produit u=x^2-1, v=e^(-x), u'=2x, v'=-e^(-x).
# 1. f' = 2x e^(-x) + (x^2-1)(-e^(-x)) = e^(-x)[2x - (x^2-1)] = e^(-x)(-x^2 + 2x + 1)
# 2. donc Q(x) = -x^2 + 2x + 1
# 3. Delta = b^2 - 4ac = 2^2 - 4*(-1)*1 = 4 + 4 = 8 ; sqrt(8) = 2 sqrt(2)
# 4. racines x = (-b +/- sqrt(Delta)) / (2a) = (-2 +/- 2 sqrt2) / (-2) = 1 -/+ sqrt2
#    alpha = 1 - sqrt2 (~ -0.41) , beta = 1 + sqrt2 (~ 2.41)
# 7. f(0) = (0-1) e^0 = -1 ; f'(0) = e^0 (0 + 0 + 1) = 1  => T : y = 1*(x-0) + (-1) = x - 1
# 8. f(1) = (1-1) e^(-1) = 0 ; f(-1) = (1-1) e^1 = 0

print("Travaille les parties A à C à la main, puis exécute la vérification repliée.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $u = x^2 - 1$, $v = e^{-x}$, $u' = 2x$, $v' = -e^{-x}$.
$$f'(x) = 2x \cdot e^{-x} + (x^2 - 1)(-e^{-x}) = e^{-x}[2x - (x^2 - 1)] = e^{-x}(2x - x^2 + 1) = e^{-x}(-x^2 + 2x + 1)$$

**2.** Vérification : $Q(x) = -x^2 + 2x + 1$ ✓.

**Partie B**

**3.** $\Delta = 2^2 - 4 \times (-1) \times 1 = 4 + 4 = 8$. $\sqrt{8} = 2\sqrt{2}$.

**4.** Racines : $x = \dfrac{-2 \pm 2\sqrt{2}}{-2} = 1 \mp \sqrt{2}$.

(Attention au signe de $a = -1$ : on a $x = \dfrac{-b \pm \sqrt{\Delta}}{2a} = \dfrac{-2 \pm 2\sqrt{2}}{-2}$.)

Donc $\alpha = 1 - \sqrt{2}$ (≈ $-0{,}41$) et $\beta = 1 + \sqrt{2}$ (≈ $2{,}41$).

**5.** $a = -1 < 0$, donc $Q(x)$ est positif **entre** les racines, négatif à l'extérieur.

Comme $e^{-x} > 0$ toujours, le signe de $f'(x)$ est celui de $Q(x)$ :
- $f'(x) < 0$ pour $x < 1 - \sqrt{2}$ et $x > 1 + \sqrt{2}$
- $f'(x) > 0$ pour $1 - \sqrt{2} < x < 1 + \sqrt{2}$

**6.** Tableau de variations :

| $x$ | $-\infty$ | | $1 - \sqrt{2}$ | | $1 + \sqrt{2}$ | | $+\infty$ |
|-----|-----------|---|-----------------|---|-----------------|---|-----------|
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | | ↘ | min | ↗ | max | ↘ | |

**Partie C**

**7.** $f(0) = (0 - 1) e^0 = -1$. $f'(0) = e^0(0 + 0 + 1) = 1$.

$T : y = 1 \cdot (x - 0) + (-1) = x - 1$.

**8.** $f(1) = (1 - 1) e^{-1} = 0$ ✓. $f(-1) = (1 - 1) e^1 = 0$ ✓.

Interprétation : la courbe $\mathcal{C}_f$ coupe l'axe des abscisses en $x = 1$ et $x = -1$.

</details>""")

code(r"""# 🔎 Vérification : dérivée, Q, discriminant, racines, tangente et points
def derivee_num(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)

f  = lambda t: (t**2 - 1) * np.exp(-t)
Q  = lambda t: -t**2 + 2*t + 1
fp = lambda t: np.exp(-t) * Q(t)              # formule factorisée f'(x) = e^(-x) Q(x)

x = 0.3
print(f"A. f'(0.3) formule={fp(x):.5f}  numérique={derivee_num(f, x):.5f}  ok ? {np.isclose(fp(x), derivee_num(f, x))}")

a, b, c = -1, 2, 1
Delta = b**2 - 4*a*c
print(f"B. Delta = {Delta} (attendu 8) ; sqrt(8) = {np.sqrt(8):.5f} = 2*sqrt(2) = {2*np.sqrt(2):.5f}")
alpha = (-b + np.sqrt(Delta)) / (2*a)
beta  = (-b - np.sqrt(Delta)) / (2*a)
alpha, beta = sorted((alpha, beta))
print(f"   racines alpha={alpha:.4f} (~ 1-sqrt2={1-np.sqrt(2):.4f}) , beta={beta:.4f} (~ 1+sqrt2={1+np.sqrt(2):.4f})")

print(f"C. tangente en 0 : f(0)={f(0):.1f}, f'(0)={fp(0):.1f}  => T : y = x - 1")
print(f"   f(1) = {f(1):.5f} (attendu 0) ; f(-1) = {f(-1):.5f} (attendu 0)")""", hide=True)

# ---- Viz récapitulative Exercice 10 : courbe + tangente + racines ----
code(r"""# Synthèse graphique : f(x) = (x^2 - 1) e^(-x), sa tangente en 0 et ses racines
x = np.linspace(-2, 5, 500)
f = (x**2 - 1) * np.exp(-x)

plt.figure()
plt.plot(x, f, color=BLEU, lw=2.5, label=r"$f(x) = (x^2 - 1)\,e^{-x}$")
plt.plot(x, x - 1, color=ORANGE, ls='--', label=r"tangente en 0 : $y = x - 1$")
plt.axhline(0, color='gray', lw=0.8)
# Racines f(x) = 0 en x = -1 et x = 1
plt.scatter([-1, 1], [0, 0], color=ROUGE, s=70, zorder=5, label=r"racines $x = -1$ et $x = 1$")
plt.title("Exercice 10 : courbe, tangente en 0 et points où la courbe coupe l'axe")
plt.xlabel("x"); plt.ylabel("f(x)"); plt.ylim(-2, 4); plt.legend()
plt.show()""")

# ---------------------------------------------------------------------------
# 6. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C5 = [
    {"q": r"La valeur de $e^0$ est :",
     "options": {"a": "$0$", "b": "$1$", "c": "$e$", "d": "$\dfrac{1}{e}$"},
     "correct": "b", "explication": r"$e^0 = 1$ par définition."},
    {"q": r"L'expression $e^a \cdot e^b$ est égale à :",
     "options": {"a": "$e^{ab}$", "b": "$e^{a+b}$", "c": "$(e^a)^b$", "d": "$e^a + e^b$"},
     "correct": "b", "explication": r"Règle fondamentale $e^a \cdot e^b = e^{a+b}$."},
    {"q": r"La dérivée de $f(x) = e^x$ est :",
     "options": {"a": "$x \cdot e^{x-1}$", "b": "$e^x$", "c": "$\ln(x)$", "d": "$1$"},
     "correct": "b", "explication": r"La fonction exp est sa propre dérivée."},
    {"q": r"La dérivée de $f(x) = e^{3x}$ est :",
     "options": {"a": "$e^{3x}$", "b": "$3 \cdot e^{3x}$", "c": "$3x \cdot e^{3x-1}$", "d": "$e^{3}$"},
     "correct": "b", "explication": r"$(e^{u})' = u' \cdot e^u$ avec $u = 3x$, $u' = 3$."},
    {"q": r"Pour tout réel $x$, $e^x$ est :",
     "options": {"a": "toujours positif", "b": "toujours négatif",
                 "c": "positif si $x > 0$, négatif si $x < 0$", "d": "nul pour $x = 0$"},
     "correct": "a", "explication": r"$e^x > 0$ pour tout $x$ réel."},
    {"q": r"La limite de $e^x$ quand $x$ tend vers $-\infty$ est :",
     "options": {"a": "$-\infty$", "b": "$0$", "c": "$1$", "d": "$+\infty$"},
     "correct": "b", "explication": r"$e^x \to 0^+$ quand $x \to -\infty$."},
    {"q": r"La solution de l'équation $e^x = 1$ est :",
     "options": {"a": "$x = 0$", "b": "$x = 1$", "c": "$x = e$", "d": "il n'y a pas de solution"},
     "correct": "a", "explication": r"$e^x = 1 = e^0 \iff x = 0$ (par injectivité de exp)."},
    {"q": r"L'expression $e^{-x}$ est égale à :",
     "options": {"a": "$-e^x$", "b": "$\dfrac{1}{e^x}$", "c": "$1 - e^x$", "d": "$e^x - 1$"},
     "correct": "b", "explication": r"$e^{-x} = \dfrac{1}{e^x}$ par règles algébriques."},
    {"q": r"La fonction $f(x) = e^{-2x}$ est :",
     "options": {"a": "strictement croissante sur $\mathbb{R}$",
                 "b": "strictement décroissante sur $\mathbb{R}$",
                 "c": "constante", "d": "croissante puis décroissante"},
     "correct": "b", "explication": r"$f'(x) = -2 e^{-2x} < 0$ pour tout $x$."},
    {"q": r"Si $e^a = e^b$, alors :",
     "options": {"a": "$a + b = 0$", "b": "$a = b$", "c": "$a = -b$", "d": "$a \cdot b = 1$"},
     "correct": "b", "explication": r"exp est strictement croissante donc injective."},
]

quiz_interactif(questions_C5, titre="C5 — Exponentielle : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **$e^a + e^b \neq e^{a+b}$** : c'est le **produit** qui se transforme en somme d'exposants, pas la somme. Erreur ultra-classique.
2. **$e^{-x}$ vs $-e^x$** : ce sont des choses très différentes ! $e^{-x} = \dfrac{1}{e^x}$ (toujours positif), tandis que $-e^x$ est négatif.
3. **Dériver $e^u$ sans facteur $u'$** : la formule est $(e^u)' = u' \cdot e^u$, pas juste $e^u$. Sans le $u'$, on perd la chaîne.
4. **$e^x > 0$ toujours** : à utiliser pour simplifier les études de signe (factoriser par $e^x$ pour éliminer son influence).
5. **Confondre $e^x = 0$ : pas de solution** vs $e^x = 1 \iff x = 0$. L'équation $e^x = 0$ n'a **jamais** de solution.
6. **Inéquation et signe de $a$ dans $e^{ax}$** : si $a < 0$, $e^{ax}$ est décroissante. Bien réfléchir.
7. **Oubli de l'injectivité** : pour résoudre $e^{f(x)} = e^{g(x)}$, on a directement $f(x) = g(x)$ — pas besoin de "logarithme" en 1ère.
8. **Confusion $e$ et $\pi$** : $e \approx 2{,}718$, pas 3,14. Ne pas écrire des valeurs interchangeables.

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Connaître e^0 = 1, la dérivée (e^x)' = e^x et le signe e^x > 0",
    "Simplifier une expression avec exponentielles (propriétés algébriques)",
    "Dériver A * e^(kx) et e^(ax+b) (multiplier par le coefficient de x)",
    "Dériver un produit ou un quotient faisant intervenir l'exponentielle",
    "Résoudre une équation e^(f(x)) = e^(g(x)) par injectivité",
    "Résoudre une inéquation exponentielle en utilisant la croissance stricte",
    "Étudier les variations d'une fonction avec exp (factoriser par e^x > 0)",
    "Reconnaître une croissance / décroissance exponentielle dans un modèle",
], titre="C5 — Exponentielle : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : revoir **C3 — Dérivation** (prérequis) ou **C4 — Étude de fonctions**.*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C5_exponentielle.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
