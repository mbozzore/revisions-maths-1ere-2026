# Mathématiques — 1ère Générale, Spécialité
# Chapitre C9 : Probabilités
## Conditionnelles, Variables aléatoires, Loi binomiale
## Programme de révision & Exercices pour l'élève

---

## PARTIE 1 — PROGRAMME OFFICIEL & NOTIONS EXIGIBLES

### Positionnement dans le programme
- **Thème** : Probabilités et statistiques
- **Programme** : BO spécial n° 1 du 22 janvier 2019
- **Horaire indicatif** : ~8-10 séances en cours
- **Chapitre lourd** : couvre 3 grandes notions (conditionnelles, variables aléatoires, loi binomiale)

### Savoirs exigibles

#### Partie A — Probabilités conditionnelles

| # | Notion | Détail |
|---|--------|--------|
| S1 | **Probabilité conditionnelle** | $P_A(B) = \dfrac{P(A \cap B)}{P(A)}$ pour $P(A) \neq 0$. "Probabilité de B sachant A". |
| S2 | **Formule des probabilités composées** | $P(A \cap B) = P(A) \times P_A(B) = P(B) \times P_B(A)$. |
| S3 | **Arbre pondéré** | Les probabilités sur les branches d'un arbre sont conditionnelles. La somme des branches issues d'un même nœud vaut 1. La probabilité d'un chemin est le produit des probabilités sur les branches. |
| S4 | **Formule des probabilités totales** | Si $A_1, A_2, \ldots, A_n$ forment une **partition** de l'univers : $P(B) = P(A_1 \cap B) + P(A_2 \cap B) + \ldots + P(A_n \cap B) = \sum P(A_i) \times P_{A_i}(B)$. |
| S5 | **Indépendance** | Deux événements $A$ et $B$ sont indépendants si $P(A \cap B) = P(A) \times P(B)$. Équivalent à $P_A(B) = P(B)$ ou $P_B(A) = P(A)$. |

#### Partie B — Variables aléatoires

| # | Notion | Détail |
|---|--------|--------|
| S6 | **Variable aléatoire réelle** | Fonction $X$ qui à chaque issue de l'univers associe un nombre réel. Notée souvent par une lettre majuscule. |
| S7 | **Loi de probabilité** | Donnée des valeurs $x_i$ prises par $X$ et des probabilités $p_i = P(X = x_i)$. La somme des $p_i$ vaut 1. |
| S8 | **Espérance** | $E(X) = \sum_i x_i \cdot p_i$. Interprétée comme la valeur moyenne attendue sur un grand nombre d'expériences. |
| S9 | **Variance et écart-type** | $V(X) = E((X - E(X))^2) = \sum_i (x_i - E(X))^2 \cdot p_i$. Formule alternative : $V(X) = E(X^2) - E(X)^2$. Écart-type : $\sigma(X) = \sqrt{V(X)}$. |
| S10 | **Linéarité de l'espérance** | $E(aX + b) = a \cdot E(X) + b$. $V(aX + b) = a^2 \cdot V(X)$. |

#### Partie C — Schéma de Bernoulli et loi binomiale

| # | Notion | Détail |
|---|--------|--------|
| S11 | **Épreuve de Bernoulli** | Expérience à deux issues : Succès (S) avec proba $p$, Échec (E) avec proba $1-p$. |
| S12 | **Schéma de Bernoulli** | Répétition de $n$ épreuves de Bernoulli **identiques et indépendantes**. |
| S13 | **Loi binomiale** | $X$ suit la loi binomiale de paramètres $n$ et $p$, notée $X \sim \mathcal{B}(n, p)$, si $X$ compte le nombre de succès dans un schéma de Bernoulli. |
| S14 | **Formule de la binomiale** | $P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$ pour $k \in \{0, 1, \ldots, n\}$. |
| S15 | **Coefficient binomial** | $\binom{n}{k}$ = nombre de façons de choisir $k$ éléments parmi $n$. Lecture dans le triangle de Pascal. |
| S16 | **Espérance et variance d'une binomiale** | Si $X \sim \mathcal{B}(n, p)$ : $E(X) = np$ et $V(X) = np(1-p)$. |

### Triangle de Pascal (à connaître)

Les coefficients binomiaux pour les petites valeurs :
```
n=0 :          1
n=1 :        1   1
n=2 :      1   2   1
n=3 :    1   3   3   1
n=4 :   1  4   6   4  1
n=5 :  1  5  10  10  5  1
n=6 : 1 6 15  20  15 6  1
```

**Propriété récurrente** : $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$.

### Savoir-faire exigibles

| # | Compétence |
|---|-----------|
| SF1 | Construire et exploiter un arbre pondéré. |
| SF2 | Appliquer la formule des probabilités totales. |
| SF3 | Calculer $P_A(B)$ à partir de $P(A \cap B)$ et $P(A)$, ou l'inverse. |
| SF4 | Démontrer (ou réfuter) l'indépendance de deux événements. |
| SF5 | Déterminer la loi de probabilité d'une variable aléatoire à partir d'une expérience. |
| SF6 | Calculer $E(X)$, $V(X)$, $\sigma(X)$. |
| SF7 | Reconnaître une situation modélisable par une loi binomiale et préciser ses paramètres. |
| SF8 | Calculer $P(X = k)$, $P(X \leq k)$, $P(X \geq k)$ pour une loi binomiale. |
| SF9 | Utiliser un arbre ou Python pour simuler / calculer une probabilité. |

### Prérequis (à maîtriser absolument)
- Définition d'une probabilité, équiprobabilité
- $P(\bar{A}) = 1 - P(A)$
- $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- Calculer un coefficient binomial avec le triangle de Pascal

---

## PARTIE 2 — PROGRAMME DE RÉVISION (≈ 2h)

### Phase 1 — Activation des prérequis (10 min)
**Flashcards** :
1. Formule de $P_A(B)$ ?
2. Quand deux événements sont-ils indépendants ?
3. Formule de $E(X)$ ?
4. À quelle condition utilise-t-on la loi binomiale ?

### Phase 2 — Probabilités conditionnelles (30 min)
- Relire arbre pondéré, formule des probabilités totales, indépendance
- Exercices 1 à 3 (★ à ★★)

### Phase 3 — Variables aléatoires (30 min)
- Relire loi, espérance, variance, écart-type
- Exercices 4 à 6 (★★)

### Phase 4 — Loi binomiale (30 min)
- Relire schéma de Bernoulli, formule, espérance/variance
- Exercices 7 et 8 (★★ à ★★★)

### Phase 5 — Synthèse type épreuve (20 min)
- Exercices 9 et 10 (★★★ à ★★★★)

---

## PARTIE 3 — 10 EXERCICES DE DIFFICULTÉ CROISSANTE

---

### Exercice 1 — Probabilité conditionnelle simple ★
**Thème** : Application directe de la formule

Dans une classe de 30 élèves :
- 18 élèves font de l'allemand (événement $A$)
- 12 élèves font du sport en option (événement $S$)
- 8 élèves font les deux

On choisit un élève au hasard.

1. Calculer $P(A)$, $P(S)$, $P(A \cap S)$.
2. Calculer $P_A(S)$ : probabilité qu'un élève fasse du sport sachant qu'il fait de l'allemand.
3. Calculer $P_S(A)$ : probabilité qu'un élève fasse de l'allemand sachant qu'il fait du sport.

---

### Exercice 2 — Arbre pondéré ★★
**Thème** : Lecture et construction d'un arbre

Dans une entreprise, 60 % des employés sont des hommes (événement $H$). Parmi les hommes, 25 % parlent l'anglais (événement $A$). Parmi les femmes, 40 % parlent l'anglais.

1. Construire l'arbre pondéré correspondant à cette situation.
2. Calculer la probabilité qu'un employé choisi au hasard soit un homme parlant l'anglais.
3. Calculer la probabilité qu'un employé parle l'anglais (formule des probabilités totales).
4. Un employé parle l'anglais. Quelle est la probabilité qu'il soit une femme ?

---

### Exercice 3 — Indépendance ★★
**Thème** : Vérifier l'indépendance

On lance deux dés équilibrés à 6 faces. Soient :
- $A$ : "le premier dé donne un nombre pair"
- $B$ : "la somme des deux dés est égale à 7"
- $C$ : "les deux dés donnent le même chiffre"

1. Calculer $P(A)$, $P(B)$, $P(A \cap B)$. Les événements $A$ et $B$ sont-ils indépendants ?
2. Calculer $P(C)$ et $P(A \cap C)$. Les événements $A$ et $C$ sont-ils indépendants ?

---

### Exercice 4 — Loi de probabilité simple ★★
**Thème** : Déterminer une loi et calculer l'espérance

Un jeu consiste à lancer un dé équilibré à 6 faces. On gagne le nombre d'euros indiqué sur la face si elle est paire ; on perd 1 € si elle est impaire. Soit $X$ le gain (en euros) du joueur.

1. Quelles sont les valeurs possibles de $X$ ?
2. Donner la loi de probabilité de $X$ (tableau).
3. Calculer $E(X)$. Le jeu est-il favorable au joueur ?
4. Calculer $V(X)$ et $\sigma(X)$. (On donne $\sqrt{\dfrac{91}{12}} \approx 2{,}75$.)

---

### Exercice 5 — Variance par formule alternative ★★
**Thème** : Utiliser $V(X) = E(X^2) - E(X)^2$

Une variable aléatoire $X$ a la loi suivante :

| $x_i$ | $0$ | $2$ | $4$ |
|-------|-----|-----|-----|
| $P(X = x_i)$ | $0{,}5$ | $0{,}3$ | $0{,}2$ |

1. Calculer $E(X)$.
2. Calculer $E(X^2)$.
3. En déduire $V(X)$ puis $\sigma(X)$. (On donne $\sqrt{2{,}44} \approx 1{,}56$.)

---

### Exercice 6 — Transformation linéaire ★★★
**Thème** : Espérance et variance de $aX + b$

Soit $X$ une variable aléatoire telle que $E(X) = 5$ et $V(X) = 9$.

1. Calculer $E(3X)$, $V(3X)$, $\sigma(3X)$.
2. Calculer $E(X + 2)$, $V(X + 2)$, $\sigma(X + 2)$.
3. Calculer $E(2X - 7)$, $V(2X - 7)$, $\sigma(2X - 7)$.
4. **Question piège** : Justifier que $E(2X) = 2 E(X)$ mais $V(2X) \neq 2 V(X)$.

---

### Exercice 7 — Reconnaître une loi binomiale ★★
**Thème** : Identifier les paramètres

Dans chacun des cas suivants, déterminer si $X$ suit une loi binomiale. Si oui, préciser ses paramètres $n$ et $p$.

1. On lance 10 fois une pièce équilibrée. $X$ = nombre de "Pile" obtenus.
2. On tire au hasard 5 boules dans une urne contenant 3 noires et 7 blanches **sans remise**. $X$ = nombre de boules noires.
3. On tire au hasard 5 boules dans la même urne **avec remise**. $X$ = nombre de boules noires.
4. Un QCM contient 20 questions à 4 choix. Un élève répond au hasard à chaque question. $X$ = nombre de bonnes réponses.

---

### Exercice 8 — Calculs avec la binomiale ★★★
**Thème** : $P(X = k)$, $P(X \leq k)$, $P(X \geq k)$

Soit $X \sim \mathcal{B}(4, 0{,}5)$.

1. Donner les valeurs possibles de $X$.
2. Calculer $P(X = 0)$, $P(X = 1)$, $P(X = 2)$, $P(X = 3)$, $P(X = 4)$ (utiliser le triangle de Pascal pour $n = 4$).
3. Vérifier que la somme des probabilités vaut 1.
4. Calculer $P(X \leq 2)$ et $P(X \geq 3)$.
5. Calculer $E(X)$ et $V(X)$ avec les formules de la binomiale, puis vérifier en utilisant directement la loi.

---

### Exercice 9 — Modélisation type épreuve ★★★★
**Thème** : Loi binomiale en contexte

Un site internet reçoit des visiteurs. Une étude montre que 20 % des visiteurs effectuent un achat. On considère un échantillon de 5 visiteurs choisis au hasard et de façon indépendante.

Soit $X$ le nombre de visiteurs (parmi les 5) qui effectuent un achat.

1. Justifier que $X$ suit une loi binomiale dont on précisera les paramètres.
2. Calculer $P(X = 0)$ et interpréter. (On gardera la forme exacte $\left(\dfrac{4}{5}\right)^5 = \dfrac{1024}{3125}$.)
3. Calculer $P(X \geq 1)$ : probabilité qu'au moins un visiteur achète.
4. Calculer $E(X)$ et interpréter.
5. Le site souhaite avoir au moins un acheteur avec une probabilité supérieure à 0,9. Combien de visiteurs minimum doit-il avoir ? (On donne : $0{,}8^{10} \approx 0{,}107$, $0{,}8^{11} \approx 0{,}086$.)

---

### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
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
7. Calculer $V(Y)$ et $\sigma(Y)$. (On donne $\sqrt{0{,}1164} \approx 0{,}34$.)

---

## PARTIE 4 — SOLUTIONS DÉTAILLÉES

### Solution Exercice 1

**1.** $P(A) = \dfrac{18}{30} = \dfrac{3}{5}$. $P(S) = \dfrac{12}{30} = \dfrac{2}{5}$. $P(A \cap S) = \dfrac{8}{30} = \dfrac{4}{15}$.

**2.** $P_A(S) = \dfrac{P(A \cap S)}{P(A)} = \dfrac{8/30}{18/30} = \dfrac{8}{18} = \dfrac{4}{9}$.

**3.** $P_S(A) = \dfrac{P(A \cap S)}{P(S)} = \dfrac{8/30}{12/30} = \dfrac{8}{12} = \dfrac{2}{3}$.

---

### Solution Exercice 2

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

---

### Solution Exercice 3

**1.** $P(A) = \dfrac{1}{2}$ (3 faces paires sur 6).

$P(B) = \dfrac{6}{36} = \dfrac{1}{6}$ (les couples qui donnent 7 : (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) → 6 cas sur 36).

$A \cap B$ : 1er dé pair et somme = 7. Les couples sont (2,5), (4,3), (6,1) → 3 cas sur 36. $P(A \cap B) = \dfrac{3}{36} = \dfrac{1}{12}$.

Test d'indépendance : $P(A) \times P(B) = \dfrac{1}{2} \times \dfrac{1}{6} = \dfrac{1}{12} = P(A \cap B)$ ✓.

**$A$ et $B$ sont indépendants.**

**2.** $P(C)$ : les couples identiques sont (1,1), (2,2), ..., (6,6) → 6 cas. $P(C) = \dfrac{6}{36} = \dfrac{1}{6}$.

$A \cap C$ : 1er dé pair et les deux égaux → (2,2), (4,4), (6,6) → 3 cas. $P(A \cap C) = \dfrac{3}{36} = \dfrac{1}{12}$.

Test : $P(A) \times P(C) = \dfrac{1}{2} \times \dfrac{1}{6} = \dfrac{1}{12} = P(A \cap C)$ ✓.

**$A$ et $C$ sont indépendants.**

---

### Solution Exercice 4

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

---

### Solution Exercice 5

**1.** $E(X) = 0 \times 0{,}5 + 2 \times 0{,}3 + 4 \times 0{,}2 = 0 + 0{,}6 + 0{,}8 = 1{,}4$.

**2.** $E(X^2) = 0 \times 0{,}5 + 4 \times 0{,}3 + 16 \times 0{,}2 = 0 + 1{,}2 + 3{,}2 = 4{,}4$.

**3.** $V(X) = E(X^2) - E(X)^2 = 4{,}4 - 1{,}96 = 2{,}44$.

$\sigma(X) = \sqrt{2{,}44} \approx 1{,}56$.

---

### Solution Exercice 6

**1.** $E(3X) = 3 E(X) = 15$. $V(3X) = 3^2 \times V(X) = 9 \times 9 = 81$. $\sigma(3X) = 3 \times \sigma(X) = 3 \times 3 = 9$.

**2.** $E(X + 2) = E(X) + 2 = 7$. $V(X + 2) = V(X) = 9$ (une translation ne change pas la dispersion). $\sigma(X + 2) = 3$.

**3.** $E(2X - 7) = 2 \times 5 - 7 = 3$. $V(2X - 7) = 4 V(X) = 36$. $\sigma(2X - 7) = 2 \sigma(X) = 6$.

**4.** L'espérance est **linéaire** : multiplier $X$ par 2 multiplie l'espérance par 2.
La variance est **quadratique** par rapport au facteur multiplicatif : $V(aX) = a^2 V(X)$, donc $V(2X) = 4 V(X)$, et non $2 V(X)$. C'est parce que la variance mesure une dispersion **au carré** (écart à la moyenne au carré).

---

### Solution Exercice 7

**1.** Oui, $X \sim \mathcal{B}(10, 0{,}5)$. (10 lancers indépendants, 2 issues équiprobables.)

**2.** **Non**, le tirage est sans remise → les épreuves ne sont **pas indépendantes**. Ce n'est pas une loi binomiale (c'est en fait une loi hypergéométrique, hors programme).

**3.** **Oui**, $X \sim \mathcal{B}(5, 0{,}3)$. Avec remise, les tirages sont indépendants et la probabilité de tirer une noire reste constante à $\dfrac{3}{10} = 0{,}3$.

**4.** Oui, $X \sim \mathcal{B}(20, 0{,}25)$. 20 questions indépendantes, probabilité de réussite à chacune $= \dfrac{1}{4}$.

---

### Solution Exercice 8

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

---

### Solution Exercice 9

**1.** On a un schéma de Bernoulli : 5 épreuves indépendantes, chaque épreuve a 2 issues (achat / pas d'achat), probabilité d'achat constante $p = 0{,}2$. Donc $X \sim \mathcal{B}(5, 0{,}2)$.

**2.** $P(X = 0) = \binom{5}{0} \times 0{,}2^0 \times 0{,}8^5 = 1 \times 1 \times 0{,}8^5 = \left(\dfrac{4}{5}\right)^5 = \dfrac{1024}{3125} \approx 0{,}328$.

Interprétation : il y a environ 33 % de chances qu'aucun des 5 visiteurs n'achète.

**3.** $P(X \geq 1) = 1 - P(X = 0) = 1 - \dfrac{1024}{3125} = \dfrac{2101}{3125} \approx 0{,}672$.

Environ 67 % de chances qu'au moins un achète.

**4.** $E(X) = np = 5 \times 0{,}2 = 1$. En moyenne, **1 visiteur sur 5 achète**. Cohérent avec le taux de 20 %.

**5.** Si $n$ visiteurs viennent indépendamment, $X \sim \mathcal{B}(n, 0{,}2)$. On veut $P(X \geq 1) > 0{,}9$, soit $1 - P(X = 0) > 0{,}9$, soit $P(X = 0) < 0{,}1$, soit $0{,}8^n < 0{,}1$.

Avec les données : $0{,}8^{10} \approx 0{,}107 > 0{,}1$ ; $0{,}8^{11} \approx 0{,}086 < 0{,}1$.

Donc à partir de **$n = 11$ visiteurs**, la condition est vérifiée.

---

### Solution Exercice 10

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

---

## PARTIE 5 — PIÈGES CLASSIQUES POUR L'ÉLÈVE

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

---

## PARTIE 6 — QCM AUTO-ÉVALUATION (10 questions, ~10 min)

> Niveau 1ère, sans calculatrice. À faire après la révision du chapitre.

**Q1.** Pour $P(A) \neq 0$, la probabilité conditionnelle $P_A(B)$ est définie par :
- a) $\dfrac{P(A \cap B)}{P(B)}$
- b) $\dfrac{P(A \cap B)}{P(A)}$
- c) $P(A) \cdot P(B)$
- d) $P(A) + P(B)$

**Q2.** Deux événements $A$ et $B$ sont indépendants si et seulement si :
- a) $A \cap B = \emptyset$
- b) $P(A \cap B) = P(A) + P(B)$
- c) $P(A \cap B) = P(A) \cdot P(B)$
- d) $P(A) = P(B)$

**Q3.** Si $\{A_1, A_2\}$ forme une partition de l'univers, la formule des probabilités totales donne $P(B) =$ :
- a) $P(A_1) + P(A_2)$
- b) $P(A_1 \cap B) + P(A_2 \cap B)$
- c) $P(A_1) \cdot P(A_2)$
- d) $P(B) \cdot P(A_1)$

**Q4.** L'espérance d'une variable aléatoire $X$ prenant les valeurs $x_i$ avec probabilités $p_i$ est :
- a) $\sum_i p_i$
- b) $\sum_i x_i$
- c) $\sum_i x_i \cdot p_i$
- d) $\max_i (x_i \cdot p_i)$

**Q5.** Pour tout réel $a$ et $b$ : $V(aX + b) =$ :
- a) $a \cdot V(X) + b$
- b) $a \cdot V(X)$
- c) $a^2 \cdot V(X) + b$
- d) $a^2 \cdot V(X)$

**Q6.** Pour qu'une variable aléatoire $X$ suive une loi binomiale, il faut que les épreuves soient :
- a) identiques et indépendantes, à 2 issues
- b) toutes différentes
- c) effectuées sans remise
- d) avec une probabilité de succès qui varie

**Q7.** Si $X \sim \mathcal{B}(10, 0{,}3)$, alors $E(X) =$ :
- a) $0{,}3$
- b) $3$
- c) $7$
- d) $10$

**Q8.** Si $X \sim \mathcal{B}(5, 0{,}5)$, alors $P(X = 5)$ vaut :
- a) $\dfrac{1}{32}$
- b) $\dfrac{5}{32}$
- c) $\dfrac{1}{5}$
- d) $\dfrac{1}{2}$

**Q9.** Si $X \sim \mathcal{B}(n, p)$, alors $V(X) =$ :
- a) $np$
- b) $np^2$
- c) $np(1 - p)$
- d) $n(1 - p)$

**Q10.** Si $P_A(B) = P(B)$, alors :
- a) $A$ et $B$ sont incompatibles
- b) $A$ et $B$ sont indépendants
- c) $A = B$
- d) $A \subset B$

### Corrigé du QCM

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| Rép | b | c | b | c | d | a | b | a | c | b |

**Justifications brèves** :
- Q1 : définition de la probabilité conditionnelle.
- Q2 : caractérisation algébrique de l'indépendance.
- Q3 : formule des probabilités totales sur une partition à 2 événements.
- Q4 : définition de l'espérance.
- Q5 : la constante $b$ disparaît (translation), le facteur $a$ est au carré.
- Q6 : 3 conditions : $n$ épreuves indépendantes, à 2 issues (succès/échec), $p$ constant.
- Q7 : $E(X) = np = 10 \times 0{,}3 = 3$.
- Q8 : $P(X = 5) = \binom{5}{5} \times 0{,}5^5 \times 0{,}5^0 = 1 \times \dfrac{1}{32} \times 1 = \dfrac{1}{32}$.
- Q9 : formule de la variance d'une binomiale.
- Q10 : $P_A(B) = P(B)$ équivaut à $P(A \cap B) = P(A) \cdot P(B)$ → indépendance.

---

*Document préparé pour l'élève — 1ère Spé Maths — Mai 2026*
