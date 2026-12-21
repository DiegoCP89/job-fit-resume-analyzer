# Job Fit Resume Analyzer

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

## Known Limitations

- Compares individual words, not actual skills, so scores can be misleading.
- Does not distinguish `C`, `C++` and `C#`.
- Corrupted PDFs and job descriptions with only common words (such as "the" or "and") cause an error.
- Does not read scanned (image-only) PDFs.

Planned work is tracked in the [project board](https://github.com/users/DiegoCP89/projects/15).
