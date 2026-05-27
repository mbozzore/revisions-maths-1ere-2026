#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C7_produit_scalaire.ipynb à partir de sources/C7_produit_scalaire_revision.md.

Construit sur le GABARIT DE RÉFÉRENCE build_C1.py. Conventions :
  - md(texte)            : cellule Markdown (LaTeX autorisé, $...$ et $$...$$)
  - code(src)            : cellule de code visible (scaffold « À COMPLÉTER »
                           ou visualisation) — DOIT s'exécuter sans erreur
  - code(src, hide=True) : cellule de code repliée (vérification complète)

Règles de fidélité : les énoncés, valeurs, solutions et QCM sont recopiés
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
md(r"""# 📐 C7 — Produit scalaire
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Calculer un produit scalaire à partir des **coordonnées** ($xx' + yy'$) et à partir des **normes et de l'angle** ($\|\vec{u}\|\,\|\vec{v}\|\cos\theta$).
- Déterminer l'angle entre deux vecteurs à partir du produit scalaire.
- Démontrer l'**orthogonalité** de deux vecteurs (ou de deux droites).
- Appliquer le **théorème d'Al-Kashi** pour calculer une longueur ou un angle dans un triangle.
- Démontrer une propriété géométrique avec le produit scalaire (médiane, hauteur, orthocentre).

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python servent
uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

# ---------------------------------------------------------------------------
# 1bis. CARTE « FORMULES À CONNAÎTRE » (PARTIE 3 — savoirs exigibles)
# ---------------------------------------------------------------------------
md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Formules à connaître par cœur

| Formule | Expression |
|---|---|
| Définition (norme et angle) | $\vec{u} \cdot \vec{v} = \|\vec{u}\| \times \|\vec{v}\| \times \cos(\theta)$ |
| Définition (coordonnées, repère orthonormé) | $\vec{u}(x, y),\ \vec{v}(x', y') \ \Rightarrow\ \vec{u} \cdot \vec{v} = xx' + yy'$ |
| Norme d'un vecteur | $\|\vec{u}\| = \sqrt{x^2 + y^2}$ |
| Carré scalaire | $\vec{u} \cdot \vec{u} = \vec{u}^{\,2} = \|\vec{u}\|^2$ |
| Orthogonalité ($\vec{u}, \vec{v}$ non nuls) | $\vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0$ |
| Commutativité | $\vec{u} \cdot \vec{v} = \vec{v} \cdot \vec{u}$ |
| Bilinéarité | $(\vec{u} + \vec{v}) \cdot \vec{w} = \vec{u} \cdot \vec{w} + \vec{v} \cdot \vec{w}$ ; $(k\vec{u}) \cdot \vec{v} = k (\vec{u} \cdot \vec{v})$ |
| Théorème d'Al-Kashi | $a^2 = b^2 + c^2 - 2 bc \cos(\widehat{A})$ avec $a = BC,\ b = AC,\ c = AB$ |
| Identités vectorielles | $\|\vec{u} + \vec{v}\|^2 = \|\vec{u}\|^2 + 2\,\vec{u} \cdot \vec{v} + \|\vec{v}\|^2$ |
|  | $\|\vec{u} - \vec{v}\|^2 = \|\vec{u}\|^2 - 2\,\vec{u} \cdot \vec{v} + \|\vec{v}\|^2$ |

</div>
""")

# ---------------------------------------------------------------------------
# 2. SETUP (recopié du gabarit build_C1.py)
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
# 3. VISUALISATIONS D'INTRODUCTION (spécifiques C7)
# ---------------------------------------------------------------------------
md(r"""## 📊 Visualiser le produit scalaire

Trois graphiques pour ancrer l'intuition : **(1)** le produit scalaire comme
projection (lien entre $\|\vec{u}\|\,\|\vec{v}\|\cos\theta$ et l'angle),
**(2)** le triangle d'**Al-Kashi**, et **(3)** des paires de vecteurs
**orthogonaux** (produit scalaire nul).""")

# --- Viz 1 : produit scalaire 2D, projection, angle ---
md(r"""### 1️⃣ Le produit scalaire vu comme une projection

On trace deux vecteurs $\vec{u}$ et $\vec{v}$ partant de l'origine, l'angle
$\alpha$ entre eux, et la **projection orthogonale** de $\vec{u}$ sur la
direction de $\vec{v}$. Le produit scalaire vaut
$\vec{u} \cdot \vec{v} = \|\vec{u}\|\,\|\vec{v}\|\cos(\alpha)$.""")

code(r"""# Visualisation 2D du produit scalaire : deux vecteurs u et v, l'angle alpha,
# et la projection de u sur la direction de v.
u = np.array([4.0, 1.0])     # vecteur u
v = np.array([2.0, 3.0])     # vecteur v

# Produit scalaire par les coordonnées : u1*v1 + u2*v2
ps = u[0]*v[0] + u[1]*v[1]
norme_u = np.hypot(*u)
norme_v = np.hypot(*v)
cos_alpha = ps / (norme_u * norme_v)          # cos(alpha) = (u.v) / (||u|| ||v||)
alpha = np.degrees(np.arccos(cos_alpha))      # angle alpha en degrés

# Projection (orthogonale) de u sur la DIRECTION de v : proj = (u.v / ||v||^2) * v
proj = (ps / norme_v**2) * v

fig, ax = plt.subplots()
# Vecteurs u et v (quiver, sans flèche d'échelle automatique)
ax.quiver(0, 0, u[0], u[1], angles='xy', scale_units='xy', scale=1,
          color=BLEU, width=0.012, label=r"$\vec{u}$")
ax.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1,
          color=ORANGE, width=0.012, label=r"$\vec{v}$")
# Projection de u sur v (vecteur projeté, en vert) + segment de projection pointillé
ax.quiver(0, 0, proj[0], proj[1], angles='xy', scale_units='xy', scale=1,
          color=VERT, width=0.010, alpha=0.9, label="projection de $\\vec{u}$ sur $\\vec{v}$")
ax.plot([u[0], proj[0]], [u[1], proj[1]], color=ROUGE, ls='--', lw=1.5)

# Arc matérialisant l'angle alpha entre u et v
ang_u = np.degrees(np.arctan2(u[1], u[0]))
ang_v = np.degrees(np.arctan2(v[1], v[0]))
arc = np.radians(np.linspace(min(ang_u, ang_v), max(ang_u, ang_v), 40))
r_arc = 1.0
ax.plot(r_arc*np.cos(arc), r_arc*np.sin(arc), color='gray', lw=1.5)
ax.text(1.4*np.cos(np.radians((ang_u+ang_v)/2)),
        1.4*np.sin(np.radians((ang_u+ang_v)/2)),
        r"$\alpha$", fontsize=15, color='gray')

# Annotation de la formule
ax.text(0.05, 0.95,
        r"$\vec{u}\cdot\vec{v} = \|\vec{u}\|\,\|\vec{v}\|\cos(\alpha)$" +
        f"\n= {norme_u:.2f} × {norme_v:.2f} × cos({alpha:.1f}°) = {ps:.0f}",
        transform=ax.transAxes, fontsize=12, va='top',
        bbox=dict(boxstyle='round', fc='#f0f8ff', ec=BLEU))

ax.set_xlim(-0.5, 5); ax.set_ylim(-0.5, 4)
ax.set_aspect('equal'); ax.axhline(0, color='k', lw=0.6); ax.axvline(0, color='k', lw=0.6)
ax.set_title("Produit scalaire et projection orthogonale")
ax.legend(loc='lower right')
plt.show()""")

# --- Viz 2 : triangle Al-Kashi ---
md(r"""### 2️⃣ Le triangle d'Al-Kashi

On trace un triangle $ABC$, en notant $a = BC$, $b = AC$, $c = AB$ et l'angle
$\widehat{A}$ au sommet $A$. La relation d'Al-Kashi généralise Pythagore :
$$a^2 = b^2 + c^2 - 2\,bc\,\cos(\widehat{A}).$$""")

code(r"""# Triangle Al-Kashi : on place A à l'origine, B et C avec l'angle  en A.
c_AB = 5.0          # côté c = AB
b_AC = 7.0          # côté b = AC
A_deg = 60.0        # angle  = angle BAC, en degrés

# Sommet A à l'origine, B sur l'axe des x, C dans le plan via l'angle A
A = np.array([0.0, 0.0])
B = np.array([c_AB, 0.0])
C = b_AC * np.array([np.cos(np.radians(A_deg)), np.sin(np.radians(A_deg))])

# Côté a = BC calculé par Al-Kashi : a^2 = b^2 + c^2 - 2bc cos(A)
a2 = b_AC**2 + c_AB**2 - 2*b_AC*c_AB*np.cos(np.radians(A_deg))
a_BC = np.sqrt(a2)

fig, ax = plt.subplots()
# Tracé du triangle (fermé : A -> B -> C -> A)
tri = np.array([A, B, C, A])
ax.plot(tri[:, 0], tri[:, 1], color=BLEU, lw=2)
ax.fill(tri[:-1, 0], tri[:-1, 1], color=BLEU, alpha=0.08)

# Sommets
for P, nom, dx, dy in [(A, "A", -0.35, -0.35), (B, "B", 0.15, -0.35), (C, "C", 0.1, 0.15)]:
    ax.plot(*P, 'o', color=ROUGE)
    ax.text(P[0]+dx, P[1]+dy, nom, fontsize=14, fontweight='bold')

# Annotation des côtés (au milieu de chaque arête)
mid = lambda P, Q: (P + Q) / 2
ax.text(*mid(A, B), r"$c = AB = 5$", color=ORANGE, fontsize=12, ha='center', va='top')
ax.text(*(mid(A, C) + np.array([-0.7, 0.1])), r"$b = AC = 7$", color=VERT, fontsize=12)
ax.text(*(mid(B, C) + np.array([0.25, 0.1])), r"$a = BC = ?$", color=ROUGE, fontsize=12)

# Annotation de l'angle A
arc = np.radians(np.linspace(0, A_deg, 40))
ax.plot(0.9*np.cos(arc), 0.9*np.sin(arc), color='gray', lw=1.5)
ax.text(1.1*np.cos(np.radians(A_deg/2)), 1.1*np.sin(np.radians(A_deg/2)),
        r"$\widehat{A}=60°$", fontsize=12, color='gray')

# Formule d'Al-Kashi à côté du triangle
ax.text(0.50, 0.97,
        r"$a^2 = b^2 + c^2 - 2\,bc\,\cos(\widehat{A})$" +
        f"\n$= 49 + 25 - 70 × ½ = 39$\n$a = BC = \\sqrt{{39}} ≈ {a_BC:.2f}$",
        transform=ax.transAxes, fontsize=12, va='top',
        bbox=dict(boxstyle='round', fc='#fff8f0', ec=ORANGE))

ax.set_aspect('equal'); ax.set_title("Théorème d'Al-Kashi dans le triangle ABC")
ax.set_xlim(-1.5, 6.5); ax.set_ylim(-1, 6.5)
plt.show()""")

# --- Viz 3 : orthogonalité ---
md(r"""### 3️⃣ Vecteurs orthogonaux : produit scalaire nul

Deux vecteurs non nuls sont **orthogonaux** si et seulement si leur produit
scalaire est nul. Astuce de coordonnées : à $(x, y)$ correspond le vecteur
orthogonal $(-y, x)$ (rotation d'un quart de tour).""")

code(r"""# Orthogonalité : trois paires de vecteurs orthogonaux, avec u.v = 0 vérifié.
paires = [
    (np.array([2.0, 1.0]),  np.array([-1.0, 2.0])),   # (2,1) perp (-1,2)
    (np.array([3.0, 0.0]),  np.array([0.0, 5.0])),    # axes : (3,0) perp (0,5)
    (np.array([1.0, 3.0]),  np.array([3.0, -1.0])),   # (1,3) perp (3,-1)
]

fig, axes = plt.subplots(1, 3, figsize=(13, 4.4))
for ax, (u, v) in zip(axes, paires):
    ps = u[0]*v[0] + u[1]*v[1]    # produit scalaire par les coordonnées
    ax.quiver(0, 0, u[0], u[1], angles='xy', scale_units='xy', scale=1,
              color=BLEU, width=0.02, label=r"$\vec{u}$")
    ax.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1,
              color=ORANGE, width=0.02, label=r"$\vec{v}$")
    # Petit carré d'angle droit à l'origine si vraiment orthogonal
    if abs(ps) < 1e-9:
        ax.plot([0.4, 0.4], [0, 0.4], color='gray', lw=1)  # marque visuelle simple
    lim = 1.2 * max(np.hypot(*u), np.hypot(*v))
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    ax.set_aspect('equal')
    ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5)
    ax.set_title(f"u=({u[0]:.0f},{u[1]:.0f}), v=({v[0]:.0f},{v[1]:.0f})\n"
                 r"$\vec{u}\cdot\vec{v}$ = " + f"{ps:.0f}  →  orthogonaux ✓")
    ax.legend(loc='upper right', fontsize=9)
fig.suptitle("Paires de vecteurs orthogonaux (produit scalaire nul)", y=1.02)
plt.tight_layout()
plt.show()""")

# --- Fonction Python demandée : produit_scalaire(u, v) ---
md(r"""### 🐍 Une fonction Python : `produit_scalaire(u, v)`

On définit une fonction qui calcule le produit scalaire de **deux façons** —
par les coordonnées ($u_1 v_1 + u_2 v_2$) et par la formule avec l'angle
($\|\vec{u}\|\,\|\vec{v}\|\cos\alpha$) — et qui teste l'**orthogonalité**
($\vec{u} \cdot \vec{v} = 0$).""")

code(r"""def produit_scalaire(u, v):
    # Calcule le produit scalaire de u et v (vecteurs du plan) de DEUX façons :
    #   - par les COORDONNÉES : u1*v1 + u2*v2
    #   - par la formule avec l'ANGLE : ||u|| * ||v|| * cos(alpha)
    # et teste l'ORTHOGONALITÉ (u.v == 0). Renvoie un dictionnaire récapitulatif.
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)

    # 1) Par les coordonnées
    ps_coord = u[0]*v[0] + u[1]*v[1]

    # 2) Par la formule avec l'angle
    norme_u = np.hypot(u[0], u[1])      # ||u|| = sqrt(x^2 + y^2)
    norme_v = np.hypot(v[0], v[1])
    if norme_u == 0 or norme_v == 0:
        cos_alpha = None
        alpha_deg = None
        ps_angle = 0.0                  # produit scalaire nul si un vecteur est nul
    else:
        cos_alpha = ps_coord / (norme_u * norme_v)
        cos_alpha = max(-1.0, min(1.0, cos_alpha))      # sécurité numérique
        alpha_deg = np.degrees(np.arccos(cos_alpha))
        ps_angle = norme_u * norme_v * cos_alpha

    # 3) Test d'orthogonalité (produit scalaire nul, à epsilon près)
    orthogonaux = abs(ps_coord) < 1e-9

    return {
        "ps_coordonnees": ps_coord,
        "ps_angle": ps_angle,
        "norme_u": norme_u,
        "norme_v": norme_v,
        "cos_alpha": cos_alpha,
        "alpha_deg": alpha_deg,
        "orthogonaux": orthogonaux,
    }


# Démonstration sur deux exemples
for u, v in [((3, 4), (-2, 5)), ((2, 1), (-1, 2))]:
    r = produit_scalaire(u, v)
    print(f"u={u}, v={v}")
    print(f"  par coordonnées : {r['ps_coordonnees']:.3f}")
    print(f"  par l'angle     : {r['ps_angle']:.3f}  (cos α = {r['cos_alpha']:.3f}, α ≈ {r['alpha_deg']:.1f}°)")
    print(f"  orthogonaux ?   : {r['orthogonaux']}")
""")

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Que vaut $\vec{u} \cdot \vec{v}$ avec coordonnées $(2, 3)$ et $(-1, 4)$ ?</summary>

$\vec{u} \cdot \vec{v} = xx' + yy' = 2 \times (-1) + 3 \times 4 = -2 + 12 = 10$.

</details>

<details><summary><b>Flashcard 2</b> — Que dire de $\vec{u} \cdot \vec{v}$ si $\vec{u} \perp \vec{v}$ ?</summary>

Si $\vec{u}$ et $\vec{v}$ sont orthogonaux (et non nuls), alors $\vec{u} \cdot \vec{v} = 0$.

</details>

<details><summary><b>Flashcard 3</b> — Que vaut $\vec{u} \cdot \vec{u}$ ?</summary>

$\vec{u} \cdot \vec{u} = \|\vec{u}\|^2$ (le **carré scalaire**, noté $\vec{u}^{\,2}$, est un nombre).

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
md(r"""### Exercice 1 — Produit scalaire en coordonnées ★
**Thème** : Application directe de la formule $xx' + yy'$

Dans un repère orthonormé du plan, on considère les vecteurs :
- $\vec{u}(3, 4)$
- $\vec{v}(-2, 5)$
- $\vec{w}(1, -1)$

1. Calculer $\vec{u} \cdot \vec{v}$, $\vec{v} \cdot \vec{w}$, $\vec{u} \cdot \vec{w}$.
2. Calculer $\|\vec{u}\|$, $\|\vec{v}\|$, $\|\vec{w}\|$.
3. Vérifier que $\vec{u} \cdot \vec{u} = \|\vec{u}\|^2$.""")

code(r"""# À toi de jouer — calcule À LA MAIN d'abord, ce code sert à vérifier.
# Rappel : u.v = x*x' + y*y'   et   ||u|| = sqrt(x^2 + y^2)
u = (3, 4)
v = (-2, 5)
w = (1, -1)

# À COMPLÉTER :
# uv = u[0]*v[0] + u[1]*v[1]
# vw = v[0]*w[0] + v[1]*w[1]
# uw = u[0]*w[0] + u[1]*w[1]
# norme_u = (u[0]**2 + u[1]**2) ** 0.5
print("Données : u =", u, ", v =", v, ", w =", w)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Calculs :
- $\vec{u} \cdot \vec{v} = 3 \times (-2) + 4 \times 5 = -6 + 20 = 14$
- $\vec{v} \cdot \vec{w} = (-2) \times 1 + 5 \times (-1) = -2 - 5 = -7$
- $\vec{u} \cdot \vec{w} = 3 \times 1 + 4 \times (-1) = 3 - 4 = -1$

**2.** Normes :
- $\|\vec{u}\| = \sqrt{9 + 16} = \sqrt{25} = 5$
- $\|\vec{v}\| = \sqrt{4 + 25} = \sqrt{29}$
- $\|\vec{w}\| = \sqrt{1 + 1} = \sqrt{2}$

**3.** $\vec{u} \cdot \vec{u} = 9 + 16 = 25 = 5^2 = \|\vec{u}\|^2$ ✓

</details>""")

code(r"""# 🔎 Vérification
u, v, w = (3, 4), (-2, 5), (1, -1)
ps = lambda a, b: a[0]*b[0] + a[1]*b[1]
norme = lambda a: (a[0]**2 + a[1]**2) ** 0.5
print(f"u.v = {ps(u, v)} | v.w = {ps(v, w)} | u.w = {ps(u, w)}")
print(f"||u|| = {norme(u):.0f} | ||v|| = sqrt(29) ≈ {norme(v):.4f} | ||w|| = sqrt(2) ≈ {norme(w):.4f}")
print(f"u.u = {ps(u, u)} = ||u||^2 = {norme(u)**2:.0f}  ✓")""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Produit scalaire avec angle ★
**Thème** : Application de la formule $\|\vec{u}\| \|\vec{v}\| \cos\theta$

Deux vecteurs $\vec{u}$ et $\vec{v}$ ont pour normes $\|\vec{u}\| = 3$ et $\|\vec{v}\| = 4$. Calculer $\vec{u} \cdot \vec{v}$ dans chacun des cas suivants :
1. L'angle entre $\vec{u}$ et $\vec{v}$ vaut $0°$ (vecteurs colinéaires de même sens).
2. L'angle vaut $90°$.
3. L'angle vaut $60°$.
4. L'angle vaut $120°$.
5. L'angle vaut $180°$ (vecteurs colinéaires de sens contraire).""")

code(r"""# Données : ||u|| = 3, ||v|| = 4. u.v = ||u|| * ||v|| * cos(theta)
norme_u, norme_v = 3, 4
# Valeurs de cosinus à connaître par cœur :
# cos(0°)=1, cos(90°)=0, cos(60°)=1/2, cos(120°)=-1/2, cos(180°)=-1
# À COMPLÉTER : pour chaque angle, calcule norme_u * norme_v * cos(angle)
print("Données : ||u|| =", norme_u, ", ||v|| =", norme_v)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\cos(0°) = 1$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times 1 = 12$.

**2.** $\cos(90°) = 0$. $\vec{u} \cdot \vec{v} = 0$.

**3.** $\cos(60°) = \dfrac{1}{2}$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times \dfrac{1}{2} = 6$.

**4.** $\cos(120°) = -\dfrac{1}{2}$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times \left(-\dfrac{1}{2}\right) = -6$.

**5.** $\cos(180°) = -1$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times (-1) = -12$.

</details>""")

code(r"""# 🔎 Vérification
norme_u, norme_v = 3, 4
for angle, cos_val, libelle in [(0, 1, "1"), (90, 0, "0"), (60, 0.5, "1/2"),
                                (120, -0.5, "-1/2"), (180, -1, "-1")]:
    ps = norme_u * norme_v * cos_val
    print(f"angle {angle:>3}° : cos = {libelle:>4}  ->  u.v = {ps:.0f}")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Orthogonalité ★★
**Thème** : Démontrer une orthogonalité

Dans un repère orthonormé, on considère les vecteurs :
- $\vec{u}(2, 1)$
- $\vec{v}(-1, 2)$
- $\vec{w}(3, -6)$
- $\vec{t}(4, 8)$

1. Calculer $\vec{u} \cdot \vec{v}$ et conclure sur l'orthogonalité de $\vec{u}$ et $\vec{v}$.
2. Calculer $\vec{u} \cdot \vec{w}$ et $\vec{u} \cdot \vec{t}$. Que peut-on dire de $\vec{u}$, $\vec{w}$, $\vec{t}$ ?
3. Donner un vecteur non nul orthogonal à $\vec{u}$ (donner les coordonnées).""")

code(r"""# Données
u, v, w, t = (2, 1), (-1, 2), (3, -6), (4, 8)
# Rappel : u perp v  <=>  u.v = 0   et   à (x, y) correspond l'orthogonal (-y, x)
# À COMPLÉTER : calcule u.v, u.w, u.t et conclus
print("Données : u =", u, ", v =", v, ", w =", w, ", t =", t)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\vec{u} \cdot \vec{v} = 2 \times (-1) + 1 \times 2 = -2 + 2 = 0$.

Donc $\vec{u}$ et $\vec{v}$ sont **orthogonaux**.

**2.** $\vec{u} \cdot \vec{w} = 2 \times 3 + 1 \times (-6) = 6 - 6 = 0$. $\vec{u} \cdot \vec{t} = 2 \times 4 + 1 \times 8 = 8 + 8 = 16 \neq 0$.

Donc $\vec{u}$ est orthogonal à $\vec{w}$ mais pas à $\vec{t}$.

**3.** Un vecteur orthogonal à $\vec{u}(2, 1)$ est par exemple $\vec{n}(-1, 2)$ (on a permuté et changé un signe). Vérification : $2 \times (-1) + 1 \times 2 = 0$ ✓.

(En général, $(x, y) \perp (-y, x)$.)

</details>""")

code(r"""# 🔎 Vérification
u, v, w, t = (2, 1), (-1, 2), (3, -6), (4, 8)
ps = lambda a, b: a[0]*b[0] + a[1]*b[1]
print(f"u.v = {ps(u, v)}  ->  u perp v (orthogonaux)")
print(f"u.w = {ps(u, w)}  ->  u perp w")
print(f"u.t = {ps(u, t)}  ->  u NON orthogonal à t")
n = (-u[1], u[0])     # orthogonal à (x, y) : (-y, x)
print(f"vecteur orthogonal à u : {n} ; vérif u.n = {ps(u, n)}")""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Recherche d'un paramètre ★★
**Thème** : Orthogonalité avec inconnue

On considère les vecteurs $\vec{u}(2, m)$ et $\vec{v}(3, -1)$ dans un repère orthonormé.

1. Pour quelle valeur de $m$ les vecteurs $\vec{u}$ et $\vec{v}$ sont-ils orthogonaux ?
2. Pour quelle valeur de $m$ le vecteur $\vec{u}$ est-il colinéaire à $\vec{v}$ ? (Rappel : colinéaire ⟺ déterminant $xy' - yx' = 0$.)""")

code(r"""# u = (2, m), v = (3, -1)
# Orthogonalité : u.v = 0  =>  2*3 + m*(-1) = 0
# Colinéarité : déterminant x*y' - y*x' = 0  =>  2*(-1) - m*3 = 0
# À COMPLÉTER : résous chaque équation pour m
print("u = (2, m), v = (3, -1). Cherche m pour : (1) orthogonaux, (2) colinéaires.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Orthogonalité : $\vec{u} \cdot \vec{v} = 0 \iff 2 \times 3 + m \times (-1) = 0 \iff 6 - m = 0 \iff m = 6$.

**2.** Colinéarité : $xy' - yx' = 0 \iff 2 \times (-1) - m \times 3 = 0 \iff -2 - 3m = 0 \iff m = -\dfrac{2}{3}$.

</details>""")

code(r"""# 🔎 Vérification
from sympy import symbols, solve, Rational
m = symbols('m')
m_ortho = solve(2*3 + m*(-1), m)[0]          # u.v = 0
m_colin = solve(2*(-1) - m*3, m)[0]          # det = 0
print("m (orthogonaux) =", m_ortho)
print("m (colinéaires) =", m_colin, "=", Rational(m_colin))""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Calcul d'angle ★★
**Thème** : Trouver l'angle entre deux vecteurs

On donne $\|\vec{u}\| = 2$, $\|\vec{v}\| = 3$ et $\vec{u} \cdot \vec{v} = 3$.

1. Exprimer $\cos(\widehat{\vec{u}, \vec{v}})$ à partir des données.
2. Calculer cet angle (en utilisant le tableau des valeurs remarquables).""")

code(r"""# Données : ||u|| = 2, ||v|| = 3, u.v = 3
# cos(theta) = (u.v) / (||u|| * ||v||)
# À COMPLÉTER : calcule cos(theta), reconnais la valeur remarquable, déduis l'angle
norme_u, norme_v, ps = 2, 3, 3
print("Données : ||u|| =", norme_u, ", ||v|| =", norme_v, ", u.v =", ps)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\vec{u} \cdot \vec{v} = \|\vec{u}\| \|\vec{v}\| \cos\theta$, donc :
$$\cos\theta = \dfrac{\vec{u} \cdot \vec{v}}{\|\vec{u}\| \|\vec{v}\|} = \dfrac{3}{2 \times 3} = \dfrac{1}{2}$$

**2.** $\cos\theta = \dfrac{1}{2} \iff \theta = \dfrac{\pi}{3}$ (= $60°$).

</details>""")

code(r"""# 🔎 Vérification
import numpy as np
norme_u, norme_v, ps = 2, 3, 3
cos_theta = ps / (norme_u * norme_v)
print(f"cos(theta) = {ps}/({norme_u}*{norme_v}) = {cos_theta}  (= 1/2)")
print(f"theta = {np.degrees(np.arccos(cos_theta)):.0f}°  =  pi/3")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Théorème d'Al-Kashi ★★★
**Thème** : Application directe

Dans un triangle $ABC$, on donne $AB = 5$, $AC = 7$ et $\widehat{BAC} = 60°$.

1. Calculer $BC$ par le théorème d'Al-Kashi.
2. Calculer le produit scalaire $\overrightarrow{AB} \cdot \overrightarrow{AC}$.
3. Calculer l'aire du triangle. (Indication : $\mathcal{A} = \dfrac{1}{2} \times AB \times AC \times \sin(\widehat{BAC})$.)""")

code(r"""# Données : AB = 5, AC = 7, angle BAC = 60°
# Al-Kashi : BC^2 = AB^2 + AC^2 - 2*AB*AC*cos(60°), avec cos(60°) = 1/2
# AB.AC = AB * AC * cos(60°) ; Aire = (1/2)*AB*AC*sin(60°), sin(60°)=sqrt(3)/2
AB, AC = 5, 7
# À COMPLÉTER : calcule BC^2, BC, le produit scalaire et l'aire
print("Données : AB =", AB, ", AC =", AC, ", angle BAC = 60°")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Al-Kashi : $BC^2 = AB^2 + AC^2 - 2 \cdot AB \cdot AC \cdot \cos(\widehat{BAC})$.
$$BC^2 = 25 + 49 - 2 \times 5 \times 7 \times \cos(60°) = 74 - 70 \times \dfrac{1}{2} = 74 - 35 = 39$$
Donc $BC = \sqrt{39}$.

**2.** $\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \times AC \times \cos(\widehat{BAC}) = 5 \times 7 \times \dfrac{1}{2} = \dfrac{35}{2} = 17{,}5$.

**3.** $\sin(60°) = \dfrac{\sqrt{3}}{2}$. $\mathcal{A} = \dfrac{1}{2} \times 5 \times 7 \times \dfrac{\sqrt{3}}{2} = \dfrac{35\sqrt{3}}{4}$.

</details>""")

code(r"""# 🔎 Vérification
import numpy as np
AB, AC = 5, 7
BC2 = AB**2 + AC**2 - 2*AB*AC*0.5
print(f"BC^2 = 25 + 49 - 70*(1/2) = {BC2:.0f}   ->   BC = sqrt(39) ≈ {np.sqrt(BC2):.4f}")
print(f"AB.AC = 5*7*(1/2) = {AB*AC*0.5}  (= 35/2 = 17,5)")
aire = 0.5 * AB * AC * (np.sqrt(3)/2)
print(f"Aire = (1/2)*5*7*(sqrt(3)/2) = 35*sqrt(3)/4 ≈ {aire:.4f}")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Angle d'un triangle ★★★
**Thème** : Trouver un angle à partir des côtés

Un triangle $ABC$ a pour côtés $AB = 4$, $BC = 6$, $AC = 5$.

1. Appliquer le théorème d'Al-Kashi pour exprimer $\cos(\widehat{BAC})$ en fonction des longueurs.
2. Calculer $\cos(\widehat{BAC})$ et en déduire la nature de l'angle $\widehat{BAC}$ (aigu, droit, obtus).
3. Faire de même pour $\cos(\widehat{ABC})$ et $\cos(\widehat{BCA})$. Quel est le plus grand angle du triangle ?""")

code(r"""# Données : AB = 4, BC = 6, AC = 5
# Al-Kashi réarrangé : cos(BAC) = (AB^2 + AC^2 - BC^2) / (2*AB*AC)
# (l'angle en A "voit" le côté opposé BC)
AB, BC, AC = 4, 6, 5
# À COMPLÉTER : calcule cos(BAC), cos(ABC), cos(BCA) avec la formule, et conclus
print("Données : AB =", AB, ", BC =", BC, ", AC =", AC)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $BC^2 = AB^2 + AC^2 - 2 \cdot AB \cdot AC \cdot \cos(\widehat{BAC})$, donc :
$$\cos(\widehat{BAC}) = \dfrac{AB^2 + AC^2 - BC^2}{2 \cdot AB \cdot AC}$$

**2.** $\cos(\widehat{BAC}) = \dfrac{16 + 25 - 36}{2 \times 4 \times 5} = \dfrac{5}{40} = \dfrac{1}{8} > 0$.

Donc $\widehat{BAC}$ est un angle **aigu** (cosinus positif).

**3.** Calcul des autres angles :
- $\cos(\widehat{ABC}) = \dfrac{AB^2 + BC^2 - AC^2}{2 \cdot AB \cdot BC} = \dfrac{16 + 36 - 25}{2 \times 4 \times 6} = \dfrac{27}{48} = \dfrac{9}{16}$.
- $\cos(\widehat{BCA}) = \dfrac{AC^2 + BC^2 - AB^2}{2 \cdot AC \cdot BC} = \dfrac{25 + 36 - 16}{2 \times 5 \times 6} = \dfrac{45}{60} = \dfrac{3}{4}$.

Tous les cosinus sont positifs → triangle **acutangle** (tous les angles aigus).

Le plus grand angle correspond au plus petit cosinus : $\widehat{BAC}$ (cos $= \dfrac{1}{8}$) est le plus grand angle.

C'est cohérent avec le théorème "à plus grand côté opposé, plus grand angle" : $BC = 6$ est le plus grand côté, donc l'angle opposé $\widehat{BAC}$ est le plus grand.

</details>""")

code(r"""# 🔎 Vérification
from fractions import Fraction
AB, BC, AC = 4, 6, 5
cos_A = Fraction(AB**2 + AC**2 - BC**2, 2*AB*AC)
cos_B = Fraction(AB**2 + BC**2 - AC**2, 2*AB*BC)
cos_C = Fraction(AC**2 + BC**2 - AB**2, 2*AC*BC)
print(f"cos(BAC) = {cos_A}  ({float(cos_A):.3f})  -> aigu")
print(f"cos(ABC) = {cos_B}  ({float(cos_B):.3f})  -> aigu")
print(f"cos(BCA) = {cos_C}  ({float(cos_C):.3f})  -> aigu")
print("Tous les cos > 0 -> triangle acutangle ; plus petit cos = plus grand angle = BAC")""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Démonstration vectorielle ★★★★
**Thème** : Identité du parallélogramme

Soient $\vec{u}$ et $\vec{v}$ deux vecteurs quelconques du plan.

1. Développer $\|\vec{u} + \vec{v}\|^2$.
2. Développer $\|\vec{u} - \vec{v}\|^2$.
3. Démontrer l'**identité du parallélogramme** :
$$\|\vec{u} + \vec{v}\|^2 + \|\vec{u} - \vec{v}\|^2 = 2 \|\vec{u}\|^2 + 2 \|\vec{v}\|^2$$

4. Interprétation géométrique : dans un parallélogramme, la somme des carrés des diagonales vaut le double de la somme des carrés des côtés.""")

code(r"""# Démonstration "à la main" — on VÉRIFIE l'identité numériquement sur des exemples.
# Identités à connaître :
#   ||u+v||^2 = ||u||^2 + 2 u.v + ||v||^2
#   ||u-v||^2 = ||u||^2 - 2 u.v + ||v||^2
# En sommant, les termes en u.v s'annulent :
#   ||u+v||^2 + ||u-v||^2 = 2||u||^2 + 2||v||^2
# À COMPLÉTER : choisis u et v, vérifie l'égalité
print("Identité du parallélogramme : ||u+v||^2 + ||u-v||^2 = 2||u||^2 + 2||v||^2")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $\|\vec{u} + \vec{v}\|^2 = (\vec{u} + \vec{v}) \cdot (\vec{u} + \vec{v}) = \vec{u} \cdot \vec{u} + 2 \vec{u} \cdot \vec{v} + \vec{v} \cdot \vec{v} = \|\vec{u}\|^2 + 2 \vec{u} \cdot \vec{v} + \|\vec{v}\|^2$.

**2.** $\|\vec{u} - \vec{v}\|^2 = (\vec{u} - \vec{v}) \cdot (\vec{u} - \vec{v}) = \|\vec{u}\|^2 - 2 \vec{u} \cdot \vec{v} + \|\vec{v}\|^2$.

**3.** Sommer (1) et (2) :
$$\|\vec{u} + \vec{v}\|^2 + \|\vec{u} - \vec{v}\|^2 = 2 \|\vec{u}\|^2 + 2 \|\vec{v}\|^2 \quad \checkmark$$

(Les termes en $\vec{u} \cdot \vec{v}$ s'annulent.)

**4.** Dans un parallélogramme $ABCD$, si on note $\vec{u} = \overrightarrow{AB}$ et $\vec{v} = \overrightarrow{AD}$, alors $\vec{u} + \vec{v} = \overrightarrow{AC}$ (diagonale) et $\vec{u} - \vec{v} = \overrightarrow{DB}$ (autre diagonale). La relation traduit : $AC^2 + BD^2 = 2 AB^2 + 2 AD^2$.

</details>""")

code(r"""# 🔎 Vérification numérique de l'identité du parallélogramme
import numpy as np
for u, v in [(np.array([3., 1.]), np.array([1., 4.])),
             (np.array([-2., 5.]), np.array([6., 0.]))]:
    gauche = np.dot(u+v, u+v) + np.dot(u-v, u-v)
    droite = 2*np.dot(u, u) + 2*np.dot(v, v)
    print(f"u={u}, v={v} : ||u+v||^2+||u-v||^2 = {gauche:.0f}  =  2||u||^2+2||v||^2 = {droite:.0f}  ✓")""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Orthocentre ★★★★
**Thème** : Démonstration géométrique avec produit scalaire

Dans un triangle $ABC$, on appelle $H$ l'intersection des hauteurs issues de $A$ et $B$. (Donc $\overrightarrow{AH} \cdot \overrightarrow{BC} = 0$ et $\overrightarrow{BH} \cdot \overrightarrow{AC} = 0$.)

1. Justifier ces deux égalités.
2. En décomposant $\overrightarrow{CH} = \overrightarrow{CA} + \overrightarrow{AH}$ et $\overrightarrow{AB} = \overrightarrow{AC} + \overrightarrow{CB}$, démontrer que $\overrightarrow{CH} \cdot \overrightarrow{AB} = 0$.
3. Conclure : que peut-on dire de la droite $(CH)$ ?

*Cet exercice démontre que les trois hauteurs d'un triangle sont concourantes (point appelé orthocentre).*""")

code(r"""# Démonstration géométrique — on VÉRIFIE numériquement sur un triangle concret.
# On choisit A, B, C, on calcule H (intersection des hauteurs issues de A et B),
# puis on vérifie que CH . AB = 0 (la droite (CH) est bien la 3e hauteur).
import numpy as np
A = np.array([0., 0.]); B = np.array([6., 0.]); C = np.array([1.5, 4.])
# À COMPLÉTER : raisonne à la main (cf. solution), le code vérifie l'orthocentre.
print("Triangle A =", A, ", B =", B, ", C =", C, ". À démontrer : CH . AB = 0.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** La hauteur issue de $A$ est par définition perpendiculaire à $(BC)$, donc $\overrightarrow{AH} \perp \overrightarrow{BC}$, soit $\overrightarrow{AH} \cdot \overrightarrow{BC} = 0$. De même pour $B$ : $\overrightarrow{BH} \cdot \overrightarrow{AC} = 0$.

**2.** Calculons $\overrightarrow{CH} \cdot \overrightarrow{AB}$. En utilisant les décompositions :
$$\overrightarrow{CH} \cdot \overrightarrow{AB} = (\overrightarrow{CA} + \overrightarrow{AH}) \cdot (\overrightarrow{AC} + \overrightarrow{CB})$$

Méthode plus directe : utilisons les hypothèses.

$\overrightarrow{AH} \cdot \overrightarrow{BC} = 0$ : $\overrightarrow{AH} \cdot (\overrightarrow{BA} + \overrightarrow{AC}) = 0$, donc $\overrightarrow{AH} \cdot \overrightarrow{BA} = -\overrightarrow{AH} \cdot \overrightarrow{AC}$. (*)

$\overrightarrow{BH} \cdot \overrightarrow{AC} = 0$ : $(\overrightarrow{BA} + \overrightarrow{AH}) \cdot \overrightarrow{AC} = 0$, donc $\overrightarrow{BA} \cdot \overrightarrow{AC} = -\overrightarrow{AH} \cdot \overrightarrow{AC}$. (**)

De (*) et (**) : $\overrightarrow{AH} \cdot \overrightarrow{BA} = \overrightarrow{BA} \cdot \overrightarrow{AC}$.

Cela donne : $\overrightarrow{BA} \cdot (\overrightarrow{AH} - \overrightarrow{AC}) = 0$, soit $\overrightarrow{BA} \cdot \overrightarrow{CH} = 0$ (car $\overrightarrow{AH} - \overrightarrow{AC} = \overrightarrow{CH}$).

Donc $\overrightarrow{CH} \cdot \overrightarrow{AB} = -\overrightarrow{CH} \cdot \overrightarrow{BA} = 0$ ✓.

**3.** $(CH)$ est perpendiculaire à $(AB)$ : c'est la **hauteur** issue de $C$. Conclusion : les trois hauteurs passent par $H$ — le triangle a un **orthocentre**.

</details>""")

code(r"""# 🔎 Vérification : on calcule H (intersection des hauteurs de A et de B) et on
# vérifie CH . AB = 0.
import numpy as np
A = np.array([0., 0.]); B = np.array([6., 0.]); C = np.array([1.5, 4.])
# Hauteur issue de A : passe par A, perpendiculaire à BC  -> AH . BC = 0
# Hauteur issue de B : passe par B, perpendiculaire à AC  -> BH . AC = 0
# On résout (H - A) . (C - B) = 0 et (H - B) . (C - A) = 0 pour H = (x, y).
BC, AC = C - B, C - A
M = np.array([BC, AC])                      # coefficients sur (x, y)
rhs = np.array([BC @ A, AC @ B])            # second membre
H = np.linalg.solve(M, rhs)
print("Orthocentre H =", np.round(H, 3))
CH, AB = H - C, B - A
print(f"AH . BC = {(H-A) @ (C-B):.1f} (=0) | BH . AC = {(H-B) @ (C-A):.1f} (=0)")
print(f"CH . AB = {CH @ AB:.1f}  ->  (CH) perpendiculaire à (AB) : c'est la 3e hauteur ✓")""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Géométrie et produit scalaire combinés

Dans un repère orthonormé, on considère les points :
- $A(1, 2)$
- $B(5, 4)$
- $C(3, 6)$

**Partie A — Calculs**

1. Donner les coordonnées des vecteurs $\overrightarrow{AB}$, $\overrightarrow{AC}$, $\overrightarrow{BC}$.
2. Calculer $\overrightarrow{AB} \cdot \overrightarrow{AC}$.
3. Calculer $AB$, $AC$, $BC$ (longueurs).

**Partie B — Nature du triangle**

4. Le triangle $ABC$ est-il rectangle en $A$ ? Justifier.
5. Vérifier en utilisant Pythagore (les longueurs satisfont-elles $AB^2 + AC^2 = BC^2$ ?).

**Partie C — Angle**

6. Calculer $\cos(\widehat{ABC})$ en utilisant le produit scalaire $\overrightarrow{BA} \cdot \overrightarrow{BC}$.""")

code(r"""# Données : A(1,2), B(5,4), C(3,6)
import numpy as np
A = np.array([1., 2.]); B = np.array([5., 4.]); C = np.array([3., 6.])
# À COMPLÉTER :
# AB = B - A ; AC = C - A ; BC = C - B
# produit scalaire AB.AC, longueurs (normes), test rectangle en A, Pythagore, cos(ABC)
print("Données : A =", A, ", B =", B, ", C =", C)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** $\overrightarrow{AB}(5-1, 4-2) = \overrightarrow{AB}(4, 2)$. $\overrightarrow{AC}(2, 4)$. $\overrightarrow{BC}(-2, 2)$.

**2.** $\overrightarrow{AB} \cdot \overrightarrow{AC} = 4 \times 2 + 2 \times 4 = 8 + 8 = 16$.

**3.** Longueurs :
- $AB = \sqrt{16 + 4} = \sqrt{20} = 2\sqrt{5}$
- $AC = \sqrt{4 + 16} = \sqrt{20} = 2\sqrt{5}$
- $BC = \sqrt{4 + 4} = \sqrt{8} = 2\sqrt{2}$

**Partie B**

**4.** Pour que le triangle soit rectangle en $A$, il faudrait $\overrightarrow{AB} \perp \overrightarrow{AC}$, c'est-à-dire $\overrightarrow{AB} \cdot \overrightarrow{AC} = 0$. Or on a calculé $16 \neq 0$.

**Le triangle n'est PAS rectangle en $A$**.

**5.** Pythagore : $AB^2 + AC^2 = 20 + 20 = 40$. $BC^2 = 8$. Comme $40 \neq 8$, le triangle n'est pas rectangle en $A$ ✓.

(On remarque : $AB = AC$, donc le triangle est **isocèle en $A$**.)

**Partie C**

**6.** $\overrightarrow{BA}(-4, -2)$ (opposé de $\overrightarrow{AB}$). $\overrightarrow{BC}(-2, 2)$.

$\overrightarrow{BA} \cdot \overrightarrow{BC} = (-4) \times (-2) + (-2) \times 2 = 8 - 4 = 4$.

$\cos(\widehat{ABC}) = \dfrac{\overrightarrow{BA} \cdot \overrightarrow{BC}}{BA \times BC} = \dfrac{4}{2\sqrt{5} \times 2\sqrt{2}} = \dfrac{4}{4\sqrt{10}} = \dfrac{1}{\sqrt{10}} = \dfrac{\sqrt{10}}{10}$.

(La valeur $\cos\theta = \dfrac{1}{\sqrt{10}}$ ne correspond pas à un angle remarquable : on laisse le résultat sous forme de **cosinus**, l'angle n'étant pas déterminable sans calculatrice.)

</details>""")

code(r"""# 🔎 Vérification
import numpy as np
A = np.array([1., 2.]); B = np.array([5., 4.]); C = np.array([3., 6.])
AB, AC, BC = B - A, C - A, C - B
print(f"AB = {AB}, AC = {AC}, BC = {BC}")
print(f"AB.AC = {AB @ AC:.0f}  (= 16, donc PAS rectangle en A)")
nAB, nAC, nBC = np.hypot(*AB), np.hypot(*AC), np.hypot(*BC)
print(f"AB = sqrt(20) ≈ {nAB:.4f} | AC = sqrt(20) ≈ {nAC:.4f} | BC = sqrt(8) ≈ {nBC:.4f}")
print(f"AB^2 + AC^2 = {nAB**2 + nAC**2:.0f}  vs  BC^2 = {nBC**2:.0f}  -> 40 ≠ 8 (pas rectangle) ; AB=AC -> isocèle en A")
BA = A - B
cos_ABC = (BA @ BC) / (nAB * nBC)
print(f"BA.BC = {BA @ BC:.0f} ; cos(ABC) = 1/sqrt(10) = sqrt(10)/10 ≈ {cos_ABC:.4f}")""", hide=True)

# ---- Visualisation de synthèse : le triangle de l'exercice 10 ----
md(r"""#### 📐 Visualisation du triangle $ABC$ de l'exercice 10
Triangle isocèle en $A$ (avec $A(1,2)$, $B(5,4)$, $C(3,6)$).""")

code(r"""# Triangle de l'exercice 10 : A(1,2), B(5,4), C(3,6)
import numpy as np
A = np.array([1., 2.]); B = np.array([5., 4.]); C = np.array([3., 6.])
tri = np.array([A, B, C, A])
plt.figure()
plt.plot(tri[:, 0], tri[:, 1], 'o-', color=BLEU, lw=2)
plt.fill(tri[:-1, 0], tri[:-1, 1], color=BLEU, alpha=0.10)
for P, nom in [(A, "A(1,2)"), (B, "B(5,4)"), (C, "C(3,6)")]:
    plt.annotate(nom, P, textcoords="offset points", xytext=(8, 6), fontsize=12, fontweight='bold')
plt.title("Triangle ABC isocèle en A (AB = AC = 2√5)")
plt.gca().set_aspect('equal'); plt.xlabel("x"); plt.ylabel("y")
plt.xlim(0, 6.5); plt.ylim(1, 7)
plt.show()""")

# ---------------------------------------------------------------------------
# 6. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C7 = [
    {"q": r"Soient $\vec{u}(2, 3)$ et $\vec{v}(1, -1)$. Alors $\vec{u} \cdot \vec{v} =$ :",
     "options": {"a": "$-1$", "b": "$1$", "c": "$5$", "d": "$-5$"},
     "correct": "a", "explication": r"$2 \times 1 + 3 \times (-1) = 2 - 3 = -1$."},
    {"q": r"Les vecteurs $\vec{u}(3, 0)$ et $\vec{v}(0, 5)$ sont :",
     "options": {"a": "colinéaires", "b": "orthogonaux", "c": "égaux", "d": "opposés"},
     "correct": "b", "explication": r"$3 \times 0 + 0 \times 5 = 0$ → orthogonaux."},
    {"q": r"Si $\vec{u} \cdot \vec{v} = 0$ avec $\vec{u} \neq \vec{0}$ et $\vec{v} \neq \vec{0}$, alors les vecteurs sont :",
     "options": {"a": "colinéaires", "b": "égaux", "c": "orthogonaux", "d": "opposés"},
     "correct": "c", "explication": r"Caractérisation de l'orthogonalité."},
    {"q": r"La norme du vecteur $\vec{u}(5, 12)$ vaut :",
     "options": {"a": "$7$", "b": "$13$", "c": "$17$", "d": "$\sqrt{17}$"},
     "correct": "b", "explication": r"$\sqrt{25 + 144} = \sqrt{169} = 13$ (triplet pythagoricien classique)."},
    {"q": r"Si deux vecteurs non nuls sont orthogonaux, leur produit scalaire vaut :",
     "options": {"a": "$0$", "b": "$1$", "c": "le produit de leurs normes", "d": "$-1$"},
     "correct": "a", "explication": r"Définition de l'orthogonalité."},
    {"q": r"Dans un triangle $ABC$, on a $AB = 4$, $AC = 5$, $\widehat{A} = 60°$. Alors $BC^2$ vaut (Al-Kashi) :",
     "options": {"a": "$41$", "b": "$21$", "c": "$61$", "d": "$40$"},
     "correct": "b", "explication": r"$BC^2 = 16 + 25 - 2 \times 4 \times 5 \times \dfrac{1}{2} = 41 - 20 = 21$."},
    {"q": r"Si $\vec{u} \cdot \vec{v} < 0$, alors l'angle entre $\vec{u}$ et $\vec{v}$ est :",
     "options": {"a": "aigu", "b": "droit", "c": "obtus", "d": "nul"},
     "correct": "c", "explication": r"$\vec{u} \cdot \vec{v} = \|\vec{u}\|\,\|\vec{v}\|\cos(\alpha)$. Si négatif, $\cos(\alpha) < 0$ → angle obtus."},
    {"q": r"Pour tout vecteur $\vec{u}$, $\vec{u} \cdot \vec{u}$ vaut :",
     "options": {"a": "$0$", "b": r"$\|\vec{u}\|$", "c": r"$\|\vec{u}\|^2$", "d": "$1$"},
     "correct": "c", "explication": r"$\vec{u} \cdot \vec{u} = \|\vec{u}\|^2 \cos(0) = \|\vec{u}\|^2$."},
    {"q": r"Pour tous vecteurs $\vec{u}, \vec{v}$ : $(2\vec{u}) \cdot \vec{v}$ est égal à :",
     "options": {"a": r"$\vec{u} \cdot \vec{v}$", "b": r"$2 (\vec{u} \cdot \vec{v})$",
                 "c": r"$4 (\vec{u} \cdot \vec{v})$", "d": r"$(\vec{u} \cdot \vec{v})^2$"},
     "correct": "b", "explication": r"Bilinéarité du produit scalaire : $(k\vec{u}) \cdot \vec{v} = k(\vec{u} \cdot \vec{v})$."},
    {"q": r"Un vecteur normal au vecteur $\vec{u}(3, 2)$ est :",
     "options": {"a": "$(3, 2)$", "b": "$(-3, -2)$", "c": "$(-2, 3)$", "d": "$(2, 3)$"},
     "correct": "c", "explication": r"Un vecteur normal à $(a, b)$ est $(-b, a)$ : ici $(-2, 3)$."},
]

quiz_interactif(questions_C7, titre="C7 — Produit scalaire : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES (PARTIE 5)
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Signe du produit scalaire** : si l'angle entre $\vec{u}$ et $\vec{v}$ est obtus, le produit scalaire est **négatif** (car $\cos\theta < 0$). Très utile pour vérifier mentalement.
2. **Confondre $\vec{u} \cdot \vec{v}$ et $\vec{u} \wedge \vec{v}$** : le produit scalaire est un **nombre réel** (pas un vecteur). Le déterminant ($xy' - yx'$, parfois noté $\det$) est utilisé pour la colinéarité.
3. **Orthogonalité dans un repère NON orthonormé** : la formule $xx' + yy'$ ne marche **que** dans un repère orthonormé. Toujours le vérifier.
4. **Théorème d'Al-Kashi — signe du dernier terme** : c'est $-2bc \cos(A)$, avec un **moins**. Si l'angle est obtus, $\cos < 0$, donc ce terme devient positif et $a^2 > b^2 + c^2$.
5. **Confondre côté et angle dans Al-Kashi** : l'angle "$A$" est celui du sommet $A$, et le côté "$a$" est celui opposé à $A$ (donc $a = BC$).
6. **Vecteur orthogonal en coordonnées** : à $(x, y)$ correspond $(-y, x)$ ou $(y, -x)$. Ne pas faire $(y, x)$ (qui n'est pas orthogonal en général).
7. **Démonstration vectorielle** : ne JAMAIS appliquer Pythagore directement sans vérifier qu'il y a bien un angle droit. Utiliser le produit scalaire pour démontrer l'angle droit avant.
8. **Identités** : ne pas oublier que $\vec{u}^{\,2} = \vec{u} \cdot \vec{u} = \|\vec{u}\|^2$. Le carré d'un vecteur est un nombre, pas un vecteur.

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Calculer un produit scalaire à partir des coordonnées (xx' + yy')",
    "Calculer un produit scalaire à partir des normes et de l'angle (||u|| ||v|| cos θ)",
    "Calculer la norme d'un vecteur (sqrt(x^2 + y^2)) et utiliser u.u = ||u||^2",
    "Déterminer l'angle entre deux vecteurs à partir du produit scalaire",
    "Démontrer l'orthogonalité de deux vecteurs (u.v = 0) et trouver un vecteur orthogonal",
    "Trouver un paramètre par orthogonalité / colinéarité (déterminant)",
    "Appliquer le théorème d'Al-Kashi pour une longueur ou un angle",
    "Démontrer une propriété géométrique (parallélogramme, orthocentre) avec le produit scalaire",
], titre="C7 — Produit scalaire : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : **C8 — Géométrie repérée** (le produit scalaire en est le prérequis).*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C7_produit_scalaire.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
