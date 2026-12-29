# Fluent Python

Personal study notes and examples while working through Luciano Ramalho's
*Fluent Python*. The repository currently focuses on Part I, the Python data
model, with chapter notes and small experiments around special methods
(“dunder” methods).

## Contents

```text
.
├── main.py
└── part-1-python-data-model/
    └── chapter-1-data-model-dunder-methods/
        ├── notes.md
        ├── exp.py
        └── card-deck.py
```

- [`notes.md`](part-1-python-data-model/chapter-1-data-model-dunder-methods/notes.md)
  summarizes the data model, protocols, and common special methods.
- `exp.py` contains a small experiment with object creation and initialization.
- `card-deck.py` is a workspace for the chapter's card-deck example.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/) (optional, for managing the project environment)

## Get started

Create and sync the project environment with uv:

```bash
uv sync
```

Run the starter script:

```bash
uv run python main.py
```

Run a chapter experiment directly:

```bash
uv run python part-1-python-data-model/chapter-1-data-model-dunder-methods/exp.py
```

The notes are Markdown and can be read directly in this repository.
