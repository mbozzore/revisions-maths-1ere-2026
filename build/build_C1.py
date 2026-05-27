#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C1_suites.ipynb à partir de sources/C1_suites_revision.md.

GABARIT DE RÉFÉRENCE pour les chapitres C2..C9. Conventions :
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
md(r"""# 📐 C1 — Suites numériques
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Reconnaître une suite arithmétique ou géométrique, donner $u_0$ et la raison.
- Calculer $u_n$ en fonction de $n$ (formules explicites).
- Calculer la somme de termes consécutifs (arithmétique et géométrique).
- Étudier le sens de variation et la limite intuitive d'une suite.
- Modéliser une situation (capital, médicament…) et chercher un seuil avec Python.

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
| Terme arithmétique | $u_n = u_0 + nr$ |
| Somme arithmétique | $S = (\text{nb termes}) \times \dfrac{\text{premier} + \text{dernier}}{2}$ |
| Terme géométrique | $u_n = u_0 \cdot q^n$ |
| Somme géométrique ($q \neq 1$) | $S = u_0 \cdot \dfrac{1 - q^{\,n+1}}{1 - q}$ |
| Cas particulier | $1 + 2 + \ldots + n = \dfrac{n(n+1)}{2}$ |
| Limite de $q^n$ | si $|q| < 1$ : tend vers $0$ ; si $q > 1$ : tend vers $+\infty$ |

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
md(r"""## 📊 Visualiser les suites

Avant les exercices, deux graphiques pour ancrer l'intuition : la différence
entre croissance **linéaire** (arithmétique) et **exponentielle** (géométrique),
puis la **convergence** d'une suite géométrique de raison $|q| < 1$.""")

code(r"""# Nuage de points : arithmétique vs géométrique (10 premiers termes)
n = np.arange(0, 11)
arith = 2 + 3 * n          # arithmétique : u0 = 2, r = 3
geom = 2 * 1.5 ** n        # géométrique : u0 = 2, q = 1,5

fig, ax = plt.subplots()
ax.plot(n, arith, color=BLEU, alpha=0.35)
ax.plot(n, geom, color=ORANGE, alpha=0.35)
ax.scatter(n, arith, color=BLEU, s=55, label=r"arithmétique : $u_n = 2 + 3n$ (linéaire)")
ax.scatter(n, geom, color=ORANGE, s=55, label=r"géométrique : $u_n = 2 \cdot 1{,}5^{\,n}$ (exponentielle)")
ax.set_title("Croissance linéaire (arithmétique) vs exponentielle (géométrique)")
ax.set_xlabel("n"); ax.set_ylabel(r"$u_n$"); ax.legend()
plt.show()""")

code(r"""# Convergence vers 0 d'une suite géométrique de raison 1/2
n = np.arange(0, 21)
u = 4 * (1/2) ** n

plt.figure()
plt.plot(n, u, 'o-', color=VERT, label=r"$u_n = 4 \cdot (1/2)^{\,n}$")
plt.axhline(0, color=ROUGE, ls='--', label="limite : 0")
plt.title(r"Convergence vers 0 ($|q| = 1/2 < 1$)")
plt.xlabel("n"); plt.ylabel(r"$u_n$"); plt.legend()
plt.show()""")

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Formule du terme général : arithmétique ? géométrique ?</summary>

- Arithmétique : $u_n = u_0 + nr$
- Géométrique : $u_n = u_0 \cdot q^n$

</details>

<details><summary><b>Flashcard 2</b> — À quelle condition une suite géométrique de raison $q$ a-t-elle pour limite 0 ?</summary>

Lorsque $|q| < 1$. (Vérifier en **valeur absolue** : $q = -0{,}5$ convient aussi.)

</details>

<details><summary><b>Flashcard 3</b> — Que vaut $1 + 2 + 3 + \ldots + n$ ?</summary>

$$1 + 2 + \ldots + n = \dfrac{n(n+1)}{2}$$

</details>

<details><summary><b>Flashcard 4</b> — Règles sur les puissances (prérequis) ?</summary>

$$a^m \cdot a^n = a^{m+n} \qquad (a^m)^n = a^{mn} \qquad a^{-n} = \dfrac{1}{a^n}$$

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
md(r"""### Exercice 1 — Reconnaître la nature ★
**Thème** : Identifier arithmétique vs géométrique

On considère les quatre suites définies par :
- $(a_n)$ : $a_n = 3n + 2$
- $(b_n)$ : $b_n = 2 \cdot 5^n$
- $(c_n)$ : $c_n = n^2 + 1$
- $(d_n)$ : $d_{n+1} = d_n - 4$ avec $d_0 = 10$

1. Pour chaque suite, déterminer si elle est arithmétique, géométrique ou ni l'une ni l'autre.
2. Pour celles qui sont arithmétiques ou géométriques, donner $u_0$ et la raison.""")

code(r"""# À toi de jouer — calcule À LA MAIN d'abord, ce code sert à vérifier.
# Indice : regarde les DIFFÉRENCES (arithmétique ?) et les RAPPORTS (géométrique ?)
#          des premiers termes.

# À COMPLÉTER : calcule les 5 premiers termes de chaque suite
# a = [3*n + 2 for n in range(5)]
# print("a :", a, "| différences :", np.diff(a))

print("Cherche d'abord à la main, puis décommente pour vérifier.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Analyse de chaque suite :
- $(a_n)$ : $a_n = 3n + 2$. On a $a_{n+1} - a_n = 3(n+1) + 2 - (3n+2) = 3$. **Arithmétique** de raison $r = 3$, $a_0 = 2$.
- $(b_n)$ : $b_n = 2 \cdot 5^n$. On a $\dfrac{b_{n+1}}{b_n} = \dfrac{2 \cdot 5^{n+1}}{2 \cdot 5^n} = 5$. **Géométrique** de raison $q = 5$, $b_0 = 2$.
- $(c_n)$ : $c_n = n^2 + 1$. $c_0 = 1$, $c_1 = 2$, $c_2 = 5$. Différences : $1, 3$ (non constante). Rapports : $2,\ 2{,}5$ (non constant). **Ni arithmétique, ni géométrique**.
- $(d_n)$ : $d_{n+1} - d_n = -4$. **Arithmétique** de raison $r = -4$, $d_0 = 10$.

**2.** Récapitulatif :

| Suite | Nature | $u_0$ | Raison |
|---|---|---|---|
| $a$ | Arithmétique | 2 | 3 |
| $b$ | Géométrique | 2 | 5 |
| $c$ | Ni l'une ni l'autre | — | — |
| $d$ | Arithmétique | 10 | $-4$ |

</details>""")

code(r"""# 🔎 Vérification
for nom, f in [("a_n = 3n+2",   lambda n: 3*n + 2),
               ("b_n = 2*5^n",  lambda n: 2*5**n),
               ("c_n = n^2+1",  lambda n: n**2 + 1),
               ("d_n=10-4n",    lambda n: 10 - 4*n)]:
    termes = [f(n) for n in range(5)]
    diffs = np.diff(termes)
    ratios = [termes[i+1]/termes[i] for i in range(len(termes)-1)]
    arith = len(set(diffs.tolist())) == 1
    geom = all(abs(r - ratios[0]) < 1e-9 for r in ratios)
    nature = "arithmétique" if arith else ("géométrique" if geom else "ni l'une ni l'autre")
    print(f"{nom:12s} {termes}  ->  {nature}")""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Application directe arithmétique ★
**Thème** : Formule du terme général et somme

Soit $(u_n)$ une suite arithmétique de premier terme $u_0 = 5$ et de raison $r = 3$.

1. Calculer $u_1$, $u_2$, $u_{10}$.
2. Exprimer $u_n$ en fonction de $n$.
3. Calculer $S = u_0 + u_1 + u_2 + \ldots + u_{10}$ (somme des 11 premiers termes).""")

code(r"""# Données
u0, r = 5, 3
# À COMPLÉTER :
# u1  = ...
# u2  = ...
# u10 = ...
# S   = (nb de termes) * (premier + dernier) / 2   # attention : 11 termes de u0 à u10
print("Données : u0 =", u0, ", r =", r)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Calculs :
- $u_1 = u_0 + r = 5 + 3 = 8$
- $u_2 = u_1 + r = 8 + 3 = 11$
- $u_{10} = u_0 + 10r = 5 + 30 = 35$

**2.** Formule générale : $u_n = 5 + 3n$.

**3.** Somme des 11 premiers termes (de $u_0$ à $u_{10}$) :
$$S = 11 \times \dfrac{u_0 + u_{10}}{2} = 11 \times \dfrac{5 + 35}{2} = 11 \times 20 = 220$$

</details>""")

code(r"""# 🔎 Vérification
u0, r = 5, 3
u1, u2, u10 = u0 + r, u0 + 2*r, u0 + 10*r
S = 11 * (u0 + u10) / 2
print(f"u1 = {u1} | u2 = {u2} | u10 = {u10}")
print(f"u_n = 5 + 3n   |   Somme des 11 premiers termes : S = {S:.0f}")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Application directe géométrique ★
**Thème** : Suite géométrique simple

Soit $(v_n)$ une suite géométrique de premier terme $v_0 = 4$ et de raison $q = \dfrac{1}{2}$.

1. Calculer $v_1$, $v_2$, $v_3$, $v_4$.
2. Exprimer $v_n$ en fonction de $n$.
3. Que peut-on dire du comportement de $v_n$ quand $n$ devient très grand ?""")

code(r"""# Données
v0, q = Fraction(4), Fraction(1, 2)
# À COMPLÉTER : calcule v1..v4 (utilise v0 * q**n) puis conclus sur la limite
# v = [v0 * q**n for n in range(5)]
print("Données : v0 =", v0, ", q =", q)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Calculs :
- $v_1 = 4 \times \dfrac{1}{2} = 2$
- $v_2 = 2 \times \dfrac{1}{2} = 1$
- $v_3 = 1 \times \dfrac{1}{2} = \dfrac{1}{2}$
- $v_4 = \dfrac{1}{2} \times \dfrac{1}{2} = \dfrac{1}{4}$

**2.** Formule générale : $v_n = 4 \cdot \left(\dfrac{1}{2}\right)^n = \dfrac{4}{2^n} = 2^{2-n}$.

**3.** Comme $\left|\dfrac{1}{2}\right| < 1$, on a $\left(\dfrac{1}{2}\right)^n \to 0$ quand $n \to +\infty$, donc $v_n \to 0$ : la suite décroît vers 0.

</details>""")

code(r"""# 🔎 Vérification
v0, q = Fraction(4), Fraction(1, 2)
v = [v0 * q**n for n in range(5)]
print("v0..v4 :", [str(x) for x in v])
print("v_n = 4*(1/2)^n = 2^(2-n)  ->  tend vers 0 car |q| < 1")""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Reconnaître une situation ★★
**Thème** : Modélisation arithmétique

Marie place 200 € sur un compte épargne le 1er janvier. Chaque mois, elle ajoute 50 €.

On note $c_n$ le capital sur le compte au début du mois $n$, avec $c_0 = 200$ (montant initial le 1er janvier).

1. Calculer $c_1$, $c_2$, $c_3$.
2. La suite $(c_n)$ est-elle arithmétique, géométrique, ou ni l'une ni l'autre ? Justifier.
3. Exprimer $c_n$ en fonction de $n$.
4. Au bout de combien de mois Marie aura-t-elle plus de 1000 € ?""")

code(r"""# Données
c0, ajout = 200, 50
# À COMPLÉTER :
# c1, c2, c3 = ...
# c_n = c0 + ajout * n
# Cherche le plus petit n tel que c_n > 1000 (résous 200 + 50 n > 1000)
print("Données : c0 =", c0, ", ajout mensuel =", ajout)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Capital chaque mois :
- $c_1 = 200 + 50 = 250$
- $c_2 = 250 + 50 = 300$
- $c_3 = 300 + 50 = 350$

**2.** $c_{n+1} - c_n = 50$ (constant). Donc $(c_n)$ est **arithmétique** de raison $r = 50$.

**3.** $c_n = c_0 + nr = 200 + 50n$.

**4.** On cherche $n$ tel que $c_n > 1000$ :
$$200 + 50n > 1000 \iff 50n > 800 \iff n > 16$$
Donc dès le **17ème mois** (en comptant à partir de $n = 0$ pour le 1er janvier), soit après 17 versements mensuels.

</details>""")

code(r"""# 🔎 Vérification
c0, ajout = 200, 50
print("c1, c2, c3 :", c0 + ajout, c0 + 2*ajout, c0 + 3*ajout)
n = 0
while c0 + ajout * n <= 1000:
    n += 1
print("c_n = 200 + 50n  ->  premier n avec c_n > 1000 :", n, "(le 17e mois)")""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Reconnaître une situation ★★
**Thème** : Modélisation géométrique (intérêts composés)

Paul place 1000 € sur un livret au taux annuel de 4 %. Les intérêts sont composés (capitalisés) chaque année.

On note $C_n$ le capital au bout de $n$ années, avec $C_0 = 1000$.

1. Calculer $C_1$ et $C_2$.
2. Justifier que $(C_n)$ est une suite géométrique. Donner sa raison.
3. Exprimer $C_n$ en fonction de $n$.
4. Calculer mentalement $C_5$ sachant que $1{,}04^5 \approx 1{,}217$. Que représente cette valeur ?""")

code(r"""# Données
C0, taux = 1000, 0.04
# À COMPLÉTER : coefficient multiplicateur = 1 + taux  (attention : 1,04 et pas 0,04 !)
# C1 = C0 * (1 + taux) ; C2 = ... ; C_n = C0 * (1+taux)**n
print("Données : C0 =", C0, ", taux annuel =", taux)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Calculs :
- $C_1 = C_0 \times (1 + 0{,}04) = 1000 \times 1{,}04 = 1040$ €
- $C_2 = C_1 \times 1{,}04 = 1040 \times 1{,}04 = 1081{,}60$ €

**2.** Chaque année, le capital est multiplié par $1{,}04$ (coefficient multiplicateur). Donc $C_{n+1} = 1{,}04 \cdot C_n$ : suite **géométrique** de raison $q = 1{,}04$.

**3.** $C_n = 1000 \cdot 1{,}04^n$.

**4.** $C_5 = 1000 \cdot 1{,}04^5 \approx 1000 \times 1{,}217 = 1217$ €. C'est le capital au bout de 5 ans, soit un gain de 217 € d'intérêts cumulés.

</details>""")

code(r"""# 🔎 Vérification
C0, q = 1000, 1.04
print(f"C1 = {C0*q:.2f} €   |   C2 = {C0*q**2:.2f} €")
print(f"C_n = 1000 * 1,04^n   ->   C5 ≈ {C0*q**5:.2f} € (≈ 1217 € avec 1,04^5 ≈ 1,217)")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Variations ★★
**Thème** : Sens de variation d'une suite

Soit la suite $(u_n)$ définie par $u_n = \dfrac{n}{n+1}$ pour $n \geq 0$.

1. Calculer $u_0$, $u_1$, $u_2$ et $u_3$.
2. La suite semble-t-elle croissante ou décroissante ? Faire une conjecture.
3. Calculer $u_{n+1} - u_n$ et démontrer la conjecture.
4. Que vaut $u_n$ quand $n$ devient très grand ? (limite intuitive)""")

code(r"""# À COMPLÉTER : calcule u0..u3 (en fractions, c'est plus parlant)
# u = [Fraction(n, n+1) for n in range(4)]
# La suite est-elle croissante ? étudie le signe de u_{n+1} - u_n
print("Calcule u0..u3 à la main, conjecture le sens de variation, puis vérifie.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Calculs : $u_0 = 0$, $u_1 = \dfrac{1}{2}$, $u_2 = \dfrac{2}{3}$, $u_3 = \dfrac{3}{4}$.

**2.** Conjecture : la suite semble **croissante**.

**3.** Calcul de $u_{n+1} - u_n$ :
$$u_{n+1} - u_n = \dfrac{n+1}{n+2} - \dfrac{n}{n+1} = \dfrac{(n+1)^2 - n(n+2)}{(n+2)(n+1)} = \dfrac{n^2 + 2n + 1 - n^2 - 2n}{(n+1)(n+2)} = \dfrac{1}{(n+1)(n+2)}$$
Cette expression est strictement positive pour tout $n \geq 0$. Donc $u_{n+1} > u_n$ : la suite est **strictement croissante**.

**4.** Quand $n \to +\infty$ : $u_n = \dfrac{n}{n+1} = \dfrac{1}{1 + \frac{1}{n}}$. Comme $\dfrac{1}{n} \to 0$, on a $u_n \to 1$.

</details>""")

code(r"""# 🔎 Vérification
for n in range(4):
    print(f"u_{n} = {Fraction(n, n+1)}")
print("u_(n+1) - u_n = 1/((n+1)(n+2)) > 0  ->  strictement croissante")
print("u_n = 1/(1 + 1/n)  ->  tend vers 1")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Somme géométrique ★★★
**Thème** : Calcul d'une somme géométrique

On considère la somme :
$$S = 1 + \frac{1}{3} + \frac{1}{9} + \frac{1}{27} + \frac{1}{81}$$

1. Justifier que $S$ est la somme des premiers termes d'une suite géométrique. Préciser $u_0$, $q$ et le nombre de termes.
2. Appliquer la formule de la somme pour calculer $S$ sous forme de fraction irréductible.
3. Quelle serait la valeur de $S$ si on poursuivait la somme indéfiniment ? (formule intuitive : $\dfrac{u_0}{1-q}$ pour $|q|<1$)""")

code(r"""# À COMPLÉTER : 5 termes, u0 = 1, q = 1/3
# Applique S = u0 * (1 - q**5) / (1 - q)  avec des fractions pour un résultat exact
# q = Fraction(1, 3)
print("u0 = 1, q = 1/3, 5 termes (de u0 à u4).")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** On reconnaît une suite géométrique de premier terme $u_0 = 1$ et de raison $q = \dfrac{1}{3}$. La somme comporte **5 termes** (de $u_0$ à $u_4$).

**2.** Formule :
$$S = 1 \cdot \dfrac{1 - \left(\frac{1}{3}\right)^5}{1 - \frac{1}{3}} = \dfrac{1 - \frac{1}{243}}{\frac{2}{3}} = \dfrac{\frac{242}{243}}{\frac{2}{3}} = \dfrac{242}{243} \times \dfrac{3}{2} = \dfrac{726}{486} = \dfrac{121}{81}$$
Vérification : $\dfrac{121}{81} \approx 1{,}494$ (proche de la limite $\frac{3}{2}$).

**3.** Limite : $\dfrac{u_0}{1-q} = \dfrac{1}{1 - \frac{1}{3}} = \dfrac{1}{\frac{2}{3}} = \dfrac{3}{2}$.

</details>""")

code(r"""# 🔎 Vérification
q = Fraction(1, 3)
S = sum(q**k for k in range(5))
print("S =", S, "≈", round(float(S), 4))
print("Par la formule (1 - (1/3)^5)/(1 - 1/3) =", (1 - q**5) / (1 - q))
print("Somme infinie u0/(1-q) = 1/(1 - 1/3) =", 1 / (1 - q))""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Seuil et Python ★★★
**Thème** : Recherche de seuil par algorithme

On considère la suite $(u_n)$ définie par $u_0 = 2$ et $u_{n+1} = 1{,}5 \cdot u_n$.

1. Quelle est la nature de cette suite ? Donner sa raison.
2. Exprimer $u_n$ en fonction de $n$.
3. Compléter le programme Python ci-dessous pour qu'il renvoie le plus petit entier $n$ tel que $u_n > 100$.
4. Sans exécuter, donner la valeur retournée (on donne : $1{,}5^{10} \approx 57{,}7$, $1{,}5^{11} \approx 86{,}5$, $1{,}5^{12} \approx 130$).""")

code(r"""# À COMPLÉTER — complète la boucle pour renvoyer le plus petit n tel que u_n > 100
def seuil():
    u = 2
    n = 0
    # while u <= ... :      # quelle condition d'arrêt ?
    #     u = ...           # comment passe-t-on de u_n à u_(n+1) ? (raison q = 1,5)
    #     n = ...           # n'oublie pas d'incrémenter le compteur !
    return n

print("Complète la fonction seuil() ci-dessus, puis appelle-la : seuil()")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $(u_n)$ est une suite **géométrique** de raison $q = 1{,}5$, premier terme $u_0 = 2$.

**2.** $u_n = 2 \cdot 1{,}5^n$.

**3.** Programme complété :
```python
def seuil():
    u = 2
    n = 0
    while u <= 100:
        u = 1.5 * u
        n = n + 1
    return n
```

**4.** On cherche le plus petit $n$ tel que $2 \cdot 1{,}5^n > 100$, soit $1{,}5^n > 50$.
- $1{,}5^{10} \approx 57{,}7 > 50$ ✓
- $1{,}5^{9} \approx 38{,}5 < 50$ ✗

Donc $n = 10$. Le programme renvoie **10**.

</details>""")

code(r"""# 🔎 Vérification
def seuil():
    u, n = 2, 0
    while u <= 100:
        u = 1.5 * u
        n += 1
    return n

print("Le programme renvoie n =", seuil())
for k in (9, 10):
    print(f"  u_{k} = 2 * 1,5^{k} ≈ {2 * 1.5**k:.1f}")""", hide=True)

# ---- Slider interactif seuil ----
md(r"""#### 🎚️ Pour expérimenter : nombre d'itérations en fonction de $u_0$, $q$ et du seuil
Déplace les curseurs pour voir comment le rang $n$ où la suite dépasse le seuil évolue.""")

code(r"""def nb_iterations(u0, q, seuil):
    u, n = u0, 0
    while u <= seuil and n < 1000:   # garde-fou anti boucle infinie
        u = q * u
        n += 1
    return n

def montre_seuil(u0=2.0, q=1.5, seuil=100.0):
    n = nb_iterations(u0, q, seuil)
    rangs = np.arange(0, n + 1)
    valeurs = u0 * q ** rangs
    plt.figure()
    plt.plot(rangs, valeurs, 'o-', color=BLEU, label=f"$u_n = {u0:g} \\cdot {q:g}^n$")
    plt.axhline(seuil, color=ROUGE, ls='--', label=f"seuil = {seuil:g}")
    plt.title(f"Premier rang où $u_n$ dépasse le seuil : n = {n}")
    plt.xlabel("n"); plt.ylabel(r"$u_n$"); plt.legend()
    plt.show()

widgets.interact(
    montre_seuil,
    u0=widgets.FloatSlider(min=1, max=10, step=1, value=2, description="u0"),
    q=widgets.FloatSlider(min=1.1, max=3, step=0.1, value=1.5, description="q"),
    seuil=widgets.FloatSlider(min=20, max=500, step=10, value=100, description="seuil"),
);""")

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Suite arithmético-géométrique ★★★★
**Thème** : Étude d'une suite par changement de variable

On considère la suite $(u_n)$ définie par $u_0 = 1$ et $u_{n+1} = 2u_n + 3$.

1. Calculer $u_1$, $u_2$, $u_3$.
2. La suite $(u_n)$ est-elle arithmétique ? Géométrique ? Justifier.
3. On pose $v_n = u_n + 3$. Calculer $v_0$, $v_1$, $v_2$.
4. Démontrer que $(v_n)$ est une suite géométrique. Préciser sa raison.
5. En déduire $v_n$ puis $u_n$ en fonction de $n$.
6. Que vaut $u_{10}$ ? (on donne $2^{10} = 1024$)""")

code(r"""# À COMPLÉTER : calcule u1, u2, u3 par récurrence, puis v_n = u_n + 3
# u = 1
# for _ in range(3):
#     u = 2*u + 3
#     print(u)
print("u0 = 1, u_(n+1) = 2 u_n + 3. Pense à la suite auxiliaire v_n = u_n + 3.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $u_1 = 2 \times 1 + 3 = 5$, $u_2 = 2 \times 5 + 3 = 13$, $u_3 = 2 \times 13 + 3 = 29$.

**2.** $u_1 - u_0 = 4$ mais $u_2 - u_1 = 8$ → **pas arithmétique**. $\dfrac{u_1}{u_0} = 5$ mais $\dfrac{u_2}{u_1} = \dfrac{13}{5}$ → **pas géométrique**.

**3.** $v_0 = u_0 + 3 = 4$, $v_1 = u_1 + 3 = 8$, $v_2 = u_2 + 3 = 16$.

**4.** Démonstration :
$$v_{n+1} = u_{n+1} + 3 = (2u_n + 3) + 3 = 2u_n + 6 = 2(u_n + 3) = 2 v_n$$
Donc $(v_n)$ est géométrique de raison $q = 2$, premier terme $v_0 = 4$.

**5.** $v_n = 4 \cdot 2^n = 2^{n+2}$, puis $u_n = v_n - 3 = 2^{n+2} - 3$.

**6.** $u_{10} = 2^{12} - 3 = 4096 - 3 = 4093$.

</details>""")

code(r"""# 🔎 Vérification
u = 1
suite = [u]
for _ in range(3):
    u = 2*u + 3
    suite.append(u)
print("u0..u3 :", suite)
print("v_n = u_n + 3 :", [x + 3 for x in suite], "-> géométrique de raison 2")
print("u_n = 2^(n+2) - 3   ->   u_10 =", 2**12 - 3)""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Modélisation médicament

Un patient prend chaque matin un médicament. Chaque prise apporte 30 mg du principe actif dans le sang. Au cours de la journée (24h), 60 % du principe actif présent est éliminé par l'organisme.

On note $u_n$ la quantité (en mg) de principe actif dans le sang juste après la $n$-ième prise (avec $u_1 = 30$ pour la première prise).

**Partie A — Modélisation**
1. Justifier que $u_{n+1} = 0{,}4 \cdot u_n + 30$.
2. Calculer $u_2$ et $u_3$. (Sans calculatrice, mentalement.)

**Partie B — Étude de la suite auxiliaire**
3. On pose $v_n = u_n - 50$. Démontrer que $(v_n)$ est géométrique de raison $0{,}4$.
4. Exprimer $v_n$ puis $u_n$ en fonction de $n$.

**Partie C — Comportement à long terme**
5. Que vaut la limite de $u_n$ quand $n$ devient très grand ? Interpréter.
6. Le traitement est efficace si la quantité reste au-dessus de 40 mg juste après chaque prise. À partir de quelle prise est-ce vérifié ? (utiliser $0{,}4^3 = 0{,}064$ et $0{,}4^2 = 0{,}16$)""")

code(r"""# À COMPLÉTER : élimination de 60 % => il RESTE 40 % => coefficient 0,4 (pas 0,6 !)
# u = 30                      # u1
# for _ in range(...):
#     u = 0.4 * u + 30
#     print(u)
print("u1 = 30, u_(n+1) = 0,4 u_n + 30. Suite auxiliaire : v_n = u_n - 50.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** Juste avant la prise du jour $n+1$, il reste 40 % de la quantité de la veille (60 % éliminé), soit $0{,}4 \cdot u_n$. On ajoute la nouvelle prise de 30 mg :
$$u_{n+1} = 0{,}4 \cdot u_n + 30$$

**2.** $u_2 = 0{,}4 \times 30 + 30 = 42$ mg ; $u_3 = 0{,}4 \times 42 + 30 = 46{,}8$ mg.

**Partie B**

**3.** $v_{n+1} = u_{n+1} - 50 = (0{,}4 u_n + 30) - 50 = 0{,}4 u_n - 20 = 0{,}4(u_n - 50) = 0{,}4 \cdot v_n$.
Donc $(v_n)$ est géométrique de raison $q = 0{,}4$, avec $v_1 = u_1 - 50 = -20$.

**4.** $v_n = -20 \cdot 0{,}4^{\,n-1}$ (suite indexée à partir de $n=1$), puis $u_n = 50 - 20 \cdot 0{,}4^{\,n-1}$.

**Partie C**

**5.** Comme $|0{,}4| < 1$, $0{,}4^{\,n-1} \to 0$, donc $u_n \to 50$ mg : la quantité juste après la prise se stabilise autour de 50 mg.

**6.** $u_n > 40 \iff 50 - 20 \cdot 0{,}4^{\,n-1} > 40 \iff 0{,}4^{\,n-1} < 0{,}5$. Pour $n = 2$ : $0{,}4^1 = 0{,}4 < 0{,}5$ ✓ (et $u_2 = 42 > 40$). Donc dès la **2ème prise**.

</details>""")

code(r"""# 🔎 Vérification
u = 30                      # u1
quantites = [u]
for _ in range(9):
    u = 0.4 * u + 30
    quantites.append(u)
print("u1..u10 :", [round(x, 3) for x in quantites])
print(f"u2 = {quantites[1]:.1f} mg | u3 = {quantites[2]:.1f} mg")
print("u_n = 50 - 20 * 0,4^(n-1)  ->  tend vers 50 mg ; u2 = 42 > 40 -> efficace dès la 2e prise")""", hide=True)

# ---- Viz médicament ----
code(r"""# Modèle médicament : accumulation sur 10 prises
n = np.arange(1, 11)
u = 50 - 20 * 0.4 ** (n - 1)
plt.figure()
plt.plot(n, u, 'o-', color=VERT, label=r"quantité $u_n$ (mg) après la $n$-ième prise")
plt.axhline(50, color=ROUGE, ls='--', label="limite asymptotique : 50 mg")
plt.axhline(40, color=ORANGE, ls=':', label="seuil d'efficacité : 40 mg")
plt.title("Modèle médicament : le principe actif se stabilise vers 50 mg")
plt.xlabel("n-ième prise"); plt.ylabel("mg dans le sang")
plt.xticks(n); plt.legend()
plt.show()""")

# ---------------------------------------------------------------------------
# 6. QCM
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C1 = [
    {"q": r"Soit $(u_n)$ arithmétique avec $u_0 = 5$ et $r = 3$. Alors $u_{10}$ vaut :",
     "options": {"a": "$30$", "b": "$33$", "c": "$35$", "d": "$38$"},
     "correct": "c", "explication": r"$u_{10} = 5 + 10 \times 3 = 35$."},
    {"q": r"Soit $(v_n)$ géométrique avec $v_0 = 2$ et $q = 3$. Alors $v_4$ vaut :",
     "options": {"a": "$24$", "b": "$54$", "c": "$162$", "d": "$486$"},
     "correct": "c", "explication": r"$v_4 = 2 \times 3^4 = 2 \times 81 = 162$."},
    {"q": r"La suite définie par $u_{n+1} = u_n + 5$ et $u_0 = 1$ est :",
     "options": {"a": "arithmétique de raison 1", "b": "arithmétique de raison 5",
                 "c": "géométrique de raison 5", "d": "ni arithmétique, ni géométrique"},
     "correct": "b", "explication": r"$u_{n+1} - u_n = 5$ constant → arithmétique de raison 5."},
    {"q": r"La somme $1 + 2 + 3 + \ldots + 100$ vaut :",
     "options": {"a": "$5000$", "b": "$5050$", "c": "$10000$", "d": "$10100$"},
     "correct": "b", "explication": r"$\dfrac{100 \times 101}{2} = 5050$."},
    {"q": r"La suite géométrique $v_n = \left(\dfrac{1}{3}\right)^n$ a pour limite quand $n \to +\infty$ :",
     "options": {"a": "$0$", "b": "$\dfrac{1}{3}$", "c": "$1$", "d": "$+\infty$"},
     "correct": "a", "explication": r"$|q| < 1$ donc $q^n \to 0$."},
    {"q": r"$(u_n)$ arithmétique avec $u_3 = 7$ et $u_8 = 22$. La raison vaut :",
     "options": {"a": "$2$", "b": "$3$", "c": "$5$", "d": "$15$"},
     "correct": "b", "explication": r"$r = \dfrac{u_8 - u_3}{8 - 3} = \dfrac{15}{5} = 3$."},
    {"q": r"Pour une suite géométrique $u_0 = 1$, $q = 2$, la somme $u_0 + u_1 + u_2 + u_3 + u_4$ vaut :",
     "options": {"a": "$15$", "b": "$16$", "c": "$31$", "d": "$32$"},
     "correct": "c", "explication": r"$1 + 2 + 4 + 8 + 16 = 31 = 2^5 - 1$."},
    {"q": r"Soit $u_n = \dfrac{n}{n+1}$. La suite est :",
     "options": {"a": "strictement croissante", "b": "strictement décroissante",
                 "c": "constante", "d": "ni croissante ni décroissante"},
     "correct": "a", "explication": r"$u_{n+1} - u_n = \dfrac{1}{(n+1)(n+2)} > 0$."},
    {"q": r"Parmi les suites suivantes, laquelle n'est ni arithmétique, ni géométrique ?",
     "options": {"a": "$u_n = 2n + 1$", "b": "$u_n = 3 \times 2^n$",
                 "c": "$u_n = n^2$", "d": "$u_n = 5$"},
     "correct": "c", "explication": r"Différences non constantes ($1, 3, 5, \ldots$) et rapports non constants."},
    {"q": r"Le programme : `u=1; n=0` ; `while u<50: u=2*u; n=n+1` ; `print(n)` renvoie :",
     "options": {"a": "$5$", "b": "$6$", "c": "$50$", "d": "$64$"},
     "correct": "b", "explication": r"$u$ prend $1,2,4,8,16,32,64$ : la condition devient fausse à $u=64$, après 6 itérations."},
]

quiz_interactif(questions_C1, titre="C1 — Suites : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Confondre les indices** : $u_n = u_0 + nr$ si on part de $u_0$, mais $u_n = u_1 + (n-1)r$ si on part de $u_1$. **Toujours regarder où commence l'indexation.**
2. **Oublier le nombre de termes dans une somme** : de $u_0$ à $u_n$, il y a $n+1$ termes (pas $n$).
3. **Inverser le quotient pour le test géométrique** : c'est $\dfrac{u_{n+1}}{u_n}$ (le suivant ÷ le précédent), constant.
4. **Coefficient multiplicateur** : une hausse de 4 % donne un coefficient de **1,04** (pas 0,04 !).
5. **Élimination de 60 %** = il reste **40 %** = coefficient **0,4** (pas 0,6 !).
6. **Suite arithmético-géométrique** : ne jamais oublier la suite auxiliaire $v_n$ pour s'y ramener.
7. **Limite de $q^n$** : $q^n \to 0$ **ssi** $|q| < 1$ (vérifier en valeur absolue : $q = -0{,}5$ convient).
8. **Boucle `while` en Python** : ne pas oublier d'incrémenter le compteur, sinon boucle infinie.

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Reconnaître si une suite est arithmétique ou géométrique (différences / rapports)",
    "Calculer u_n avec la formule explicite (arithmétique et géométrique)",
    "Calculer la somme de termes consécutifs (arithmétique et géométrique)",
    "Étudier le sens de variation par le signe de u_(n+1) - u_n",
    "Déterminer la limite intuitive d'une suite géométrique selon |q|",
    "Modéliser une situation (capital, médicament) par une suite",
    "Compléter / écrire un programme Python de recherche de seuil",
    "Étudier une suite arithmético-géométrique via une suite auxiliaire",
], titre="C1 — Suites : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : **C3 — Dérivation** (transversal) ou **C2 — Second degré**.*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C1_suites.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
