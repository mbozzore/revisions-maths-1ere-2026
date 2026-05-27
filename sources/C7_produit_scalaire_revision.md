# Mathématiques — 1ère Générale, Spécialité
# Chapitre C7 : Produit scalaire dans le plan
## Programme de révision & Exercices pour l'élève

---

## PARTIE 1 — PROGRAMME OFFICIEL & NOTIONS EXIGIBLES

### Positionnement dans le programme
- **Thème** : Géométrie — Calcul vectoriel et produit scalaire
- **Programme** : BO spécial n° 1 du 22 janvier 2019
- **Lien fort** : prérequis pour le chapitre C8 (Géométrie repérée) et la géométrie en Terminale.

### Savoirs exigibles

| # | Notion | Détail |
|---|--------|--------|
| S1 | **Définition 1 — Norme et angle** | $\vec{u} \cdot \vec{v} = \|\vec{u}\| \times \|\vec{v}\| \times \cos(\theta)$ où $\theta$ est l'angle entre $\vec{u}$ et $\vec{v}$. |
| S2 | **Définition 2 — Coordonnées** | Dans un repère orthonormé : si $\vec{u}(x, y)$ et $\vec{v}(x', y')$, alors $\vec{u} \cdot \vec{v} = xx' + yy'$. |
| S3 | **Définition 3 — Polarisation** | $\vec{u} \cdot \vec{v} = \dfrac{1}{2}\left( \|\vec{u} + \vec{v}\|^2 - \|\vec{u}\|^2 - \|\vec{v}\|^2 \right)$. |
| S4 | **Définition 4 — Projection** | $\vec{u} \cdot \vec{v} = \vec{u} \cdot \vec{v_H}$ où $\vec{v_H}$ est la projection orthogonale de $\vec{v}$ sur la droite portant $\vec{u}$. |
| S5 | **Propriétés** | Commutatif : $\vec{u} \cdot \vec{v} = \vec{v} \cdot \vec{u}$. Bilinéaire : $(\vec{u} + \vec{v}) \cdot \vec{w} = \vec{u} \cdot \vec{w} + \vec{v} \cdot \vec{w}$, $(k\vec{u}) \cdot \vec{v} = k (\vec{u} \cdot \vec{v})$. |
| S6 | **Carré scalaire** | $\vec{u} \cdot \vec{u} = \|\vec{u}\|^2$. Noté $\vec{u}^2$. |
| S7 | **Orthogonalité** | $\vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0$ (avec $\vec{u}, \vec{v}$ non nuls). |
| S8 | **Théorème d'Al-Kashi** | Dans un triangle $ABC$, en notant $a = BC$, $b = AC$, $c = AB$ : $a^2 = b^2 + c^2 - 2 bc \cos(\widehat{A})$. |
| S9 | **Identités vectorielles** | $\|\vec{u} + \vec{v}\|^2 = \|\vec{u}\|^2 + 2 \vec{u} \cdot \vec{v} + \|\vec{v}\|^2$. $\|\vec{u} - \vec{v}\|^2 = \|\vec{u}\|^2 - 2 \vec{u} \cdot \vec{v} + \|\vec{v}\|^2$. |

### Savoir-faire exigibles

| # | Compétence |
|---|-----------|
| SF1 | Calculer un produit scalaire à partir des coordonnées. |
| SF2 | Calculer un produit scalaire à partir des normes et de l'angle. |
| SF3 | Déterminer l'angle entre deux vecteurs à partir du produit scalaire. |
| SF4 | Démontrer l'orthogonalité de deux vecteurs (ou de deux droites). |
| SF5 | Appliquer le théorème d'Al-Kashi pour calculer une longueur ou un angle dans un triangle. |
| SF6 | Démontrer une propriété géométrique avec le produit scalaire (médiane, hauteur). |
| SF7 | Calculer une longueur à l'aide d'un produit scalaire. |

### Prérequis (à maîtriser absolument)
- Vecteurs : somme, multiplication par un scalaire, coordonnées dans un repère
- Norme d'un vecteur : $\|\vec{u}\| = \sqrt{x^2 + y^2}$
- Théorème de Pythagore
- Trigonométrie : valeurs remarquables (cf. C6)

---

## PARTIE 2 — PROGRAMME DE RÉVISION (≈ 90 min)

### Phase 1 — Activation des prérequis (10 min)
**Flashcards** :
1. Que vaut $\vec{u} \cdot \vec{v}$ avec coordonnées $(2, 3)$ et $(-1, 4)$ ?
2. Que dire de $\vec{u} \cdot \vec{v}$ si $\vec{u} \perp \vec{v}$ ?
3. Que vaut $\vec{u} \cdot \vec{u}$ ?

### Phase 2 — Calculs simples (20 min)
- Exercices 1 et 2 (★)

### Phase 3 — Orthogonalité (25 min)
- Exercices 3 à 5 (★ à ★★)

### Phase 4 — Al-Kashi & application (20 min)
- Exercices 6 et 7 (★★ à ★★★)

### Phase 5 — Démonstration géométrique (15 min)
- Exercices 8 à 10 (★★★ à ★★★★)

---

## PARTIE 3 — 10 EXERCICES DE DIFFICULTÉ CROISSANTE

---

### Exercice 1 — Produit scalaire en coordonnées ★
**Thème** : Application directe de la formule $xx' + yy'$

Dans un repère orthonormé du plan, on considère les vecteurs :
- $\vec{u}(3, 4)$
- $\vec{v}(-2, 5)$
- $\vec{w}(1, -1)$

1. Calculer $\vec{u} \cdot \vec{v}$, $\vec{v} \cdot \vec{w}$, $\vec{u} \cdot \vec{w}$.
2. Calculer $\|\vec{u}\|$, $\|\vec{v}\|$, $\|\vec{w}\|$.
3. Vérifier que $\vec{u} \cdot \vec{u} = \|\vec{u}\|^2$.

---

### Exercice 2 — Produit scalaire avec angle ★
**Thème** : Application de la formule $\|\vec{u}\| \|\vec{v}\| \cos\theta$

Deux vecteurs $\vec{u}$ et $\vec{v}$ ont pour normes $\|\vec{u}\| = 3$ et $\|\vec{v}\| = 4$. Calculer $\vec{u} \cdot \vec{v}$ dans chacun des cas suivants :
1. L'angle entre $\vec{u}$ et $\vec{v}$ vaut $0°$ (vecteurs colinéaires de même sens).
2. L'angle vaut $90°$.
3. L'angle vaut $60°$.
4. L'angle vaut $120°$.
5. L'angle vaut $180°$ (vecteurs colinéaires de sens contraire).

---

### Exercice 3 — Orthogonalité ★★
**Thème** : Démontrer une orthogonalité

Dans un repère orthonormé, on considère les vecteurs :
- $\vec{u}(2, 1)$
- $\vec{v}(-1, 2)$
- $\vec{w}(3, -6)$
- $\vec{t}(4, 8)$

1. Calculer $\vec{u} \cdot \vec{v}$ et conclure sur l'orthogonalité de $\vec{u}$ et $\vec{v}$.
2. Calculer $\vec{u} \cdot \vec{w}$ et $\vec{u} \cdot \vec{t}$. Que peut-on dire de $\vec{u}$, $\vec{w}$, $\vec{t}$ ?
3. Donner un vecteur non nul orthogonal à $\vec{u}$ (donner les coordonnées).

---

### Exercice 4 — Recherche d'un paramètre ★★
**Thème** : Orthogonalité avec inconnue

On considère les vecteurs $\vec{u}(2, m)$ et $\vec{v}(3, -1)$ dans un repère orthonormé.

1. Pour quelle valeur de $m$ les vecteurs $\vec{u}$ et $\vec{v}$ sont-ils orthogonaux ?
2. Pour quelle valeur de $m$ le vecteur $\vec{u}$ est-il colinéaire à $\vec{v}$ ? (Rappel : colinéaire ⟺ déterminant $xy' - yx' = 0$.)

---

### Exercice 5 — Calcul d'angle ★★
**Thème** : Trouver l'angle entre deux vecteurs

On donne $\|\vec{u}\| = 2$, $\|\vec{v}\| = 3$ et $\vec{u} \cdot \vec{v} = 3$.

1. Exprimer $\cos(\widehat{\vec{u}, \vec{v}})$ à partir des données.
2. Calculer cet angle (en utilisant le tableau des valeurs remarquables).

---

### Exercice 6 — Théorème d'Al-Kashi ★★★
**Thème** : Application directe

Dans un triangle $ABC$, on donne $AB = 5$, $AC = 7$ et $\widehat{BAC} = 60°$.

1. Calculer $BC$ par le théorème d'Al-Kashi.
2. Calculer le produit scalaire $\overrightarrow{AB} \cdot \overrightarrow{AC}$.
3. Calculer l'aire du triangle. (Indication : $\mathcal{A} = \dfrac{1}{2} \times AB \times AC \times \sin(\widehat{BAC})$.)

---

### Exercice 7 — Angle d'un triangle ★★★
**Thème** : Trouver un angle à partir des côtés

Un triangle $ABC$ a pour côtés $AB = 4$, $BC = 6$, $AC = 5$.

1. Appliquer le théorème d'Al-Kashi pour exprimer $\cos(\widehat{BAC})$ en fonction des longueurs.
2. Calculer $\cos(\widehat{BAC})$ et en déduire la nature de l'angle $\widehat{BAC}$ (aigu, droit, obtus).
3. Faire de même pour $\cos(\widehat{ABC})$ et $\cos(\widehat{BCA})$. Quel est le plus grand angle du triangle ?

---

### Exercice 8 — Démonstration vectorielle ★★★★
**Thème** : Identité du parallélogramme

Soient $\vec{u}$ et $\vec{v}$ deux vecteurs quelconques du plan.

1. Développer $\|\vec{u} + \vec{v}\|^2$.
2. Développer $\|\vec{u} - \vec{v}\|^2$.
3. Démontrer l'**identité du parallélogramme** :
$$\|\vec{u} + \vec{v}\|^2 + \|\vec{u} - \vec{v}\|^2 = 2 \|\vec{u}\|^2 + 2 \|\vec{v}\|^2$$

4. Interprétation géométrique : dans un parallélogramme, la somme des carrés des diagonales vaut le double de la somme des carrés des côtés.

---

### Exercice 9 — Orthocentre ★★★★
**Thème** : Démonstration géométrique avec produit scalaire

Dans un triangle $ABC$, on appelle $H$ l'intersection des hauteurs issues de $A$ et $B$. (Donc $\overrightarrow{AH} \cdot \overrightarrow{BC} = 0$ et $\overrightarrow{BH} \cdot \overrightarrow{AC} = 0$.)

1. Justifier ces deux égalités.
2. En décomposant $\overrightarrow{CH} = \overrightarrow{CA} + \overrightarrow{AH}$ et $\overrightarrow{AB} = \overrightarrow{AC} + \overrightarrow{CB}$, démontrer que $\overrightarrow{CH} \cdot \overrightarrow{AB} = 0$.
3. Conclure : que peut-on dire de la droite $(CH)$ ?

*Cet exercice démontre que les trois hauteurs d'un triangle sont concourantes (point appelé orthocentre).*

---

### Exercice 10 — Exercice de synthèse (type épreuve) ★★★★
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

6. Calculer $\cos(\widehat{ABC})$ en utilisant le produit scalaire $\overrightarrow{BA} \cdot \overrightarrow{BC}$.

---

## PARTIE 4 — SOLUTIONS DÉTAILLÉES

### Solution Exercice 1

**1.** Calculs :
- $\vec{u} \cdot \vec{v} = 3 \times (-2) + 4 \times 5 = -6 + 20 = 14$
- $\vec{v} \cdot \vec{w} = (-2) \times 1 + 5 \times (-1) = -2 - 5 = -7$
- $\vec{u} \cdot \vec{w} = 3 \times 1 + 4 \times (-1) = 3 - 4 = -1$

**2.** Normes :
- $\|\vec{u}\| = \sqrt{9 + 16} = \sqrt{25} = 5$
- $\|\vec{v}\| = \sqrt{4 + 25} = \sqrt{29}$
- $\|\vec{w}\| = \sqrt{1 + 1} = \sqrt{2}$

**3.** $\vec{u} \cdot \vec{u} = 9 + 16 = 25 = 5^2 = \|\vec{u}\|^2$ ✓

---

### Solution Exercice 2

**1.** $\cos(0°) = 1$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times 1 = 12$.

**2.** $\cos(90°) = 0$. $\vec{u} \cdot \vec{v} = 0$.

**3.** $\cos(60°) = \dfrac{1}{2}$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times \dfrac{1}{2} = 6$.

**4.** $\cos(120°) = -\dfrac{1}{2}$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times \left(-\dfrac{1}{2}\right) = -6$.

**5.** $\cos(180°) = -1$. $\vec{u} \cdot \vec{v} = 3 \times 4 \times (-1) = -12$.

---

### Solution Exercice 3

**1.** $\vec{u} \cdot \vec{v} = 2 \times (-1) + 1 \times 2 = -2 + 2 = 0$.

Donc $\vec{u}$ et $\vec{v}$ sont **orthogonaux**.

**2.** $\vec{u} \cdot \vec{w} = 2 \times 3 + 1 \times (-6) = 6 - 6 = 0$. $\vec{u} \cdot \vec{t} = 2 \times 4 + 1 \times 8 = 8 + 8 = 16 \neq 0$.

Donc $\vec{u}$ est orthogonal à $\vec{w}$ mais pas à $\vec{t}$.

**3.** Un vecteur orthogonal à $\vec{u}(2, 1)$ est par exemple $\vec{n}(-1, 2)$ (on a permuté et changé un signe). Vérification : $2 \times (-1) + 1 \times 2 = 0$ ✓.

(En général, $(x, y) \perp (-y, x)$.)

---

### Solution Exercice 4

**1.** Orthogonalité : $\vec{u} \cdot \vec{v} = 0 \iff 2 \times 3 + m \times (-1) = 0 \iff 6 - m = 0 \iff m = 6$.

**2.** Colinéarité : $xy' - yx' = 0 \iff 2 \times (-1) - m \times 3 = 0 \iff -2 - 3m = 0 \iff m = -\dfrac{2}{3}$.

---

### Solution Exercice 5

**1.** $\vec{u} \cdot \vec{v} = \|\vec{u}\| \|\vec{v}\| \cos\theta$, donc :
$$\cos\theta = \dfrac{\vec{u} \cdot \vec{v}}{\|\vec{u}\| \|\vec{v}\|} = \dfrac{3}{2 \times 3} = \dfrac{1}{2}$$

**2.** $\cos\theta = \dfrac{1}{2} \iff \theta = \dfrac{\pi}{3}$ (= $60°$).

---

### Solution Exercice 6

**1.** Al-Kashi : $BC^2 = AB^2 + AC^2 - 2 \cdot AB \cdot AC \cdot \cos(\widehat{BAC})$.
$$BC^2 = 25 + 49 - 2 \times 5 \times 7 \times \cos(60°) = 74 - 70 \times \dfrac{1}{2} = 74 - 35 = 39$$
Donc $BC = \sqrt{39}$.

**2.** $\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \times AC \times \cos(\widehat{BAC}) = 5 \times 7 \times \dfrac{1}{2} = \dfrac{35}{2} = 17{,}5$.

**3.** $\sin(60°) = \dfrac{\sqrt{3}}{2}$. $\mathcal{A} = \dfrac{1}{2} \times 5 \times 7 \times \dfrac{\sqrt{3}}{2} = \dfrac{35\sqrt{3}}{4}$.

---

### Solution Exercice 7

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

---

### Solution Exercice 8

**1.** $\|\vec{u} + \vec{v}\|^2 = (\vec{u} + \vec{v}) \cdot (\vec{u} + \vec{v}) = \vec{u} \cdot \vec{u} + 2 \vec{u} \cdot \vec{v} + \vec{v} \cdot \vec{v} = \|\vec{u}\|^2 + 2 \vec{u} \cdot \vec{v} + \|\vec{v}\|^2$.

**2.** $\|\vec{u} - \vec{v}\|^2 = (\vec{u} - \vec{v}) \cdot (\vec{u} - \vec{v}) = \|\vec{u}\|^2 - 2 \vec{u} \cdot \vec{v} + \|\vec{v}\|^2$.

**3.** Sommer (1) et (2) :
$$\|\vec{u} + \vec{v}\|^2 + \|\vec{u} - \vec{v}\|^2 = 2 \|\vec{u}\|^2 + 2 \|\vec{v}\|^2 \quad \checkmark$$

(Les termes en $\vec{u} \cdot \vec{v}$ s'annulent.)

**4.** Dans un parallélogramme $ABCD$, si on note $\vec{u} = \overrightarrow{AB}$ et $\vec{v} = \overrightarrow{AD}$, alors $\vec{u} + \vec{v} = \overrightarrow{AC}$ (diagonale) et $\vec{u} - \vec{v} = \overrightarrow{DB}$ (autre diagonale). La relation traduit : $AC^2 + BD^2 = 2 AB^2 + 2 AD^2$.

---

### Solution Exercice 9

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

---

### Solution Exercice 10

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

---

## PARTIE 5 — PIÈGES CLASSIQUES POUR L'ÉLÈVE

1. **Signe du produit scalaire** : si l'angle entre $\vec{u}$ et $\vec{v}$ est obtus, le produit scalaire est **négatif** (car $\cos\theta < 0$). Très utile pour vérifier mentalement.
2. **Confondre $\vec{u} \cdot \vec{v}$ et $\vec{u} \wedge \vec{v}$** : le produit scalaire est un **nombre réel** (pas un vecteur). Le déterminant ($xy' - yx'$, parfois noté $\det$) est utilisé pour la colinéarité.
3. **Orthogonalité dans un repère NON orthonormé** : la formule $xx' + yy'$ ne marche **que** dans un repère orthonormé. Toujours le vérifier.
4. **Théorème d'Al-Kashi — signe du dernier terme** : c'est $-2bc \cos(A)$, avec un **moins**. Si l'angle est obtus, $\cos < 0$, donc ce terme devient positif et $a^2 > b^2 + c^2$.
5. **Confondre côté et angle dans Al-Kashi** : l'angle "$A$" est celui du sommet $A$, et le côté "$a$" est celui opposé à $A$ (donc $a = BC$).
6. **Vecteur orthogonal en coordonnées** : à $(x, y)$ correspond $(-y, x)$ ou $(y, -x)$. Ne pas faire $(y, x)$ (qui n'est pas orthogonal en général).
7. **Démonstration vectorielle** : ne JAMAIS appliquer Pythagore directement sans vérifier qu'il y a bien un angle droit. Utiliser le produit scalaire pour démontrer l'angle droit avant.
8. **Identités** : ne pas oublier que $\vec{u}^2 = \vec{u} \cdot \vec{u} = \|\vec{u}\|^2$. Le carré d'un vecteur est un nombre, pas un vecteur.

---

## PARTIE 6 — QCM AUTO-ÉVALUATION (10 questions, ~10 min)

> Niveau 1ère, sans calculatrice. À faire après la révision du chapitre.

**Q1.** Soient $\vec{u}(2, 3)$ et $\vec{v}(1, -1)$. Alors $\vec{u} \cdot \vec{v} =$ :
- a) $-1$
- b) $1$
- c) $5$
- d) $-5$

**Q2.** Les vecteurs $\vec{u}(3, 0)$ et $\vec{v}(0, 5)$ sont :
- a) colinéaires
- b) orthogonaux
- c) égaux
- d) opposés

**Q3.** Si $\vec{u} \cdot \vec{v} = 0$ avec $\vec{u} \neq \vec{0}$ et $\vec{v} \neq \vec{0}$, alors les vecteurs sont :
- a) colinéaires
- b) égaux
- c) orthogonaux
- d) opposés

**Q4.** La norme du vecteur $\vec{u}(5, 12)$ vaut :
- a) $7$
- b) $13$
- c) $17$
- d) $\sqrt{17}$

**Q5.** Si deux vecteurs non nuls sont orthogonaux, leur produit scalaire vaut :
- a) $0$
- b) $1$
- c) le produit de leurs normes
- d) $-1$

**Q6.** Dans un triangle $ABC$, on a $AB = 4$, $AC = 5$, $\widehat{A} = 60°$. Alors $BC^2$ vaut (Al-Kashi) :
- a) $41$
- b) $21$
- c) $61$
- d) $40$

(On rappelle : $\cos 60° = \dfrac{1}{2}$.)

**Q7.** Si $\vec{u} \cdot \vec{v} < 0$, alors l'angle entre $\vec{u}$ et $\vec{v}$ est :
- a) aigu
- b) droit
- c) obtus
- d) nul

**Q8.** Pour tout vecteur $\vec{u}$, $\vec{u} \cdot \vec{u}$ vaut :
- a) $0$
- b) $||\vec{u}||$
- c) $||\vec{u}||^2$
- d) $1$

**Q9.** Pour tous vecteurs $\vec{u}, \vec{v}$ : $(2\vec{u}) \cdot \vec{v}$ est égal à :
- a) $\vec{u} \cdot \vec{v}$
- b) $2 (\vec{u} \cdot \vec{v})$
- c) $4 (\vec{u} \cdot \vec{v})$
- d) $(\vec{u} \cdot \vec{v})^2$

**Q10.** Un vecteur normal au vecteur $\vec{u}(3, 2)$ est :
- a) $(3, 2)$
- b) $(-3, -2)$
- c) $(-2, 3)$
- d) $(2, 3)$

### Corrigé du QCM

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| Rép | a | b | c | b | a | b | c | c | b | c |

**Justifications brèves** :
- Q1 : $2 \times 1 + 3 \times (-1) = 2 - 3 = -1$.
- Q2 : $3 \times 0 + 0 \times 5 = 0$ → orthogonaux.
- Q3 : caractérisation de l'orthogonalité.
- Q4 : $\sqrt{25 + 144} = \sqrt{169} = 13$ (triplet pythagoricien classique).
- Q5 : définition de l'orthogonalité.
- Q6 : $BC^2 = 16 + 25 - 2 \times 4 \times 5 \times \dfrac{1}{2} = 41 - 20 = 21$.
- Q7 : $\vec{u} \cdot \vec{v} = ||\vec{u}|| \times ||\vec{v}|| \times \cos(\alpha)$. Si négatif, $\cos(\alpha) < 0$ → angle obtus.
- Q8 : $\vec{u} \cdot \vec{u} = ||\vec{u}||^2 \cdot \cos(0) = ||\vec{u}||^2$.
- Q9 : bilinéarité du produit scalaire.
- Q10 : un vecteur normal à $(a, b)$ est $(-b, a)$.

---

*Document préparé pour l'élève — 1ère Spé Maths — Mai 2026*
