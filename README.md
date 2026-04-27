# python_test1

A clean Python project template using a `src/` layout.

## Project Structure

```text
.
├── pyproject.toml
├── README.md
├── requirements.txt
├── run.py
├── src/
│   └── my_package/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── test_basic.py
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Run

Run the application:

```bash
python run.py
```

Set the logging level when needed:

```bash
python run.py --log-level DEBUG
```

Or run the package module directly:

```bash
python -m my_package.main
```

## Test

Run tests with pytest:

```bash
pytest
```
