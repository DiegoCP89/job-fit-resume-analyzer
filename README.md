# Job Fit Resume Analyzer

[![CI](https://github.com/DiegoCP89/job-fit-resume-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/DiegoCP89/job-fit-resume-analyzer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A web application that helps job seekers see how well their resume matches a job description.

Upload a resume in PDF format, paste a job description, and get a compatibility score with the matched and missing words.

> **Status:** in development.

## Features

- Extracts text from PDF resumes
- Compares resume and job description keywords
- Recognizes some synonyms, such as `js` and `javascript`
- Shows a score, matched words, missing words and general feedback

## Tech Stack

Python, Flask, Jinja2, PyMuPDF, HTML and CSS.

## Getting Started

Requires Git and Python (tested with 3.13).

```bash
git clone https://github.com/DiegoCP89/job-fit-resume-analyzer.git
cd job-fit-resume-analyzer
python -m venv venv
```

Activate the virtual environment:

| Terminal | Command |
| --- | --- |
| Windows (PowerShell) | `venv\Scripts\Activate.ps1` |
| Windows (Git Bash) | `source venv/Scripts/activate` |
| macOS / Linux | `source venv/bin/activate` |

Install the dependencies and start the application:

```bash
python -m pip install -r requirements.txt
flask --app app.main run
```

Open http://127.0.0.1:5000 in your browser.

## Development

Install the development tools and enable the Git hooks:

```bash
python -m pip install -r requirements-dev.txt
pre-commit install
```

Run the quality checks:

```bash
ruff check .
ruff format --check .
mypy app
pytest
```

The pre-commit hooks run Ruff and mypy on every commit. Keep the virtual environment activated when committing.

## Known Limitations

- Compares individual words, not actual skills, so scores can be misleading.
- Does not distinguish `C`, `C++` and `C#`.
- Corrupted PDFs and job descriptions with only common words (such as "the" or "and") cause an error.
- Does not read scanned (image-only) PDFs.

Planned work is tracked in the [project board](https://github.com/users/DiegoCP89/projects/15).

## License

The source code in this repository is licensed under the [MIT License](LICENSE).

It depends on [PyMuPDF](https://pymupdf.readthedocs.io/), which is available under the AGPL 3.0 or a commercial license. Check its terms before distributing or hosting this application.
