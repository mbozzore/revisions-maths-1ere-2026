#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C6_trigonometrie.ipynb à partir de sources/C6_trigonometrie_revision.md.

Même gabarit que build_C1.py (chapitre de référence). Conventions :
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
md(r"""# 📐 C6 — Fonctions trigonométriques
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Placer un point sur le cercle trigonométrique et lire $\cos x$, $\sin x$.
- Connaître par cœur les valeurs remarquables et convertir degrés ↔ radians.
- Utiliser les symétries (angles associés) et l'identité $\cos^2 x + \sin^2 x = 1$.
- Résoudre $\cos x = a$ ou $\sin x = a$ sur un intervalle donné.
- Étudier les **variations** et la **périodicité** d'une fonction trigonométrique simple (à partir de la monotonie connue de $\cos$ et $\sin$) et **modéliser** un phénomène périodique.

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python servent
uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

# ---- Carte « Formules à connaître » (PARTIE 3 + valeurs remarquables) ----
md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Formules à connaître par cœur

| Formule | Expression |
|---|---|
| Identité fondamentale | $\cos^2 x + \sin^2 x = 1$ |
| Conversion radians | $180° = \pi$ rad ; $1° = \dfrac{\pi}{180}$ rad ; $1$ rad $= \dfrac{180°}{\pi}$ |
| Parité | $\cos(-x) = \cos x$ (paire) ; $\sin(-x) = -\sin x$ (impaire) |
| Périodicité | $\cos(x + 2\pi) = \cos x$ ; $\sin(x + 2\pi) = \sin x$ (période $2\pi$) |
| Symétries $\pi - x$ | $\cos(\pi - x) = -\cos x$ ; $\sin(\pi - x) = \sin x$ |
| Symétries $\pi + x$ | $\cos(\pi + x) = -\cos x$ ; $\sin(\pi + x) = -\sin x$ |
| Symétries $\tfrac{\pi}{2} - x$ | $\cos\left(\dfrac{\pi}{2} - x\right) = \sin x$ ; $\sin\left(\dfrac{\pi}{2} - x\right) = \cos x$ |
| Variations de $\cos$ | décroissante sur $[0, \pi]$, croissante sur $[\pi, 2\pi]$ |
| Période d'un modèle | $\cos(a\,t)$ et $\sin(a\,t)$ ont pour période $\dfrac{2\pi}{a}$ |
| Équation $\cos x = \cos a$ | $x = a + 2k\pi$ ou $x = -a + 2k\pi$ ($k \in \mathbb{Z}$) |
| Équation $\sin x = \sin a$ | $x = a + 2k\pi$ ou $x = \pi - a + 2k\pi$ ($k \in \mathbb{Z}$) |

### 🎯 Valeurs remarquables (par cœur)

| $x$ (rad) | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ | $\pi$ |
|---|---|---|---|---|---|---|
| $x$ (degrés) | $0°$ | $30°$ | $45°$ | $60°$ | $90°$ | $180°$ |
| $\cos x$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ | $-1$ |
| $\sin x$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ | $0$ |

**Astuce mnémo** : pour $\sin x$, la suite $0, \dfrac{1}{2}, \dfrac{\sqrt{2}}{2}, \dfrac{\sqrt{3}}{2}, 1$ se lit $\dfrac{\sqrt{0}}{2}, \dfrac{\sqrt{1}}{2}, \dfrac{\sqrt{2}}{2}, \dfrac{\sqrt{3}}{2}, \dfrac{\sqrt{4}}{2}$. Pour $\cos x$, c'est la suite inverse.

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
import sympy as sp                 # pour les valeurs EXACTES (√3/2, etc.)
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

# ---- Fonction valeur_remarquable(x) : cos/sin exacts via sympy ----
md(r"""### 🔧 Outil : valeurs exactes de $\cos$ et $\sin$

La fonction `valeur_remarquable(x)` renvoie $\cos x$ et $\sin x$ **sous forme exacte**
(par exemple $\dfrac{\sqrt{3}}{2}$, pas $0{,}866$). Elle s'appuie sur `sympy`,
qui sait simplifier les valeurs remarquables. On l'utilisera plus bas pour vérifier
nos calculs **à la main**.""")

code(r"""def valeur_remarquable(x):
    '''Renvoie (cos x, sin x) sous forme EXACTE (objets sympy) pour un x donné.

    x peut être un réel ou une expression sympy (ex. sp.pi/6, 2*sp.pi/3).
    sympy simplifie les valeurs remarquables : sp.cos(sp.pi/6) -> sqrt(3)/2.
    '''
    c = sp.simplify(sp.cos(x))
    s = sp.simplify(sp.sin(x))
    return c, s

def affiche_valeur(x, nom="x"):
    '''Affiche cos(x) et sin(x) en LaTeX (rendu MathJax) pour un x remarquable.'''
    c, s = valeur_remarquable(x)
    display(Markdown(
        f"Pour ${nom} = {sp.latex(x)}$ : "
        f"$\\\\cos({nom}) = {sp.latex(c)}$  et  "
        f"$\\\\sin({nom}) = {sp.latex(s)}$"
    ))

# Démonstration sur quelques angles remarquables
for x in [0, sp.pi/6, sp.pi/4, sp.pi/3, sp.pi/2, sp.pi]:
    affiche_valeur(x)""")

# ---------------------------------------------------------------------------
# 3. VISUALISATIONS D'INTRODUCTION
# ---------------------------------------------------------------------------
md(r"""## 📊 Visualiser la trigonométrie

Trois outils pour ancrer l'intuition : le **cercle trigonométrique interactif**
(point $M$, projections $\cos x$ et $\sin x$), les **courbes de $\cos$ et $\sin$**
avec les valeurs remarquables, puis $\sin(a\,x + b)$ pour voir **amplitude,
période et déphasage**.""")

# ---- Viz 1 : cercle trigonométrique interactif ----
md(r"""### 1️⃣ Cercle trigonométrique interactif

Déplace le curseur $x$ (en radians, de $0$ à $2\pi$) : le point $M$ se déplace
sur le cercle, sa projection sur l'axe **horizontal** donne $\cos x$, sa projection
sur l'axe **vertical** donne $\sin x$. Les angles remarquables sont marqués.""")

code(r"""# Valeurs remarquables à marquer sur le cercle (en radians)
ANGLES_REMARQUABLES = [0, np.pi/6, np.pi/4, np.pi/3, np.pi/2,
                       2*np.pi/3, 3*np.pi/4, 5*np.pi/6, np.pi,
                       7*np.pi/6, 5*np.pi/4, 4*np.pi/3, 3*np.pi/2,
                       5*np.pi/3, 7*np.pi/4, 11*np.pi/6]

def cercle_trigo(x=np.pi/3):
    # On utilise numpy.cos / numpy.sin pour les coordonnées du point M
    cx, sx = np.cos(x), np.sin(x)

    fig, ax = plt.subplots(figsize=(7, 7))
    # Le cercle de rayon 1
    theta = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(theta), np.sin(theta), color=BLEU, lw=1.5)
    # Axes
    ax.axhline(0, color='gray', lw=0.8); ax.axvline(0, color='gray', lw=0.8)

    # Points remarquables sur le cercle
    ax.scatter([np.cos(a) for a in ANGLES_REMARQUABLES],
               [np.sin(a) for a in ANGLES_REMARQUABLES],
               color=BLEU, s=18, zorder=3)

    # Rayon OM et point M
    ax.plot([0, cx], [0, sx], color=ROUGE, lw=2)
    ax.scatter([cx], [sx], color=ROUGE, s=80, zorder=5)
    ax.annotate("M", (cx, sx), textcoords="offset points",
                xytext=(8, 8), color=ROUGE, fontsize=13)

    # Projection cos(x) sur l'axe horizontal
    ax.plot([cx, cx], [0, sx], color=ORANGE, ls='--', lw=1.5)
    ax.scatter([cx], [0], color=ORANGE, s=55, zorder=4)
    ax.annotate(f"cos x = {cx:.2f}", (cx, 0), textcoords="offset points",
                xytext=(0, -18), color=ORANGE, ha='center')
    # Projection sin(x) sur l'axe vertical
    ax.plot([0, cx], [sx, sx], color=VERT, ls='--', lw=1.5)
    ax.scatter([0], [sx], color=VERT, s=55, zorder=4)
    ax.annotate(f"sin x = {sx:.2f}", (0, sx), textcoords="offset points",
                xytext=(10, 0), color=VERT, va='center')

    ax.set_title(f"Cercle trigonométrique — x = {x:.2f} rad")
    ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
    ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
    plt.show()

widgets.interact(
    cercle_trigo,
    x=widgets.FloatSlider(min=0, max=2*np.pi, step=np.pi/24,
                          value=np.pi/3, description="x (rad)",
                          readout_format=".2f"),
);""")

# ---- Viz 2 : courbes de cos et sin sur [-2pi, 2pi] ----
md(r"""### 2️⃣ Courbes de $\cos$ et $\sin$ sur $[-2\pi, 2\pi]$

Les deux courbes sont périodiques (période $2\pi$). $\cos$ est **paire**
(symétrique par rapport à l'axe vertical), $\sin$ est **impaire** (symétrique
par rapport à l'origine). Les graduations sont en multiples de $\pi$.""")

code(r"""x = np.linspace(-2*np.pi, 2*np.pi, 600)

fig, ax = plt.subplots()
ax.plot(x, np.cos(x), color=BLEU, lw=2, label=r"$\cos x$")
ax.plot(x, np.sin(x), color=ORANGE, lw=2, label=r"$\sin x$")
ax.axhline(0, color='gray', lw=0.8); ax.axvline(0, color='gray', lw=0.8)

# Annoter quelques valeurs remarquables sur [0, 2pi]
for a, etiq in [(0, "0"), (np.pi/2, r"$\frac{\pi}{2}$"), (np.pi, r"$\pi$"),
                (3*np.pi/2, r"$\frac{3\pi}{2}$"), (2*np.pi, r"$2\pi$")]:
    ax.scatter([a, a], [np.cos(a), np.sin(a)], color=ROUGE, s=35, zorder=4)

# Graduations en multiples de pi
ticks = np.arange(-2, 2.5, 0.5) * np.pi
labels = [r"$-2\pi$", r"$-\frac{3\pi}{2}$", r"$-\pi$", r"$-\frac{\pi}{2}$",
          "$0$", r"$\frac{\pi}{2}$", r"$\pi$", r"$\frac{3\pi}{2}$", r"$2\pi$"]
ax.set_xticks(ticks); ax.set_xticklabels(labels)
ax.set_title(r"$\cos$ et $\sin$ sur $[-2\pi,\ 2\pi]$ — période $2\pi$, amplitude $1$")
ax.set_xlabel("x (rad)"); ax.set_ylabel("valeur"); ax.legend(loc='upper right')
plt.show()""")

# ---- Viz 3 : sin(a x + b) interactif ----
md(r"""### 3️⃣ Effet de $a$ et $b$ sur $\sin(a\,x + b)$

- $a$ change la **période** : $T = \dfrac{2\pi}{a}$ (plus $a$ est grand, plus la courbe oscille vite).
- $b$ provoque un **déphasage** (décalage horizontal de la courbe).
- L'**amplitude** reste $1$ ici (le facteur devant $\sin$ vaut $1$).""")

code(r"""x = np.linspace(-2*np.pi, 2*np.pi, 600)

def montre_sinusoide(a=1.0, b=0.0):
    plt.figure()
    plt.plot(x, np.sin(x), color='gray', ls='--', lw=1, label=r"$\sin x$ (référence)")
    plt.plot(x, np.sin(a*x + b), color=BLEU, lw=2,
             label=rf"$\sin({a:g}\,x + {b:g})$")
    plt.axhline(0, color='gray', lw=0.8); plt.axvline(0, color='gray', lw=0.8)
    periode = 2*np.pi/abs(a) if a != 0 else float('inf')
    plt.title(f"sin(a·x + b) — a = {a:g}, b = {b:g}  ->  période T = 2π/|a| ≈ {periode:.2f}")
    plt.xlabel("x (rad)"); plt.ylabel("valeur"); plt.ylim(-1.3, 1.3)
    plt.legend(loc='upper right')
    plt.show()

widgets.interact(
    montre_sinusoide,
    a=widgets.FloatSlider(min=0.5, max=4, step=0.5, value=1, description="a"),
    b=widgets.FloatSlider(min=-np.pi, max=np.pi, step=np.pi/8, value=0,
                          description="b", readout_format=".2f"),
);""")

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Combien font 60° en radians ? Et 90° ?</summary>

- $60° = \dfrac{\pi}{3}$ rad
- $90° = \dfrac{\pi}{2}$ rad

(Règle : multiplier les degrés par $\dfrac{\pi}{180}$.)

</details>

<details><summary><b>Flashcard 2</b> — Que vaut $\cos\left(\dfrac{\pi}{3}\right)$ ? $\sin\left(\dfrac{\pi}{3}\right)$ ?</summary>

$$\cos\left(\dfrac{\pi}{3}\right) = \dfrac{1}{2} \qquad \sin\left(\dfrac{\pi}{3}\right) = \dfrac{\sqrt{3}}{2}$$

</details>

<details><summary><b>Flashcard 3</b> — Que vaut $\cos(-x)$ ? $\sin(-x)$ ?</summary>

- $\cos(-x) = \cos x$ ($\cos$ est **paire**)
- $\sin(-x) = -\sin x$ ($\sin$ est **impaire**)

</details>

<details><summary><b>Flashcard 4</b> — Sur $[0, 2\pi]$, où la fonction $\cos$ est-elle croissante / décroissante ?</summary>

$\cos$ est **décroissante** sur $[0, \pi]$ (de $1$ à $-1$), puis **croissante** sur $[\pi, 2\pi]$ (de $-1$ à $1$). Cela se lit directement sur le cercle ou sur la courbe.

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
md(r"""### Exercice 1 — Valeurs remarquables ★
**Thème** : Mémorisation du tableau

Donner la valeur exacte (sans décimale) de :
1. $\cos\left(\dfrac{\pi}{4}\right)$
2. $\sin\left(\dfrac{\pi}{6}\right)$
3. $\cos\left(\dfrac{\pi}{3}\right)$
4. $\sin\left(\dfrac{\pi}{2}\right)$
5. $\cos(\pi)$
6. $\sin(0)$""")

code(r"""# À toi de jouer — récite le tableau À LA MAIN d'abord, ce code sert à vérifier.
# Indice : utilise valeur_remarquable(x) défini plus haut (renvoie cos, sin EXACTS).

# À COMPLÉTER : décommente pour vérifier une valeur, ex. cos(pi/4)
# c, s = valeur_remarquable(sp.pi/4)
# print("cos(pi/4) =", c, " | sin(pi/4) =", s)

print("Récite le tableau de tête, puis décommente pour vérifier.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

1. $\cos\left(\dfrac{\pi}{4}\right) = \dfrac{\sqrt{2}}{2}$
2. $\sin\left(\dfrac{\pi}{6}\right) = \dfrac{1}{2}$
3. $\cos\left(\dfrac{\pi}{3}\right) = \dfrac{1}{2}$
4. $\sin\left(\dfrac{\pi}{2}\right) = 1$
5. $\cos(\pi) = -1$
6. $\sin(0) = 0$

</details>""")

code(r"""# 🔎 Vérification (valeurs EXACTES via sympy)
for x, attendu in [(sp.pi/4, "cos"), (sp.pi/6, "sin"), (sp.pi/3, "cos"),
                   (sp.pi/2, "sin"), (sp.pi, "cos"), (sp.Integer(0), "sin")]:
    c, s = valeur_remarquable(x)
    val = c if attendu == "cos" else s
    print(f"{attendu}({x}) = {val}")""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Conversion degrés-radians ★
**Thème** : Aller-retour des unités

1. Convertir en radians : 90°, 60°, 45°, 30°, 120°, 270°.
2. Convertir en degrés : $\dfrac{\pi}{2}$, $\dfrac{2\pi}{3}$, $\dfrac{3\pi}{4}$, $\dfrac{5\pi}{6}$, $\dfrac{7\pi}{6}$.""")

code(r"""# Règle : degrés -> radians : multiplier par pi/180 ; radians -> degrés : par 180/pi.
# À COMPLÉTER : décommente pour vérifier une conversion exacte
# print("90° =", sp.nsimplify(90 * sp.pi/180), "rad")        # attendu : pi/2
# print("pi/2 rad =", (sp.pi/2) * 180/sp.pi, "°")            # attendu : 90

print("Convertis à la main (×pi/180 ou ×180/pi), puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Degrés → radians (multiplier par $\dfrac{\pi}{180}$) :
- $90° = \dfrac{\pi}{2}$
- $60° = \dfrac{\pi}{3}$
- $45° = \dfrac{\pi}{4}$
- $30° = \dfrac{\pi}{6}$
- $120° = \dfrac{2\pi}{3}$
- $270° = \dfrac{3\pi}{2}$

**2.** Radians → degrés (multiplier par $\dfrac{180}{\pi}$) :
- $\dfrac{\pi}{2} = 90°$
- $\dfrac{2\pi}{3} = 120°$
- $\dfrac{3\pi}{4} = 135°$
- $\dfrac{5\pi}{6} = 150°$
- $\dfrac{7\pi}{6} = 210°$

</details>""")

code(r"""# 🔎 Vérification
print("Degrés -> radians :")
for d in [90, 60, 45, 30, 120, 270]:
    print(f"  {d}° = {sp.nsimplify(d * sp.pi / 180)} rad")
print("Radians -> degrés :")
for r in [sp.pi/2, 2*sp.pi/3, 3*sp.pi/4, 5*sp.pi/6, 7*sp.pi/6]:
    print(f"  {r} rad = {sp.simplify(r * 180 / sp.pi)}°")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Symétries du cercle ★★
**Thème** : Utiliser les formules d'angles associés

Calculer (valeur exacte) :
1. $\cos\left(\dfrac{2\pi}{3}\right)$ (utiliser $\dfrac{2\pi}{3} = \pi - \dfrac{\pi}{3}$)
2. $\sin\left(\dfrac{3\pi}{4}\right)$ (utiliser $\dfrac{3\pi}{4} = \pi - \dfrac{\pi}{4}$)
3. $\cos\left(\dfrac{5\pi}{6}\right)$
4. $\sin\left(-\dfrac{\pi}{4}\right)$
5. $\cos\left(\dfrac{7\pi}{6}\right)$ (utiliser $\dfrac{7\pi}{6} = \pi + \dfrac{\pi}{6}$)""")

code(r"""# Décompose chaque angle pour appliquer une symétrie (pi - x, pi + x, -x).
# À COMPLÉTER : décommente pour vérifier
# c, s = valeur_remarquable(2*sp.pi/3)
# print("cos(2pi/3) =", c)        # attendu : -1/2

print("Applique les symétries à la main, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\cos\left(\dfrac{2\pi}{3}\right) = \cos\left(\pi - \dfrac{\pi}{3}\right) = -\cos\left(\dfrac{\pi}{3}\right) = -\dfrac{1}{2}$.

**2.** $\sin\left(\dfrac{3\pi}{4}\right) = \sin\left(\pi - \dfrac{\pi}{4}\right) = \sin\left(\dfrac{\pi}{4}\right) = \dfrac{\sqrt{2}}{2}$.

**3.** $\cos\left(\dfrac{5\pi}{6}\right) = \cos\left(\pi - \dfrac{\pi}{6}\right) = -\cos\left(\dfrac{\pi}{6}\right) = -\dfrac{\sqrt{3}}{2}$.

**4.** $\sin\left(-\dfrac{\pi}{4}\right) = -\sin\left(\dfrac{\pi}{4}\right) = -\dfrac{\sqrt{2}}{2}$ (parité impaire).

**5.** $\cos\left(\dfrac{7\pi}{6}\right) = \cos\left(\pi + \dfrac{\pi}{6}\right) = -\cos\left(\dfrac{\pi}{6}\right) = -\dfrac{\sqrt{3}}{2}$.

</details>""")

code(r"""# 🔎 Vérification (valeurs EXACTES via sympy)
print("cos(2pi/3) =", valeur_remarquable(2*sp.pi/3)[0])
print("sin(3pi/4) =", valeur_remarquable(3*sp.pi/4)[1])
print("cos(5pi/6) =", valeur_remarquable(5*sp.pi/6)[0])
print("sin(-pi/4) =", valeur_remarquable(-sp.pi/4)[1])
print("cos(7pi/6) =", valeur_remarquable(7*sp.pi/6)[0])""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Identité fondamentale ★★
**Thème** : Utiliser $\cos^2 + \sin^2 = 1$

1. On donne $\cos x = \dfrac{3}{5}$ avec $x \in \left[0, \dfrac{\pi}{2}\right]$. Calculer la valeur exacte de $\sin x$.
2. On donne $\sin x = \dfrac{\sqrt{3}}{2}$ avec $x \in \left[\dfrac{\pi}{2}, \pi\right]$. Calculer $\cos x$.
3. Démontrer que pour tout $x$ : $\cos^2 x - \sin^2 x = 1 - 2\sin^2 x$.""")

code(r"""# Identité : sin^2 x = 1 - cos^2 x. Le SIGNE se déduit de l'intervalle de x.
# À COMPLÉTER :
# cosx = Fraction(3, 5)
# sin2 = 1 - cosx**2                  # = (sin x)^2
# print("sin^2 x =", sin2)            # x dans [0, pi/2] => sin x >= 0

print("Calcule à la main (signe via l'intervalle), puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\sin^2 x = 1 - \cos^2 x = 1 - \dfrac{9}{25} = \dfrac{16}{25}$. Donc $\sin x = \pm\dfrac{4}{5}$. Comme $x \in \left[0, \dfrac{\pi}{2}\right]$, $\sin x \geq 0$, donc $\sin x = \dfrac{4}{5}$.

**2.** $\cos^2 x = 1 - \sin^2 x = 1 - \dfrac{3}{4} = \dfrac{1}{4}$. Donc $\cos x = \pm\dfrac{1}{2}$. Comme $x \in \left[\dfrac{\pi}{2}, \pi\right]$, $\cos x \leq 0$, donc $\cos x = -\dfrac{1}{2}$.

**3.** Utiliser $\cos^2 x = 1 - \sin^2 x$ :
$$\cos^2 x - \sin^2 x = (1 - \sin^2 x) - \sin^2 x = 1 - 2 \sin^2 x \quad \checkmark$$

</details>""")

code(r"""# 🔎 Vérification
# 1) cos x = 3/5, x dans [0, pi/2] -> sin x >= 0
sin2 = 1 - Fraction(3, 5)**2
print("1) sin^2 x =", sin2, "-> sin x = +", sp.sqrt(sin2), "= 4/5 (positif)")
# 2) sin x = sqrt(3)/2, x dans [pi/2, pi] -> cos x <= 0
cos2 = 1 - sp.Rational(3, 4)
print("2) cos^2 x =", cos2, "-> cos x = -", sp.sqrt(cos2), "= -1/2 (négatif)")
# 3) identité formelle vérifiée par sympy
xs = sp.Symbol('x')
print("3) cos^2 x - sin^2 x - (1 - 2 sin^2 x) =",
      sp.simplify(sp.cos(xs)**2 - sp.sin(xs)**2 - (1 - 2*sp.sin(xs)**2)),
      "(donc l'égalité est vraie)")""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Équations trigonométriques ★★
**Thème** : Résolution sur un intervalle

Résoudre sur $[0, 2\pi[$ :
1. $\cos x = \dfrac{1}{2}$
2. $\sin x = \dfrac{\sqrt{2}}{2}$
3. $\cos x = -\dfrac{\sqrt{3}}{2}$
4. $\sin x = -1$""")

code(r"""# Méthode : reconnaître la valeur remarquable, puis chercher TOUTES les
# solutions du tour (2 en général pour cos ou sin = a).
# À COMPLÉTER : pour cos x = 1/2, une solution est pi/3 ; l'autre est 2pi - pi/3.
# print("cos x = 1/2 -> x = pi/3 ou x = 2pi - pi/3 = 5pi/3")

print("Cherche les solutions à la main, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\cos x = \dfrac{1}{2} = \cos\left(\dfrac{\pi}{3}\right)$. Sur $[0, 2\pi[$, les solutions sont $x = \dfrac{\pi}{3}$ et $x = 2\pi - \dfrac{\pi}{3} = \dfrac{5\pi}{3}$.

**Solutions : $\left\{\dfrac{\pi}{3}, \dfrac{5\pi}{3}\right\}$**.

**2.** $\sin x = \dfrac{\sqrt{2}}{2} = \sin\left(\dfrac{\pi}{4}\right)$. Solutions : $x = \dfrac{\pi}{4}$ et $x = \pi - \dfrac{\pi}{4} = \dfrac{3\pi}{4}$.

**Solutions : $\left\{\dfrac{\pi}{4}, \dfrac{3\pi}{4}\right\}$**.

**3.** $\cos x = -\dfrac{\sqrt{3}}{2} = \cos\left(\dfrac{5\pi}{6}\right)$. Solutions : $x = \dfrac{5\pi}{6}$ et $x = 2\pi - \dfrac{5\pi}{6} = \dfrac{7\pi}{6}$.

**Solutions : $\left\{\dfrac{5\pi}{6}, \dfrac{7\pi}{6}\right\}$**.

**4.** $\sin x = -1 = \sin\left(\dfrac{3\pi}{2}\right)$. Une seule solution sur $[0, 2\pi[$ : $x = \dfrac{3\pi}{2}$.

**Solution : $\left\{\dfrac{3\pi}{2}\right\}$**.

</details>""")

code(r"""# 🔎 Vérification : on résout chaque équation sur [0, 2pi[ avec sympy
xs = sp.Symbol('x')
intervalle = sp.Interval.Ropen(0, 2*sp.pi)
for membre_gauche, droite, txt in [
    (sp.cos(xs), sp.Rational(1, 2),        "cos x = 1/2"),
    (sp.sin(xs), sp.sqrt(2)/2,             "sin x = sqrt(2)/2"),
    (sp.cos(xs), -sp.sqrt(3)/2,            "cos x = -sqrt(3)/2"),
    (sp.sin(xs), -sp.Integer(1),           "sin x = -1"),
]:
    sols = sp.solveset(sp.Eq(membre_gauche, droite), xs, domain=intervalle)
    print(f"{txt:22s} -> {sols}")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Calculer $\cos$ ou $\sin$ avec l'identité fondamentale ★★
**Thème** : $\cos^2 x + \sin^2 x = 1$ et signe selon le quadrant

1. On sait que $\cos x = \dfrac{3}{5}$ et que $x \in \left[0, \dfrac{\pi}{2}\right]$. Calculer $\sin x$.
2. Même question si $x \in \left[-\dfrac{\pi}{2}, 0\right]$ (toujours avec $\cos x = \dfrac{3}{5}$).
3. On sait que $\sin x = \dfrac{\sqrt{3}}{2}$ et $x \in \left[\dfrac{\pi}{2}, \pi\right]$. Calculer $\cos x$.""")

code(r"""# Identité : cos^2 x + sin^2 x = 1  ->  sin^2 x = 1 - cos^2 x.
# Le SIGNE de sin x (ou cos x) se choisit selon le quadrant (l'intervalle donné).
# À COMPLÉTER : décommente pour vérifier le 1.
# from fractions import Fraction
# print("sin^2 x =", 1 - Fraction(3, 5)**2)   # 16/25 -> sin x = +4/5 sur [0, pi/2]

print("Utilise sin^2 = 1 - cos^2, puis choisis le signe selon l'intervalle.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\sin^2 x = 1 - \cos^2 x = 1 - \dfrac{9}{25} = \dfrac{16}{25}$, donc $\sin x = \pm\dfrac{4}{5}$. Sur $\left[0, \dfrac{\pi}{2}\right]$, $\sin x \geq 0$, donc $\sin x = \dfrac{4}{5}$.

**2.** Même calcul : $\sin x = \pm\dfrac{4}{5}$. Sur $\left[-\dfrac{\pi}{2}, 0\right]$, $\sin x \leq 0$, donc $\sin x = -\dfrac{4}{5}$.

**3.** $\cos^2 x = 1 - \sin^2 x = 1 - \dfrac{3}{4} = \dfrac{1}{4}$, donc $\cos x = \pm\dfrac{1}{2}$. Sur $\left[\dfrac{\pi}{2}, \pi\right]$ (2ᵉ quadrant), $\cos x \leq 0$, donc $\cos x = -\dfrac{1}{2}$.

</details>""")

code(r"""# 🔎 Vérification
from fractions import Fraction
sin2 = 1 - Fraction(3, 5)**2
print("1) sin^2 x = 1 - (3/5)^2 =", sin2, "-> sin x = +4/5 sur [0, pi/2]")
print("2) meme valeur, mais sin x = -4/5 sur [-pi/2, 0]")
cos2 = 1 - Fraction(3, 4)
print("3) cos^2 x = 1 - 3/4 =", cos2, "-> cos x = -1/2 sur [pi/2, pi]")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Simplifier avec les angles associés ★★★
**Thème** : Formules de symétrie du cercle

Simplifier chaque expression et l'écrire en fonction de $\cos x$ et/ou $\sin x$ :
1. $A = \cos(\pi - x) + \cos(\pi + x)$
2. $B = \sin\left(\dfrac{\pi}{2} - x\right) + \sin(\pi - x)$
3. $C = \cos(-x)\,\sin(\pi + x) + \cos\left(\dfrac{\pi}{2} - x\right)\sin\left(\dfrac{\pi}{2} - x\right)$""")

code(r"""# Rappels : cos(pi - x) = -cos x ; cos(pi + x) = -cos x ; sin(pi - x) = sin x ;
#           sin(pi/2 - x) = cos x ; cos(pi/2 - x) = sin x ; cos(-x) = cos x ; sin(pi + x) = -sin x.
# À COMPLÉTER : remplace chaque terme par sa forme en cos x / sin x, puis simplifie.
print("Remplace chaque angle associé par sa forme en cos x / sin x, puis réduis.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\cos(\pi - x) = -\cos x$ et $\cos(\pi + x) = -\cos x$, donc
$$A = -\cos x + (-\cos x) = -2\cos x.$$

**2.** $\sin\left(\dfrac{\pi}{2} - x\right) = \cos x$ et $\sin(\pi - x) = \sin x$, donc
$$B = \cos x + \sin x.$$

**3.** $\cos(-x) = \cos x$, $\sin(\pi + x) = -\sin x$, $\cos\left(\dfrac{\pi}{2} - x\right) = \sin x$, $\sin\left(\dfrac{\pi}{2} - x\right) = \cos x$. Donc
$$C = \cos x \cdot(-\sin x) + \sin x \cdot \cos x = -\sin x\cos x + \sin x\cos x = 0.$$

</details>""")

code(r"""# 🔎 Vérification (les expressions se simplifient symboliquement)
xs = sp.Symbol('x')
A = sp.cos(sp.pi - xs) + sp.cos(sp.pi + xs)
B = sp.sin(sp.pi/2 - xs) + sp.sin(sp.pi - xs)
C = sp.cos(-xs)*sp.sin(sp.pi + xs) + sp.cos(sp.pi/2 - xs)*sp.sin(sp.pi/2 - xs)
print("A =", sp.simplify(A), " (attendu : -2 cos x)")
print("B =", sp.simplify(B), " (attendu : sin x + cos x)")
print("C =", sp.simplify(C), " (attendu : 0)")""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Identités à démontrer ★★★
**Thème** : Manipulation et démonstration

1. Démontrer que pour tout $x$ :
$$(\cos x + \sin x)^2 = 1 + 2 \sin x \cos x$$

2. Démontrer que $\cos\left(\dfrac{\pi}{2} - x\right) + \sin\left(\dfrac{\pi}{2} - x\right) = \sin x + \cos x$.

3. Démontrer que pour tout $x$ : $\cos^4 x - \sin^4 x = \cos^2 x - \sin^2 x$.""")

code(r"""# 1) Développe (cos x + sin x)^2 puis utilise cos^2 + sin^2 = 1.
# 2) Utilise cos(pi/2 - x) = sin x et sin(pi/2 - x) = cos x.
# 3) Factorise cos^4 - sin^4 = (cos^2 - sin^2)(cos^2 + sin^2), puis cos^2 + sin^2 = 1.
# À COMPLÉTER : décommente pour vérifier l'identité 1
# xs = sp.Symbol('x')
# print(sp.simplify((sp.cos(xs)+sp.sin(xs))**2 - (1 + 2*sp.sin(xs)*sp.cos(xs))))  # 0

print("Démontre à la main, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Développement :
$$(\cos x + \sin x)^2 = \cos^2 x + 2 \cos x \sin x + \sin^2 x = (\cos^2 x + \sin^2 x) + 2 \cos x \sin x = 1 + 2 \sin x \cos x \quad \checkmark$$

**2.** En utilisant les formules de symétrie $\cos\left(\dfrac{\pi}{2} - x\right) = \sin x$ et $\sin\left(\dfrac{\pi}{2} - x\right) = \cos x$ :
$$\cos\left(\dfrac{\pi}{2} - x\right) + \sin\left(\dfrac{\pi}{2} - x\right) = \sin x + \cos x \quad \checkmark$$

**3.** On factorise (différence de deux carrés, avec $a = \cos^2 x$ et $b = \sin^2 x$) :
$$\cos^4 x - \sin^4 x = (\cos^2 x - \sin^2 x)(\cos^2 x + \sin^2 x) = (\cos^2 x - \sin^2 x)\times 1 = \cos^2 x - \sin^2 x \quad \checkmark$$
(On a utilisé l'identité fondamentale $\cos^2 x + \sin^2 x = 1$.)

</details>""")

code(r"""# 🔎 Vérification
xs = sp.Symbol('x')
# 1) la différence des deux membres se simplifie en 0 -> identité vraie
print("1) (cos+sin)^2 - (1 + 2 sin cos) =",
      sp.simplify((sp.cos(xs)+sp.sin(xs))**2 - (1 + 2*sp.sin(xs)*sp.cos(xs))))
# 2) idem
print("2) [cos(pi/2 - x)+sin(pi/2 - x)] - (sin x + cos x) =",
      sp.simplify(sp.cos(sp.pi/2 - xs) + sp.sin(sp.pi/2 - xs) - (sp.sin(xs)+sp.cos(xs))))
# 3) cos^4 - sin^4 - (cos^2 - sin^2) se simplifie en 0 -> identité vraie
print("3) (cos^4 x - sin^4 x) - (cos^2 x - sin^2 x) =",
      sp.simplify(sp.cos(xs)**4 - sp.sin(xs)**4 - (sp.cos(xs)**2 - sp.sin(xs)**2)))""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Variations d'une fonction trigonométrique ★★★★
**Thème** : Variations à partir de la monotonie connue de $\cos$

Soit $f$ définie sur $[0, 2\pi]$ par $f(x) = 2\cos x + 1$.

1. Calculer $f(0)$, $f\left(\dfrac{\pi}{2}\right)$, $f(\pi)$, $f\left(\dfrac{3\pi}{2}\right)$, $f(2\pi)$.
2. On rappelle que $\cos$ est **décroissante sur $[0, \pi]$** et **croissante sur $[\pi, 2\pi]$**. En déduire les variations de $f$ sur $[0, 2\pi]$ et dresser son tableau de variations.
3. En déduire le **maximum** et le **minimum** de $f$ sur $[0, 2\pi]$, et les valeurs de $x$ où ils sont atteints.
4. Résoudre $f(x) = 0$ sur $[0, 2\pi]$ (s'aider du cercle trigonométrique).""")

code(r"""# f(x) = 2 cos x + 1.  cos décroît sur [0, pi], croît sur [pi, 2pi]
# (et le coefficient 2 > 0 conserve le sens de variation).
# f(x) = 0  <=>  cos x = -1/2.
# À COMPLÉTER : calcule les 5 valeurs, déduis le tableau, résous cos x = -1/2.
print("Calcule f en 0, pi/2, pi, 3pi/2, 2pi ; déduis les variations ; résous cos x = -1/2.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Valeurs :
- $f(0) = 2 \times 1 + 1 = 3$
- $f\left(\dfrac{\pi}{2}\right) = 2 \times 0 + 1 = 1$
- $f(\pi) = 2 \times (-1) + 1 = -1$
- $f\left(\dfrac{3\pi}{2}\right) = 2 \times 0 + 1 = 1$
- $f(2\pi) = 2 \times 1 + 1 = 3$

**2.** Le coefficient $2$ étant **positif**, $f = 2\cos x + 1$ a le **même sens de variation que $\cos$** : **décroissante sur $[0, \pi]$**, **croissante sur $[\pi, 2\pi]$**.

| $x$ | $0$ | | $\pi$ | | $2\pi$ |
|-----|-----|---|-------|---|--------|
| $f(x)$ | $3$ | ↘ | $-1$ | ↗ | $3$ |

**3.** Maximum $= 3$, atteint en $x = 0$ et $x = 2\pi$. Minimum $= -1$, atteint en $x = \pi$.

**4.** $f(x) = 0 \iff 2\cos x + 1 = 0 \iff \cos x = -\dfrac{1}{2}$. Sur $[0, 2\pi]$, le cercle donne $x = \dfrac{2\pi}{3}$ ou $x = \dfrac{4\pi}{3}$.

</details>""")

code(r"""# 🔎 Vérification
xs = sp.Symbol('x')
f = 2*sp.cos(xs) + 1
for val, nom in [(0, '0'), (sp.pi/2, 'pi/2'), (sp.pi, 'pi'), (3*sp.pi/2, '3pi/2'), (2*sp.pi, '2pi')]:
    print(f"f({nom}) =", f.subs(xs, val))
print("max = 3 (en 0 et 2pi) ; min = -1 (en pi)")
sols = sp.solveset(sp.Eq(f, 0), xs, domain=sp.Interval(0, 2*sp.pi))
print("f(x) = 0 sur [0, 2pi] :", sols, " -> 2pi/3 et 4pi/3")""", hide=True)

# ---- Viz fonction sinusoïdale Exo 9 ----
md(r"""#### 📈 Courbe de $f(x) = 2\cos x + 1$ sur $[0, 2\pi]$
Maximum $3$ en $0$ et $2\pi$, minimum $-1$ en $\pi$ ; $f$ s'annule en $\dfrac{2\pi}{3}$ et $\dfrac{4\pi}{3}$.""")

code(r"""x = np.linspace(0, 2*np.pi, 400)
f = 2*np.cos(x) + 1
plt.figure()
plt.plot(x, f, color=BLEU, lw=2, label=r"$f(x) = 2\cos x + 1$")
plt.axhline(3, color=VERT, ls='--', label="max = 3")
plt.axhline(-1, color=ROUGE, ls='--', label="min = -1")
plt.axhline(0, color='gray', lw=0.8)
plt.scatter([0, np.pi, 2*np.pi], [3, -1, 3], color=ORANGE, s=70, zorder=5)
plt.scatter([2*np.pi/3, 4*np.pi/3], [0, 0], color=ROUGE, s=55, zorder=5)
plt.xticks([0, 2*np.pi/3, np.pi, 4*np.pi/3, 2*np.pi],
           ["0", r"$\frac{2\pi}{3}$", r"$\pi$", r"$\frac{4\pi}{3}$", r"$2\pi$"])
plt.title(r"$f(x) = 2\cos x + 1$ : max 3, min -1, zéros en $\frac{2\pi}{3}$ et $\frac{4\pi}{3}$")
plt.xlabel("x (rad)"); plt.ylabel("f(x)"); plt.legend()
plt.show()""")

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Modélisation d'un phénomène périodique

La hauteur (en mètres) d'une nacelle d'une grande roue, $t$ minutes après le départ, est modélisée sur $[0, +\infty[$ par :
$$h(t) = 25 - 20\cos\left(\dfrac{\pi}{5}\,t\right).$$

**Partie A — Lecture du modèle**

1. Quelle est la hauteur de la nacelle au départ ($t = 0$) ?
2. Entre quelles valeurs la hauteur varie-t-elle ? (hauteur minimale et maximale)

**Partie B — Période**

3. Déterminer la **période** $T$ de $h$ (durée d'un tour complet). On rappelle que $\cos(a\,t)$ a pour période $\dfrac{2\pi}{a}$.

**Partie C — Équations**

4. À quels instants $t \in [0, 10]$ la nacelle est-elle à $25$ m de hauteur ?
5. Résoudre $h(t) = 35$ sur $[0, 10]$ (on s'aidera du cercle : $\cos\theta = -\dfrac{1}{2}$ pour $\theta = \dfrac{2\pi}{3}$ ou $\dfrac{4\pi}{3}$).""")

code(r"""# h(t) = 25 - 20 cos(pi/5 * t).
# Période de cos(a t) : T = 2pi / a, ici a = pi/5.
# h(t) = 25  <=> cos(pi/5 t) = 0 ;  h(t) = 35 <=> cos(pi/5 t) = -1/2.
# À COMPLÉTER : traite A, B, C à la main, puis vérifie.
print("Lis le modèle (départ, min/max), calcule la période, résous les équations.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $h(0) = 25 - 20\cos(0) = 25 - 20 = 5$ m. La nacelle part à $5$ m du sol (point bas).

**2.** Comme $-1 \leq \cos\left(\dfrac{\pi}{5}t\right) \leq 1$, on a $-20\cos(\dots) \in [-20,\ 20]$, donc $h(t) \in [25 - 20,\ 25 + 20] = [5,\ 45]$. La hauteur varie entre **5 m** (bas) et **45 m** (haut).

**Partie B**

**3.** Avec $a = \dfrac{\pi}{5}$ : $T = \dfrac{2\pi}{a} = \dfrac{2\pi}{\pi/5} = 10$ minutes. Un tour complet dure **10 min**.

**Partie C**

**4.** $h(t) = 25 \iff 25 - 20\cos\left(\dfrac{\pi}{5}t\right) = 25 \iff \cos\left(\dfrac{\pi}{5}t\right) = 0 \iff \dfrac{\pi}{5}t = \dfrac{\pi}{2} + k\pi$, soit $t = \dfrac{5}{2} + 5k$. Sur $[0, 10]$ : $t = 2{,}5$ min et $t = 7{,}5$ min.

**5.** $h(t) = 35 \iff -20\cos\left(\dfrac{\pi}{5}t\right) = 10 \iff \cos\left(\dfrac{\pi}{5}t\right) = -\dfrac{1}{2}$. Donc $\dfrac{\pi}{5}t = \dfrac{2\pi}{3} + 2k\pi$ ou $\dfrac{\pi}{5}t = \dfrac{4\pi}{3} + 2k\pi$, soit $t = \dfrac{10}{3} + 10k$ ou $t = \dfrac{20}{3} + 10k$. Sur $[0, 10]$ : $t = \dfrac{10}{3} \approx 3{,}33$ min et $t = \dfrac{20}{3} \approx 6{,}67$ min.

</details>""")

code(r"""# 🔎 Vérification
ts = sp.Symbol('t')
h = 25 - 20*sp.cos(sp.pi/5 * ts)
print("Partie A :")
print("  h(0) =", h.subs(ts, 0), "m (départ, point bas)")
print("  min/max : h dans [25-20, 25+20] = [5, 45] m")
print("Partie B :")
print("  période T = 2pi/(pi/5) =", sp.simplify(2*sp.pi/(sp.pi/5)), "min")
print("Partie C :")
sol25 = sp.solveset(sp.Eq(h, 25), ts, domain=sp.Interval(0, 10))
sol35 = sp.solveset(sp.Eq(h, 35), ts, domain=sp.Interval(0, 10))
print("  h(t) = 25 sur [0,10] :", sol25, " -> 2,5 et 7,5 min")
print("  h(t) = 35 sur [0,10] :", sol35, " -> 10/3 ≈ 3,33 et 20/3 ≈ 6,67 min")""", hide=True)

# ---------------------------------------------------------------------------
# 6. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C6 = [
    {"q": r"$\cos\left(\dfrac{\pi}{3}\right)$ vaut :",
     "options": {"a": "$0$", "b": "$\dfrac{1}{2}$", "c": "$\dfrac{\sqrt{2}}{2}$", "d": "$\dfrac{\sqrt{3}}{2}$"},
     "correct": "b", "explication": r"Valeur remarquable $\cos(\pi/3) = 1/2$."},
    {"q": r"$\sin\left(\dfrac{\pi}{4}\right)$ vaut :",
     "options": {"a": "$\dfrac{1}{2}$", "b": "$\dfrac{\sqrt{2}}{2}$", "c": "$\dfrac{\sqrt{3}}{2}$", "d": "$1$"},
     "correct": "b", "explication": r"Valeur remarquable $\sin(\pi/4) = \sqrt{2}/2$."},
    {"q": r"Pour tout réel $x$, $\cos^2(x) + \sin^2(x) =$ :",
     "options": {"a": "$0$", "b": "$\dfrac{1}{2}$", "c": "$1$", "d": "$2$"},
     "correct": "c", "explication": r"Identité fondamentale de la trigonométrie."},
    {"q": r"$\cos(\pi)$ vaut :",
     "options": {"a": "$-1$", "b": "$0$", "c": "$1$", "d": "$\dfrac{1}{2}$"},
     "correct": "a", "explication": r"Sur le cercle trigo, point $(-1, 0)$ en $\pi$."},
    {"q": r"$\cos\left(\dfrac{\pi}{2} - x\right)$ est égal à :",
     "options": {"a": r"$\cos x$", "b": r"$\sin x$", "c": r"$-\sin x$", "d": r"$-\cos x$"},
     "correct": "b", "explication": r"Angle associé : $\cos\left(\dfrac{\pi}{2} - x\right) = \sin x$."},
    {"q": r"Sur $[0, 2\pi]$, l'équation $\cos x = -\dfrac{1}{2}$ a pour solutions :",
     "options": {"a": r"$\dfrac{\pi}{3}$ et $\dfrac{2\pi}{3}$", "b": r"$\dfrac{2\pi}{3}$ et $\dfrac{4\pi}{3}$",
                 "c": r"$\dfrac{\pi}{3}$ et $\dfrac{5\pi}{3}$", "d": r"$\dfrac{5\pi}{6}$ et $\dfrac{7\pi}{6}$"},
     "correct": "b", "explication": r"$\cos x = -\dfrac{1}{2}$ sur $[0, 2\pi]$ : $x = \dfrac{2\pi}{3}$ ou $x = \dfrac{4\pi}{3}$."},
    {"q": r"$60°$ en radians vaut :",
     "options": {"a": "$\dfrac{\pi}{6}$", "b": "$\dfrac{\pi}{4}$", "c": "$\dfrac{\pi}{3}$", "d": "$\dfrac{\pi}{2}$"},
     "correct": "c", "explication": r"$180° = \pi$ rad, donc $60° = \dfrac{\pi}{3}$."},
    {"q": r"La période de la fonction $\cos$ est :",
     "options": {"a": "$\pi$", "b": "$2\pi$", "c": "$\dfrac{\pi}{2}$", "d": "$1$"},
     "correct": "b", "explication": r"$\cos(x + 2\pi) = \cos(x)$."},
    {"q": r"Si $\cos(x) = \dfrac{1}{2}$ et $x \in \left[0, \dfrac{\pi}{2}\right]$, alors $x =$ :",
     "options": {"a": "$\dfrac{\pi}{6}$", "b": "$\dfrac{\pi}{4}$", "c": "$\dfrac{\pi}{3}$", "d": "$\dfrac{\pi}{2}$"},
     "correct": "c", "explication": r"Sur $[0, \pi/2]$, $\cos$ est injective, $\cos(\pi/3) = 1/2$."},
    {"q": r"Pour tout réel $x$, $\sin(-x)$ vaut :",
     "options": {"a": "$\sin(x)$", "b": "$-\sin(x)$", "c": "$\cos(x)$", "d": "$-\cos(x)$"},
     "correct": "b", "explication": r"$\sin$ est une fonction impaire."},
]

quiz_interactif(questions_C6, titre="C6 — Trigonométrie : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Confondre les valeurs de $\cos$ et $\sin$** au tableau : pour mémoriser, utiliser l'astuce $\dfrac{\sqrt{n}}{2}$ pour $\sin x$ avec $n = 0, 1, 2, 3, 4$.
2. **Travailler en degrés au lieu de radians** : en analyse trigonométrique, on travaille en **radians**. Toujours convertir les degrés en radians.
3. **Solutions de $\cos x = a$ sur $[0, 2\pi]$** : elles sont symétriques par rapport à l'axe horizontal, $x$ et $2\pi - x$. Ex. $\cos x = \dfrac{1}{2}$ → $\dfrac{\pi}{3}$ et $\dfrac{5\pi}{3}$ (pas $\dfrac{2\pi}{3}$).
4. **Solutions de $\sin x = a$ sur $[0, 2\pi]$** : ce sont $x$ et $\pi - x$. Ex. $\sin x = \dfrac{1}{2}$ → $\dfrac{\pi}{6}$ et $\dfrac{5\pi}{6}$.
5. **Résolution sur un intervalle borné** : ne pas oublier que $\cos x = a$ a généralement 2 solutions par tour. Sur $[0, 2\pi[$, donc 2 solutions.
6. **Confusion entre $\cos(\pi - x) = -\cos x$ et $\cos(-x) = \cos x$** : bien dessiner sur le cercle pour se rappeler.
7. **$\cos^2 x \neq \cos(x^2)$** : $\cos^2 x = (\cos x)^2$.
8. **Période de $\sin(ax)$** : c'est $\dfrac{2\pi}{a}$, pas $2\pi$. Bien calculer la période pour les modèles physiques.
9. **Quand on a $\cos x$, on déduit $\sin x$ au signe près** : utiliser l'intervalle de $x$ pour déterminer le signe (cercle trigo).

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Placer un point sur le cercle trigonométrique à partir d'une mesure d'angle",
    "Convertir degrés ↔ radians",
    "Donner cos x et sin x pour x remarquable, et utiliser les symétries (2pi/3, 5pi/6...)",
    "Démontrer une identité trigonométrique (utiliser cos^2 + sin^2 = 1)",
    "Résoudre cos x = a ou sin x = a sur un intervalle donné",
    "Calculer cos x à partir de sin x (ou l'inverse) via cos^2 + sin^2 = 1 et le signe du quadrant",
    "Étudier les variations d'une fonction trigonométrique simple à partir de la monotonie de cos/sin",
    "Modéliser un phénomène périodique : lire min/max, calculer la période, résoudre une équation",
], titre="C6 — Trigonométrie : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : **C7 — Produit scalaire** (réutilise le cosinus d'un angle) ou **C9 — Probabilités**.*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C6_trigonometrie.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
