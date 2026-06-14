import marimo

__generated_with = "0.23.9"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import random
    import json
    from pathlib import Path

    return Path, json, mo, random


@app.cell
def _(Path):
    parent_folder = Path(__file__).parent
    json_filepath = parent_folder / "json" / "index.json"
    json_url = 'https://raw.githubusercontent.com/starchildluke/randomyles/refs/heads/main/json/index.json'
    return json_filepath, json_url, parent_folder


@app.cell
def _(json, json_filepath, json_url, parent_folder):
    if parent_folder.exists():
        with open(json_filepath, 'r') as f:
            idx = json.load(f)
    else:
        import urllib
        with urllib.request.urlopen(json_url) as response:
            idx = json.loads(response.read())
    return (idx,)


@app.cell
def _(idx):
    characters = idx['characters']
    actions = idx['actions']
    settings = idx['settings']
    return actions, characters, settings


@app.cell
def _(mo, random):
    def random_prompt(characters: list, actions: list, settings: list):
        return mo.md(f'## **✨ What if {random.choice(characters)} was {random.choice(actions)} in/on {random.choice(settings)}? ✨**')

    return (random_prompt,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Randomyles

    **Click the button to generate a brand new prompt!**
    """)
    return


@app.cell
def _(mo):
    button = mo.ui.run_button(label=f"Generate prompt {mo.icon('cil:pencil')}")

    button
    return (button,)


@app.cell
def _(actions, button, characters, mo, random_prompt, settings):
    mo.stop(not button.value)

    mo.center(
        random_prompt(characters, actions, settings)
    )
    return


if __name__ == "__main__":
    app.run()
