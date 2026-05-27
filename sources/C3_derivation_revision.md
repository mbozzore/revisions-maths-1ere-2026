# Mathématiques — 1ère Générale, Spécialité
# Chapitre C3 : Dérivation
## Programme de révision & Exercices pour l'élève

---

## PARTIE 1 — PROGRAMME OFFICIEL & NOTIONS EXIGIBLES

### Positionnement dans le programme
- **Thème** : Analyse — Dérivation
- **Programme** : BO spécial n° 1 du 22 janvier 2019
- **Horaire indicatif** : ~8-9 séances en cours
- **Lien** : prérequis essentiel pour le chapitre C4 (Étude de fonctions)

### Savoirs exigibles

| # | Notion | Détail |
|---|--------|--------|
| S1 | **Taux d'accroissement** | Entre $a$ et $a+h$ : $\tau(h) = \dfrac{f(a+h) - f(a)}{h}$. |
| S2 | **Nombre dérivé** | $f'(a) = \displaystyle\lim_{h \to 0} \dfrac{f(a+h) - f(a)}{h}$, si cette limite existe (notion intuitive). |
| S3 | **Interprétation géométrique** | $f'(a)$ est le coefficient directeur de la tangente à la courbe de $f$ au point d'abscisse $a$. |
| S4 | **Équation de la tangente** | Au point d'abscisse $a$ : $y = f'(a)(x - a) + f(a)$. |
| S5 | **Fonction dérivée** | Si $f$ est dérivable sur un intervalle $I$, la fonction $f'$ associe à chaque $x \in I$ le nombre $f'(x)$. |
| S6 | **Dérivées usuelles** | Voir tableau ci-dessous. |
| S7 | **Opérations sur les dérivées** | $(u+v)' = u' + v'$, $(ku)' = ku'$, $(uv)' = u'v + uv'$, $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, et $(g(ax+b))' = a\,g'(ax+b)$ (composée **affine**). |
| S8 | **Interprétation physique** | Si $f(t)$ représente une position, $f'(t)$ est la vitesse instantanée. Si $f(t)$ est une vitesse, $f'(t)$ est l'accélération. |

### Tableau des dérivées usuelles (à connaître par cœur)

| Fonction $f(x)$ | Dérivée $f'(x)$ | Ensemble de validité |
|-----------------|------------------|----------------------|
| $k$ (constante) | $0$ | $\mathbb{R}$ |
| $x$ | $1$ | $\mathbb{R}$ |
| $x^n$ ($n \in \mathbb{N}^*$) | $n x^{n-1}$ | $\mathbb{R}$ |
| $\dfrac{1}{x}$ | $-\dfrac{1}{x^2}$ | $\mathbb{R}^*$ |
| $\dfrac{1}{x^n}$ | $-\dfrac{n}{x^{n+1}}$ | $\mathbb{R}^*$ |
| $\sqrt{x}$ | $\dfrac{1}{2\sqrt{x}}$ | $]0, +\infty[$ |
| $e^x$ | $e^x$ | $\mathbb{R}$ |

### Savoir-faire exigibles

| # | Compétence |
|---|-----------|
| SF1 | Calculer un taux d'accroissement entre deux points. |
| SF2 | Connaître les dérivées des fonctions usuelles. |
| SF3 | Calculer la dérivée d'une somme, d'un produit, d'un quotient. |
| SF4 | Calculer la dérivée d'une composée **affine** $g(ax+b)$ (ex. $(3x-2)^4$). |
| SF5 | Déterminer l'équation de la tangente en un point. |
| SF6 | Déterminer les abscisses des points où la tangente est horizontale (résoudre $f'(x) = 0$). |
| SF7 | Vérifier si une droite est tangente à une courbe. |
| SF8 | Interpréter $f'(a)$ dans un contexte (vitesse, croissance, marginal). |

### Prérequis (à maîtriser absolument)
- Identités remarquables (utiles pour les calculs de taux d'accroissement)
- Manipulation d'expressions fractionnaires
- Notion de pente d'une droite
- Équation d'une droite : $y = mx + p$, où $m$ est le coefficient directeur

---

## PARTIE 2 — PROGRAMME DE RÉVISION (≈ 90 min)

### Phase 1 — Activation des prérequis (10 min)
**Flashcards** :
1. Quelle est la dérivée de $x^3$ ? De $\sqrt{x}$ ? De $\dfrac{1}{x}$ ?
2. Quelle est la formule de la dérivée d'un produit $uv$ ?
3. Quelle est l'équation de la tangente à $\mathcal{C}_f$ au point d'abscisse $a$ ?

### Phase 2 — Dérivées usuelles et opérations (25 min)
- Réciter le tableau des dérivées usuelles
- Exercices 1 à 3 (★)

### Phase 3 — Produit, quotient, composée (25 min)
- Bien revoir les formules
- Exercices 4 à 6 (★★)

### Phase 4 — Tangentes (20 min)
- Exercices 7 et 8 (★★ à ★★★)

### Phase 5 — Synthèse & application (10 min)
- Exercices 9 et 10 (★★★ à ★★★★)

---

## PARTIE 3 — 10 EXERCICES DE DIFFICULTÉ CROISSANTE

---

### Exercice 1 — Dérivées usuelles ★
**Thème** : Application directe du tableau

Déterminer la dérivée de chacune des fonctions suivantes :
1. $f(x) = 3x^4 - 5x^2 + 2x - 7$
2. $g(x) = \sqrt{x} - \dfrac{1}{x} + 1$
3. $h(x) = 5x^3 - \dfrac{2}{x} + 4$
4. $k(x) = \dfrac{x^3}{4} - \dfrac{x^2}{3} + \dfrac{x}{2}$

---

### Exercice 2 — Calcul d'un nombre dérivé ★
**Thème** : Évaluer $f'(a)$

Soit $f(x) = x^3 - 6x + 4$.

1. Calculer $f'(x)$.
2. Calculer $f'(0)$, $f'(1)$, $f'(2)$, $f'(-1)$.
3. Pour quelles valeurs de $x$ a-t-on $f'(x) = 0$ ? (Sans calculer $\sqrt{2}$ ni $\sqrt{3}$ avec précision — on donnera la forme exacte.)

---

### Exercice 3 — Dérivée d'un produit ★
**Thème** : Formule $(uv)' = u'v + uv'$

Calculer la dérivée des fonctions suivantes :
1. $f(x) = (2x + 1)(x^2 - 3)$
2. $g(x) = x^2 \cdot \sqrt{x}$ (on développera d'abord et on dérivera ensuite)
3. $h(x) = (x^2 + 1)(2x - 3)$

---

### Exercice 4 — Dérivée d'un quotient ★★
**Thème** : Formule $(u/v)' = (u'v - uv')/v^2$

Calculer la dérivée des fonctions suivantes :
1. $f(x) = \dfrac{x}{x + 1}$ pour $x \neq -1$
2. $g(x) = \dfrac{2x - 1}{x^2 + 1}$ pour $x \in \mathbb{R}$
3. $h(x) = \dfrac{x^2 - 4}{x - 2}$ pour $x \neq 2$ (vérifier en simplifiant d'abord)

---

### Exercice 5 — Composition affine et développement ★★
**Thème** : Dérivée de $g(ax+b)$ et dérivée après développement

Calculer la dérivée des fonctions suivantes :
1. $f(x) = (3x - 2)^4$ (composition affine : dérivée de $g(ax+b)$)
2. $g(x) = (x^2 + 1)^3$ (développer puis dériver)
3. $h(x) = (x^2 - x + 1)^2$ (développer puis dériver)

---

### Exercice 6 — Calcul mixte ★★
**Thème** : Combinaison des règles

Calculer la dérivée des fonctions suivantes :
1. $f(x) = \dfrac{1}{x^2 + 1}$ pour $x \in \mathbb{R}$
2. $g(x) = \dfrac{x}{(x+1)^2}$ pour $x \neq -1$
3. $h(x) = (x + 1)^2 \cdot (x - 1)$ (faire au choix : produit ou développement)

---

### Exercice 7 — Équation de tangente ★★★
**Thème** : Construction de la tangente

Soit $f(x) = x^2 - 4x + 3$.

1. Calculer $f'(x)$.
2. Déterminer l'équation de la tangente $T_1$ à $\mathcal{C}_f$ au point d'abscisse $a = 1$.
3. Déterminer l'équation de la tangente $T_2$ au point d'abscisse $a = 2$. Qu'a-t-elle de particulier ?
4. Déterminer les abscisses des points de $\mathcal{C}_f$ où la tangente est parallèle à la droite $y = 2x + 1$.

---

### Exercice 8 — Tangente : recherche du point ★★★
**Thème** : Trouver $a$ à partir de la tangente

Soit $f(x) = x^3 - 3x$. On note $\mathcal{C}_f$ sa courbe représentative.

1. Calculer $f'(x)$.
2. Déterminer les coordonnées des points de $\mathcal{C}_f$ où la tangente est horizontale.
3. Existe-t-il un point de $\mathcal{C}_f$ où la tangente a pour équation $y = 9x - 16$ ? Si oui, le déterminer.

---

### Exercice 9 — Application : optimisation avec dérivée ★★★★
**Thème** : Utiliser la dérivée pour un problème concret

Une entreprise produit $x$ centaines d'objets par jour, avec $0 \leq x \leq 8$. Le bénéfice (en milliers d'euros) est modélisé par :
$$B(x) = -x^3 + 12x^2 - 36x + 50$$

1. Calculer $B'(x)$ et factoriser le résultat.
2. Étudier le signe de $B'(x)$ sur $[0, 8]$.
3. En déduire le sens de variation de $B$ sur $[0, 8]$.
4. Quel est le nombre d'objets à produire pour maximiser le bénéfice ? Quel est le bénéfice maximal ?

---

### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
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
7. La fonction $f$ admet-elle un extremum global sur $]0, +\infty[$ ? Si oui, lequel ?

---

## PARTIE 4 — SOLUTIONS DÉTAILLÉES

### Solution Exercice 1

**1.** $f'(x) = 12x^3 - 10x + 2$.

**2.** $g(x) = x^{1/2} - x^{-1} + 1$. $g'(x) = \dfrac{1}{2\sqrt{x}} + \dfrac{1}{x^2}$. (Domaine : $x > 0$.)

**3.** $h'(x) = 15x^2 + \dfrac{2}{x^2}$.

**4.** $k'(x) = \dfrac{3x^2}{4} - \dfrac{2x}{3} + \dfrac{1}{2}$.

---

### Solution Exercice 2

**1.** $f'(x) = 3x^2 - 6$.

**2.** Évaluations :
- $f'(0) = -6$
- $f'(1) = 3 - 6 = -3$
- $f'(2) = 12 - 6 = 6$
- $f'(-1) = 3 - 6 = -3$

**3.** $f'(x) = 0 \iff 3x^2 = 6 \iff x^2 = 2 \iff x = \pm\sqrt{2}$.

**Les solutions sont $x = \sqrt{2}$ et $x = -\sqrt{2}$**.

---

### Solution Exercice 3

**1.** $f(x) = (2x + 1)(x^2 - 3)$. On pose $u = 2x + 1$ et $v = x^2 - 3$, donc $u' = 2$ et $v' = 2x$.
$$f'(x) = u'v + uv' = 2(x^2 - 3) + (2x + 1)(2x) = 2x^2 - 6 + 4x^2 + 2x = 6x^2 + 2x - 6$$

**2.** $g(x) = x^2 \cdot \sqrt{x} = x^{2 + 1/2} = x^{5/2}$. Donc $g'(x) = \dfrac{5}{2} x^{3/2} = \dfrac{5}{2} x \sqrt{x}$.

**3.** $h(x) = (x^2 + 1)(2x - 3)$. $u = x^2 + 1$, $v = 2x - 3$, $u' = 2x$, $v' = 2$.
$$h'(x) = 2x(2x - 3) + (x^2 + 1)\times 2 = 4x^2 - 6x + 2x^2 + 2 = 6x^2 - 6x + 2$$

---

### Solution Exercice 4

**1.** $f(x) = \dfrac{x}{x+1}$. $u = x$, $v = x + 1$, $u' = 1$, $v' = 1$.
$$f'(x) = \dfrac{1 \times (x+1) - x \times 1}{(x+1)^2} = \dfrac{x + 1 - x}{(x+1)^2} = \dfrac{1}{(x+1)^2}$$

**2.** $g(x) = \dfrac{2x - 1}{x^2 + 1}$. $u = 2x - 1$, $v = x^2 + 1$, $u' = 2$, $v' = 2x$.
$$g'(x) = \dfrac{2(x^2 + 1) - (2x - 1)(2x)}{(x^2 + 1)^2} = \dfrac{2x^2 + 2 - 4x^2 + 2x}{(x^2 + 1)^2} = \dfrac{-2x^2 + 2x + 2}{(x^2 + 1)^2}$$

On peut factoriser au numérateur par $-2$ : $g'(x) = \dfrac{-2(x^2 - x - 1)}{(x^2 + 1)^2}$.

**3.** $h(x) = \dfrac{x^2 - 4}{x - 2} = \dfrac{(x-2)(x+2)}{x - 2} = x + 2$ pour $x \neq 2$. Donc $h'(x) = 1$.

(Si on applique la formule du quotient, on doit obtenir le même résultat — bon exercice de vérification.)

---

### Solution Exercice 5

**1.** $f(x) = (3x - 2)^4$ est une composée **affine** $g(ax+b)$ avec $g(t) = t^4$, $a = 3$, $b = -2$. On applique $\big(g(ax+b)\big)' = a \cdot g'(ax+b)$ avec $g'(t) = 4t^3$ :
$$f'(x) = 3 \times 4(3x - 2)^3 = 12(3x - 2)^3$$

**2.** $g(x) = (x^2 + 1)^3$. On **développe** : $g(x) = x^6 + 3x^4 + 3x^2 + 1$, puis on dérive terme à terme :
$$g'(x) = 6x^5 + 12x^3 + 6x = 6x(x^2 + 1)^2$$

**3.** $h(x) = (x^2 - x + 1)^2$. On **développe** : $h(x) = x^4 - 2x^3 + 3x^2 - 2x + 1$, puis :
$$h'(x) = 4x^3 - 6x^2 + 6x - 2$$

---

### Solution Exercice 6

**1.** $f(x) = \dfrac{1}{x^2 + 1}$. On peut l'écrire $(x^2 + 1)^{-1}$ ou utiliser la formule du quotient avec $u = 1$, $v = x^2 + 1$.
$$f'(x) = \dfrac{0 \times (x^2+1) - 1 \times 2x}{(x^2+1)^2} = \dfrac{-2x}{(x^2+1)^2}$$

**2.** $g(x) = \dfrac{x}{(x+1)^2}$. $u = x$, $v = (x+1)^2$, $u' = 1$, $v' = 2(x+1)$.
$$g'(x) = \dfrac{1 \times (x+1)^2 - x \times 2(x+1)}{(x+1)^4} = \dfrac{(x+1)[(x+1) - 2x]}{(x+1)^4} = \dfrac{1 - x}{(x+1)^3}$$

(Factorisation par $(x+1)$ pour simplifier.)

**3.** Choix 1 : développement. $h(x) = (x+1)^2(x-1) = (x^2 + 2x + 1)(x - 1) = x^3 - x^2 + 2x^2 - 2x + x - 1 = x^3 + x^2 - x - 1$.
Donc $h'(x) = 3x^2 + 2x - 1$.

Choix 2 : produit. $u = (x+1)^2$, $v = x-1$, $u' = 2(x+1)$, $v' = 1$.
$h'(x) = 2(x+1)(x-1) + (x+1)^2 = (x+1)[2(x-1) + (x+1)] = (x+1)(3x - 1) = 3x^2 + 2x - 1$ ✓

---

### Solution Exercice 7

**1.** $f'(x) = 2x - 4$.

**2.** Au point $a = 1$ : $f(1) = 1 - 4 + 3 = 0$, $f'(1) = 2 - 4 = -2$.
$$T_1 : y = -2(x - 1) + 0 = -2x + 2$$

**3.** Au point $a = 2$ : $f(2) = 4 - 8 + 3 = -1$, $f'(2) = 4 - 4 = 0$.
$$T_2 : y = 0 \times (x - 2) + (-1) = -1$$

C'est une **tangente horizontale**. Le point $(2, -1)$ est le sommet de la parabole (extremum).

**4.** La droite $y = 2x + 1$ a pour coefficient directeur 2. On cherche $x$ tel que $f'(x) = 2$ :
$$2x - 4 = 2 \iff x = 3$$

Au point d'abscisse 3, la tangente est parallèle à $y = 2x + 1$.

---

### Solution Exercice 8

**1.** $f'(x) = 3x^2 - 3 = 3(x^2 - 1) = 3(x - 1)(x + 1)$.

**2.** Tangente horizontale ⟺ $f'(x) = 0 \iff x = 1$ ou $x = -1$.
- $f(1) = 1 - 3 = -2$ → point $(1, -2)$
- $f(-1) = -1 + 3 = 2$ → point $(-1, 2)$

**3.** Si la tangente a pour équation $y = 9x - 16$, son coefficient directeur est 9. On cherche $x$ tel que $f'(x) = 9$ :
$$3x^2 - 3 = 9 \iff x^2 = 4 \iff x = 2 \text{ ou } x = -2$$

- Pour $x = 2$ : $f(2) = 8 - 6 = 2$. Tangente : $y = 9(x - 2) + 2 = 9x - 16$ ✓
- Pour $x = -2$ : $f(-2) = -8 + 6 = -2$. Tangente : $y = 9(x + 2) - 2 = 9x + 16$ ✗ (≠ équation demandée)

Le point cherché est **$(2, 2)$**.

---

### Solution Exercice 9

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

---

### Solution Exercice 10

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
| $f'(x)$ | | $+$ | $0$ | $-$ | $\\|$ | $-$ | $0$ | $+$ | |

- $f$ est **croissante** sur $]-\infty, -1]$ et sur $[1, +\infty[$
- $f$ est **décroissante** sur $[-1, 0[$ et sur $]0, 1]$

**7.** Sur $]0, +\infty[$ : $f$ est décroissante sur $]0, 1]$ puis croissante sur $[1, +\infty[$. Donc $f$ admet un **minimum global** sur $]0, +\infty[$ en $x = 1$, valant $f(1) = 2$.

---

## PARTIE 5 — PIÈGES CLASSIQUES POUR L'ÉLÈVE

1. **Confondre $f$ et $f'$** : $f'(a)$ est un **nombre** (la pente), $f(a)$ est aussi un nombre (la hauteur). Ne pas confondre dans l'équation de la tangente : $y = f'(a)(x-a) + f(a)$.
2. **Dérivée d'une constante** : $(5)' = 0$, pas $5$ ! Toute constante a une dérivée nulle.
3. **Dérivée d'un quotient — ordre du numérateur** : c'est **$u'v - uv'$** (toujours dans cet ordre), pas $uv' - u'v$.
4. **Oubli du facteur $a$ dans $(g(ax+b))'$** : la dérivée est $a \cdot g'(ax+b)$. Ex. : $\big((3x-2)^4\big)' = 3 \times 4(3x-2)^3$, pas $4(3x-2)^3$.
5. **Dérivée de $1/x$** : c'est $-1/x^2$, **avec le signe moins**. Erreur très fréquente.
6. **Tangente horizontale ≠ extremum systématique** : si $f'(a) = 0$, il faut vérifier le **changement de signe** de $f'$ autour de $a$. Sinon il n'y a pas d'extremum (ex. $x^3$ en $0$ : tangente horizontale mais $f$ reste croissante).
7. **Domaine de définition de $f$ et de $f'$** : ils peuvent différer (ex. $f(x) = \sqrt{x}$ définie sur $[0, +\infty[$ mais $f'$ seulement sur $]0, +\infty[$).
8. **Oubli de simplifier** : après calcul, toujours essayer de factoriser $f'(x)$ (notamment pour l'étude de signe). Ex. : factoriser par $(x+1)$ ou un terme commun.
9. **Notation $f'(a)$ vs $f'(x)$** : $f'(a)$ est un nombre (évaluation), $f'(x)$ est une fonction. Bien distinguer.

---

## PARTIE 6 — QCM AUTO-ÉVALUATION (10 questions, ~10 min)

> Niveau 1ère, sans calculatrice. À faire après la révision du chapitre.

**Q1.** La dérivée de $f(x) = x^3 + 2x - 5$ est :
- a) $3x^2 + 2$
- b) $3x^2 + 2x$
- c) $x^2 + 2$
- d) $3x^2 - 5$

**Q2.** La dérivée de $f(x) = \dfrac{1}{x}$ est :
- a) $\dfrac{1}{x^2}$
- b) $-\dfrac{1}{x^2}$
- c) $\ln(x)$
- d) $-\dfrac{1}{x}$

**Q3.** La valeur de $f'(4)$ pour $f(x) = \sqrt{x}$ est :
- a) $\dfrac{1}{2}$
- b) $2$
- c) $\dfrac{1}{4}$
- d) $\dfrac{1}{8}$

(Indication : $f'(x) = \dfrac{1}{2\sqrt{x}}$)

**Q4.** Soit $f(x) = (2x + 1)(x - 3)$. Alors $f'(x) =$ :
- a) $4x - 5$
- b) $2$
- c) $2(x - 3)$
- d) $2x - 3$

**Q5.** L'équation de la tangente à la courbe de $f(x) = x^2$ au point d'abscisse $1$ est :
- a) $y = 2x$
- b) $y = 2x - 1$
- c) $y = x + 1$
- d) $y = 2x + 1$

**Q6.** Si $f'(x) = 3(x - 1)^2$, alors la tangente est horizontale en :
- a) $x = 0$ et $x = 1$
- b) $x = 1$ uniquement
- c) $x = 3$
- d) aucune valeur

**Q7.** La dérivée de $f(x) = (x^2 + 1)^3$ est :
- a) $3(x^2 + 1)^2$
- b) $6x(x^2 + 1)^2$
- c) $6x(x^2 + 1)^3$
- d) $(2x)^3$

**Q8.** Soit $f(x) = \dfrac{x}{x + 1}$. Alors $f'(x) =$ :
- a) $\dfrac{1}{(x + 1)^2}$
- b) $\dfrac{1}{x + 1}$
- c) $\dfrac{x}{(x + 1)^2}$
- d) $\dfrac{-1}{(x + 1)^2}$

**Q9.** Si $f'(2) = 0$, alors :
- a) $f$ admet nécessairement un extremum en $2$
- b) $f$ admet un extremum en $2$ uniquement si $f'$ change de signe en $2$
- c) $f$ est constante au voisinage de $2$
- d) $f(2) = 0$

**Q10.** La dérivée de $f(x) = (2x - 1)^3$ est :
- a) $3(2x - 1)^2$
- b) $6(2x - 1)^2$
- c) $2(2x - 1)^2$
- d) $6(2x - 1)^3$

### Corrigé du QCM

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| Rép | a | b | c | a | b | b | b | a | b | b |

**Justifications brèves** :
- Q1 : $(x^3)' = 3x^2$, $(2x)' = 2$, $(-5)' = 0$.
- Q2 : règle classique, attention au signe $-$.
- Q3 : $f'(4) = \dfrac{1}{2\sqrt{4}} = \dfrac{1}{4}$.
- Q4 : développer puis dériver : $2x^2 - 5x - 3 \to 4x - 5$.
- Q5 : $f(1) = 1$, $f'(1) = 2$. Tangente : $y = 2(x-1) + 1 = 2x - 1$.
- Q6 : tangente horizontale ⟺ $f'(x) = 0 \iff (x-1)^2 = 0 \iff x = 1$.
- Q7 : en développant $(x^2+1)^3$ ou par la règle du produit, $f'(x) = 6x(x^2+1)^2$ ; l'option a) oublie le facteur $2x$, c) oublie d'abaisser l'exposant.
- Q8 : formule quotient : $\dfrac{1 \times (x+1) - x \times 1}{(x+1)^2} = \dfrac{1}{(x+1)^2}$.
- Q9 : $f'(a) = 0$ est nécessaire mais pas suffisant pour un extremum (ex : $f(x) = x^3$ en 0).
- Q10 : composée affine $g(ax+b)$, $f'(x) = 2 \times 3(2x-1)^2 = 6(2x-1)^2$.

---

*Document préparé pour l'élève — 1ère Spé Maths — Mai 2026*
