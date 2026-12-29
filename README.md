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
        ├── card-deck.py
        ├── debug-new-dunder-method.py
        └── vector2d.py
```

- [`notes.md`](part-1-python-data-model/chapter-1-data-model-dunder-methods/notes.md)
  summarizes the data model, protocols, and common special methods.
- [`card-deck.py`](part-1-python-data-model/chapter-1-data-model-dunder-methods/card-deck.py)
  demonstrates a French deck using `__len__` and `__getitem__`.
- [`debug-new-dunder-method.py`](part-1-python-data-model/chapter-1-data-model-dunder-methods/debug-new-dunder-method.py)
  traces the order of `__new__` and `__init__`.
- [`vector2d.py`](part-1-python-data-model/chapter-1-data-model-dunder-methods/vector2d.py)
  demonstrates representations, truthiness, arithmetic, and `abs()` on a vector.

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

Run a chapter example directly:

```bash
uv run python part-1-python-data-model/chapter-1-data-model-dunder-methods/card-deck.py
```

You can run the other examples the same way by substituting their filenames.
The notes are Markdown and can be read directly in this repository.
