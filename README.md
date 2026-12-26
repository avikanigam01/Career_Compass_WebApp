# Career Compass

A Python and Streamlit app for students choosing a small project to explore a career direction. Compare software, data and AI, design, and business. Each result shows which answers contributed and which skills to practise next.

[Review the scoring rules](app.py) · [Read the tests](test_compass.py) · [Inspect a passing run](https://github.com/avikanigam01/Career_Compass_WebApp/actions/runs/51948694615)

## Try a comparison

In a clean Python 3.12 environment run the following from the repository root.

~~~bash
python -m pip install -r requirements.txt
python -m unittest -v test_compass
python -m streamlit run app.py
~~~

Choose **Building apps and software**, **Computer Science**, **Working with data**, **Data and Research** and **Create content or designs**. Software and data each receive two votes and design receives one. Select Data & AI to explore the tie. Mark Python as practised and NumPy moves to the front of the suggested list.

## How the result is built

~~~mermaid
flowchart TD
    A[Five preferences] --> B{All choices valid?}
    B -->|No| C[Explain missing input]
    B -->|Yes| D[Count votes and retain each reason]
    D --> E[Show all leaders and alternatives]
    E --> F[Selected track]
    G[Self-reported skills] --> H[Ordered skill gaps]
    F --> H
    H --> I[Up to three topics and a sample project]
~~~

The form keeps the last submitted comparison in Streamlit session state. No database, external model or account is required. A tied result requires an explicit selection. Each choice contributes one vote, so the denominator stays at five even when preferences are mixed.

## Evidence and limits

The [six tests](test_compass.py) cover all 1,024 combinations against a counting reference, the previously mismatched environment labels, invalid input, skill filtering, form submission and a tied result. Equal counts across a uniform grid verify symmetry of the rule. They cannot establish usefulness for real students. A single answer can relate to more than one discipline. Skills are self-reported. The app makes no salary or hiring predictions.

## Progress dashboard

- **Completed and verified** — deterministic ranking, tied results, input checks, skills filtering and Streamlit interaction tests in [Actions](https://github.com/avikanigam01/Career_Compass_WebApp/actions/runs/51948694615).
- **Implemented but not fully verified** — track-specific roadmap and project content need feedback from students.
- **In progress** — review of the branch before release.
- **Not started** — evaluation with consenting users, mobile visual review and deployment of this branch.

## Contributions

Avika Nigam designed and developed the original Career Compass. This review branch uses Codex-assisted changes to the form, scoring, skill suggestions, tests, CI and documentation. It retains the original career lists, illustrations, advice and topic sequences.
