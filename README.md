# Chilean RUT Validator (`rut-validator`)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-51%20Passed-success?logo=pytest&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-Layered%20%7C%20Pipes%20%26%20Filters-informational)
![Version](https://img.shields.io/badge/Version-1.1.0-brightgreen)

A lightweight, dependency-free Chilean National Identification Number (**RUT**) validator built in Python following clean layered architecture, Modulo 11 verification rules, and full unit test coverage.

---

## Key Features

- **Zero External Runtime Dependencies:** Pure Python implementation without `pandas` or heavy external packages.
- **Strict Format & Domain Validation:** Normalizes dots, hyphens, whitespace, and casing while rejecting malformed inputs, leading-zero bodies, `None`, or `NaN` values.
- **Exact Modulo 11 Engine:** Handles standard check digits (`1`–`9`) as well as edge cases (`0` for remainder `11` and `K` for remainder `10`).
- **Modular & Testable Design:** Decoupled sanitization, parsing, mathematical calculation, orchestration, and CLI layers backed by 51 parameterized `pytest` cases.

---

## Project Architecture

The codebase follows a **Layered Architecture** combined with a **Pipes and Filters** validation pipeline:

    rut-validator/
    ├── main.py                      # Interactive CLI entry point
    ├── src/
    │   ├── utils/
    │   │   └── sanitizers.py        # Input normalization & null/NaN handling (clean_rut)
    │   ├── core/
    │   │   └── rut_engine.py        # Regex parsing (parse_rut) & Modulo 11 math (calculate_dv)
    │   └── services/
    │       └── rut_validator.py     # Public Facade orchestrating the pipeline (validate_rut)
    └── tests/
        ├── test_sanitizers.py       # Unit tests for string cleaning and edge types
        ├── test_rut_engine.py       # Unit tests for regex boundaries and Modulo 11 cases
        └── test_rut_validator.py    # End-to-end integration tests for validate_rut

### Validation Pipeline Flow

    raw_rut ──▶ [ clean_rut ] ──▶ [ parse_rut ] ──▶ [ calculate_dv ] ──▶ bool
                 (Sanitizer)       (Regex Guard)      (Modulo 11)

---

## Getting Started

### Prerequisites

- Python **3.10** or higher
- `pytest` (only required for running the test suite)

### Installation

    git clone https://github.com/Tooshiroxd/rut-validator.git
    cd rut-validator
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    pip install pytest

---

## Usage

### 1. As a Python Module

Import the public `validate_rut` facade directly into your scripts or data pipelines:

    from src.services.rut_validator import validate_rut

    print(validate_rut("18.928.031-9"))   # True
    print(validate_rut("10.000.030-k"))   # True
    print(validate_rut("01.234.567-8"))   # False (leading zero rejected)
    print(validate_rut("12.345.678-9"))   # False (invalid check digit)
    print(validate_rut(None))             # False

### 2. Interactive CLI Mode

Run `main.py` from your terminal to validate RUTs interactively:

    python main.py

    ----- Validador de RUT Chile -----
    Escribe 'salir' para terminar

    Digite RUT que desea validar: 18.928.031-9
    Su RUT es válido

    Digite RUT que desea validar: salir

---

## Running Tests

Execute the full parameterized test suite with `pytest`:

    pytest -v

---

## Changelog

- **v1.1.0:** Refactored monolithic script into modular layered architecture (`utils`, `core`, `services`, `cli`) with 51 `pytest` test cases.
- **v1.0.0:** Initial monolithic baseline implementation.