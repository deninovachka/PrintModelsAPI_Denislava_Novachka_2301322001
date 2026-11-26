
# PrintModelsAPI

## Overview

PrintModelsAPI is a REST API application developed with FastAPI for managing 3D printing models, designers, categories and materials. The application provides CRUD operations, data validation, filtering and material quantity calculations for printing models.

## Technologies

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Alembic

## Features

- CRUD operations for Designers
- CRUD operations for Print Models
- CRUD operations for Categories
- CRUD operations for Materials
- Assign materials to print models
- Calculate material quantities for requested copies
- Filter print models by title, category and print time
- Data validation
- Duplicate data prevention
- Database migrations using Alembic
- API documentation through Swagger UI

## Project Structure

```text
PrintModelsAPI/
├── app/
│   ├── routers/
│   │   ├── categories.py
│   │   ├── designers.py
│   │   ├── materials.py
│   │   └── print_models.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── alembic/
│   └── versions/
├── migrations/
├── alembic.ini
├── requirements.txt
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/deninovachka/PrintModelsAPI_Denislava_Novachka_2301322001.git
```

2. Navigate to the project directory:

```bash
cd PrintModelsAPI
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Database Migrations

The project uses Alembic to manage database migrations.

To apply the migrations:

```bash
alembic upgrade head
```

## Running the Application

Start the application using:

```bash
uvicorn app.main:app --reload
```

The application will be available at:

http://127.0.0.1:8000

## API Documentation

Interactive API documentation is available through Swagger UI:

http://127.0.0.1:8000/docs

Alternative API documentation:

http://127.0.0.1:8000/redoc

## Database

The application uses SQLite as its database and SQLAlchemy for database operations.

Alembic is used to manage database schema changes and migrations.

## Author

Developed as a university project.
