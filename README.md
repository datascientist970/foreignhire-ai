# ForeignHire AI

AI powered hiring and internship platform. Live at https://foreignhire-ai.com

Employers post jobs and internships, screen CVs with AI, run assessments
and AI interviews, and message candidates. Candidates get a student portal
with tasks, deadlines, progress tracking, a public portfolio, a CV builder,
and career guidance. Completed internships come with verifiable
certificates and performance transcripts that anyone can check online
through a public verification page with QR codes and digital signatures.

This repository is the public codebase of the platform: job postings,
resume upload and AI parsing, candidate job fit scoring, recruiter
dashboard, analytics, shortlisting, and PDF scorecards.

## Tech stack

- Python, Django 5.1, Django REST Framework
- Google Gemini for resume parsing and fit scoring
- pdfplumber and PyPDF2 for PDF text extraction
- ReportLab for PDF scorecards
- WhiteNoise for static files

## Getting started

```bash
git clone https://github.com/datascientist970/foreignhire-ai.git
cd foreignhire-ai
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Fill in your own values in `.env`. Never commit a real `.env` file or any
secret. For local development you can leave `DATABASE_URL` unset and Django
will use a local SQLite database.

## Tests

```bash
python manage.py test
```

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to contribute and
[SECURITY.md](SECURITY.md) for reporting vulnerabilities privately.

## Author

Muhammad Dawood, AI and Data Science Engineer, Mardan, Pakistan.
GitHub: https://github.com/datascientist970

## License

Copyright (C) 2026 Muhammad Dawood.

This program is free software: you can redistribute it and/or modify it
under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or (at
your option) any later version. See [LICENSE](LICENSE) for the full text.
