# djangodrive

Self-hosted photo storage and gallery app built with **Django** and **Django REST Framework**, featuring authentication, albums, and media management.

## Requirements

- Python 3
- Django
- Django REST Framework

## Installation

Clone the repository:

```bash
git clone https://github.com/OCOYE/djangodrive.git
cd djangodrive
```

Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install django djangorestframework
```

Run migrations and start the server:

```bash
python manage.py migrate
python manage.py runserver
```

## License

This project is released into the public domain under the [Unlicense](LICENSE).
