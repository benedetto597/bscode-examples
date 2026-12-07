# BSCode Examples

![Python](https://img.shields.io/badge/python-3-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Self-contained, runnable code examples accompanying the [BSCode Shorts](https://www.youtube.com/@bscodedev) YouTube channel, where each `<year>/<slug>` folder maps one-to-one to a video. Published by [bscode-studio](https://github.com/benedetto597/bscode-studio), every script runs directly with the Python standard library—no virtual environment or external packages required.

## Overview

- **One folder per Short**: every video on [youtube.com/@bscodedev](https://www.youtube.com/@bscodedev) gets its own directory under `<year>/<slug>/` containing the runnable script and a short README.
- **Automated publishing**: examples are generated and committed here by [bscode-studio](https://github.com/benedetto597/bscode-studio), keeping the repository index and folder layout consistent across releases.
- **Zero-friction execution**: all current scripts are 13–41 lines of standard-library Python with fixed random seeds or isolated temporary directories, so anyone can clone the repository and run an example in seconds.

## Features

- **Standard-library only**: zero third-party dependencies across all examples.
- **Deterministic and safe to run**: randomized demos fix their RNG seed (`random.seed`) and file-modifying demos operate inside `tempfile.TemporaryDirectory()`.
- **Bilingual per-example notes**: each folder includes a `README.md` with an English explanation, a Spanish summary (`Resumen`), and the run command.

### Examples (newest first)

| Example | Topic | How to run |
| --- | --- | --- |
| [2026/como-funciona-claude-siguiente-token](2026/como-funciona-claude-siguiente-token) | Next-token prediction loop in miniature using a word-level bigram model (`defaultdict` + weighted sampling) | `python 2026/como-funciona-claude-siguiente-token/main.py` |
| [2026/bubble-sort-explicado](2026/bubble-sort-explicado) | O(n^2) bubble sort comparing and swapping adjacent elements | `python 2026/bubble-sort-explicado/main.py` |
| [2026/bogosort-demo](2026/bogosort-demo) | O(n * n!) bogosort teaching demo seeded on a 5-element list | `python 2026/bogosort-demo/main.py` |
| [2026/como-funciona-un-programa](2026/como-funciona-un-programa) | Sequential top-to-bottom execution illustrated with a running sum `for` loop | `python 2026/como-funciona-un-programa/main.py` |
| [2026/coding-agent-prove-loop](2026/coding-agent-prove-loop) | Minimal verify-and-fix agent loop running a subprocess check in a temp directory until exit code 0 | `python 2026/coding-agent-prove-loop/main.py` |
| [2026/two-pointers](2026/two-pointers) | O(n) two-pointer pair sum over a sorted list | `python 2026/two-pointers/main.py` |

## Architecture

Each example is published as an isolated folder with no shared local modules or cross-folder imports. The publishing pipeline and runtime model work as follows:

```mermaid
flowchart LR
    subgraph STUDIO["bscode-studio (external generator)"]
        VID["Short script &<br/>code sample"] --> GEN["Generate example<br/>main.py + README.md"]
    end

    VID -.->|"companion video"| YT["YouTube Shorts<br/>(@bscodedev)"]
    GEN --> COMMIT["Single git commit<br/>(add slug)"]

    subgraph REPO["bscode-examples repository"]
        IDX["Root README.md<br/>(chronological index)"]
        subgraph EX["Self-contained folder (year/slug)"]
            CODE["main.py<br/>(Python 3 stdlib only)"]
            DOC["README.md<br/>(EN notes + ES summary)"]
        end
    end

    COMMIT --> IDX
    COMMIT --> EX
    CODE -->|"python main.py"| OUT["Deterministic stdout<br/>(no external deps or shared state)"]
```

| Component | Role |
| --- | --- |
| [bscode-studio](https://github.com/benedetto597/bscode-studio) | Generates each example's `main.py` and `README.md`, adds the `<year>/<slug>/` directory, and updates the root index in one commit (`add <slug>`). |
| `<year>/<slug>/main.py` | Standalone Python 3 script executable from either the repo root or its own folder, relying strictly on the standard library. |
| `<year>/<slug>/README.md` | Short concept explanation in English, a Spanish `Resumen`, and the exact command to execute the script. |
| Root `README.md` | Top-level catalog of all published examples ordered newest first. |

## Tech stack

| Layer | Technology |
| --- | --- |
| Language | Python 3 |
| Standard library modules used | `collections`, `pathlib`, `random`, `subprocess`, `sys`, `tempfile` (no third-party packages) |
| Documentation | Markdown (root index and per-example READMEs) |
| Publishing generator | [bscode-studio](https://github.com/benedetto597/bscode-studio) |

## Getting started

### Prerequisites

- **Git**
- **Python 3** (`python3` on macOS/Linux, `python` or `py` on Windows)

### Clone and run

```bash
git clone https://github.com/benedetto597/bscode-examples.git
cd bscode-examples

# Run any example directly from the repository root
python 2026/coding-agent-prove-loop/main.py
python 2026/como-funciona-claude-siguiente-token/main.py

# Or enter a folder and run its main.py
cd 2026/two-pointers
python main.py
```

> On macOS/Linux, replace `python` with `python3` if `python` is not aliased. On Windows PowerShell, `python` or `py` works out of the box.

Sample output from `2026/coding-agent-prove-loop/main.py`:

```text
error: AssertionError: add(2, 3) != 5
proved=True attempts=2
```

Sample output from `2026/como-funciona-claude-siguiente-token/main.py`:

```text
Despues de 'el':
  ciclo    0.20
  modelo   0.60
  texto    0.20

Generacion 1: el modelo lee el texto y el modelo agrega
Generacion 2: el ciclo
Generacion 3: el modelo agrega la siguiente palabra y el texto
```

## Project structure

```text
bscode-examples/
├── 2026/
│   ├── bogosort-demo/                         # O(n * n!) bogosort demo (main.py + README.md)
│   ├── bubble-sort-explicado/                 # O(n^2) bubble sort (main.py + README.md)
│   ├── coding-agent-prove-loop/               # Verify-and-fix subprocess loop (main.py + README.md)
│   ├── como-funciona-claude-siguiente-token/  # Bigram next-token prediction loop (main.py + README.md)
│   ├── como-funciona-un-programa/             # Sequential execution running sum (main.py + README.md)
│   └── two-pointers/                          # O(n) sorted two-sum (main.py + README.md)
├── LICENSE                                    # MIT License
└── README.md                                  # Repository documentation and example index
```

## Roadmap

- Add a GitHub Actions workflow to smoke-run every `<year>/<slug>/main.py` on push and pull requests.
- Include direct YouTube Short links alongside each entry in the examples table once published.
- Support additional languages beyond Python as future Shorts cover other stacks.

## License

[MIT](LICENSE) © 2026 Edgar Benedetto
