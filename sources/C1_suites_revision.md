# Mathématiques — 1ère Générale, Spécialité
# Chapitre C1 : Suites numériques
## Programme de révision & Exercices pour l'élève

---

## PARTIE 1 — PROGRAMME OFFICIEL & NOTIONS EXIGIBLES

### Positionnement dans le programme
- **Thème** : Algèbre — Suites numériques, modèles discrets
- **Programme** : BO spécial n° 1 du 22 janvier 2019, applicable depuis rentrée 2019
- **Horaire indicatif** : ~5-6 séances en cours

### Savoirs exigibles

| # | Notion | Détail |
|---|--------|--------|
| S1 | **Suite numérique** | Application de $\mathbb{N}$ (ou d'une partie de $\mathbb{N}$) dans $\mathbb{R}$. Notation $(u_n)$ ou $(u_n)_{n \in \mathbb{N}}$. |
| S2 | **Modes de génération** | (a) Explicite : $u_n = f(n)$. (b) Par récurrence : $u_{n+1} = f(u_n)$ avec $u_0$ donné. |
| S3 | **Sens de variation** | $(u_n)$ croissante si $u_{n+1} \geq u_n$ pour tout $n$ ; décroissante si $u_{n+1} \leq u_n$. |
| S4 | **Suite arithmétique** | $(u_n)$ est arithmétique de raison $r$ si $u_{n+1} = u_n + r$. Formule explicite : $u_n = u_0 + nr$. |
| S5 | **Suite géométrique** | $(u_n)$ est géométrique de raison $q$ si $u_{n+1} = q \cdot u_n$. Formule explicite : $u_n = u_0 \cdot q^n$. |
| S6 | **Somme d'une arithmétique** | $S_n = u_0 + u_1 + \ldots + u_n = (n+1) \cdot \dfrac{u_0 + u_n}{2}$. Cas particulier : $1 + 2 + \ldots + n = \dfrac{n(n+1)}{2}$. |
| S7 | **Somme d'une géométrique** | Pour $q \neq 1$ : $1 + q + q^2 + \ldots + q^n = \dfrac{1 - q^{n+1}}{1 - q}$. Donc $u_0 + u_1 + \ldots + u_n = u_0 \cdot \dfrac{1 - q^{n+1}}{1 - q}$. |
| S8 | **Notion intuitive de limite** | Comportement de $u_n$ quand $n$ devient très grand. Pour $q^n$ : si $|q| < 1$, tend vers 0 ; si $q > 1$, tend vers $+\infty$. |
| S9 | **Algorithmique** | Implémenter une suite en Python : boucle `for` ou `while`, recherche de seuil. |

### Savoir-faire exigibles

| # | Compétence |
|---|-----------|
| SF1 | Reconnaître si une suite est arithmétique ou géométrique (calcul $u_{n+1} - u_n$ ou $u_{n+1}/u_n$). |
| SF2 | Calculer $u_n$ en fonction de $n$ pour une suite arithmétique ou géométrique. |
| SF3 | Étudier le sens de variation d'une suite (par $u_{n+1} - u_n$, par $u_{n+1}/u_n$ si tous positifs, ou par étude de la fonction associée). |
| SF4 | Calculer la somme des termes consécutifs d'une suite arithmétique ou géométrique. |
| SF5 | Modéliser une situation (capital placé à intérêts composés, population, médicament) par une suite. |
| SF6 | Déterminer un seuil à partir duquel $u_n$ dépasse (ou descend sous) une valeur, par balayage ou par calcul. |
| SF7 | Écrire ou compléter un programme Python qui calcule un terme, une somme, ou cherche un seuil. |

### Prérequis (à maîtriser absolument)
- Calcul avec puissances : $a^m \cdot a^n = a^{m+n}$, $(a^m)^n = a^{mn}$, $a^{-n} = 1/a^n$.
- Calcul fractionnaire mental.
- Identification d'une progression dans une liste de nombres.

---

## PARTIE 2 — PROGRAMME DE RÉVISION (≈ 90 min)

### Phase 1 — Activation des prérequis (10 min)
**Flashcards** :
1. Quelle est la formule du terme général d'une suite arithmétique ? Géométrique ?
2. À quelle condition une suite géométrique de raison $q$ a-t-elle pour limite 0 ?
3. Que vaut $1 + 2 + 3 + \ldots + n$ ?

### Phase 2 — Suites arithmétiques (20 min)
- Relire la définition, la formule explicite, la somme
- Exercices 1 et 2 (★)

### Phase 3 — Suites géométriques (25 min)
- Relire la définition, la formule explicite, la somme
- Exercices 3 et 4 (★ à ★★)

### Phase 4 — Variations & modélisation (25 min)
- Exercices 5 à 8 (★★ à ★★★)

### Phase 5 — Synthèse & Python (10 min)
- Exercices 9 et 10 (★★★ à ★★★★)

---

## PARTIE 3 — 10 EXERCICES DE DIFFICULTÉ CROISSANTE

### Données utiles (à connaître par cœur, sans calculatrice)

| Formule | Expression |
|---------|-----------|
| Terme arithmétique | $u_n = u_0 + nr$ |
| Somme arithmétique | $S = (\text{nb termes}) \times \dfrac{\text{premier} + \text{dernier}}{2}$ |
| Terme géométrique | $u_n = u_0 \cdot q^n$ |
| Somme géométrique ($q \neq 1$) | $S = u_0 \cdot \dfrac{1 - q^{n+1}}{1 - q}$ |
| Cas particulier | $1 + 2 + \ldots + n = \dfrac{n(n+1)}{2}$ |

---

### Exercice 1 — Reconnaître la nature ★
**Thème** : Identifier arithmétique vs géométrique

On considère les quatre suites définies par :
- $(a_n)$ : $a_n = 3n + 2$
- $(b_n)$ : $b_n = 2 \cdot 5^n$
- $(c_n)$ : $c_n = n^2 + 1$
- $(d_n)$ : $d_{n+1} = d_n - 4$ avec $d_0 = 10$

1. Pour chaque suite, déterminer si elle est arithmétique, géométrique ou ni l'une ni l'autre.
2. Pour celles qui sont arithmétiques ou géométriques, donner $u_0$ et la raison.

---

### Exercice 2 — Application directe arithmétique ★
**Thème** : Formule du terme général et somme

Soit $(u_n)$ une suite arithmétique de premier terme $u_0 = 5$ et de raison $r = 3$.

1. Calculer $u_1$, $u_2$, $u_{10}$.
2. Exprimer $u_n$ en fonction de $n$.
3. Calculer $S = u_0 + u_1 + u_2 + \ldots + u_{10}$ (somme des 11 premiers termes).

---

### Exercice 3 — Application directe géométrique ★
**Thème** : Suite géométrique simple

Soit $(v_n)$ une suite géométrique de premier terme $v_0 = 4$ et de raison $q = \dfrac{1}{2}$.

1. Calculer $v_1$, $v_2$, $v_3$, $v_4$.
2. Exprimer $v_n$ en fonction de $n$.
3. Que peut-on dire du comportement de $v_n$ quand $n$ devient très grand ?

---

### Exercice 4 — Reconnaître une situation ★★
**Thème** : Modélisation arithmétique

Marie place 200 € sur un compte épargne le 1er janvier. Chaque mois, elle ajoute 50 €.

On note $c_n$ le capital sur le compte au début du mois $n$, avec $c_0 = 200$ (montant initial le 1er janvier).

1. Calculer $c_1$, $c_2$, $c_3$.
2. La suite $(c_n)$ est-elle arithmétique, géométrique, ou ni l'une ni l'autre ? Justifier.
3. Exprimer $c_n$ en fonction de $n$.
4. Au bout de combien de mois Marie aura-t-elle plus de 1000 € ?

---

### Exercice 5 — Reconnaître une situation ★★
**Thème** : Modélisation géométrique (intérêts composés)

Paul place 1000 € sur un livret au taux annuel de 4 %. Les intérêts sont composés (capitalisés) chaque année.

On note $C_n$ le capital au bout de $n$ années, avec $C_0 = 1000$.

1. Calculer $C_1$ et $C_2$.
2. Justifier que $(C_n)$ est une suite géométrique. Donner sa raison.
3. Exprimer $C_n$ en fonction de $n$.
4. Calculer mentalement $C_5$ sachant que $1{,}04^5 \approx 1{,}217$. Que représente cette valeur ?

---

### Exercice 6 — Variations ★★
**Thème** : Sens de variation d'une suite

Soit la suite $(u_n)$ définie par $u_n = \dfrac{n}{n+1}$ pour $n \geq 0$.

1. Calculer $u_0$, $u_1$, $u_2$ et $u_3$.
2. La suite semble-t-elle croissante ou décroissante ? Faire une conjecture.
3. Calculer $u_{n+1} - u_n$ et démontrer la conjecture.
4. Que vaut $u_n$ quand $n$ devient très grand ? (limite intuitive)

---

### Exercice 7 — Somme géométrique ★★★
**Thème** : Calcul d'une somme géométrique

On considère la somme :
$$S = 1 + \frac{1}{3} + \frac{1}{9} + \frac{1}{27} + \frac{1}{81}$$

1. Justifier que $S$ est la somme des premiers termes d'une suite géométrique. Préciser $u_0$, $q$ et le nombre de termes.
2. Appliquer la formule de la somme pour calculer $S$ sous forme de fraction irréductible.
3. Quelle serait la valeur de $S$ si on poursuivait la somme indéfiniment ? (formule intuitive : $\dfrac{u_0}{1-q}$ pour $|q|<1$)

---

### Exercice 8 — Seuil et Python ★★★
**Thème** : Recherche de seuil par algorithme

On considère la suite $(u_n)$ définie par $u_0 = 2$ et $u_{n+1} = 1{,}5 \cdot u_n$.

1. Quelle est la nature de cette suite ? Donner sa raison.
2. Exprimer $u_n$ en fonction de $n$.
3. Compléter le programme Python suivant pour qu'il retourne le plus petit entier $n$ tel que $u_n > 100$ :

```python
def seuil():
    u = 2
    n = 0
    while u <= ... :
        u = ...
        n = ...
    return n
```

4. Sans exécuter le programme, donner la valeur retournée (on donne : $1{,}5^{10} \approx 57{,}7$ et $1{,}5^{11} \approx 86{,}5$ et $1{,}5^{12} \approx 130$).

---

### Exercice 9 — Suite arithmético-géométrique ★★★★
**Thème** : Étude d'une suite par changement de variable

On considère la suite $(u_n)$ définie par $u_0 = 1$ et $u_{n+1} = 2u_n + 3$.

1. Calculer $u_1$, $u_2$, $u_3$.
2. La suite $(u_n)$ est-elle arithmétique ? Géométrique ? Justifier.
3. On pose $v_n = u_n + 3$. Calculer $v_0$, $v_1$, $v_2$.
4. Démontrer que $(v_n)$ est une suite géométrique. Préciser sa raison.
5. En déduire $v_n$ puis $u_n$ en fonction de $n$.
6. Que vaut $u_{10}$ ? (on donne $2^{10} = 1024$)

---

### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
**Thème** : Modélisation médicament

Un patient prend chaque matin un médicament. Chaque prise apporte 30 mg du principe actif dans le sang. Au cours de la journée (24h), 60 % du principe actif présent est éliminé par l'organisme.

On note $u_n$ la quantité (en mg) de principe actif dans le sang juste après la $n$-ième prise (avec $u_1 = 30$ pour la première prise).

**Partie A — Modélisation**

1. Justifier que $u_{n+1} = 0{,}4 \cdot u_n + 30$.
2. Calculer $u_2$ et $u_3$. (Garder en tête : sans calculatrice, faites mentalement.)

**Partie B — Étude de la suite auxiliaire**

3. On pose $v_n = u_n - 50$. Démontrer que $(v_n)$ est géométrique de raison $0{,}4$.
4. Exprimer $v_n$ puis $u_n$ en fonction de $n$.

**Partie C — Comportement à long terme**

5. Que vaut la limite de $u_n$ quand $n \to +\infty$ ? Interpréter dans le contexte du patient.
6. Le médecin estime que le traitement est efficace si la quantité reste au-dessus de 40 mg juste après chaque prise. À partir de quelle prise cette condition est-elle vérifiée ? (utiliser $0{,}4^3 = 0{,}064$ et $0{,}4^2 = 0{,}16$)

---

## PARTIE 4 — SOLUTIONS DÉTAILLÉES

### Solution Exercice 1

**1.** Analyse de chaque suite :
- $(a_n)$ : $a_n = 3n + 2$. On a $a_{n+1} - a_n = 3(n+1) + 2 - (3n+2) = 3$. **Arithmétique** de raison $r = 3$, $a_0 = 2$.
- $(b_n)$ : $b_n = 2 \cdot 5^n$. On a $\dfrac{b_{n+1}}{b_n} = \dfrac{2 \cdot 5^{n+1}}{2 \cdot 5^n} = 5$. **Géométrique** de raison $q = 5$, $b_0 = 2$.
- $(c_n)$ : $c_n = n^2 + 1$. $c_0 = 1$, $c_1 = 2$, $c_2 = 5$. Différences : $1, 3$ (non constante). Rapports : $2, 2{,}5$ (non constant). **Ni arithmétique, ni géométrique**.
- $(d_n)$ : $d_{n+1} - d_n = -4$. **Arithmétique** de raison $r = -4$, $d_0 = 10$.

**2.** Récapitulatif :
| Suite | Nature | $u_0$ | Raison |
|-------|--------|-------|--------|
| $a$ | Arithmétique | 2 | 3 |
| $b$ | Géométrique | 2 | 5 |
| $c$ | Ni l'une ni l'autre | — | — |
| $d$ | Arithmétique | 10 | $-4$ |

---

### Solution Exercice 2

**1.** Calculs :
- $u_1 = u_0 + r = 5 + 3 = 8$
- $u_2 = u_1 + r = 8 + 3 = 11$
- $u_{10} = u_0 + 10r = 5 + 30 = 35$

**2.** Formule générale : $u_n = 5 + 3n$.

**3.** Somme des 11 premiers termes (de $u_0$ à $u_{10}$) :
$$S = 11 \times \dfrac{u_0 + u_{10}}{2} = 11 \times \dfrac{5 + 35}{2} = 11 \times 20 = 220$$

---

### Solution Exercice 3

**1.** Calculs :
- $v_1 = 4 \times \dfrac{1}{2} = 2$
- $v_2 = 2 \times \dfrac{1}{2} = 1$
- $v_3 = 1 \times \dfrac{1}{2} = \dfrac{1}{2}$
- $v_4 = \dfrac{1}{2} \times \dfrac{1}{2} = \dfrac{1}{4}$

**2.** Formule générale : $v_n = 4 \cdot \left(\dfrac{1}{2}\right)^n = \dfrac{4}{2^n} = \dfrac{2^2}{2^n} = 2^{2-n}$.

**3.** Comme $\left|\dfrac{1}{2}\right| < 1$, on a $\left(\dfrac{1}{2}\right)^n \to 0$ quand $n \to +\infty$, donc $v_n \to 0$. La suite décroît vers 0.

---

### Solution Exercice 4

**1.** Capital chaque mois :
- $c_1 = 200 + 50 = 250$
- $c_2 = 250 + 50 = 300$
- $c_3 = 300 + 50 = 350$

**2.** $c_{n+1} - c_n = 50$ (constant). Donc $(c_n)$ est **arithmétique** de raison $r = 50$.

**3.** $c_n = c_0 + nr = 200 + 50n$.

**4.** On cherche $n$ tel que $c_n > 1000$ :
$$200 + 50n > 1000 \iff 50n > 800 \iff n > 16$$
Donc dès le **17ème mois** (en comptant à partir de $n = 0$ pour le 1er janvier), soit après 17 versements mensuels.

---

### Solution Exercice 5

**1.** Calculs :
- $C_1 = C_0 \times (1 + 0{,}04) = 1000 \times 1{,}04 = 1040$ €
- $C_2 = C_1 \times 1{,}04 = 1040 \times 1{,}04 = 1081{,}60$ €

**2.** Chaque année, le capital est multiplié par $1{,}04$ (coefficient multiplicateur). Donc $C_{n+1} = 1{,}04 \cdot C_n$ : suite **géométrique** de raison $q = 1{,}04$.

**3.** $C_n = 1000 \cdot 1{,}04^n$.

**4.** $C_5 = 1000 \cdot 1{,}04^5 \approx 1000 \times 1{,}217 = 1217$ €. C'est le capital au bout de 5 ans, soit un gain de 217 € sur les intérêts cumulés.

---

### Solution Exercice 6

**1.** Calculs :
- $u_0 = \dfrac{0}{1} = 0$
- $u_1 = \dfrac{1}{2}$
- $u_2 = \dfrac{2}{3}$
- $u_3 = \dfrac{3}{4}$

**2.** Conjecture : la suite semble **croissante**.

**3.** Calcul de $u_{n+1} - u_n$ :
$$u_{n+1} - u_n = \dfrac{n+1}{n+2} - \dfrac{n}{n+1} = \dfrac{(n+1)^2 - n(n+2)}{(n+2)(n+1)} = \dfrac{n^2 + 2n + 1 - n^2 - 2n}{(n+1)(n+2)} = \dfrac{1}{(n+1)(n+2)}$$

Cette expression est strictement positive pour tout $n \geq 0$. Donc $u_{n+1} > u_n$ : la suite est **strictement croissante**.

**4.** Quand $n \to +\infty$ : $u_n = \dfrac{n}{n+1} = \dfrac{1}{1 + \frac{1}{n}}$. Comme $\dfrac{1}{n} \to 0$, on a $u_n \to 1$.

---

### Solution Exercice 7

**1.** On reconnaît une suite géométrique de premier terme $u_0 = 1$ et de raison $q = \dfrac{1}{3}$. La somme comporte **5 termes** (de $u_0$ à $u_4$).

**2.** Formule :
$$S = 1 \cdot \dfrac{1 - \left(\frac{1}{3}\right)^5}{1 - \frac{1}{3}} = \dfrac{1 - \frac{1}{243}}{\frac{2}{3}} = \dfrac{\frac{242}{243}}{\frac{2}{3}} = \dfrac{242}{243} \times \dfrac{3}{2} = \dfrac{242 \times 3}{243 \times 2} = \dfrac{726}{486} = \dfrac{121}{81}$$

Vérification : $\dfrac{121}{81} \approx 1{,}494$. Cohérent (somme proche de la limite $\frac{3}{2}$).

**3.** Limite : $\dfrac{u_0}{1-q} = \dfrac{1}{1 - \frac{1}{3}} = \dfrac{1}{\frac{2}{3}} = \dfrac{3}{2}$.

---

### Solution Exercice 8

**1.** $(u_n)$ est une suite **géométrique** de raison $q = 1{,}5$, premier terme $u_0 = 2$.

**2.** $u_n = 2 \cdot 1{,}5^n$.

**3.** Programme complété :
```python
def seuil():
    u = 2
    n = 0
    while u <= 100 :
        u = 1.5 * u
        n = n + 1
    return n
```

**4.** On cherche le plus petit $n$ tel que $2 \cdot 1{,}5^n > 100$, soit $1{,}5^n > 50$.
- $1{,}5^{10} \approx 57{,}7 > 50$ ✓
- $1{,}5^{9} = \dfrac{57{,}7}{1{,}5} \approx 38{,}5 < 50$ ✗

Donc $n = 10$. Le programme retourne **10**.

---

### Solution Exercice 9

**1.** Calculs :
- $u_1 = 2 \times 1 + 3 = 5$
- $u_2 = 2 \times 5 + 3 = 13$
- $u_3 = 2 \times 13 + 3 = 29$

**2.** $u_1 - u_0 = 4$ mais $u_2 - u_1 = 8$ : différences non constantes → **pas arithmétique**.
$\dfrac{u_1}{u_0} = 5$ mais $\dfrac{u_2}{u_1} = \dfrac{13}{5}$ : rapports non constants → **pas géométrique**.

**3.** Calculs :
- $v_0 = u_0 + 3 = 4$
- $v_1 = u_1 + 3 = 8$
- $v_2 = u_2 + 3 = 16$

**4.** Démonstration :
$$v_{n+1} = u_{n+1} + 3 = (2u_n + 3) + 3 = 2u_n + 6 = 2(u_n + 3) = 2 v_n$$

Donc $(v_n)$ est géométrique de raison $q = 2$, premier terme $v_0 = 4$.

**5.** $v_n = 4 \cdot 2^n = 2^2 \cdot 2^n = 2^{n+2}$.
Puis $u_n = v_n - 3 = 2^{n+2} - 3$.

**6.** $u_{10} = 2^{12} - 3 = 4096 - 3 = 4093$.

---

### Solution Exercice 10

**Partie A**

**1.** Justification de la relation : juste avant la prise du jour $n+1$, il reste 40 % de la quantité présente la veille (car 60 % a été éliminé), soit $0{,}4 \cdot u_n$. Puis on ajoute la nouvelle prise de 30 mg :
$$u_{n+1} = 0{,}4 \cdot u_n + 30$$

**2.** Calculs :
- $u_2 = 0{,}4 \times 30 + 30 = 12 + 30 = 42$ mg
- $u_3 = 0{,}4 \times 42 + 30 = 16{,}8 + 30 = 46{,}8$ mg

**Partie B**

**3.** Démonstration :
$$v_{n+1} = u_{n+1} - 50 = (0{,}4 u_n + 30) - 50 = 0{,}4 u_n - 20 = 0{,}4(u_n - 50) = 0{,}4 \cdot v_n$$

Donc $(v_n)$ est géométrique de raison $q = 0{,}4$. Premier terme : $v_1 = u_1 - 50 = 30 - 50 = -20$.

**4.** $v_n = -20 \cdot 0{,}4^{n-1}$ (attention, suite indexée à partir de $n=1$).
Puis $u_n = v_n + 50 = 50 - 20 \cdot 0{,}4^{n-1}$.

**Partie C**

**5.** Comme $|0{,}4| < 1$, on a $0{,}4^{n-1} \to 0$, donc $u_n \to 50$ mg. À long terme, la quantité dans le sang juste après la prise se stabilise autour de 50 mg.

**6.** On cherche $n$ tel que $u_n > 40$ :
$$50 - 20 \cdot 0{,}4^{n-1} > 40 \iff 10 > 20 \cdot 0{,}4^{n-1} \iff 0{,}4^{n-1} < 0{,}5$$

Avec les valeurs données :
- Si $n = 2$ : $0{,}4^1 = 0{,}4 < 0{,}5$ ✓ (et $u_2 = 42 > 40$)

Donc dès la **2ème prise**, la quantité dépasse 40 mg juste après la prise.

---

## PARTIE 5 — PIÈGES CLASSIQUES POUR L'ÉLÈVE

1. **Confondre indices** : $u_n = u_0 + nr$ si on part de $u_0$, mais $u_n = u_1 + (n-1)r$ si on part de $u_1$. **Toujours regarder où commence l'indexation.**
2. **Oublier le nombre de termes dans une somme** : de $u_0$ à $u_n$, il y a $n+1$ termes (pas $n$).
3. **Inverser le quotient pour le test géométrique** : c'est $\dfrac{u_{n+1}}{u_n}$ (le suivant divisé par le précédent), constant.
4. **Coefficient multiplicateur** : une hausse de 4 % donne un coefficient de **1,04** (pas 0,04 !).
5. **Élimination de 60 %** = il reste **40 %** = coefficient **0,4** (pas 0,6 !).
6. **Suite arithmético-géométrique** : ne jamais oublier d'introduire la suite auxiliaire $v_n$ (point fixe) pour s'y ramener.
7. **Limite intuitive de $q^n$** : $q^n \to 0$ ssi $|q| < 1$. Vérifier en valeur absolue ! (Si $q = -0{,}5$, $|q| < 1$ donc $q^n \to 0$.)
8. **Python boucle while** : ne pas oublier d'incrémenter le compteur, sinon boucle infinie.

---

## PARTIE 6 — QCM AUTO-ÉVALUATION (10 questions, ~10 min)

> Niveau 1ère, sans calculatrice. À faire après la révision du chapitre.

**Q1.** Soit $(u_n)$ arithmétique avec $u_0 = 5$ et $r = 3$. Alors $u_{10}$ vaut :
- a) $30$
- b) $33$
- c) $35$
- d) $38$

**Q2.** Soit $(v_n)$ géométrique avec $v_0 = 2$ et $q = 3$. Alors $v_4$ vaut :
- a) $24$
- b) $54$
- c) $162$
- d) $486$

**Q3.** La suite définie par $u_{n+1} = u_n + 5$ et $u_0 = 1$ est :
- a) arithmétique de raison 1
- b) arithmétique de raison 5
- c) géométrique de raison 5
- d) ni arithmétique, ni géométrique

**Q4.** La somme $1 + 2 + 3 + \ldots + 100$ vaut :
- a) $5000$
- b) $5050$
- c) $10000$
- d) $10100$

**Q5.** La suite géométrique $v_n = \left(\dfrac{1}{3}\right)^n$ a pour limite quand $n \to +\infty$ :
- a) $0$
- b) $\dfrac{1}{3}$
- c) $1$
- d) $+\infty$

**Q6.** $(u_n)$ arithmétique avec $u_3 = 7$ et $u_8 = 22$. La raison vaut :
- a) $2$
- b) $3$
- c) $5$
- d) $15$

**Q7.** Pour une suite géométrique $u_0 = 1$, $q = 2$, la somme $u_0 + u_1 + u_2 + u_3 + u_4$ vaut :
- a) $15$
- b) $16$
- c) $31$
- d) $32$

**Q8.** Soit $u_n = \dfrac{n}{n+1}$. La suite est :
- a) strictement croissante
- b) strictement décroissante
- c) constante
- d) ni croissante ni décroissante

**Q9.** Parmi les suites suivantes, laquelle n'est ni arithmétique, ni géométrique ?
- a) $u_n = 2n + 1$
- b) $u_n = 3 \times 2^n$
- c) $u_n = n^2$
- d) $u_n = 5$

**Q10.** Le programme Python ci-dessous renvoie :
```python
u = 1
n = 0
while u < 50:
    u = 2*u
    n = n + 1
print(n)
```
- a) $5$
- b) $6$
- c) $50$
- d) $64$

### Corrigé du QCM

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| Rép | c | c | b | b | a | b | c | a | c | b |

**Justifications brèves** :
- Q1 : $u_{10} = 5 + 10 \times 3 = 35$.
- Q2 : $v_4 = 2 \times 3^4 = 2 \times 81 = 162$.
- Q3 : $u_{n+1} - u_n = 5$ constant → arithmétique de raison 5.
- Q4 : $\dfrac{100 \times 101}{2} = 5050$.
- Q5 : $|q| < 1$ donc $q^n \to 0$.
- Q6 : $r = \dfrac{u_8 - u_3}{8 - 3} = \dfrac{15}{5} = 3$.
- Q7 : $1 + 2 + 4 + 8 + 16 = 31 = 2^5 - 1$.
- Q8 : $u_{n+1} - u_n = \dfrac{1}{(n+1)(n+2)} > 0$.
- Q9 : différences non constantes ($1, 3, 5, \ldots$), rapports non constants → ni arith, ni géo.
- Q10 : $u$ prend $1, 2, 4, 8, 16, 32, 64$. La condition $u < 50$ devient fausse quand $u = 64$, après 6 itérations.

---

*Document préparé pour l'élève — 1ère Spé Maths — Mai 2026*
