# Contributing to ForeignHire AI

Thanks for your interest in contributing. ForeignHire AI is an AI powered
hiring platform built with Django: job and internship posting, AI CV
screening, assessments, AI interviews, and candidate messaging.

## Getting set up

Requirements: Python 3.12 and Git.

```bash
git clone https://github.com/datascientist970/foreignhire-ai.git
cd foreignhire-ai
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then fill in your own values
python manage.py migrate
python manage.py runserver
```

Environment variables are read from `.env`; see `.env.example` for the list.
Never commit a real `.env` file or any secret. For local development you can
leave `DATABASE_URL` unset and Django will use a local SQLite database.

## Running tests

```bash
python manage.py test
```

Please make sure the test suite passes before opening a pull request, and
add tests for new behaviour where practical.

## Making changes

1. Fork the repository and create a branch from `main`, for example
   `fix/login-redirect` or `feature/export-csv`.
2. Keep changes focused: one fix or feature per pull request.
3. Follow the existing code style: standard Django conventions, PEP 8,
   descriptive names, and comments only where the code is not self evident.
4. Do not commit secrets, credentials, database files, media uploads, or
   generated static files. The `.gitignore` covers the common cases.
5. Update documentation and the CHANGELOG when your change affects users or
   setup steps.
6. Open a pull request describing what changed and why, and link any related
   issue.

## Reporting bugs

Use GitHub Issues for bugs and feature requests. Include steps to reproduce,
what you expected, what happened instead, and your environment (browser,
Python version) where relevant.

For security vulnerabilities, do not open a public issue. Follow the
process in [SECURITY.md](SECURITY.md) instead.

## Questions

For general questions about the project, open a GitHub issue or contact the
maintainer at foreignhireai@gmail.com.
