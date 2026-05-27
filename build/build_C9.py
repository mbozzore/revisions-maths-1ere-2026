#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construit C9_probabilites.ipynb à partir de sources/C9_probabilites_revision.md.

Calqué sur le GABARIT build_C1.py. Conventions :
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
md(r"""# 📐 C9 — Probabilités
### Conditionnelles · Variables aléatoires · Loi binomiale
### Préparation Épreuve Anticipée Maths — 12 juin 2026

**Objectifs du chapitre**
- Calculer une probabilité conditionnelle $P_A(B)$ et exploiter un arbre pondéré.
- Appliquer la formule des probabilités totales ; tester l'indépendance de deux événements.
- Déterminer la loi d'une variable aléatoire et calculer $E(X)$, $V(X)$, $\sigma(X)$.
- Utiliser la linéarité : $E(aX+b)$ et $V(aX+b)$.
- Reconnaître une loi binomiale $\mathcal{B}(n,p)$, calculer $P(X=k)$, $P(X\leq k)$, $P(X\geq k)$.
- Connaître $E(X)=np$ et $V(X)=np(1-p)$ ; modéliser et simuler avec Python.

⏱️ **Durée estimée : ~90 min**

<div style="background:#fff3cd; border-left:5px solid #e0a800; padding:10px 14px; border-radius:4px;">
⚠️ <b>Sans calculatrice.</b> L'épreuve du 12 juin se fait sans calculatrice.
Fais chaque exercice <b>à la main d'abord</b> : les cellules Python servent
uniquement à <b>vérifier</b> tes calculs, pas à les faire à ta place.
</div>
""")

# ---------------------------------------------------------------------------
#    Carte « Formules à connaître » (correspond à la PARTIE 3 / savoirs)
# ---------------------------------------------------------------------------
md(r"""<div style="background:#f0f8ff; border-left:5px solid #1e90ff; padding:10px 14px; border-radius:4px;">

### 🧮 Formules à connaître par cœur

| Formule | Expression |
|---|---|
| Probabilité conditionnelle | $P_A(B) = \dfrac{P(A \cap B)}{P(A)}$ (pour $P(A) \neq 0$) |
| Probabilités composées | $P(A \cap B) = P(A)\,P_A(B) = P(B)\,P_B(A)$ |
| Probabilités totales (partition $A_1,\ldots,A_n$) | $P(B) = \sum_i P(A_i)\,P_{A_i}(B)$ |
| Indépendance | $P(A \cap B) = P(A)\,P(B)$ |
| Espérance | $E(X) = \sum_i x_i\,p_i$ |
| Variance | $V(X) = E(X^2) - E(X)^2 = \sum_i (x_i - E(X))^2 p_i$ |
| Écart-type | $\sigma(X) = \sqrt{V(X)}$ |
| Linéarité | $E(aX+b) = a\,E(X)+b \qquad V(aX+b) = a^2\,V(X)$ |
| Loi binomiale $\mathcal{B}(n,p)$ | $P(X=k) = \dbinom{n}{k} p^k (1-p)^{n-k}$ |
| Espérance / variance binomiale | $E(X) = np \qquad V(X) = np(1-p)$ |

**Triangle de Pascal** (coefficients $\binom{n}{k}$) — propriété : $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$
```
n=0 :          1
n=1 :        1   1
n=2 :      1   2   1
n=3 :    1   3   3   1
n=4 :   1  4   6   4  1
n=5 :  1  5  10  10  5  1
n=6 : 1 6 15  20  15 6  1
```

</div>
""")

# ---------------------------------------------------------------------------
# 2. SETUP  (recopié de build_C1.py + import math + scipy.stats)
# ---------------------------------------------------------------------------
code(r"""%matplotlib inline
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown, HTML
import ipywidgets as widgets
from fractions import Fraction
import math                       # math.comb pour les coefficients binomiaux
from scipy import stats           # scipy.stats.binom : probabilités exactes
import matplotlib.patches as mpatches  # pour dessiner l'arbre pondéré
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

print("Environnement prêt ✓  (numpy, matplotlib, ipywidgets, scipy.stats, math)")""")

# ---------------------------------------------------------------------------
# 3. VISUALISATIONS D'INTRODUCTION
# ---------------------------------------------------------------------------
md(r"""## 📊 Visualiser les probabilités

Avant les exercices, trois outils visuels pour ancrer l'intuition :
1. un **arbre pondéré** dessiné avec `matplotlib` (probabilités conditionnelles sur les branches) ;
2. le **diagramme en bâtons** d'une loi binomiale, interactif (curseurs sur $n$ et $p$) ;
3. une **simulation Monte Carlo** comparant fréquences empiriques et loi théorique.""")

# ---- Fonction réutilisable : arbre pondéré ----
md(r"""### 🌳 Un arbre pondéré générique

La fonction `dessine_arbre` ci-dessous trace un arbre à **2 niveaux** :
- niveau 1 : l'événement et son contraire (ex. $H$ / $\bar H$) avec leurs probabilités ;
- niveau 2 : pour chaque branche, l'événement conditionnel et son contraire.

Les **branches** portent des **probabilités conditionnelles** ; les **bouts de chemin**
correspondent à des **intersections** dont la probabilité est le **produit** des branches.""")

code(r"""def dessine_arbre(p1, label1, label1c,
                  p2a, p2b, label2, label2c,
                  titre="Arbre pondéré à 2 niveaux"):
    # Dessine un arbre pondéré à 2 niveaux avec matplotlib.patches.
    #   p1  : P(label1)             (la branche du contraire vaut 1 - p1)
    #   p2a : P_{label1}(label2)    sur le sous-arbre du haut
    #   p2b : P_{label1c}(label2)   sur le sous-arbre du bas
    # Les étiquettes des branches sont les probabilités conditionnelles ;
    # les feuilles affichent la probabilité de chaque CHEMIN (produit des branches).
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.axis('off')

    racine = (0.05, 0.5)
    n1 = [(0.42, 0.78), (0.42, 0.22)]          # noeuds niveau 1 : label1 / label1c
    feuilles = [(0.85, 0.90), (0.85, 0.66),    # label1 ->  label2 / label2c
                (0.85, 0.34), (0.85, 0.10)]    # label1c -> label2 / label2c

    # --- branches niveau 1 ---
    p1c = 1 - p1
    for (x, y), prob, lab, col in [(n1[0], p1, label1, BLEU),
                                   (n1[1], p1c, label1c, ORANGE)]:
        ax.plot([racine[0], x], [racine[1], y], color=col, lw=2)
        ax.text((racine[0]+x)/2, (racine[1]+y)/2 + 0.03,
                f"{prob:g}", fontsize=12, color=col, ha='center',
                fontweight='bold')
        ax.text(x + 0.01, y, lab, fontsize=14, va='center', fontweight='bold')

    # --- branches niveau 2 ---
    # depuis label1
    for (fx, fy), prob, lab, chemin in [
            (feuilles[0], p2a, label2, p1 * p2a),
            (feuilles[1], 1 - p2a, label2c, p1 * (1 - p2a))]:
        ax.plot([n1[0][0], fx], [n1[0][1], fy], color=VERT, lw=1.6)
        ax.text((n1[0][0]+fx)/2, (n1[0][1]+fy)/2 + 0.02,
                f"{prob:g}", fontsize=11, color=VERT, ha='center')
        ax.text(fx + 0.01, fy, f"{label1}∩{lab}", fontsize=12, va='center')
        ax.text(fx + 0.16, fy, f"P = {chemin:g}", fontsize=11,
                va='center', color='#555')
    # depuis label1c
    for (fx, fy), prob, lab, chemin in [
            (feuilles[2], p2b, label2, p1c * p2b),
            (feuilles[3], 1 - p2b, label2c, p1c * (1 - p2b))]:
        ax.plot([n1[1][0], fx], [n1[1][1], fy], color=VERT, lw=1.6)
        ax.text((n1[1][0]+fx)/2, (n1[1][1]+fy)/2 + 0.02,
                f"{prob:g}", fontsize=11, color=VERT, ha='center')
        ax.text(fx + 0.01, fy, f"{label1c}∩{lab}", fontsize=12, va='center')
        ax.text(fx + 0.16, fy, f"P = {chemin:g}", fontsize=11,
                va='center', color='#555')

    # noeud racine
    ax.add_patch(mpatches.Circle(racine, 0.012, color='black'))
    ax.set_xlim(0, 1.15); ax.set_ylim(0, 1)
    ax.set_title(titre, fontsize=13)
    plt.show()

# Démonstration sur l'entreprise de l'Exercice 2 :
# P(H) = 0,6 ; parmi H, 25 % parlent anglais ; parmi F, 40 % parlent anglais.
dessine_arbre(p1=0.6, label1="H", label1c="F",
              p2a=0.25, p2b=0.40, label2="A", label2c="Ā",
              titre="Exemple : hommes/femmes × parle anglais (Exercice 2)")""")

# ---- Diagramme en bâtons interactif de la loi binomiale ----
md(r"""### 📶 Diagramme en bâtons de la loi binomiale (interactif)

Déplace les curseurs sur $n$ et $p$ pour voir comment se déforme la loi
$\mathcal{B}(n,p)$. Le trait rouge marque l'espérance $E(X) = np$.""")

code(r"""def batons_binomiale(n=4, p=0.5):
    k = np.arange(0, n + 1)
    # scipy.stats.binom donne les probabilités exactes P(X = k)
    proba = stats.binom.pmf(k, n, p)
    plt.figure()
    plt.bar(k, proba, color=BLEU, alpha=0.85, edgecolor='white',
            label=r"$P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$")
    esperance = n * p
    plt.axvline(esperance, color=ROUGE, ls='--', lw=2,
                label=f"$E(X) = np = {esperance:g}$")
    plt.title(f"Loi binomiale $\\mathcal{{B}}(n={n},\\ p={p:g})$")
    plt.xlabel("k (nombre de succès)"); plt.ylabel("P(X = k)")
    plt.xticks(k); plt.legend()
    plt.show()

widgets.interact(
    batons_binomiale,
    n=widgets.IntSlider(min=1, max=30, step=1, value=10, description="n"),
    p=widgets.FloatSlider(min=0.05, max=0.95, step=0.05, value=0.5, description="p"),
);""")

# ---- Simulation Monte Carlo ----
md(r"""### 🎲 Simulation Monte Carlo : empirique vs théorique

On simule $10\,000$ tirages d'une binomiale avec `numpy.random.binomial`, puis
on compare la **distribution empirique** (histogramme des fréquences) avec la
**loi théorique** (bâtons `scipy.stats.binom`). Plus le nombre de tirages est
grand, plus les fréquences observées collent aux probabilités exactes : c'est la
**loi des grands nombres**.""")

code(r"""# Paramètres de la simulation
n_param, p_param = 10, 0.3
N = 10_000                                  # nombre de tirages
rng = np.random.default_rng(42)             # générateur reproductible

# Simulation : N réalisations d'une variable B(n, p)
echantillon = rng.binomial(n_param, p_param, size=N)

# Distribution empirique : fréquence de chaque valeur k = 0..n
k = np.arange(0, n_param + 1)
freq_empirique = np.array([np.mean(echantillon == ki) for ki in k])

# Loi théorique exacte (scipy.stats.binom)
proba_theorique = stats.binom.pmf(k, n_param, p_param)

plt.figure()
plt.bar(k, freq_empirique, color=ORANGE, alpha=0.6, edgecolor='white',
        label=f"fréquences empiriques ({N:,} tirages)".replace(",", " "))
plt.plot(k, proba_theorique, 'o-', color=BLEU, lw=2,
         label=r"loi théorique $\mathcal{B}(10,\ 0{,}3)$")
plt.axvline(n_param * p_param, color=ROUGE, ls='--',
            label=f"$E(X) = np = {n_param * p_param:g}$")
plt.title("Monte Carlo : fréquences observées ≈ probabilités exactes")
plt.xlabel("k (nombre de succès)"); plt.ylabel("fréquence / probabilité")
plt.xticks(k); plt.legend()
plt.show()

print(f"Moyenne empirique : {echantillon.mean():.3f}   (théorique E(X) = np = {n_param*p_param})")
print(f"Variance empirique : {echantillon.var():.3f}   (théorique V(X) = np(1-p) = {n_param*p_param*(1-p_param)})")""")

# ---------------------------------------------------------------------------
# 4. PHASE 1 — FLASHCARDS
# ---------------------------------------------------------------------------
md(r"""## Phase 1 — Activation des prérequis (≈ 10 min)

Réponds **dans ta tête** avant d'ouvrir la réponse.""")

md(r"""<details><summary><b>Flashcard 1</b> — Formule de $P_A(B)$ ?</summary>

$$P_A(B) = \dfrac{P(A \cap B)}{P(A)} \qquad (\text{pour } P(A) \neq 0)$$

C'est la « probabilité de $B$ **sachant** $A$ ».

</details>

<details><summary><b>Flashcard 2</b> — Quand deux événements sont-ils indépendants ?</summary>

Lorsque $P(A \cap B) = P(A) \times P(B)$.
Équivalent à $P_A(B) = P(B)$ ou $P_B(A) = P(A)$.
(À ne pas confondre avec **incompatibles** : $A \cap B = \emptyset$.)

</details>

<details><summary><b>Flashcard 3</b> — Formule de $E(X)$ ?</summary>

$$E(X) = \sum_i x_i \cdot p_i$$

(valeur moyenne attendue sur un grand nombre d'expériences).

</details>

<details><summary><b>Flashcard 4</b> — À quelle condition utilise-t-on la loi binomiale ?</summary>

On répète $n$ épreuves de Bernoulli **identiques et indépendantes** (deux issues :
succès de proba $p$, échec de proba $1-p$). $X$ compte le nombre de succès, et
alors $X \sim \mathcal{B}(n, p)$ avec $P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}$.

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
md(r"""### Exercice 1 — Probabilité conditionnelle simple ★
**Thème** : Application directe de la formule

Dans une classe de 30 élèves :
- 18 élèves font de l'allemand (événement $A$)
- 12 élèves font du sport en option (événement $S$)
- 8 élèves font les deux

On choisit un élève au hasard.

1. Calculer $P(A)$, $P(S)$, $P(A \cap S)$.
2. Calculer $P_A(S)$ : probabilité qu'un élève fasse du sport sachant qu'il fait de l'allemand.
3. Calculer $P_S(A)$ : probabilité qu'un élève fasse de l'allemand sachant qu'il fait du sport.""")

code(r"""# Données — calcule À LA MAIN d'abord ; ce code sert à vérifier.
# Indice : P_A(S) = P(A∩S) / P(A) ; attention, on divise par P(A) (les 18), pas par 30 !
total, nA, nS, nAS = 30, 18, 12, 8

# À COMPLÉTER (réponses en commentaire — décommente pour vérifier) :
# pA  = Fraction(nA, total)      # = 3/5
# pS  = Fraction(nS, total)      # = 2/5
# pAS = Fraction(nAS, total)     # = 4/15
# pA_S = Fraction(nAS, nA)       # P_A(S) = 8/18 = 4/9
# pS_A = Fraction(nAS, nS)       # P_S(A) = 8/12 = 2/3

print("Données :", total, "élèves | allemand :", nA, "| sport :", nS, "| les deux :", nAS)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $P(A) = \dfrac{18}{30} = \dfrac{3}{5}$. $P(S) = \dfrac{12}{30} = \dfrac{2}{5}$. $P(A \cap S) = \dfrac{8}{30} = \dfrac{4}{15}$.

**2.** $P_A(S) = \dfrac{P(A \cap S)}{P(A)} = \dfrac{8/30}{18/30} = \dfrac{8}{18} = \dfrac{4}{9}$.

**3.** $P_S(A) = \dfrac{P(A \cap S)}{P(S)} = \dfrac{8/30}{12/30} = \dfrac{8}{12} = \dfrac{2}{3}$.

</details>""")

code(r"""# 🔎 Vérification
total, nA, nS, nAS = 30, 18, 12, 8
pA, pS, pAS = Fraction(nA, total), Fraction(nS, total), Fraction(nAS, total)
pA_S = pAS / pA          # P_A(S)
pS_A = pAS / pS          # P_S(A)
print(f"P(A) = {pA} | P(S) = {pS} | P(A∩S) = {pAS}")
print(f"P_A(S) = {pA_S}  (= 8/18 = 4/9)")
print(f"P_S(A) = {pS_A}  (= 8/12 = 2/3)")""", hide=True)

# ---- Exercice 2 ----
md(r"""### Exercice 2 — Arbre pondéré ★★
**Thème** : Lecture et construction d'un arbre

Dans une entreprise, 60 % des employés sont des hommes (événement $H$). Parmi les hommes, 25 % parlent l'anglais (événement $A$). Parmi les femmes, 40 % parlent l'anglais.

1. Construire l'arbre pondéré correspondant à cette situation.
2. Calculer la probabilité qu'un employé choisi au hasard soit un homme parlant l'anglais.
3. Calculer la probabilité qu'un employé parle l'anglais (formule des probabilités totales).
4. Un employé parle l'anglais. Quelle est la probabilité qu'il soit une femme ?""")

code(r"""# Données : P(H) = 0,6 ; P_H(A) = 0,25 ; P_F(A) = 0,40  (donc P(F) = 0,4)
pH, pH_A, pF_A = 0.6, 0.25, 0.40

# Réutilise la fonction d'arbre pour visualiser la situation :
dessine_arbre(p1=pH, label1="H", label1c="F",
              p2a=pH_A, p2b=pF_A, label2="A", label2c="Ā",
              titre="Exercice 2 — homme/femme × parle anglais")

# À COMPLÉTER (réponses en commentaire) :
# pH_inter_A = pH * pH_A                         # = 0,15
# pA = pH * pH_A + (1 - pH) * pF_A               # probas totales = 0,31
# pA_F = ((1 - pH) * pF_A) / pA                  # P_A(F) = 0,16/0,31 = 16/31 ≈ 0,516
print("Données : P(H) =", pH, "| P_H(A) =", pH_A, "| P_F(A) =", pF_A)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Arbre pondéré :
```
                  0,25 (A)
              H ────────── H∩A
           /     0,75 (Ā)
         0,6 ───────────── H∩Ā
          \   0,40 (A)
           F ─────────── F∩A
              0,60 (Ā)
              ───────────── F∩Ā
            (P(F) = 0,4)
```

**2.** $P(H \cap A) = P(H) \times P_H(A) = 0{,}6 \times 0{,}25 = 0{,}15$.

**3.** Formule des probabilités totales :
$$P(A) = P(H \cap A) + P(F \cap A) = 0{,}6 \times 0{,}25 + 0{,}4 \times 0{,}40 = 0{,}15 + 0{,}16 = 0{,}31$$

**4.** $P_A(F) = \dfrac{P(F \cap A)}{P(A)} = \dfrac{0{,}16}{0{,}31} = \dfrac{16}{31} \approx 0{,}516$.

Il y a environ 51,6 % de chances que ce soit une femme.

</details>""")

code(r"""# 🔎 Vérification
pH, pH_A, pF_A = 0.6, 0.25, 0.40
pF = 1 - pH
pH_inter_A = pH * pH_A
pF_inter_A = pF * pF_A
pA = pH_inter_A + pF_inter_A                 # probabilités totales
pA_F = pF_inter_A / pA                       # P_A(F)
print(f"P(H∩A) = {pH_inter_A:.2f}")
print(f"P(A)   = {pA:.2f}   (= 0,15 + 0,16)")
print(f"P_A(F) = {pA_F:.3f}  (= 16/31 ≈ 0,516)")""", hide=True)

# ---- Exercice 3 ----
md(r"""### Exercice 3 — Indépendance ★★
**Thème** : Vérifier l'indépendance

On lance deux dés équilibrés à 6 faces. Soient :
- $A$ : "le premier dé donne un nombre pair"
- $B$ : "la somme des deux dés est égale à 7"
- $C$ : "les deux dés donnent le même chiffre"

1. Calculer $P(A)$, $P(B)$, $P(A \cap B)$. Les événements $A$ et $B$ sont-ils indépendants ?
2. Calculer $P(C)$ et $P(A \cap C)$. Les événements $A$ et $C$ sont-ils indépendants ?""")

code(r"""# On peut énumérer les 36 issues (i, j) pour COMPTER (vérification).
# À LA MAIN : compte les cas favorables sur 36.
# Rappel test indépendance : A et B indépendants <=> P(A∩B) = P(A)*P(B)

# À COMPLÉTER (réponses en commentaire) :
# P(A) = 1/2 ; P(B) = 6/36 = 1/6 ; P(A∩B) = 3/36 = 1/12  -> 1/2 * 1/6 = 1/12 => INDÉPENDANTS
# P(C) = 6/36 = 1/6 ; P(A∩C) = 3/36 = 1/12 -> 1/2 * 1/6 = 1/12 => INDÉPENDANTS

issues = [(i, j) for i in range(1, 7) for j in range(1, 7)]
print("Nombre total d'issues équiprobables :", len(issues))""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $P(A) = \dfrac{1}{2}$ (3 faces paires sur 6).

$P(B) = \dfrac{6}{36} = \dfrac{1}{6}$ (les couples qui donnent 7 : (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) → 6 cas sur 36).

$A \cap B$ : 1er dé pair et somme = 7. Les couples sont (2,5), (4,3), (6,1) → 3 cas sur 36. $P(A \cap B) = \dfrac{3}{36} = \dfrac{1}{12}$.

Test d'indépendance : $P(A) \times P(B) = \dfrac{1}{2} \times \dfrac{1}{6} = \dfrac{1}{12} = P(A \cap B)$ ✓.

**$A$ et $B$ sont indépendants.**

**2.** $P(C)$ : les couples identiques sont (1,1), (2,2), ..., (6,6) → 6 cas. $P(C) = \dfrac{6}{36} = \dfrac{1}{6}$.

$A \cap C$ : 1er dé pair et les deux égaux → (2,2), (4,4), (6,6) → 3 cas. $P(A \cap C) = \dfrac{3}{36} = \dfrac{1}{12}$.

Test : $P(A) \times P(C) = \dfrac{1}{2} \times \dfrac{1}{6} = \dfrac{1}{12} = P(A \cap C)$ ✓.

**$A$ et $C$ sont indépendants.**

</details>""")

code(r"""# 🔎 Vérification par énumération des 36 issues
issues = [(i, j) for i in range(1, 7) for j in range(1, 7)]
A = [(i, j) for (i, j) in issues if i % 2 == 0]
B = [(i, j) for (i, j) in issues if i + j == 7]
C = [(i, j) for (i, j) in issues if i == j]
pA = Fraction(len(A), 36)
pB = Fraction(len(B), 36)
pC = Fraction(len(C), 36)
pAB = Fraction(len(set(A) & set(B)), 36)
pAC = Fraction(len(set(A) & set(C)), 36)
print(f"P(A) = {pA} | P(B) = {pB} | P(A∩B) = {pAB} | P(A)*P(B) = {pA*pB}",
      "-> indépendants" if pAB == pA*pB else "-> non indépendants")
print(f"P(C) = {pC} | P(A∩C) = {pAC} | P(A)*P(C) = {pA*pC}",
      "-> indépendants" if pAC == pA*pC else "-> non indépendants")""", hide=True)

# ---- Exercice 4 ----
md(r"""### Exercice 4 — Loi de probabilité simple ★★
**Thème** : Déterminer une loi et calculer l'espérance

Un jeu consiste à lancer un dé équilibré à 6 faces. On gagne le nombre d'euros indiqué sur la face si elle est paire ; on perd 1 € si elle est impaire. Soit $X$ le gain (en euros) du joueur.

1. Quelles sont les valeurs possibles de $X$ ?
2. Donner la loi de probabilité de $X$ (tableau).
3. Calculer $E(X)$. Le jeu est-il favorable au joueur ?
4. Calculer $V(X)$ et $\sigma(X)$. (On donne $\sqrt{\dfrac{91}{12}} \approx 2{,}75$.)""")

code(r"""# Faces paires (2,4,6) -> gain = la face ; faces impaires (1,3,5) -> gain = -1.
# Valeurs de X : -1 (avec proba 3/6), 2, 4, 6 (chacun proba 1/6).

# À COMPLÉTER (réponses en commentaire) :
# valeurs = [-1, 2, 4, 6]
# probas  = [Fraction(1,2), Fraction(1,6), Fraction(1,6), Fraction(1,6)]
# E(X)  = sum(x*p) = 3/2 = 1,5  -> jeu FAVORABLE (E(X) > 0)
# E(X^2)= 59/6 ; V(X) = E(X^2) - E(X)^2 = 91/12 ≈ 7,58 ; sigma ≈ 2,75

print("X prend les valeurs -1, 2, 4, 6.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Faces paires : 2, 4, 6 → gain = 2, 4, 6. Faces impaires : 1, 3, 5 → gain = $-1$ pour les trois.

Valeurs possibles de $X$ : $\{-1, 2, 4, 6\}$.

**2.** Loi de $X$ :

| $x_i$ | $-1$ | $2$ | $4$ | $6$ |
|-------|------|-----|-----|-----|
| $P(X = x_i)$ | $\frac{3}{6} = \frac{1}{2}$ | $\frac{1}{6}$ | $\frac{1}{6}$ | $\frac{1}{6}$ |

**3.** $E(X) = -1 \times \dfrac{1}{2} + 2 \times \dfrac{1}{6} + 4 \times \dfrac{1}{6} + 6 \times \dfrac{1}{6} = -\dfrac{1}{2} + \dfrac{2 + 4 + 6}{6} = -\dfrac{1}{2} + 2 = \dfrac{3}{2}$.

$E(X) = 1{,}50$ € > 0 : **le jeu est favorable** au joueur (gain moyen de 1,50 € par partie sur le long terme).

**4.** $E(X^2) = 1 \times \dfrac{1}{2} + 4 \times \dfrac{1}{6} + 16 \times \dfrac{1}{6} + 36 \times \dfrac{1}{6} = \dfrac{1}{2} + \dfrac{4 + 16 + 36}{6} = \dfrac{1}{2} + \dfrac{56}{6} = \dfrac{3}{6} + \dfrac{56}{6} = \dfrac{59}{6}$.

$V(X) = E(X^2) - E(X)^2 = \dfrac{59}{6} - \dfrac{9}{4} = \dfrac{118}{12} - \dfrac{27}{12} = \dfrac{91}{12} \approx 7{,}58$.

$\sigma(X) = \sqrt{V(X)} \approx \sqrt{7{,}58} \approx 2{,}75$ €.

</details>""")

code(r"""# 🔎 Vérification (valeurs exactes via Fraction)
valeurs = [-1, 2, 4, 6]
probas = [Fraction(1, 2), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)]
assert sum(probas) == 1, "la somme des probabilités doit valoir 1"
EX = sum(x * p for x, p in zip(valeurs, probas))
EX2 = sum(x**2 * p for x, p in zip(valeurs, probas))
VX = EX2 - EX**2
print(f"E(X)   = {EX}  = {float(EX):.2f} €  -> jeu favorable (E(X) > 0)")
print(f"E(X^2) = {EX2}")
print(f"V(X)   = {VX}  ≈ {float(VX):.2f}")
print(f"σ(X)   ≈ {float(VX) ** 0.5:.2f} €")""", hide=True)

# ---- Exercice 5 ----
md(r"""### Exercice 5 — Variance par formule alternative ★★
**Thème** : Utiliser $V(X) = E(X^2) - E(X)^2$

Une variable aléatoire $X$ a la loi suivante :

| $x_i$ | $0$ | $2$ | $4$ |
|-------|-----|-----|-----|
| $P(X = x_i)$ | $0{,}5$ | $0{,}3$ | $0{,}2$ |

1. Calculer $E(X)$.
2. Calculer $E(X^2)$.
3. En déduire $V(X)$ puis $\sigma(X)$. (On donne $\sqrt{2{,}44} \approx 1{,}56$.)""")

code(r"""# Données de la loi
valeurs = [0, 2, 4]
probas  = [0.5, 0.3, 0.2]

# À COMPLÉTER (réponses en commentaire) :
# E(X)   = 0*0,5 + 2*0,3 + 4*0,2 = 1,4
# E(X^2) = 0*0,5 + 4*0,3 + 16*0,2 = 4,4
# V(X)   = 4,4 - 1,4^2 = 4,4 - 1,96 = 2,44 ; sigma = sqrt(2,44) ≈ 1,56

print("Loi de X :", list(zip(valeurs, probas)), "  (somme des probas =", sum(probas), ")")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $E(X) = 0 \times 0{,}5 + 2 \times 0{,}3 + 4 \times 0{,}2 = 0 + 0{,}6 + 0{,}8 = 1{,}4$.

**2.** $E(X^2) = 0 \times 0{,}5 + 4 \times 0{,}3 + 16 \times 0{,}2 = 0 + 1{,}2 + 3{,}2 = 4{,}4$.

**3.** $V(X) = E(X^2) - E(X)^2 = 4{,}4 - 1{,}96 = 2{,}44$.

$\sigma(X) = \sqrt{2{,}44} \approx 1{,}56$.

</details>""")

code(r"""# 🔎 Vérification
valeurs = [0, 2, 4]
probas = [0.5, 0.3, 0.2]
EX = sum(x * p for x, p in zip(valeurs, probas))
EX2 = sum(x**2 * p for x, p in zip(valeurs, probas))
VX = EX2 - EX**2
print(f"E(X)   = {EX}")
print(f"E(X^2) = {EX2}")
print(f"V(X)   = {VX:.2f}")
print(f"σ(X)   ≈ {VX ** 0.5:.2f}")""", hide=True)

# ---- Exercice 6 ----
md(r"""### Exercice 6 — Transformation linéaire ★★★
**Thème** : Espérance et variance de $aX + b$

Soit $X$ une variable aléatoire telle que $E(X) = 5$ et $V(X) = 9$.

1. Calculer $E(3X)$, $V(3X)$, $\sigma(3X)$.
2. Calculer $E(X + 2)$, $V(X + 2)$, $\sigma(X + 2)$.
3. Calculer $E(2X - 7)$, $V(2X - 7)$, $\sigma(2X - 7)$.
4. **Question piège** : Justifier que $E(2X) = 2 E(X)$ mais $V(2X) \neq 2 V(X)$.""")

code(r"""# Rappels : E(aX+b) = a*E(X) + b  ;  V(aX+b) = a^2 * V(X)  ;  σ = sqrt(V).
EX, VX = 5, 9
sigmaX = VX ** 0.5    # = 3

# À COMPLÉTER (réponses en commentaire) :
# E(3X) = 3*5 = 15 ; V(3X) = 9*9 = 81 ; σ(3X) = 3*3 = 9
# E(X+2) = 7 ; V(X+2) = 9 (inchangée) ; σ(X+2) = 3
# E(2X-7) = 2*5-7 = 3 ; V(2X-7) = 4*9 = 36 ; σ(2X-7) = 2*3 = 6
print("E(X) =", EX, "| V(X) =", VX, "| σ(X) =", sigmaX)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $E(3X) = 3 E(X) = 15$. $V(3X) = 3^2 \times V(X) = 9 \times 9 = 81$. $\sigma(3X) = 3 \times \sigma(X) = 3 \times 3 = 9$.

**2.** $E(X + 2) = E(X) + 2 = 7$. $V(X + 2) = V(X) = 9$ (une translation ne change pas la dispersion). $\sigma(X + 2) = 3$.

**3.** $E(2X - 7) = 2 \times 5 - 7 = 3$. $V(2X - 7) = 4 V(X) = 36$. $\sigma(2X - 7) = 2 \sigma(X) = 6$.

**4.** L'espérance est **linéaire** : multiplier $X$ par 2 multiplie l'espérance par 2.
La variance est **quadratique** par rapport au facteur multiplicatif : $V(aX) = a^2 V(X)$, donc $V(2X) = 4 V(X)$, et non $2 V(X)$. C'est parce que la variance mesure une dispersion **au carré** (écart à la moyenne au carré).

</details>""")

code(r"""# 🔎 Vérification
EX, VX = 5, 9
sigmaX = VX ** 0.5
def transfo(a, b):
    return a*EX + b, a**2 * VX, abs(a) * sigmaX
for (a, b, nom) in [(3, 0, "3X"), (1, 2, "X+2"), (2, -7, "2X-7")]:
    e, v, s = transfo(a, b)
    print(f"E({nom}) = {e:g} | V({nom}) = {v:g} | σ({nom}) = {s:g}")
print("Piège : V(2X) = 4*V(X) =", 4*VX, "≠ 2*V(X) =", 2*VX, "(le facteur est mis au carré)")""", hide=True)

# ---- Exercice 7 ----
md(r"""### Exercice 7 — Reconnaître une loi binomiale ★★
**Thème** : Identifier les paramètres

Dans chacun des cas suivants, déterminer si $X$ suit une loi binomiale. Si oui, préciser ses paramètres $n$ et $p$.

1. On lance 10 fois une pièce équilibrée. $X$ = nombre de "Pile" obtenus.
2. On tire au hasard 5 boules dans une urne contenant 3 noires et 7 blanches **sans remise**. $X$ = nombre de boules noires.
3. On tire au hasard 5 boules dans la même urne **avec remise**. $X$ = nombre de boules noires.
4. Un QCM contient 20 questions à 4 choix. Un élève répond au hasard à chaque question. $X$ = nombre de bonnes réponses.""")

code(r"""# Les 3 conditions de la binomiale : n épreuves, INDÉPENDANTES, à 2 issues, p CONSTANT.
# Le piège : le tirage SANS REMISE rend les épreuves dépendantes -> PAS binomiale.

# À COMPLÉTER (réponses en commentaire) :
# 1. OUI : B(10, 0,5)
# 2. NON : sans remise -> épreuves non indépendantes (loi hypergéométrique, hors programme)
# 3. OUI : B(5, 0,3)   (avec remise, p = 3/10 constant)
# 4. OUI : B(20, 0,25) (p = 1/4)
print("Vérifie les 3 conditions pour chaque cas, puis conclus.")""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** Oui, $X \sim \mathcal{B}(10, 0{,}5)$. (10 lancers indépendants, 2 issues équiprobables.)

**2.** **Non**, le tirage est sans remise → les épreuves ne sont **pas indépendantes**. Ce n'est pas une loi binomiale (c'est en fait une loi hypergéométrique, hors programme).

**3.** **Oui**, $X \sim \mathcal{B}(5, 0{,}3)$. Avec remise, les tirages sont indépendants et la probabilité de tirer une noire reste constante à $\dfrac{3}{10} = 0{,}3$.

**4.** Oui, $X \sim \mathcal{B}(20, 0{,}25)$. 20 questions indépendantes, probabilité de réussite à chacune $= \dfrac{1}{4}$.

</details>""")

code(r"""# 🔎 Vérification (résumé)
cas = [
    ("1. 10 lancers de pièce, X = nb de Pile",          "OUI", "B(10, 0,5)"),
    ("2. 5 boules SANS remise, X = nb noires",          "NON", "épreuves dépendantes (hypergéom.)"),
    ("3. 5 boules AVEC remise, X = nb noires (p=3/10)",  "OUI", "B(5, 0,3)"),
    ("4. QCM 20 questions à 4 choix au hasard",          "OUI", "B(20, 0,25)"),
]
for enonce, binom, detail in cas:
    print(f"{enonce:48s} -> binomiale ? {binom:3s}  {detail}")""", hide=True)

# ---- Exercice 8 ----
md(r"""### Exercice 8 — Calculs avec la binomiale ★★★
**Thème** : $P(X = k)$, $P(X \leq k)$, $P(X \geq k)$

Soit $X \sim \mathcal{B}(4, 0{,}5)$.

1. Donner les valeurs possibles de $X$.
2. Calculer $P(X = 0)$, $P(X = 1)$, $P(X = 2)$, $P(X = 3)$, $P(X = 4)$ (utiliser le triangle de Pascal pour $n = 4$).
3. Vérifier que la somme des probabilités vaut 1.
4. Calculer $P(X \leq 2)$ et $P(X \geq 3)$.
5. Calculer $E(X)$ et $V(X)$ avec les formules de la binomiale, puis vérifier en utilisant directement la loi.""")

code(r"""# X ~ B(4, 0,5). Triangle de Pascal pour n=4 : 1, 4, 6, 4, 1.
# math.comb(4, k) donne le coefficient binomial ; scipy.stats.binom.pmf(k, n, p) la proba.
n, p = 4, 0.5

# À COMPLÉTER (réponses en commentaire) :
# P(X=k) = comb(4,k) * 0,5^4 = comb(4,k)/16
# -> 1/16, 4/16, 6/16, 4/16, 1/16   (somme = 16/16 = 1)
# P(X<=2) = (1+4+6)/16 = 11/16 ; P(X>=3) = (4+1)/16 = 5/16
# E(X) = np = 2 ; V(X) = np(1-p) = 1
print("Coefficients de Pascal n=4 :", [math.comb(n, k) for k in range(n + 1)])""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** $X$ prend ses valeurs dans $\{0, 1, 2, 3, 4\}$.

**2.** Triangle de Pascal pour $n = 4$ : $1, 4, 6, 4, 1$. Avec $p = 1 - p = 0{,}5$ :
$$P(X = k) = \binom{4}{k} \times 0{,}5^k \times 0{,}5^{4-k} = \binom{4}{k} \times 0{,}5^4 = \dfrac{\binom{4}{k}}{16}$$

- $P(X = 0) = \dfrac{1}{16}$
- $P(X = 1) = \dfrac{4}{16} = \dfrac{1}{4}$
- $P(X = 2) = \dfrac{6}{16} = \dfrac{3}{8}$
- $P(X = 3) = \dfrac{4}{16} = \dfrac{1}{4}$
- $P(X = 4) = \dfrac{1}{16}$

**3.** Somme : $\dfrac{1 + 4 + 6 + 4 + 1}{16} = \dfrac{16}{16} = 1$ ✓

**4.** $P(X \leq 2) = P(X = 0) + P(X = 1) + P(X = 2) = \dfrac{1 + 4 + 6}{16} = \dfrac{11}{16}$.

$P(X \geq 3) = P(X = 3) + P(X = 4) = \dfrac{4 + 1}{16} = \dfrac{5}{16}$.

**5.** Formules de la binomiale : $E(X) = np = 4 \times 0{,}5 = 2$. $V(X) = np(1-p) = 4 \times 0{,}5 \times 0{,}5 = 1$.

Vérification par la loi :
$$E(X) = 0 \times \dfrac{1}{16} + 1 \times \dfrac{4}{16} + 2 \times \dfrac{6}{16} + 3 \times \dfrac{4}{16} + 4 \times \dfrac{1}{16} = \dfrac{0 + 4 + 12 + 12 + 4}{16} = \dfrac{32}{16} = 2 \checkmark$$

</details>""")

code(r"""# 🔎 Vérification (Fractions exactes + scipy.stats.binom + math.comb)
n, p = 4, Fraction(1, 2)
probas = [math.comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)]
print("P(X=k) exacts :", [str(x) for x in probas], " | somme =", sum(probas))
print("P(X<=2) =", sum(probas[:3]), " | P(X>=3) =", sum(probas[3:]))
EX = sum(k * probas[k] for k in range(n + 1))
VX = sum(k**2 * probas[k] for k in range(n + 1)) - EX**2
print(f"Par la loi : E(X) = {EX} | V(X) = {VX}")
print(f"Formules binomiale : E = np = {n*0.5:g} | V = np(1-p) = {n*0.5*0.5:g}")
# Recoupement numérique avec scipy.stats.binom
print("scipy P(X=k) :", np.round(stats.binom.pmf(np.arange(n + 1), n, 0.5), 4))""", hide=True)

# ---- Exercice 9 ----
md(r"""### Exercice 9 — Modélisation type épreuve ★★★★
**Thème** : Loi binomiale en contexte

Un site internet reçoit des visiteurs. Une étude montre que 20 % des visiteurs effectuent un achat. On considère un échantillon de 5 visiteurs choisis au hasard et de façon indépendante.

Soit $X$ le nombre de visiteurs (parmi les 5) qui effectuent un achat.

1. Justifier que $X$ suit une loi binomiale dont on précisera les paramètres.
2. Calculer $P(X = 0)$ et interpréter. (On gardera la forme exacte $\left(\dfrac{4}{5}\right)^5 = \dfrac{1024}{3125}$.)
3. Calculer $P(X \geq 1)$ : probabilité qu'au moins un visiteur achète.
4. Calculer $E(X)$ et interpréter.
5. Le site souhaite avoir au moins un acheteur avec une probabilité supérieure à 0,9. Combien de visiteurs minimum doit-il avoir ? (On donne : $0{,}8^{10} \approx 0{,}107$, $0{,}8^{11} \approx 0{,}086$.)""")

code(r"""# X ~ B(5, 0,2). Astuce "au moins 1" : P(X>=1) = 1 - P(X=0).
n, p = 5, Fraction(1, 5)     # p = 0,2 = 1/5

# À COMPLÉTER (réponses en commentaire) :
# 1. B(5, 0,2) : 5 épreuves indépendantes, 2 issues, p = 0,2 constant
# 2. P(X=0) = (4/5)^5 = 1024/3125 ≈ 0,328
# 3. P(X>=1) = 1 - 1024/3125 = 2101/3125 ≈ 0,672
# 4. E(X) = np = 5*0,2 = 1 (en moyenne 1 acheteur sur 5)
# 5. Cherche le plus petit n tel que 0,8^n < 0,1 -> n = 11
print("X ~ B(5, 0,2).  (4/5)^5 =", Fraction(4, 5)**5)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**1.** On a un schéma de Bernoulli : 5 épreuves indépendantes, chaque épreuve a 2 issues (achat / pas d'achat), probabilité d'achat constante $p = 0{,}2$. Donc $X \sim \mathcal{B}(5, 0{,}2)$.

**2.** $P(X = 0) = \binom{5}{0} \times 0{,}2^0 \times 0{,}8^5 = 1 \times 1 \times 0{,}8^5 = \left(\dfrac{4}{5}\right)^5 = \dfrac{1024}{3125} \approx 0{,}328$.

Interprétation : il y a environ 33 % de chances qu'aucun des 5 visiteurs n'achète.

**3.** $P(X \geq 1) = 1 - P(X = 0) = 1 - \dfrac{1024}{3125} = \dfrac{2101}{3125} \approx 0{,}672$.

Environ 67 % de chances qu'au moins un achète.

**4.** $E(X) = np = 5 \times 0{,}2 = 1$. En moyenne, **1 visiteur sur 5 achète**. Cohérent avec le taux de 20 %.

**5.** Si $n$ visiteurs viennent indépendamment, $X \sim \mathcal{B}(n, 0{,}2)$. On veut $P(X \geq 1) > 0{,}9$, soit $1 - P(X = 0) > 0{,}9$, soit $P(X = 0) < 0{,}1$, soit $0{,}8^n < 0{,}1$.

Avec les données : $0{,}8^{10} \approx 0{,}107 > 0{,}1$ ; $0{,}8^{11} \approx 0{,}086 < 0{,}1$.

Donc à partir de **$n = 11$ visiteurs**, la condition est vérifiée.

</details>""")

code(r"""# 🔎 Vérification
n, p = 5, Fraction(1, 5)
pX0 = (1 - p)**n                      # (4/5)^5
pX1plus = 1 - pX0
print(f"P(X=0)   = {pX0} ≈ {float(pX0):.3f}")
print(f"P(X>=1)  = {pX1plus} ≈ {float(pX1plus):.3f}")
print(f"E(X)     = np = {n * float(p):g}  (1 acheteur en moyenne)")
# Seuil : plus petit n avec 0,8^n < 0,1
k = 1
while 0.8 ** k >= 0.1:
    k += 1
print(f"Plus petit n avec 0,8^n < 0,1 : n = {k}  "
      f"(0,8^10 ≈ {0.8**10:.3f} ; 0,8^11 ≈ {0.8**11:.3f})")""", hide=True)

# ---- Exercice 10 ----
md(r"""### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Probabilités totales + variable aléatoire + binomiale

Une usine fabrique des composants électroniques sur deux chaînes de production A et B. La chaîne A produit 70 % des composants ; la chaîne B en produit 30 %. Le taux de défauts est de 2 % sur la chaîne A et 5 % sur la chaîne B.

**Partie A — Probabilités conditionnelles**

1. Représenter la situation par un arbre pondéré.
2. Calculer la probabilité qu'un composant choisi au hasard soit défectueux. (Formule des probabilités totales.)
3. Sachant qu'un composant est défectueux, quelle est la probabilité qu'il provienne de la chaîne B ?

**Partie B — Variable aléatoire**

On prélève au hasard 4 composants dans la production globale, de façon indépendante.

4. Soit $Y$ le nombre de composants défectueux parmi les 4. Justifier que $Y$ suit une loi binomiale dont on précisera les paramètres (utiliser le résultat de la question 2). On donnera la valeur exacte : ici $p = 0{,}029$.
5. **Approximation pédagogique** : pour simplifier les calculs sans calculatrice, on prend $p = 0{,}03$. Donner la formule de $P(Y = k)$.

**Partie C — Espérance**

6. Calculer $E(Y)$ (avec $p = 0{,}03$). Interpréter ce résultat.
7. Calculer $V(Y)$ et $\sigma(Y)$. (On donne $\sqrt{0{,}1164} \approx 0{,}34$.)""")

code(r"""# Partie A : arbre A (70%, défaut 2%) / B (30%, défaut 5%).
pA, pB = 0.7, 0.3
defA, defB = 0.02, 0.05

# Visualiser l'arbre (chaîne -> défectueux ou non) :
dessine_arbre(p1=pA, label1="A", label1c="B",
              p2a=defA, p2b=defB, label2="D", label2c="D̄",
              titre="Exercice 10 — chaîne (A/B) × défectueux (D)")

# À COMPLÉTER (réponses en commentaire) :
# 2. P(D) = 0,7*0,02 + 0,3*0,05 = 0,014 + 0,015 = 0,029
# 3. P_D(B) = 0,015 / 0,029 = 15/29 ≈ 0,517
# 4. Y ~ B(4, 0,029)
# 5. avec p=0,03 : P(Y=k) = comb(4,k) * 0,03^k * 0,97^(4-k)
# 6. E(Y) = np = 4*0,03 = 0,12
# 7. V(Y) = np(1-p) = 4*0,03*0,97 = 0,1164 ; σ ≈ 0,34
print("Données : P(A) =", pA, "| défaut A =", defA, "| P(B) =", pB, "| défaut B =", defB)""")

md(r"""<details><summary>🔑 Solution détaillée</summary>

**Partie A**

**1.** Arbre :
```
            0,02 (D)
        A ────────── A∩D
       0,7  0,98 (D̄)
              ────────── A∩D̄
       0,3   0,05 (D)
        B ────────── B∩D
            0,95 (D̄)
              ────────── B∩D̄
```

**2.** $P(D) = P(A \cap D) + P(B \cap D) = 0{,}7 \times 0{,}02 + 0{,}3 \times 0{,}05 = 0{,}014 + 0{,}015 = 0{,}029$.

Soit **2,9 %** de composants défectueux dans la production globale.

**3.** $P_D(B) = \dfrac{P(B \cap D)}{P(D)} = \dfrac{0{,}015}{0{,}029} = \dfrac{15}{29} \approx 0{,}517$.

Sachant qu'un composant est défectueux, il y a environ 51,7 % de chances qu'il vienne de la chaîne B (ce qui est cohérent : la chaîne B a un taux de défaut plus élevé alors qu'elle produit moins).

**Partie B**

**4.** 4 prélèvements indépendants, 2 issues (défectueux / non), probabilité $p$ constante. Donc $Y \sim \mathcal{B}(4, 0{,}029)$.

**5.** Avec $p = 0{,}03$ : $P(Y = k) = \binom{4}{k} \times 0{,}03^k \times 0{,}97^{4-k}$.

**Partie C**

**6.** $E(Y) = np = 4 \times 0{,}03 = 0{,}12$. En moyenne, il y a **0,12 composant défectueux par lot de 4** prélevés, soit un taux de **3 % par composant** (c'est-à-dire environ 1 composant défectueux sur 33).

**7.** $V(Y) = np(1-p) = 4 \times 0{,}03 \times 0{,}97 = 0{,}1164$. $\sigma(Y) = \sqrt{0{,}1164} \approx 0{,}34$.

</details>""")

code(r"""# 🔎 Vérification
pA, pB, defA, defB = 0.7, 0.3, 0.02, 0.05
pD = pA * defA + pB * defB                    # probabilités totales
pD_B = (pB * defB) / pD                        # P_D(B)
print(f"P(D)    = {pD:.3f}   (= 0,014 + 0,015)")
print(f"P_D(B)  = {pD_B:.3f}  (= 15/29)")
# Partie B/C avec p = 0,03
n, p = 4, 0.03
print("Y ~ B(4, 0,029) ; approx p = 0,03")
print("P(Y=k) =", np.round(stats.binom.pmf(np.arange(n + 1), n, p), 4),
      "  (coeffs Pascal :", [math.comb(n, k) for k in range(n + 1)], ")")
EY, VY = n * p, n * p * (1 - p)
print(f"E(Y) = np = {EY:.2f} | V(Y) = np(1-p) = {VY:.4f} | σ(Y) ≈ {VY ** 0.5:.2f}")""", hide=True)

# ---------------------------------------------------------------------------
# 6. QCM  (PARTIE 6 — recopié fidèlement)
# ---------------------------------------------------------------------------
md(r"""---
## 🧪 QCM d'auto-évaluation (10 questions)

> Niveau 1ère, **sans calculatrice**. À faire après la révision du chapitre.
> Choisis une réponse par question puis clique sur **Valider**.""")

code(r"""questions_C9 = [
    {"q": r"Pour $P(A) \neq 0$, la probabilité conditionnelle $P_A(B)$ est définie par :",
     "options": {"a": r"$\dfrac{P(A \cap B)}{P(B)}$", "b": r"$\dfrac{P(A \cap B)}{P(A)}$",
                 "c": r"$P(A) \cdot P(B)$", "d": r"$P(A) + P(B)$"},
     "correct": "b", "explication": r"Définition de la probabilité conditionnelle."},
    {"q": r"Deux événements $A$ et $B$ sont indépendants si et seulement si :",
     "options": {"a": r"$A \cap B = \emptyset$", "b": r"$P(A \cap B) = P(A) + P(B)$",
                 "c": r"$P(A \cap B) = P(A) \cdot P(B)$", "d": r"$P(A) = P(B)$"},
     "correct": "c", "explication": r"Caractérisation algébrique de l'indépendance."},
    {"q": r"Si $\{A_1, A_2\}$ forme une partition de l'univers, la formule des probabilités totales donne $P(B) =$ :",
     "options": {"a": r"$P(A_1) + P(A_2)$", "b": r"$P(A_1 \cap B) + P(A_2 \cap B)$",
                 "c": r"$P(A_1) \cdot P(A_2)$", "d": r"$P(B) \cdot P(A_1)$"},
     "correct": "b", "explication": r"Formule des probabilités totales sur une partition à 2 événements."},
    {"q": r"L'espérance d'une variable aléatoire $X$ prenant les valeurs $x_i$ avec probabilités $p_i$ est :",
     "options": {"a": r"$\sum_i p_i$", "b": r"$\sum_i x_i$",
                 "c": r"$\sum_i x_i \cdot p_i$", "d": r"$\max_i (x_i \cdot p_i)$"},
     "correct": "c", "explication": r"Définition de l'espérance."},
    {"q": r"Pour tout réel $a$ et $b$ : $V(aX + b) =$ :",
     "options": {"a": r"$a \cdot V(X) + b$", "b": r"$a \cdot V(X)$",
                 "c": r"$a^2 \cdot V(X) + b$", "d": r"$a^2 \cdot V(X)$"},
     "correct": "d", "explication": r"La constante $b$ disparaît (translation), le facteur $a$ est au carré."},
    {"q": r"Pour qu'une variable aléatoire $X$ suive une loi binomiale, il faut que les épreuves soient :",
     "options": {"a": r"identiques et indépendantes, à 2 issues", "b": r"toutes différentes",
                 "c": r"effectuées sans remise", "d": r"avec une probabilité de succès qui varie"},
     "correct": "a", "explication": r"3 conditions : $n$ épreuves indépendantes, à 2 issues (succès/échec), $p$ constant."},
    {"q": r"Si $X \sim \mathcal{B}(10, 0{,}3)$, alors $E(X) =$ :",
     "options": {"a": r"$0{,}3$", "b": r"$3$", "c": r"$7$", "d": r"$10$"},
     "correct": "b", "explication": r"$E(X) = np = 10 \times 0{,}3 = 3$."},
    {"q": r"Si $X \sim \mathcal{B}(5, 0{,}5)$, alors $P(X = 5)$ vaut :",
     "options": {"a": r"$\dfrac{1}{32}$", "b": r"$\dfrac{5}{32}$", "c": r"$\dfrac{1}{5}$", "d": r"$\dfrac{1}{2}$"},
     "correct": "a", "explication": r"$P(X = 5) = \binom{5}{5} \times 0{,}5^5 \times 0{,}5^0 = 1 \times \dfrac{1}{32} \times 1 = \dfrac{1}{32}$."},
    {"q": r"Si $X \sim \mathcal{B}(n, p)$, alors $V(X) =$ :",
     "options": {"a": r"$np$", "b": r"$np^2$", "c": r"$np(1 - p)$", "d": r"$n(1 - p)$"},
     "correct": "c", "explication": r"Formule de la variance d'une binomiale."},
    {"q": r"Si $P_A(B) = P(B)$, alors :",
     "options": {"a": r"$A$ et $B$ sont incompatibles", "b": r"$A$ et $B$ sont indépendants",
                 "c": r"$A = B$", "d": r"$A \subset B$"},
     "correct": "b", "explication": r"$P_A(B) = P(B)$ équivaut à $P(A \cap B) = P(A) \cdot P(B)$ → indépendance."},
]

quiz_interactif(questions_C9, titre="C9 — Probabilités : QCM (10 questions)")""")

# ---------------------------------------------------------------------------
# 7. PIÈGES  (PARTIE 5 — recopié fidèlement)
# ---------------------------------------------------------------------------
md(r"""---
## ⚠️ Pièges classiques (à relire la veille)

<div style="background:#fdecea; border-left:5px solid #922b21; padding:10px 14px; border-radius:4px;">

1. **Confondre $P_A(B)$ et $P(A \cap B)$** : la conditionnelle est **divisée** par $P(A)$. Erreur fréquente : "il y en a 8 sur 30" pour $P_A(S)$ — non, c'est 8 sur 18 (les 18 qui font allemand).
2. **Sens de l'arbre** : les probabilités **sur les branches** sont des **conditionnelles** ($P_H(A)$), les probabilités **aux bouts des chemins** sont des **intersections** ($P(H \cap A)$). Ne pas mélanger.
3. **Indépendance ≠ incompatibilité** : deux événements peuvent être indépendants tout en pouvant se produire ensemble. Indépendant = $P(A \cap B) = P(A) P(B)$. Incompatibles = $A \cap B = \emptyset$ (donc $P(A \cap B) = 0$).
4. **Variance vs écart-type** : la variance $V(X)$ est un carré (toujours $\geq 0$), l'écart-type $\sigma(X) = \sqrt{V(X)}$ est dans la même unité que $X$. Demande l'unité voulue à l'exercice.
5. **Loi binomiale — les 3 conditions** : $n$ épreuves, **indépendantes**, à **2 issues**, avec **$p$ constant**. Si l'une manque, ce n'est PAS une binomiale. Le tirage sans remise est l'erreur la plus fréquente.
6. **Notation $\mathcal{B}(n, p)$** : $n$ est le nombre d'épreuves, $p$ est la probabilité **du succès** (pas de l'échec).
7. **$\binom{n}{k}$ vs $n^k$** : ce sont des choses très différentes ! Le coefficient binomial $\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$, à lire dans le triangle de Pascal.
8. **$V(aX + b) \neq a V(X) + b$** : la formule correcte est $V(aX + b) = a^2 V(X)$. La constante $b$ disparaît (translation), et le facteur $a$ est **mis au carré**.
9. **Sommation des probabilités** : toujours vérifier que la somme des $P(X = x_i)$ vaut bien 1. C'est un test rapide en fin d'exercice.
10. **"Au moins 1"** : presque toujours plus simple de calculer le complémentaire. $P(X \geq 1) = 1 - P(X = 0)$.

</div>
""")

# ---------------------------------------------------------------------------
# 8. CHECKLIST
# ---------------------------------------------------------------------------
md(r"""---
## ✅ Checklist « Je sais faire »
Coche ce que tu maîtrises. Tout doit être coché avant le 12 juin !""")

code(r"""checklist([
    "Calculer une probabilité conditionnelle P_A(B) = P(A∩B)/P(A)",
    "Construire et exploiter un arbre pondéré (branches = conditionnelles)",
    "Appliquer la formule des probabilités totales sur une partition",
    "Démontrer ou réfuter l'indépendance : P(A∩B) = P(A)·P(B)",
    "Déterminer la loi d'une variable aléatoire à partir d'une expérience",
    "Calculer E(X), V(X), σ(X) (par la loi et par E(X²) - E(X)²)",
    "Utiliser la linéarité : E(aX+b) = aE(X)+b et V(aX+b) = a²V(X)",
    "Reconnaître une loi binomiale B(n, p) et vérifier les 3 conditions",
    "Calculer P(X=k), P(X≤k), P(X≥k) pour une binomiale (triangle de Pascal)",
    "Connaître E(X) = np et V(X) = np(1-p) ; utiliser \"au moins 1\" = 1 - P(X=0)",
], titre="C9 — Probabilités : je sais faire")""")

md(r"""---
*Notebook préparé pour l'élève — 1ère Spé Maths — Épreuve anticipée du 12 juin 2026.*
*Chapitre lourd : conditionnelles + variables aléatoires + loi binomiale. Bonne révision !*""")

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
sortie = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "C9_probabilites.ipynb")
with open(sortie, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Écrit :", sortie, "—", len(cells), "cellules")
