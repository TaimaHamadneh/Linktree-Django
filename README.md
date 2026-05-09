# Link Plant

Link Plant is a Django-based web application designed to manage and organize links effectively. This project is structured to follow Django's best practices and includes configurations for development and deployment.

## Project Structure

```
.gitignore          # Specifies files and directories to ignore in version control
db.sqlite3          # SQLite database file (ignored in version control)
manage.py           # Django's command-line utility
config/             # Django project configuration
link_plant/         # Main application for the project
env/                # Virtual environment (ignored in version control)
```

### Key Directories

- **config/**: Contains Django project settings, URLs, and WSGI/ASGI configurations.
- **link_plant/**: The main Django app, including models, views, templates, and migrations.
- **env/**: Virtual environment for managing dependencies.

## Prerequisites

- Python 3.12 or higher
- Django (installed via `pip`)
- Virtual environment (recommended)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/TaimaHamadneh/Linktree-Django 
   cd link
   ```

2. Set up a virtual environment:
   ```bash
   python -m venv env
   source env/Scripts/activate  # On Windows
   source env/bin/activate      # On macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

- Access the application at `http://127.0.0.1:8000/` in your browser.
- Use the Django admin interface at `http://127.0.0.1:8000/admin/` for managing data.
