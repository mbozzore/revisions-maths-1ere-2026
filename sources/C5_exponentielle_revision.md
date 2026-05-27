# Mathématiques — 1ère Générale, Spécialité
# Chapitre C5 : Fonction exponentielle
## Programme de révision & Exercices pour l'élève

---

## PARTIE 1 — PROGRAMME OFFICIEL & NOTIONS EXIGIBLES

### Positionnement dans le programme
- **Thème** : Analyse — Fonction exponentielle
- **Programme** : BO spécial n° 1 du 22 janvier 2019
- **Lien fort** : applications en physique (radioactivité, refroidissement) et probas (modèles de croissance/décroissance).

### Savoirs exigibles

| # | Notion | Détail |
|---|--------|--------|
| S1 | **Définition** | $\exp$ est l'unique fonction $f$ dérivable sur $\mathbb{R}$ vérifiant : $f' = f$ et $f(0) = 1$. |
| S2 | **Notation** | $\exp(x) = e^x$. Le nombre $e \approx 2{,}718$ est défini par $e = \exp(1)$. |
| S3 | **Valeurs particulières** | $\exp(0) = e^0 = 1$, $\exp(1) = e$, $\exp(-1) = \dfrac{1}{e}$, $\exp(2) = e^2$. |
| S4 | **Dérivée** | $(\exp)' = \exp$, soit $(e^x)' = e^x$ pour tout $x$. |
| S5 | **Signe** | $\exp(x) > 0$ pour tout $x \in \mathbb{R}$. |
| S6 | **Propriétés algébriques** | $e^{a+b} = e^a \cdot e^b$, $e^{-a} = \dfrac{1}{e^a}$, $e^{a-b} = \dfrac{e^a}{e^b}$, $(e^a)^n = e^{na}$. |
| S7 | **Variations** | $\exp$ est strictement croissante sur $\mathbb{R}$. |
| S8 | **Limites intuitives** | $e^x \to +\infty$ quand $x \to +\infty$ ; $e^x \to 0$ quand $x \to -\infty$. |
| S9 | **Dérivée composée** | $(e^u)' = u' \cdot e^u$ ; en particulier $(e^{ax + b})' = a \cdot e^{ax + b}$. |
| S10 | **Équations / inéquations** | $e^x = a$ a une solution ssi $a > 0$. Si $a > 0$, l'unique solution est $x = \ln(a)$ (notation introduite en Terminale, ici on raisonne par injectivité). |

### Propriété fondamentale d'injectivité
$\exp$ étant strictement croissante : $e^a = e^b \iff a = b$, et $e^a < e^b \iff a < b$.

### Savoir-faire exigibles

| # | Compétence |
|---|-----------|
| SF1 | Simplifier une expression contenant des exponentielles (utiliser les propriétés algébriques). |
| SF2 | Dériver une fonction de la forme $A \cdot e^{kx}$ ou $e^{u(x)}$. |
| SF3 | Résoudre une équation ou inéquation de la forme $e^{f(x)} = e^{g(x)}$, ou $e^{f(x)} > e^{g(x)}$. |
| SF4 | Étudier les variations d'une fonction faisant intervenir l'exponentielle. |
| SF5 | Reconnaître une croissance ou décroissance exponentielle dans un problème modélisé. |
| SF6 | Établir le lien entre $e^x$ et la fonction $x \mapsto e^{kx}$ pour différents $k$. |

### Prérequis (à maîtriser absolument)
- Règles sur les puissances : $a^m \cdot a^n = a^{m+n}$, $(a^m)^n = a^{mn}$, $a^{-n} = 1/a^n$
- Dérivation des fonctions composées (chapitre C3)
- Étude de fonctions (chapitre C4)
- Notion d'asymptote intuitive

---

## PARTIE 2 — PROGRAMME DE RÉVISION (≈ 90 min)

### Phase 1 — Activation des prérequis (10 min)
**Flashcards** :
1. Que vaut $e^0$ ? $e^1$ ? $e^{-1}$ ?
2. Quelle est la dérivée de $e^x$ ?
3. Quelle est la dérivée de $e^{3x+1}$ ?
4. Quel est le signe de $e^x$ pour tout $x$ ?

### Phase 2 — Manipulations algébriques (25 min)
- Réciter les propriétés
- Exercices 1 et 2 (★)

### Phase 3 — Dérivation (25 min)
- Exercices 3 à 5 (★ à ★★)

### Phase 4 — Équations & étude de fonctions (20 min)
- Exercices 6 à 8 (★★ à ★★★)

### Phase 5 — Synthèse (10 min)
- Exercices 9 et 10 (★★★ à ★★★★)

---

## PARTIE 3 — 10 EXERCICES DE DIFFICULTÉ CROISSANTE

---

### Exercice 1 — Simplifications algébriques ★
**Thème** : Application des propriétés

Simplifier les expressions suivantes (les écrire sous la forme $e^a$ avec $a$ le plus simple possible) :
1. $e^3 \cdot e^{-1}$
2. $\dfrac{e^5}{e^2}$
3. $(e^2)^3$
4. $\dfrac{e^{2x}}{e^{-x}}$
5. $e^x \cdot e^{x+1} \cdot e^{-2x}$

---

### Exercice 2 — Évaluation à partir de $e$ ★
**Thème** : Exprimer des nombres en fonction de $e$

Sachant que $e \approx 2{,}718$, exprimer les valeurs suivantes en fonction de $e$ (sans valeur numérique) :
1. $e^4$
2. $\dfrac{1}{e^3}$
3. $e \cdot e^{-2}$
4. $\dfrac{e^7}{e^4 \cdot e^2}$
5. $(e^{1/2})^2$

---

### Exercice 3 — Dérivées simples ★
**Thème** : Dériver $e^{ax+b}$

Calculer la dérivée des fonctions suivantes :
1. $f(x) = e^{3x}$
2. $g(x) = e^{-2x + 1}$
3. $h(x) = 4 e^{x/2}$
4. $k(x) = e^x + e^{-x}$

---

### Exercice 4 — Dérivée d'un produit avec exp ★★
**Thème** : Formule $(uv)'$ avec exponentielle

Calculer la dérivée des fonctions suivantes :
1. $f(x) = x \cdot e^x$
2. $g(x) = (x + 1) e^{-x}$
3. $h(x) = x^2 e^{2x}$ (factoriser le résultat)

---

### Exercice 5 — Dérivée d'un quotient avec exp ★★
**Thème** : Formule $(u/v)'$ avec exponentielle

Calculer la dérivée des fonctions suivantes :
1. $f(x) = \dfrac{e^x}{x}$ pour $x \neq 0$
2. $g(x) = \dfrac{e^x - 1}{e^x + 1}$ pour $x \in \mathbb{R}$

---

### Exercice 6 — Équations exponentielles ★★
**Thème** : Utiliser l'injectivité

Résoudre dans $\mathbb{R}$ :
1. $e^{2x - 1} = e^{x + 3}$
2. $e^{x^2} = e^{4}$
3. $e^x \cdot e^{2x - 3} = 1$ (utiliser $e^0 = 1$)
4. $\dfrac{e^{2x}}{e^{x+1}} = e$

---

### Exercice 7 — Inéquations exponentielles ★★★
**Thème** : Croissance stricte

Résoudre dans $\mathbb{R}$ :
1. $e^{3x - 2} > e^{x + 4}$
2. $e^{x^2} \leq e^{2x + 3}$
3. $e^{-x} > 1$ (utiliser $1 = e^0$)
4. $e^{2x} \geq e^{-x}$

---

### Exercice 8 — Étude de variations ★★★
**Thème** : Tableau de variations

Soit $f(x) = (x - 2) e^x$ définie sur $\mathbb{R}$.

1. Calculer $f'(x)$ et factoriser le résultat.
2. Étudier le signe de $f'(x)$ (rappel : $e^x > 0$).
3. Dresser le tableau de variations de $f$ sur $\mathbb{R}$.
4. En déduire le minimum de $f$ et la valeur où il est atteint.

---

### Exercice 9 — Modélisation : décroissance radioactive ★★★★
**Thème** : Application en physique

La quantité $N(t)$ de noyaux radioactifs dans un échantillon est modélisée par :
$$N(t) = N_0 \cdot e^{-\lambda t}$$
où $N_0$ est la quantité initiale, $\lambda > 0$ est une constante (en s⁻¹) et $t$ le temps (en s).

1. Calculer $N(0)$. Que représente cette valeur ?
2. Calculer $N'(t)$ et montrer que $N'(t) = -\lambda N(t)$. Interpréter physiquement (vitesse de désintégration).
3. La **demi-vie** $T$ est le temps au bout duquel la quantité a diminué de moitié : $N(T) = \dfrac{N_0}{2}$. Exprimer $e^{-\lambda T} = \dfrac{1}{2}$.
4. **Question piège** : montrer que $\lambda T$ ne dépend pas de $N_0$ (la demi-vie est intrinsèque au matériau, pas à la quantité initiale).

---

### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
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
8. Vérifier que $f(1) = 0$ et $f(-1) = 0$. Interpréter graphiquement.

---

## PARTIE 4 — SOLUTIONS DÉTAILLÉES

### Solution Exercice 1

**1.** $e^3 \cdot e^{-1} = e^{3 + (-1)} = e^2$.

**2.** $\dfrac{e^5}{e^2} = e^{5 - 2} = e^3$.

**3.** $(e^2)^3 = e^{2 \times 3} = e^6$.

**4.** $\dfrac{e^{2x}}{e^{-x}} = e^{2x - (-x)} = e^{3x}$.

**5.** $e^x \cdot e^{x+1} \cdot e^{-2x} = e^{x + x + 1 - 2x} = e^1 = e$.

---

### Solution Exercice 2

**1.** $e^4$ (déjà sous cette forme).

**2.** $\dfrac{1}{e^3} = e^{-3}$.

**3.** $e \cdot e^{-2} = e^{1 - 2} = e^{-1} = \dfrac{1}{e}$.

**4.** $\dfrac{e^7}{e^4 \cdot e^2} = \dfrac{e^7}{e^6} = e^{7 - 6} = e$.

**5.** $(e^{1/2})^2 = e^{(1/2) \times 2} = e^1 = e$.

---

### Solution Exercice 3

**1.** $f'(x) = 3 e^{3x}$.

**2.** $g'(x) = -2 \cdot e^{-2x + 1}$.

**3.** $h'(x) = 4 \times \dfrac{1}{2} \cdot e^{x/2} = 2 e^{x/2}$.

**4.** $k'(x) = e^x + (-1) e^{-x} = e^x - e^{-x}$.

---

### Solution Exercice 4

**1.** $f(x) = x \cdot e^x$. $u = x$, $v = e^x$, $u' = 1$, $v' = e^x$.
$$f'(x) = 1 \cdot e^x + x \cdot e^x = e^x(1 + x) = (1 + x) e^x$$

**2.** $g(x) = (x + 1) e^{-x}$. $u = x + 1$, $v = e^{-x}$, $u' = 1$, $v' = -e^{-x}$.
$$g'(x) = e^{-x} + (x + 1)(-e^{-x}) = e^{-x}(1 - x - 1) = -x e^{-x}$$

**3.** $h(x) = x^2 e^{2x}$. $u = x^2$, $v = e^{2x}$, $u' = 2x$, $v' = 2 e^{2x}$.
$$h'(x) = 2x e^{2x} + x^2 \cdot 2 e^{2x} = 2x e^{2x}(1 + x) = 2x(1 + x) e^{2x}$$

---

### Solution Exercice 5

**1.** $f(x) = \dfrac{e^x}{x}$. $u = e^x$, $v = x$, $u' = e^x$, $v' = 1$.
$$f'(x) = \dfrac{e^x \cdot x - e^x \cdot 1}{x^2} = \dfrac{e^x(x - 1)}{x^2}$$

**2.** $g(x) = \dfrac{e^x - 1}{e^x + 1}$. $u = e^x - 1$, $v = e^x + 1$, $u' = e^x$, $v' = e^x$.
$$g'(x) = \dfrac{e^x(e^x + 1) - (e^x - 1) e^x}{(e^x + 1)^2} = \dfrac{e^x[(e^x + 1) - (e^x - 1)]}{(e^x + 1)^2} = \dfrac{e^x \cdot 2}{(e^x + 1)^2} = \dfrac{2 e^x}{(e^x + 1)^2}$$

---

### Solution Exercice 6

**1.** $e^{2x - 1} = e^{x + 3} \iff 2x - 1 = x + 3 \iff x = 4$. **Solution : $\{4\}$**.

**2.** $e^{x^2} = e^4 \iff x^2 = 4 \iff x = 2$ ou $x = -2$. **Solution : $\{-2, 2\}$**.

**3.** $e^x \cdot e^{2x - 3} = 1 \iff e^{3x - 3} = e^0 \iff 3x - 3 = 0 \iff x = 1$. **Solution : $\{1\}$**.

**4.** $\dfrac{e^{2x}}{e^{x+1}} = e \iff e^{2x - x - 1} = e^1 \iff e^{x - 1} = e^1 \iff x - 1 = 1 \iff x = 2$. **Solution : $\{2\}$**.

---

### Solution Exercice 7

**1.** $e^{3x - 2} > e^{x + 4}$. Comme $\exp$ est strictement croissante : $3x - 2 > x + 4 \iff 2x > 6 \iff x > 3$. **Solution : $]3, +\infty[$**.

**2.** $e^{x^2} \leq e^{2x + 3} \iff x^2 \leq 2x + 3 \iff x^2 - 2x - 3 \leq 0$. $\Delta = 4 + 12 = 16$, racines $-1$ et $3$. Trinôme positif à l'extérieur, négatif entre les racines. **Solution : $[-1, 3]$**.

**3.** $e^{-x} > 1 = e^0 \iff -x > 0 \iff x < 0$. **Solution : $]-\infty, 0[$**.

**4.** $e^{2x} \geq e^{-x} \iff 2x \geq -x \iff 3x \geq 0 \iff x \geq 0$. **Solution : $[0, +\infty[$**.

---

### Solution Exercice 8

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

---

### Solution Exercice 9

**1.** $N(0) = N_0 \cdot e^0 = N_0 \cdot 1 = N_0$. **C'est la quantité initiale de noyaux**.

**2.** $N'(t) = N_0 \cdot (-\lambda) \cdot e^{-\lambda t} = -\lambda \cdot N_0 e^{-\lambda t} = -\lambda N(t)$.

Interprétation : la vitesse de désintégration ($N'$ est négative car la quantité diminue) est proportionnelle au nombre de noyaux présents. C'est la loi de désintégration radioactive.

**3.** $N(T) = \dfrac{N_0}{2} \iff N_0 e^{-\lambda T} = \dfrac{N_0}{2} \iff e^{-\lambda T} = \dfrac{1}{2}$.

**4.** L'équation $e^{-\lambda T} = \dfrac{1}{2}$ ne contient plus $N_0$. Donc $\lambda T$ est une constante qui ne dépend que de la nature du matériau (via $\lambda$), pas de la quantité initiale.

(On verrait en Terminale que $-\lambda T = \ln(1/2) = -\ln 2$, donc $T = \dfrac{\ln 2}{\lambda}$.)

---

### Solution Exercice 10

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

---

## PARTIE 5 — PIÈGES CLASSIQUES POUR L'ÉLÈVE

1. **$e^a + e^b \neq e^{a+b}$** : c'est le **produit** qui se transforme en somme d'exposants, pas la somme. Erreur ultra-classique.
2. **$e^{-x}$ vs $-e^x$** : ce sont des choses très différentes ! $e^{-x} = \dfrac{1}{e^x}$ (toujours positif), tandis que $-e^x$ est négatif.
3. **Dériver $e^u$ sans facteur $u'$** : la formule est $(e^u)' = u' \cdot e^u$, pas juste $e^u$. Sans le $u'$, on perd la chaîne.
4. **$e^x > 0$ toujours** : à utiliser pour simplifier les études de signe (factoriser par $e^x$ pour éliminer son influence).
5. **Confondre $e^x = 0$ : pas de solution** vs $e^x = 1 \iff x = 0$. L'équation $e^x = 0$ n'a **jamais** de solution.
6. **Inéquation et signe de $a$ dans $e^{ax}$** : si $a < 0$, $e^{ax}$ est décroissante. Bien réfléchir.
7. **Oubli de l'injectivité** : pour résoudre $e^{f(x)} = e^{g(x)}$, on a directement $f(x) = g(x)$ — pas besoin de "logarithme" en 1ère.
8. **Confusion $e$ et $\pi$** : $e \approx 2{,}718$, pas 3,14. Ne pas écrire des valeurs interchangeables.

---

## PARTIE 6 — QCM AUTO-ÉVALUATION (10 questions, ~10 min)

> Niveau 1ère, sans calculatrice. À faire après la révision du chapitre.

**Q1.** La valeur de $e^0$ est :
- a) $0$
- b) $1$
- c) $e$
- d) $\dfrac{1}{e}$

**Q2.** L'expression $e^a \cdot e^b$ est égale à :
- a) $e^{ab}$
- b) $e^{a+b}$
- c) $(e^a)^b$
- d) $e^a + e^b$

**Q3.** La dérivée de $f(x) = e^x$ est :
- a) $x \cdot e^{x-1}$
- b) $e^x$
- c) $\ln(x)$
- d) $1$

**Q4.** La dérivée de $f(x) = e^{3x}$ est :
- a) $e^{3x}$
- b) $3 \cdot e^{3x}$
- c) $3x \cdot e^{3x-1}$
- d) $e^{3}$

**Q5.** Pour tout réel $x$, $e^x$ est :
- a) toujours positif
- b) toujours négatif
- c) positif si $x > 0$, négatif si $x < 0$
- d) nul pour $x = 0$

**Q6.** La limite de $e^x$ quand $x \to -\infty$ est :
- a) $-\infty$
- b) $0$
- c) $1$
- d) $+\infty$

**Q7.** La solution de l'équation $e^x = 1$ est :
- a) $x = 0$
- b) $x = 1$
- c) $x = e$
- d) il n'y a pas de solution

**Q8.** L'expression $e^{-x}$ est égale à :
- a) $-e^x$
- b) $\dfrac{1}{e^x}$
- c) $1 - e^x$
- d) $e^x - 1$

**Q9.** La fonction $f(x) = e^{-2x}$ est :
- a) strictement croissante sur $\mathbb{R}$
- b) strictement décroissante sur $\mathbb{R}$
- c) constante
- d) croissante puis décroissante

**Q10.** Si $e^a = e^b$, alors :
- a) $a + b = 0$
- b) $a = b$
- c) $a = -b$
- d) $a \cdot b = 1$

### Corrigé du QCM

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| Rép | b | b | b | b | a | b | a | b | b | b |

**Justifications brèves** :
- Q1 : $e^0 = 1$ par définition.
- Q2 : règle fondamentale $e^a \cdot e^b = e^{a+b}$.
- Q3 : la fonction exp est sa propre dérivée.
- Q4 : $(e^{u})' = u' \cdot e^u$ avec $u = 3x$, $u' = 3$.
- Q5 : $e^x > 0$ pour tout $x$ réel.
- Q6 : $e^x \to 0^+$ quand $x \to -\infty$.
- Q7 : $e^x = 1 = e^0 \iff x = 0$ (par injectivité de exp).
- Q8 : $e^{-x} = \dfrac{1}{e^x}$ par règles algébriques.
- Q9 : $f'(x) = -2 e^{-2x} < 0$ pour tout $x$.
- Q10 : exp est strictement croissante donc injective.

---

*Document préparé pour l'élève — 1ère Spé Maths — Mai 2026*
