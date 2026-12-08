# Todo List

Django web application for managing tasks and tags with CRUD functionality and Bootstrap 4 UI.

## Features

- Models `Task` (`content`, `created_at`, `deadline`, `is_done`, `tags`) and `Tag` (`name`) with a many-to-many relationship.
- Home page (`127.0.0.1:8000/`) with a persistent sidebar (`Home` and `Tags`), task list ordered from not done to done and newest to oldest, task details, pagination, `Add task` button, `Update` / `Delete` links, and `Complete` / `Undo` status toggle button redirecting back to the home page.
- Tags page (`127.0.0.1:8000/tags/`) with a table of tag names, pagination, `Update` and `Delete` links, and `Add tag` button.
- Create, update, and delete views/pages for both tasks and tags.

## Environment Variables

The project reads configuration from environment variables (and loads `.env` from the project root if present):

- `DJANGO_SECRET_KEY` — secret key used by Django for cryptographic signing (generate a unique random value for your environment).
- `DJANGO_DEBUG` — enables or disables debug mode (`True` for local development so `runserver` serves static files and shows detailed error pages; `False` for production).
- `DJANGO_ALLOWED_HOSTS` — comma-separated list of allowed hostnames (for example, `localhost,127.0.0.1`).

## Setup and Run

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
