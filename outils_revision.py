"""Outils partagés pour les notebooks de révision — Maths 1ère Spé.

Ce module fournit :
  - quiz_interactif(questions) : moteur de QCM interactif (ipywidgets) avec
    score et corrigé détaillé révélé au clic sur « Valider ».
  - checklist(items)          : liste de cases à cocher « Je sais faire ».

Le module est volontairement léger et sans dépendance autre qu'ipywidgets /
IPython, pour que chaque notebook reste exécutable avec un kernel Python 3
standard. Les notebooks l'importent via `from outils_revision import ...`.

Format attendu pour `questions` (liste de dictionnaires) :

    {
        "q": "Énoncé de la question, LaTeX autorisé : $u_{10}$ ...",
        "options": {"a": "$30$", "b": "$33$", "c": "$35$", "d": "$38$"},
        "correct": "c",
        "explication": "Justification courte, LaTeX autorisé.",
    }

Les énoncés et options sont rendus avec MathJax (LaTeX visible). Les boutons
radio n'affichent que les lettres (a, b, c, d) pour rester lisibles.
"""

import ipywidgets as widgets
from IPython.display import display, Markdown, clear_output


def quiz_interactif(questions, titre="QCM — auto-évaluation"):
    """Affiche un QCM interactif et renvoie le widget conteneur.

    Chaque question est rendue avec son énoncé et ses options en LaTeX.
    L'élève choisit une lettre par question, puis clique sur « Valider » :
    le score /N s'affiche avec, pour chaque question, la bonne réponse et
    une explication.
    """
    radios = []
    blocs = []
    for i, q in enumerate(questions, start=1):
        options = q["options"]
        lignes_opt = "".join(
            f"<div style='margin:2px 0'><b>{lettre})</b>&nbsp; {texte}</div>"
            for lettre, texte in options.items()
        )
        enonce = widgets.HTMLMath(
            value=(
                f"<div style='margin-bottom:4px'><b>Q{i}.</b> {q['q']}</div>"
                f"<div style='margin-left:12px'>{lignes_opt}</div>"
            )
        )
        rb = widgets.RadioButtons(
            options=list(options.keys()),
            value=None,
            description="Ta réponse :",
            style={"description_width": "initial"},
            layout=widgets.Layout(margin="4px 0 0 12px"),
        )
        radios.append(rb)
        blocs.append(enonce)
        blocs.append(rb)
        blocs.append(widgets.HTML("<hr style='border:0;border-top:1px solid #eee'>"))

    sortie = widgets.Output()
    bouton = widgets.Button(
        description="Valider mes réponses",
        button_style="success",
        icon="check",
        layout=widgets.Layout(width="220px"),
    )

    def _valider(_):
        with sortie:
            clear_output()
            score = 0
            lignes = []
            for i, (q, rb) in enumerate(zip(questions, radios), start=1):
                rep = rb.value
                juste = rep == q["correct"]
                score += int(juste)
                marque = "✅" if juste else "❌"
                rep_txt = rep if rep is not None else "_(pas de réponse)_"
                lignes.append(
                    f"{marque} **Q{i}** — ta réponse : **{rep_txt}** · "
                    f"bonne réponse : **{q['correct']}**. {q['explication']}"
                )
            n = len(questions)
            entete = f"### 🎯 Score : {score} / {n}\n\n"
            if score == n:
                entete += "_Parfait ! Tu maîtrises ce chapitre._\n\n"
            elif score >= n * 0.7:
                entete += "_Bon niveau — revois les questions ratées ci-dessous._\n\n"
            else:
                entete += "_À retravailler : reprends le cours et les exercices du chapitre._\n\n"
            display(Markdown(entete + "\n\n".join(lignes)))

    bouton.on_click(_valider)

    conteneur = widgets.VBox(
        [widgets.HTML(f"<h3>{titre}</h3>")] + blocs + [bouton, sortie]
    )
    display(conteneur)
    return conteneur


def checklist(items, titre="Je sais faire"):
    """Affiche une liste de cases à cocher (auto-évaluation des compétences)."""
    cases = [
        widgets.Checkbox(
            value=False,
            description=item,
            indent=False,
            layout=widgets.Layout(width="100%"),
        )
        for item in items
    ]
    display(widgets.HTML(f"<h3>✅ {titre}</h3>"))
    display(widgets.VBox(cases))
    return cases
