# alquran-app

Behold My Awesome Project!

[![Built with Cookiecutter Django](https://img.shields.io/badge/built%20with-Cookiecutter%20Django-ff69b4.svg?logo=cookiecutter)](https://github.com/cookiecutter/cookiecutter-django/)
[![Black code style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/ambv/black)

License: MIT

## Settings

Moved to [settings](http://cookiecutter-django.readthedocs.io/en/latest/settings.html).

## Basic Commands

### Setting Up Your Users

-   To create a **normal user account**, just go to Sign Up and fill out the form. Once you submit it, you'll see a "Verify Your E-mail Address" page. Go to your console to see a simulated email verification message. Copy the link into your browser. Now the user's email should be verified and ready to go.

-   To create a **superuser account**, use this command:

        $ python manage.py createsuperuser

For convenience, you can keep your normal user logged in on Chrome and your superuser logged in on Firefox (or similar), so that you can see how the site behaves for both kinds of users.

### Type checks

Running type checks with mypy:

    $ mypy alquran_app

### Test coverage

To run the tests, check your test coverage, and generate an HTML coverage report:

    $ coverage run -m pytest
    $ coverage html
    $ open htmlcov/index.html

#### Running tests with pytest

    $ pytest

### Live reloading and Sass CSS compilation

Moved to [Live reloading and SASS compilation](https://cookiecutter-django.readthedocs.io/en/latest/developing-locally.html#sass-compilation-live-reloading).

## Data Management

This project includes management commands for populating and importing Al-Quran data:

### Quick Start

```bash
# 1. Create all 114 Surahs
python manage.py populate_quran_data --surahs-only

# 2. Import verses from Excel
python manage.py import_excel_verses

# 3. (Optional) Create sample bookmarks
python manage.py populate_quran_data --bookmarks
```

### Available Commands

- **`populate_quran_data`** - Creates Surahs and sample verses
- **`import_excel_verses`** - Imports complete verses data from Excel file with theme system

For detailed documentation, see [DATA_MANAGEMENT.md](DATA_MANAGEMENT.md).

## Deployment

The following details how to deploy this application.
