# 📐 Révisions Maths — 1ère Spé · Épreuve Anticipée du 12 juin 2026

Notebooks Jupyter interactifs pour préparer la **nouvelle épreuve anticipée de
mathématiques** (arrêté du 10 juin 2025), qui a lieu le **vendredi 12 juin 2026,
de 8h à 10h, sans calculatrice, coefficient 2**.

L'épreuve comporte :
- **Partie 1 (6 pts)** : QCM d'automatismes (~12 questions, niveau Seconde) → notebook **A0**
- **Partie 2 (14 pts)** : 2-3 exercices, programme de spécialité 1ère (BO 17 janvier 2019) → notebooks **C1 à C9**

> ⚠️ **Sans calculatrice.** Les cellules Python servent à **vérifier** tes
> calculs, pas à les faire à ta place. Fais chaque exercice à la main d'abord.

## ▶️ Lancer en ligne (sans rien installer)

Ouvre le dépôt dans ton navigateur via **Binder** — gratuit, sans compte, tout
fonctionne (QCM, curseurs, graphiques) :

[![Lancer sur Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD)

> ⏳ Premier lancement : 1 à 3 min (construction de l'environnement). Session
> **temporaire** : rien n'est sauvegardé, pense à noter tes réponses. Pour ouvrir
> directement un chapitre, utilise les liens **▶ ouvrir** du tableau ci-dessous.

## 📚 Les notebooks

| # | Notebook | Chapitre | Durée | Lancer |
|---|----------|----------|-------|--------|
| A0 | `A0_automatismes_QCM.ipynb` | Automatismes (QCM Seconde, 60 questions) | ~entraînement | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=A0_automatismes_QCM.ipynb) |
| C1 | `C1_suites.ipynb` | Suites numériques | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C1_suites.ipynb) |
| C2 | `C2_second_degre.ipynb` | Second degré | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C2_second_degre.ipynb) |
| C3 | `C3_derivation.ipynb` | Dérivation | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C3_derivation.ipynb) |
| C4 | `C4_etude_fonctions.ipynb` | Étude de fonctions | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C4_etude_fonctions.ipynb) |
| C5 | `C5_exponentielle.ipynb` | Fonction exponentielle | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C5_exponentielle.ipynb) |
| C6 | `C6_trigonometrie.ipynb` | Fonctions trigonométriques | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C6_trigonometrie.ipynb) |
| C7 | `C7_produit_scalaire.ipynb` | Produit scalaire | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C7_produit_scalaire.ipynb) |
| C8 | `C8_geometrie_reperee.ipynb` | Géométrie repérée | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C8_geometrie_reperee.ipynb) |
| C9 | `C9_probabilites.ipynb` | Probabilités | ~90 min | [▶ ouvrir](https://mybinder.org/v2/gh/mbozzore/revisions-maths-1ere-2026/HEAD?labpath=C9_probabilites.ipynb) |

Chaque notebook de chapitre contient : objectifs, formules clés, flashcards de
prérequis, **10 exercices** (★ à ★★★★) avec énoncé, cellule à compléter,
solution détaillée repliée et cellule de vérification, des **visualisations
matplotlib** (dont des graphiques interactifs), un **QCM de 10 questions**
auto-corrigé, les pièges classiques et une checklist « Je sais faire ».

## 🗓️ Ordre de révision conseillé

Vu l'urgence (épreuve le 12 juin), prioriser par retour sur investissement :

1. **A0 — Automatismes** (6 pts sécurisables vite)
2. **C1 — Suites** (dans tous les sujets)
3. **C3 — Dérivation** (transversal, prérequis de C4)
4. **C2 — Second degré** (calcul sans calculatrice)
5. **C9 — Probabilités** (chapitre lourd, omniprésent)
6. **C4 — Étude de fonctions** (suite de C3)
7. **C5 — Exponentielle**
8. **C6 — Trigonométrie** (valeurs remarquables critiques)
9. **C7 — Produit scalaire**
10. **C8 — Géométrie repérée**

➡️ **Priorités absolues si peu de temps : A0 + C1 + C3 + C2 + C9.**

## 🚀 Démarrage en local (alternative à Binder)

Pour travailler hors-ligne ou conserver ses réponses :

```bash
# 1. Créer un environnement et installer les dépendances
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. Lancer Jupyter
jupyter lab             # ou : jupyter notebook
```

Ouvre un notebook, puis **exécute les cellules dans l'ordre** (menu *Run* →
*Run All Above* pour rejouer le contexte). Les curseurs (sliders) et les QCM
nécessitent un kernel actif — ils ne fonctionnent pas dans l'aperçu GitHub.

## 🗂️ Organisation du dépôt

```
revisions-maths-1ere-2026/
├── C1_suites.ipynb … C9_probabilites.ipynb   # notebooks de chapitre
├── A0_automatismes_QCM.ipynb                  # QCM automatismes
├── outils_revision.py                         # moteur de QCM + checklist (importé par les notebooks)
├── requirements.txt
├── LICENSE                                    # CC BY-NC 4.0
├── sources/                                   # contenus .md de référence (énoncés, solutions, QCM)
└── build/                                     # scripts de génération des notebooks (nbformat)
```

Les notebooks sont **générés** par les scripts de `build/` à partir des contenus
de `sources/` : pour régénérer un notebook, `python build/build_C1.py`.

## 📄 Licence

© 2026 mbozzore — contenu pédagogique sous licence **[Creative Commons
Attribution - Pas d'Utilisation Commerciale 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/deed.fr)**.

Tu peux **partager et adapter** ce contenu, à condition de **créditer la source**
et de **ne pas en faire un usage commercial**. Texte complet : [`LICENSE`](LICENSE).

---
*Notebooks de révision — 1ère Spé Maths. Bon courage pour le 12 juin ! 💪*
