#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit A0_automatismes_QCM.ipynb à partir de
sources/automatismes_QCM_revision.md.

A0 = Partie 1 de l'épreuve (QCM d'automatismes, 6 pts, niveau Seconde).
Contrairement aux chapitres C1..C9 (10 exercices rédigés), A0 est centré sur
l'entraînement QCM : un mémo de calcul mental, puis les **60 questions** de la
source réparties en 8 QCM interactifs par domaine (A..H), un examen blanc mixte
chronométré, le récapitulatif ultime et la checklist.

Conventions identiques au gabarit build_C1.py :
  - md(texte)            : cellule Markdown (LaTeX $...$ et $$...$$)
  - code(src)            : cellule de code visible — DOIT s'exécuter sans erreur
  - code(src, hide=True) : cellule de code repliée

Fidélité : énoncés, propositions, bonnes réponses et justifications sont
recopiés depuis le .md source (Parties 2 et 3). Aucune question inventée.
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
md(r"""# 🎯 A0 — Automatismes (QCM, Partie 1 de l'épreuve)
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectif de cette partie : sécuriser les 6 points du QCM (30 % de l'épreuve).**

Le QCM porte **quasi exclusivement sur le programme de Seconde** (parfois 1-2
questions de 1ère). C'est le **meilleur retour sur investissement** d'ici le
12 juin : niveau accessible, points sécurisables vite — à condition d'avoir des
**réflexes automatiques**.

- **Partie 1** : 6 points sur 20 · format QCM (~12 questions dans les sujets zéro)
- **Calculatrice interdite** sur toute l'épreuve
- En QCM, pas de demi-mesure : c'est juste ou faux. Une erreur d'inattention = 0,5 pt perdu.

⏱️ **Mode d'emploi** : révise le mémo de calcul mental, puis enchaîne les 8 QCM
par domaine. Termine par l'**examen blanc mixte** chronométré.

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> Réponds <b>de tête</b> à chaque question avant de
valider. Les cellules Python ne servent qu'à <b>vérifier</b> un calcul après coup,
jamais à le faire à ta place.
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
import random
import sys, os

# Permet d'importer outils_revision.py (placé à la racine du dépôt)
sys.path.insert(0, os.getcwd())
from outils_revision import quiz_interactif, checklist

# Style commun à tous les notebooks
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['figure.dpi'] = 110
plt.rcParams['font.size'] = 12
BLEU, ORANGE, VERT, ROUGE = '#1f3b73', '#e67e22', '#1e8449', '#922b21'

print("Environnement prêt ✓  (numpy, matplotlib, ipywidgets)")""")

# ---------------------------------------------------------------------------
# 3. MÉMO DE CALCUL MENTAL
# ---------------------------------------------------------------------------
md(r"""---
## 🧮 Mémo de calcul mental (à connaître par cœur)

Ces tables et réflexes doivent être **instantanés** le jour J. Relis-les avant
chaque session de QCM.""")

md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### Tables indispensables

**Carrés**

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 20 | 25 |
|-----|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|----|----|
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 | 100 | 121 | 144 | 169 | 196 | 225 | 256 | 400 | 625 |

**Cubes utiles** : $1^3=1$, $2^3=8$, $3^3=27$, $4^3=64$, $5^3=125$, $10^3=1000$.

**Puissances de 2** : $2,\ 4,\ 8,\ 16,\ 32,\ 64,\ 128,\ 256,\ 512,\ 1024$ (jusqu'à $2^{10}$).

**Racines** : $\sqrt{2} \approx 1{,}41$ ; $\sqrt{3} \approx 1{,}73$ ; $\sqrt{5} \approx 2{,}24$ ; $\sqrt{10} \approx 3{,}16$.

</div>
""")

md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### Valeurs trigonométriques remarquables

| Angle | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ |
|-------|-----|----|----|----|----|
| $\cos$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |
| $\sin$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ |

### Identités remarquables (dans les deux sens)

| Forme développée | Forme factorisée |
|------------------|------------------|
| $a^2 + 2ab + b^2$ | $(a + b)^2$ |
| $a^2 - 2ab + b^2$ | $(a - b)^2$ |
| $a^2 - b^2$ | $(a - b)(a + b)$ |

### Pourcentages — coefficients multiplicateurs

| Évolution | Coeff. | | Évolution | Coeff. |
|---|---|---|---|---|
| $+10\%$ | $\times 1{,}1$ | | $-10\%$ | $\times 0{,}9$ |
| $+20\%$ | $\times 1{,}2$ | | $-20\%$ | $\times 0{,}8$ |
| $+50\%$ | $\times 1{,}5$ | | $-50\%$ | $\times 0{,}5$ |
| $+100\%$ | $\times 2$ | | $-100\%$ | $\times 0$ |

➡️ **Évolutions successives : on MULTIPLIE les coefficients.** Ex. $+20\%$ puis
$-20\%$ donne $1{,}2 \times 0{,}8 = 0{,}96$, soit $-4\%$ (et non $0\%$).

</div>
""")

md(r"""### ⚡ Astuces de calcul mental

1. **× 5** : multiplier par 10 puis diviser par 2. Ex. $34 \times 5 = 340/2 = 170$.
2. **× 25** : multiplier par 100 puis diviser par 4. Ex. $16 \times 25 = 1600/4 = 400$.
3. **× 11** (nombre à 2 chiffres $\overline{ab}$) : intercaler $a+b$. Ex. $34 \times 11 = 3\,|\,7\,|\,4 = 374$.
4. **Pourcentages** : $x\%$ de $y = y\%$ de $x$. Ex. $8\%$ de $50 = 50\%$ de $8 = 4$.
5. **Diviser une fraction** : multiplier par l'inverse. $\dfrac{a}{b} \div \dfrac{c}{d} = \dfrac{a}{b} \times \dfrac{d}{c}$.

### 🎯 Tactiques jour J

1. **Lis toutes les propositions** avant de répondre — souvent une est absurde, on élimine.
2. **Vérifie l'ordre de grandeur** : un résultat à 1000 quand les choix sont autour de 10 = erreur de virgule/puissance.
3. **Ne t'attarde pas** : ~12 questions en ~30 min ≈ 2,5 min/question. Bloqué > 2 min → marque et reviens-y.
4. **Teste des cas particuliers** ($x = 0, 1, -1$) pour éliminer de mauvaises réponses.
5. **Pas de point négatif** dans les sujets zéro : entre deux propositions, on choisit — jamais de blanc.
""")

# ---- Visualisation : cercle trigonométrique ----
md(r"""#### 📐 Visualiser : le cercle trigonométrique (1er quadrant)
Les angles remarquables se lisent comme l'abscisse ($\cos$) et l'ordonnée
($\sin$) d'un point du cercle de rayon 1.""")

code(r"""fig, ax = plt.subplots(figsize=(7, 7))
theta = np.linspace(0, np.pi / 2, 200)
ax.plot(np.cos(theta), np.sin(theta), color=BLEU, lw=2)

remarquables = [(r"$0$", 0.0), (r"$\pi/6$", np.pi/6), (r"$\pi/4$", np.pi/4),
                (r"$\pi/3$", np.pi/3), (r"$\pi/2$", np.pi/2)]
for label, a in remarquables:
    x, y = np.cos(a), np.sin(a)
    ax.plot([0, x], [0, y], color=ORANGE, alpha=0.5)
    ax.scatter([x], [y], color=ROUGE, s=60, zorder=5)
    ax.annotate(label, (x, y), textcoords="offset points", xytext=(10, 8), fontsize=13)

ax.axhline(0, color='gray', lw=0.6); ax.axvline(0, color='gray', lw=0.6)
ax.set_aspect('equal')
ax.set_xlim(-0.15, 1.25); ax.set_ylim(-0.15, 1.25)
ax.set_xlabel(r"$\cos$"); ax.set_ylabel(r"$\sin$")
ax.set_title("Cercle trigonométrique — angles remarquables")
plt.show()""")

# ---------------------------------------------------------------------------
# 4. FLASHCARDS DE PRÉ-CHAUFFE
# ---------------------------------------------------------------------------
md(r"""---
## 🔥 Flashcards de pré-chauffe

Réponds **dans ta tête** avant d'ouvrir.""")

md(r"""<details><summary><b>Flashcard 1</b> — $(-3)^2$ vaut-il la même chose que $-3^2$ ?</summary>

**Non.** $(-3)^2 = 9$ (le carré d'un négatif est positif) mais $-3^2 = -9$
(priorité : on élève au carré avant le signe).

</details>

<details><summary><b>Flashcard 2</b> — $\sqrt{a+b} = \sqrt{a} + \sqrt{b}$ ?</summary>

**FAUX.** Ex. $\sqrt{9+16} = \sqrt{25} = 5$ mais $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$.

</details>

<details><summary><b>Flashcard 3</b> — Combien de solutions a $x^2 = a$ ?</summary>

Si $a > 0$ : **deux** solutions $\pm\sqrt{a}$. Si $a = 0$ : une seule ($0$).
Si $a < 0$ : **aucune** solution réelle (un carré est toujours $\geq 0$).

</details>

<details><summary><b>Flashcard 4</b> — Une hausse de 4 % correspond à quel coefficient ?</summary>

$\times 1{,}04$ (et non $\times 0{,}04$). Une baisse de 4 % : $\times 0{,}96$.

</details>

<details><summary><b>Flashcard 5</b> — Triplets pythagoriciens à connaître ?</summary>

$(3, 4, 5)$, $(5, 12, 13)$, $(8, 15, 17)$ — et leurs multiples.

</details>
""")

# ---------------------------------------------------------------------------
# 5. LES 60 QUESTIONS — 8 QCM PAR DOMAINE
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 Entraînement QCM — 60 questions par domaine

> Chaque question a 4 propositions, **une seule** est correcte. Choisis ta
> réponse puis clique sur **Valider** : tu obtiens ton score, la bonne réponse
> et une justification courte pour chaque question.""")

# ---- Domaine A ----
md(r"""### Domaine A — Calcul numérique (10 questions)
Fractions, puissances, racines, ordres de grandeur.""")

code(r"""questions_A = [
    {"q": r"$\dfrac{2}{3} + \dfrac{1}{6} = ?$",
     "options": {"a": r"$\dfrac{3}{9}$", "b": r"$\dfrac{5}{6}$", "c": r"$\dfrac{1}{2}$", "d": r"$\dfrac{3}{6}$"},
     "correct": "b", "explication": r"$\dfrac{4}{6} + \dfrac{1}{6} = \dfrac{5}{6}$."},
    {"q": r"$\dfrac{3}{4} - \dfrac{1}{8} = ?$",
     "options": {"a": r"$\dfrac{2}{4}$", "b": r"$\dfrac{1}{4}$", "c": r"$\dfrac{5}{8}$", "d": r"$\dfrac{2}{8}$"},
     "correct": "c", "explication": r"$\dfrac{6}{8} - \dfrac{1}{8} = \dfrac{5}{8}$."},
    {"q": r"$\dfrac{2}{5} \times \dfrac{15}{4} = ?$",
     "options": {"a": r"$\dfrac{3}{2}$", "b": r"$\dfrac{17}{20}$", "c": r"$\dfrac{6}{20}$", "d": r"$\dfrac{30}{9}$"},
     "correct": "a", "explication": r"$\dfrac{30}{20} = \dfrac{3}{2}$ (simplifier avant : $\dfrac{1}{2}\times 3$)."},
    {"q": r"$(-3)^4 = ?$",
     "options": {"a": r"$-12$", "b": r"$-81$", "c": r"$81$", "d": r"$12$"},
     "correct": "c", "explication": r"Exposant pair $\Rightarrow$ résultat positif : $81$."},
    {"q": r"$\dfrac{2^7}{2^4} = ?$",
     "options": {"a": r"$2^3 = 8$", "b": r"$2^{11}$", "c": r"$2$", "d": r"$2^{28}$"},
     "correct": "a", "explication": r"$2^{7-4} = 2^3 = 8$."},
    {"q": r"$\sqrt{72} = ?$",
     "options": {"a": r"$8\sqrt{2}$", "b": r"$6\sqrt{2}$", "c": r"$\sqrt{36 \times 2}$", "d": r"$9\sqrt{2}$"},
     "correct": "b", "explication": r"$\sqrt{36 \times 2} = 6\sqrt{2}$."},
    {"q": r"$\sqrt{50} - \sqrt{18} = ?$",
     "options": {"a": r"$\sqrt{32}$", "b": r"$2\sqrt{2}$", "c": r"$4\sqrt{2}$", "d": r"$8\sqrt{2}$"},
     "correct": "b", "explication": r"$5\sqrt{2} - 3\sqrt{2} = 2\sqrt{2}$."},
    {"q": r"$10^{-3} \times 10^5 = ?$",
     "options": {"a": r"$10^{-15}$", "b": r"$10^2 = 100$", "c": r"$10^8$", "d": r"$10^{-2}$"},
     "correct": "b", "explication": r"$10^{-3+5} = 10^2 = 100$."},
    {"q": r"L'expression $\dfrac{1}{\frac{1}{3}}$ vaut :",
     "options": {"a": r"$\dfrac{1}{3}$", "b": r"$0$", "c": r"$3$", "d": r"$\dfrac{2}{3}$"},
     "correct": "c", "explication": r"Diviser = multiplier par l'inverse : $1 \times 3 = 3$."},
    {"q": r"La valeur exacte de $\sqrt{\dfrac{49}{16}}$ est :",
     "options": {"a": r"$\dfrac{7}{16}$", "b": r"$\dfrac{49}{4}$", "c": r"$\dfrac{7}{4}$", "d": r"$\dfrac{14}{8}$"},
     "correct": "c", "explication": r"$\dfrac{\sqrt{49}}{\sqrt{16}} = \dfrac{7}{4}$."},
]
quiz_interactif(questions_A, titre="Domaine A — Calcul numérique")""")

# ---- Domaine B ----
md(r"""### Domaine B — Calcul littéral (10 questions)
Développement, factorisation, identités remarquables.""")

code(r"""questions_B = [
    {"q": r"Le développement de $(x + 3)^2$ est :",
     "options": {"a": r"$x^2 + 9$", "b": r"$x^2 + 6x + 9$", "c": r"$x^2 + 3x + 9$", "d": r"$x^2 + 6x + 6$"},
     "correct": "b", "explication": r"$x^2 + 2\times x \times 3 + 9$ : ne pas oublier le double produit."},
    {"q": r"Le développement de $(2x - 1)(x + 4)$ est :",
     "options": {"a": r"$2x^2 + 7x - 4$", "b": r"$2x^2 + 9x - 4$", "c": r"$2x^2 - 7x - 4$", "d": r"$2x^2 + 8x - 4$"},
     "correct": "a", "explication": r"$2x^2 + 8x - x - 4 = 2x^2 + 7x - 4$."},
    {"q": r"Une factorisation de $x^2 - 25$ est :",
     "options": {"a": r"$(x - 25)(x + 25)$", "b": r"$(x - 5)^2$", "c": r"$(x - 5)(x + 5)$", "d": r"$x(x - 25)$"},
     "correct": "c", "explication": r"$a^2 - b^2 = (a-b)(a+b)$ avec $b = 5$."},
    {"q": r"Une factorisation de $9x^2 - 6x + 1$ est :",
     "options": {"a": r"$(3x - 1)^2$", "b": r"$(3x + 1)^2$", "c": r"$(9x - 1)^2$", "d": r"$3(x - 1)^2$"},
     "correct": "a", "explication": r"$(3x)^2 - 2\times 3x \times 1 + 1^2 = (3x - 1)^2$."},
    {"q": r"Une factorisation de $x^2(x + 2) - 3(x + 2)$ est :",
     "options": {"a": r"$(x + 2)(x^2 - 3)$", "b": r"$(x + 2)(x^2 + 3)$", "c": r"$(x - 2)(x^2 + 3)$", "d": r"$(x + 2)^2 (x^2 - 3)$"},
     "correct": "a", "explication": r"Facteur commun $(x+2)$ : $(x+2)(x^2 - 3)$."},
    {"q": r"Si $a = 2$ et $b = -3$, alors $a^2 - 2ab + b^2 = ?$",
     "options": {"a": r"$13$", "b": r"$25$", "c": r"$-5$", "d": r"$1$"},
     "correct": "b", "explication": r"$(a-b)^2 = (2-(-3))^2 = 5^2 = 25$."},
    {"q": r"L'expression $\dfrac{2x + 4}{x + 2}$ (pour $x \neq -2$) se simplifie en :",
     "options": {"a": r"$2$", "b": r"$2x$", "c": r"$x + 2$", "d": r"$\dfrac{2x}{x}$"},
     "correct": "a", "explication": r"$\dfrac{2(x+2)}{x+2} = 2$."},
    {"q": r"$3(x - 2) - 2(x + 1) = ?$",
     "options": {"a": r"$x - 4$", "b": r"$x - 8$", "c": r"$5x - 8$", "d": r"$x + 4$"},
     "correct": "b", "explication": r"$3x - 6 - 2x - 2 = x - 8$."},
    {"q": r"$(a - b)^2 - (a + b)^2 = ?$",
     "options": {"a": r"$0$", "b": r"$-4ab$", "c": r"$4ab$", "d": r"$-2b^2$"},
     "correct": "b", "explication": r"$(a^2 - 2ab + b^2) - (a^2 + 2ab + b^2) = -4ab$."},
    {"q": r"$\dfrac{1}{a} + \dfrac{1}{b}$ (avec $a, b \neq 0$) est égal à :",
     "options": {"a": r"$\dfrac{2}{a + b}$", "b": r"$\dfrac{a + b}{ab}$", "c": r"$\dfrac{1}{a + b}$", "d": r"$\dfrac{ab}{a + b}$"},
     "correct": "b", "explication": r"$\dfrac{b}{ab} + \dfrac{a}{ab} = \dfrac{a+b}{ab}$."},
]
quiz_interactif(questions_B, titre="Domaine B — Calcul littéral")""")

# ---- Domaine C ----
md(r"""### Domaine C — Équations & inéquations (8 questions)
1er degré, $x^2 = a$, équations produit, inéquations.""")

code(r"""questions_C = [
    {"q": r"La solution de $3x - 5 = 7$ est :",
     "options": {"a": r"$x = 4$", "b": r"$x = 2$", "c": r"$x = -4$", "d": r"$x = 12$"},
     "correct": "a", "explication": r"$3x = 12 \Rightarrow x = 4$."},
    {"q": r"Les solutions de $x^2 = 49$ sont :",
     "options": {"a": r"$7$ uniquement", "b": r"$-7$ uniquement", "c": r"$7$ et $-7$", "d": r"Pas de solution"},
     "correct": "c", "explication": r"$x^2 = 49 \iff x = \pm 7$."},
    {"q": r"L'équation $(x - 3)(x + 5) = 0$ a pour solutions :",
     "options": {"a": r"$3$ et $5$", "b": r"$-3$ et $-5$", "c": r"$3$ et $-5$", "d": r"$-3$ et $5$"},
     "correct": "c", "explication": r"Produit nul : un facteur nul $\Rightarrow x = 3$ ou $x = -5$."},
    {"q": r"L'ensemble des solutions de $2x - 6 \leq 0$ est :",
     "options": {"a": r"$]-\infty,\, 3]$", "b": r"$[3,\, +\infty[$", "c": r"$]-\infty,\, -3]$", "d": r"$[-3,\, +\infty[$"},
     "correct": "a", "explication": r"$2x \leq 6 \iff x \leq 3$."},
    {"q": r"L'équation $x^2 + 4 = 0$ :",
     "options": {"a": r"a deux solutions", "b": r"a une solution unique", "c": r"n'a pas de solution réelle", "d": r"a pour solution $x = 2$"},
     "correct": "c", "explication": r"$x^2 = -4$ : un carré ne peut être négatif."},
    {"q": r"Résoudre $\dfrac{x}{3} = \dfrac{4}{5}$. Solution :",
     "options": {"a": r"$x = \dfrac{12}{5}$", "b": r"$x = \dfrac{15}{4}$", "c": r"$x = \dfrac{5}{12}$", "d": r"$x = \dfrac{4}{15}$"},
     "correct": "a", "explication": r"Produit en croix : $5x = 12 \Rightarrow x = \dfrac{12}{5}$."},
    {"q": r"Pour quelles valeurs de $x$ a-t-on $x^2 < 9$ ?",
     "options": {"a": r"$x < 3$", "b": r"$x > -3$", "c": r"$-3 < x < 3$", "d": r"$x > 3$ ou $x < -3$"},
     "correct": "c", "explication": r"$x^2 < 9 \iff |x| < 3 \iff -3 < x < 3$."},
    {"q": r"L'équation $2x + 1 = 5x - 8$ a pour solution :",
     "options": {"a": r"$x = 3$", "b": r"$x = -3$", "c": r"$x = \dfrac{7}{3}$", "d": r"$x = \dfrac{9}{7}$"},
     "correct": "a", "explication": r"$9 = 3x \Rightarrow x = 3$."},
]
quiz_interactif(questions_C, titre="Domaine C — Équations & inéquations")""")

# ---- Domaine D ----
md(r"""### Domaine D — Proportions & pourcentages (6 questions)
Coefficients multiplicateurs, évolutions.""")

code(r"""questions_D = [
    {"q": r"Une quantité augmente de $25\%$. Le coefficient multiplicateur est :",
     "options": {"a": r"$1{,}025$", "b": r"$0{,}25$", "c": r"$0{,}75$", "d": r"$1{,}25$"},
     "correct": "d", "explication": r"$1 + 0{,}25 = 1{,}25$."},
    {"q": r"Un article coûtait $80$ €. Son prix baisse de $15\%$. Le nouveau prix est :",
     "options": {"a": r"$68$ €", "b": r"$72$ €", "c": r"$76$ €", "d": r"$65$ €"},
     "correct": "a", "explication": r"$80 \times 0{,}85 = 68$ € (15 % de 80 = 12)."},
    {"q": r"Une grandeur augmente de $20\%$ puis baisse de $20\%$. Au final, elle a :",
     "options": {"a": r"augmenté de $0\%$", "b": r"augmenté de $4\%$", "c": r"baissé de $4\%$", "d": r"baissé de $40\%$"},
     "correct": "c", "explication": r"$1{,}2 \times 0{,}8 = 0{,}96$ : baisse de 4 %."},
    {"q": r"Si $30\%$ d'un nombre vaut $60$, alors ce nombre vaut :",
     "options": {"a": r"$90$", "b": r"$180$", "c": r"$200$", "d": r"$20$"},
     "correct": "c", "explication": r"$N = 60 / 0{,}3 = 200$."},
    {"q": r"Achat $50$ €, revente $65$ €. Le taux de marge (sur le prix d'achat) est :",
     "options": {"a": r"$15\%$", "b": r"$20\%$", "c": r"$30\%$", "d": r"$50\%$"},
     "correct": "c", "explication": r"$\dfrac{65 - 50}{50} = \dfrac{15}{50} = 30\%$."},
    {"q": r"Pour passer de $80$ à $100$, on multiplie par :",
     "options": {"a": r"$0{,}8$", "b": r"$1{,}2$", "c": r"$1{,}25$", "d": r"$1{,}5$"},
     "correct": "c", "explication": r"$\dfrac{100}{80} = 1{,}25$."},
]
quiz_interactif(questions_D, titre="Domaine D — Proportions & pourcentages")""")

# ---- Domaine E ----
md(r"""### Domaine E — Fonctions (6 questions)
Image, antécédent, domaine, lecture graphique, fonctions de référence.""")

code(r"""questions_E = [
    {"q": r"Soit $f(x) = 2x^2 - 1$. Alors $f(-3) = ?$",
     "options": {"a": r"$-19$", "b": r"$17$", "c": r"$-13$", "d": r"$11$"},
     "correct": "b", "explication": r"$2 \times 9 - 1 = 17$."},
    {"q": r"Soit $f(x) = \dfrac{1}{x}$. Le domaine de définition est :",
     "options": {"a": r"$\mathbb{R}$", "b": r"$\mathbb{R}^*$ ($\mathbb{R}$ privé de $0$)", "c": r"$\mathbb{R}_+$", "d": r"$]-\infty,\, 0[$"},
     "correct": "b", "explication": r"$\dfrac{1}{x}$ définie pour $x \neq 0$."},
    {"q": r"Sur la courbe de $f$, on lit $f(2) = -3$. Le point correspondant est :",
     "options": {"a": r"$(-3,\, 2)$", "b": r"$(2,\, -3)$", "c": r"$(2,\, 3)$", "d": r"$(-2,\, 3)$"},
     "correct": "b", "explication": r"Un point de la courbe a pour coordonnées $(x,\, f(x))$."},
    {"q": r"La fonction $f(x) = x^2$ est :",
     "options": {"a": r"croissante sur $\mathbb{R}$", "b": r"décroissante sur $\mathbb{R}$",
                 "c": r"croissante sur $]-\infty,0]$ puis décroissante sur $[0,+\infty[$",
                 "d": r"décroissante sur $]-\infty,0]$ puis croissante sur $[0,+\infty[$"},
     "correct": "d", "explication": r"La parabole décroît jusqu'à $0$ puis croît."},
    {"q": r"Un antécédent de $4$ par la fonction $f(x) = x^2$ est :",
     "options": {"a": r"$2$ seulement", "b": r"$-2$ seulement", "c": r"$2$ ou $-2$", "d": r"$16$"},
     "correct": "c", "explication": r"$x^2 = 4 \iff x = \pm 2$ : deux antécédents."},
    {"q": r"Soit $f(x) = \sqrt{x}$. Alors $f(9) + f(16) = ?$",
     "options": {"a": r"$5$", "b": r"$7$", "c": r"$\sqrt{25} = 5$", "d": r"$25$"},
     "correct": "b", "explication": r"$3 + 4 = 7$. Piège : $\sqrt{9} + \sqrt{16} \neq \sqrt{9+16}$."},
]
quiz_interactif(questions_E, titre="Domaine E — Fonctions")""")

# ---- Domaine F ----
md(r"""### Domaine F — Géométrie (10 questions)
Pythagore, trigo du triangle rectangle, vecteurs, repère.""")

code(r"""questions_F = [
    {"q": r"Triangle $ABC$ rectangle en $A$, $AB = 3$, $AC = 4$. Alors $BC = ?$",
     "options": {"a": r"$5$", "b": r"$7$", "c": r"$\sqrt{7}$", "d": r"$25$"},
     "correct": "a", "explication": r"Pythagore : $BC^2 = 9 + 16 = 25 \Rightarrow BC = 5$."},
    {"q": r"Triangle rectangle : hypoténuse $13$, un côté $5$. L'autre côté mesure :",
     "options": {"a": r"$8$", "b": r"$12$", "c": r"$18$", "d": r"$\sqrt{194}$"},
     "correct": "b", "explication": r"$169 - 25 = 144 \Rightarrow x = 12$ (triplet 5-12-13)."},
    {"q": r"Triangle $ABC$ rectangle en $B$, $AB = 6$, $\widehat{A} = 60°$. Alors $BC = ?$ (rappel : $\tan 60° = \sqrt{3}$)",
     "options": {"a": r"$6$", "b": r"$3$", "c": r"$6\sqrt{3}$", "d": r"$3\sqrt{3}$"},
     "correct": "c", "explication": r"$\tan 60° = \dfrac{BC}{AB} \Rightarrow BC = 6\sqrt{3}$."},
    {"q": r"$\vec{u}(3, -2)$ et $\vec{v}(-1, 4)$. Alors $\vec{u} + \vec{v}$ a pour coordonnées :",
     "options": {"a": r"$(2,\, 2)$", "b": r"$(4,\, -6)$", "c": r"$(-3,\, -8)$", "d": r"$(2,\, -2)$"},
     "correct": "a", "explication": r"$(3 + (-1),\ -2 + 4) = (2,\, 2)$."},
    {"q": r"La norme du vecteur $\vec{u}(3, 4)$ est :",
     "options": {"a": r"$7$", "b": r"$5$", "c": r"$\sqrt{7}$", "d": r"$25$"},
     "correct": "b", "explication": r"$\sqrt{3^2 + 4^2} = \sqrt{25} = 5$."},
    {"q": r"Deux vecteurs $\vec{u}(2, 5)$ et $\vec{v}(6, 15)$ sont :",
     "options": {"a": r"colinéaires", "b": r"orthogonaux", "c": r"ni colinéaires ni orthogonaux", "d": r"égaux"},
     "correct": "a", "explication": r"$\vec{v} = 3\vec{u}$ ; déterminant $2\times 15 - 5\times 6 = 0$."},
    {"q": r"Sur une droite graduée, la distance entre les abscisses $-3$ et $7$ est :",
     "options": {"a": r"$4$", "b": r"$10$", "c": r"$-10$", "d": r"$\sqrt{10}$"},
     "correct": "b", "explication": r"$|7 - (-3)| = 10$."},
    {"q": r"Milieu du segment $[AB]$ avec $A(2, -1)$ et $B(6, 5)$ :",
     "options": {"a": r"$(8,\, 4)$", "b": r"$(4,\, 2)$", "c": r"$(4,\, 6)$", "d": r"$(2,\, 3)$"},
     "correct": "b", "explication": r"$\left(\dfrac{2+6}{2},\ \dfrac{-1+5}{2}\right) = (4,\, 2)$."},
    {"q": r"L'aire d'un disque de rayon $3$ est :",
     "options": {"a": r"$6\pi$", "b": r"$9\pi$", "c": r"$3\pi$", "d": r"$\pi^2$"},
     "correct": "b", "explication": r"$\pi r^2 = 9\pi$."},
    {"q": r"Si $\cos(\alpha) = \dfrac{1}{2}$ et $\alpha \in [0, \pi/2]$, alors $\alpha = ?$",
     "options": {"a": r"$\dfrac{\pi}{6}$", "b": r"$\dfrac{\pi}{4}$", "c": r"$\dfrac{\pi}{3}$", "d": r"$\dfrac{\pi}{2}$"},
     "correct": "c", "explication": r"$\cos(\pi/3) = \dfrac{1}{2}$."},
]
quiz_interactif(questions_F, titre="Domaine F — Géométrie")""")

# ---- Domaine G ----
md(r"""### Domaine G — Statistiques (5 questions)
Moyenne (simple et pondérée), médiane (nombre pair ou impair de valeurs), étendue.""")

code(r"""questions_G = [
    {"q": r"La moyenne de la série $\{4, 6, 8, 10, 12\}$ est :",
     "options": {"a": r"$8$", "b": r"$10$", "c": r"$40$", "d": r"$6$"},
     "correct": "a", "explication": r"$\dfrac{40}{5} = 8$."},
    {"q": r"La médiane de la série $\{2, 5, 7, 8, 11, 14, 20\}$ est :",
     "options": {"a": r"$7$", "b": r"$8$", "c": r"$11$", "d": r"$9$"},
     "correct": "b", "explication": r"7 valeurs ordonnées : la 4ᵉ est la médiane = $8$."},
    {"q": r"Dans une classe de 20 élèves, 12 ont obtenu $14$ et 8 ont obtenu $9$. La moyenne de la classe est :",
     "options": {"a": r"$11$", "b": r"$11{,}5$", "c": r"$12$", "d": r"$12{,}5$"},
     "correct": "c", "explication": r"Moyenne pondérée : $\dfrac{12 \times 14 + 8 \times 9}{20} = \dfrac{168 + 72}{20} = \dfrac{240}{20} = 12$."},
    {"q": r"L'étendue de la série $\{3, 7, 1, 9, 5\}$ est :",
     "options": {"a": r"$5$", "b": r"$8$", "c": r"$9$", "d": r"$25$"},
     "correct": "b", "explication": r"$\max - \min = 9 - 1 = 8$."},
    {"q": r"La médiane de la série $\{4, 7, 8, 11, 13, 16\}$ (6 valeurs ordonnées) est :",
     "options": {"a": r"$8$", "b": r"$9$", "c": r"$9{,}5$", "d": r"$11$"},
     "correct": "c", "explication": r"Nombre pair de valeurs : médiane = moyenne des deux centrales (3ᵉ et 4ᵉ) = $\dfrac{8 + 11}{2} = 9{,}5$."},
]
quiz_interactif(questions_G, titre="Domaine G — Statistiques")""")

# ---- Domaine H ----
md(r"""### Domaine H — Probabilités (5 questions)
Équiprobabilité, événement contraire, incompatibilité.""")

code(r"""questions_H = [
    {"q": r"On lance un dé équilibré à 6 faces. La probabilité d'obtenir un nombre pair est :",
     "options": {"a": r"$\dfrac{1}{6}$", "b": r"$\dfrac{1}{3}$", "c": r"$\dfrac{1}{2}$", "d": r"$\dfrac{2}{3}$"},
     "correct": "c", "explication": r"3 cas favorables (2, 4, 6) sur 6 : $\dfrac{1}{2}$."},
    {"q": r"Si $P(A) = 0{,}3$, alors $P(\bar{A}) = ?$",
     "options": {"a": r"$0{,}3$", "b": r"$0{,}7$", "c": r"$-0{,}3$", "d": r"$1{,}3$"},
     "correct": "b", "explication": r"$P(\bar{A}) = 1 - 0{,}3 = 0{,}7$."},
    {"q": r"Une carte tirée au hasard dans un jeu de 32 cartes. Probabilité d'une dame :",
     "options": {"a": r"$\dfrac{1}{32}$", "b": r"$\dfrac{4}{32} = \dfrac{1}{8}$", "c": r"$\dfrac{1}{4}$", "d": r"$\dfrac{8}{32}$"},
     "correct": "b", "explication": r"4 dames sur 32 : $\dfrac{1}{8}$."},
    {"q": r"$A$ et $B$ sont incompatibles. Alors $P(A \cup B) = ?$",
     "options": {"a": r"$P(A) + P(B) - P(A)\,P(B)$", "b": r"$P(A) + P(B)$", "c": r"$P(A)\,P(B)$", "d": r"$1 - P(A) - P(B)$"},
     "correct": "b", "explication": r"Incompatibles $\Rightarrow P(A \cap B) = 0$, donc $P(A) + P(B)$."},
    {"q": r"Une urne contient 3 boules rouges et 7 vertes. Probabilité de tirer une rouge :",
     "options": {"a": r"$\dfrac{1}{3}$", "b": r"$\dfrac{3}{10}$", "c": r"$\dfrac{3}{7}$", "d": r"$\dfrac{7}{10}$"},
     "correct": "b", "explication": r"3 rouges sur 10 boules : $\dfrac{3}{10}$."},
]
quiz_interactif(questions_H, titre="Domaine H — Probabilités")""")

# ---------------------------------------------------------------------------
# 6. SCORE GLOBAL /60
# ---------------------------------------------------------------------------
md(r"""---
## 🧮 Score global /60 — bilan

Reporte ci-dessous le **score partiel** obtenu à chacun des 8 domaines, puis
clique sur **Calculer mon score global** pour obtenir ton total sur 60 et son
interprétation.

| Score /60 | Interprétation |
|-----------|----------------|
| **> 50** | 🟢 Excellent — les automatismes sont solides |
| **40 – 50** | 🟡 Bon — quelques domaines à consolider |
| **30 – 40** | 🟠 À renforcer — reprends les domaines faibles |
| **< 30** | 🔴 Retravailler les bases de Seconde en priorité |
""")

code(r"""domaines = [
    ("A — Calcul numérique", 10), ("B — Calcul littéral", 10),
    ("C — Équations & inéquations", 8), ("D — Proportions & %", 6),
    ("E — Fonctions", 6), ("F — Géométrie", 10),
    ("G — Statistiques", 5), ("H — Probabilités", 5),
]
champs = [
    widgets.IntSlider(min=0, max=n, value=0, description=nom,
                      continuous_update=False,
                      style={"description_width": "initial"},
                      layout=widgets.Layout(width="460px"))
    for nom, n in domaines
]
sortie_score = widgets.Output()
btn_score = widgets.Button(description="Calculer mon score global",
                           button_style="info", icon="calculator",
                           layout=widgets.Layout(width="260px"))

def _score_global(_):
    with sortie_score:
        sortie_score.clear_output()
        total = sum(c.value for c in champs)
        if total > 50:
            verdict = "🟢 **Excellent** — les automatismes sont solides."
        elif total >= 40:
            verdict = "🟡 **Bon** — quelques domaines à consolider."
        elif total >= 30:
            verdict = "🟠 **À renforcer** — reprends les domaines les plus faibles."
        else:
            verdict = "🔴 **Retravailler les bases de Seconde** en priorité."
        display(Markdown(f"### Score global : {total} / 60\n\n{verdict}"))

btn_score.on_click(_score_global)
display(widgets.VBox(champs + [btn_score, sortie_score]))""")

# ---------------------------------------------------------------------------
# 7. MODE ÉPREUVE
# ---------------------------------------------------------------------------
md(r"""---
## ⏱️ Mode épreuve — 12 questions chronométrées

Simulation du format réel de la Partie 1 : **12 questions** tirées au hasard
parmi les 60. Mets-toi en conditions : **lance un minuteur de 30 min**, **sans
calculatrice**, et réponds d'un trait. Objectif : **9/12 ou plus**.

🔁 Relance la cellule pour obtenir un **nouveau tirage** à chaque entraînement.""")

code(r"""toutes_les_questions = (questions_A + questions_B + questions_C + questions_D
                        + questions_E + questions_F + questions_G + questions_H)

# Tirage aléatoire de 12 questions (nouveau mélange à chaque exécution)
mode_epreuve = random.sample(toutes_les_questions, 12)
quiz_interactif(mode_epreuve, titre="Mode épreuve — 12 questions (chrono 30 min, sans calculatrice)")""")

# ---------------------------------------------------------------------------
# 8. PROGRAMME D'ENTRAÎNEMENT
# ---------------------------------------------------------------------------
md(r"""---
## 🗓️ Programme d'entraînement (4 jours)

| Jour | Domaines | Volume | Objectif |
|------|----------|--------|----------|
| **1** | A + B (calcul numérique & littéral) | 20 q. en 20 min chrono | $\geq 15/20$ |
| **2** | C + D + E (équations, %, fonctions) | 20 q. en 30 min | $\geq 15/20$ |
| **3** | F (géométrie & vecteurs) | 10 q. en 15 min | $\geq 8/10$ |
| **4** | G + H + **mode épreuve** | 12 q. en 30 min, conditions réelles | $\geq 9/12$ |

Après chaque session : **corrige, liste tes erreurs, refais les fautes** le
lendemain à froid.""")

# ---------------------------------------------------------------------------
# 9. RÉCAPITULATIF ULTIME
# ---------------------------------------------------------------------------
md(r"""---
## 🏆 Récapitulatif ultime (à relire la veille)

### Les 10 réflexes qui font gagner des points

1. $a^2 - b^2 = (a-b)(a+b)$ — à repérer **en premier** pour factoriser.
2. $(a+b)^2 = a^2 + 2ab + b^2$ — ne jamais oublier le double produit.
3. Évolutions successives : **on multiplie** les coefficients, on n'additionne pas les %.
4. $\sqrt{a^2 b} = a\sqrt{b}$ (pour $a > 0$).
5. $\dfrac{1}{a/b} = \dfrac{b}{a}$.
6. Triplets de Pythagore : **(3, 4, 5)**, **(5, 12, 13)**, **(8, 15, 17)**.
7. Un carré est toujours $\geq 0$ : $x^2 = -k$ (avec $k > 0$) n'a **pas** de solution.
8. $x^2 = a$ a **deux** solutions $\pm\sqrt{a}$ (si $a > 0$).
9. Fonctions de référence : domaine, sens de variation, courbe — par cœur.
10. Probabilités : la **somme des probabilités vaut 1**, toujours.
""")

md(r"""<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

### ⚠️ Pièges à éviter

- $\sqrt{a + b} \neq \sqrt{a} + \sqrt{b}$ (très fréquent !)
- $(a + b)^2 \neq a^2 + b^2$ (oubli du double produit)
- $-x^2 \neq (-x)^2$ : ce sont deux choses différentes
- $(-3)^2 = 9$ mais $-3^2 = -9$ (priorité des opérations)
- « $+10\%$ puis $-10\%$ » $\neq 0\%$ (résultat : $-1\%$)
- $P(A \cup B) = P(A) + P(B)$ **uniquement si** $A$ et $B$ incompatibles

</div>
""")

# ---------------------------------------------------------------------------
# 10. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises sans calculatrice. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Additionner / soustraire / multiplier des fractions de tête",
    "Manipuler puissances et racines (a^m·a^n, √(a²b) = a√b)",
    "Développer et factoriser avec les identités remarquables",
    "Résoudre une équation du 1er degré, une équation produit, x² = a",
    "Résoudre une inéquation simple et donner l'ensemble en intervalle",
    "Appliquer un coefficient multiplicateur et enchaîner des évolutions (%)",
    "Calculer image, antécédent et reconnaître les fonctions de référence",
    "Appliquer Pythagore et la trigo du triangle rectangle",
    "Manipuler des vecteurs (somme, norme, colinéarité) dans un repère",
    "Calculer moyenne (simple et pondérée), médiane (nombre pair ou impair de valeurs) et étendue d'une série",
    "Calculer une probabilité simple (équiprobabilité, contraire, incompatibilité)",
], titre="A0 — Automatismes : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Prochaine étape conseillée : **C1 — Suites** (présent dans tous les sujets).*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "A0_automatismes_QCM.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
