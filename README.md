# Galgalo Godana — Portfolio and Task Management Workspace

A personal portfolio and authenticated workspace powered by FastAPI and PostgreSQL.

The application combines a public portfolio website with a private workspace where authenticated users can manage tasks, workspace entries, profile pictures, and gallery images.

## Features

### Public portfolio
- Public portfolio homepage.
- Static frontend built with HTML, CSS, and JavaScript.
- Portfolio assets served from the `frontend/` directory.

### Authentication and security
- User registration and login.
- JWT-based authentication.
- Password hashing.
- Protected user-specific resources.
- Input validation with Pydantic.

### Task management
- Create, retrieve, update, and delete tasks.
- Filter tasks by completion status and priority.
- Search tasks.
- Sort tasks by supported fields.
- Paginate task results.

### Personal workspace
- Create, list, retrieve, update, and delete workspace entries.
- Filter workspace entries by section.
- Upload, retrieve, and delete workspace images.
- Upload, retrieve, and delete profile pictures.

### Database and deployment
- PostgreSQL database.
- SQLAlchemy ORM.
- Alembic database migrations.
- Automated tests with pytest and HTTPX.
- Deployment on Vercel.

## Technology stack

| Area | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Authentication | JWT, Argon2 password hashing |
| Migrations | Alembic |
| Testing | pytest, HTTPX |
| Code quality | Ruff |
| Deployment | Vercel |
| Containerization | Docker, Docker Compose |

## Project structure

```text
taskapi/
├── frontend/             # Portfolio and workspace frontend
├── migrations/           # Alembic migration environment
│   └── versions/         # Database migration scripts
├── tests/                # Automated tests
├── auth.py               # Authentication logic
├── config.py             # Application configuration
├── database.py           # Database connection and sessions
├── main.py               # FastAPI application and routes
├── models.py             # SQLAlchemy database models
├── schemas.py            # Pydantic request/response schemas
├── security.py           # Password and security utilities
├── services.py           # Application business logic
├── alembic.ini           # Alembic configuration
├── docker-compose.yml    # API and PostgreSQL services
├── Dockerfile            # API container configuration
├── requirements.txt      # Application dependencies
├── requirements-dev.txt  # Development dependencies
├── pyproject.toml        # Python project configuration
├── uv.lock               # Locked dependency versions
└── vercel.json           # Vercel deployment configuration
```

## Requirements

For local development without Docker:

- Python 3.12 or later
- PostgreSQL
- Git

For containerized development:

- Docker
- Docker Compose

## Local development

### 1. Clone the repository

```bash
git clone https://github.com/galgalogodana885-star/galgalo-portfolio-workspace.git
cd galgalo-portfolio-workspace
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements-dev.txt
```

### 4. Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Set the following variables in `.env`:

```env
SECRET_KEY=your-random-secret-key
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/taskdb
```

Use your own PostgreSQL username, password, host, and database name.

Generate a secure secret key rather than using the example placeholder.

Never commit `.env` files, credentials, access tokens, or production database URLs.

### 5. Run database migrations

Make sure PostgreSQL is running and the configured database exists.

Apply all migrations:

```powershell
python -m alembic upgrade head
```

Check the current migration:

```powershell
python -m alembic current
```

### 6. Start the application

```powershell
python -m uvicorn main:app --reload
```

The application will be available at:

- Portfolio: http://127.0.0.1:8000/
- API documentation: http://127.0.0.1:8000/docs
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

## Docker development

Docker Compose starts the API and PostgreSQL services together.

1. Create `.env` from `.env.example`.
2. Add a PostgreSQL password to `.env`:

```env
POSTGRES_PASSWORD=your-local-database-password
```

3. Start the containers:

```powershell
docker compose up --build
```

4. Apply database migrations:

```powershell
docker compose exec api python -m alembic upgrade head
```

5. Open http://localhost:8000/.

Stop the containers:

```powershell
docker compose down
```

To remove the local database volume as well:

```powershell
docker compose down -v
```

**Warning:** Removing the volume permanently deletes the PostgreSQL data stored in that Docker volume.

## API endpoints

Protected endpoints require a valid bearer access token.

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users` | Register a user |
| POST | `/login` | Authenticate and obtain an access token |
| GET | `/users/me` | Get the authenticated user's information |

The login endpoint uses OAuth2 form data with `username` and `password` fields. The username field accepts the user's email address.

For protected requests, include:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Tasks

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/me/tasks` | Create a task |
| GET | `/users/me/tasks` | List tasks |
| GET | `/users/me/tasks/{task_id}` | Retrieve a task |
| PUT | `/users/me/tasks/{task_id}` | Replace/update a task |
| PATCH | `/users/me/tasks/{task_id}` | Partially update a task |
| DELETE | `/users/me/tasks/{task_id}` | Delete a task |

Task listing supports these query parameters:

| Parameter | Description |
|---|---|
| `page` | Page number |
| `limit` | Number of results per page |
| `completed` | Filter by completion status |
| `priority` | Filter by priority |
| `search` | Search tasks |
| `sort_by` | Sort by a supported field |
| `order` | Sort direction: ascending or descending |

Example:

```http
GET /users/me/tasks?priority=high&sort_by=due_date&order=asc&page=1&limit=10
```

### Workspace entries

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/me/workspace/entries` | Create an entry |
| GET | `/users/me/workspace/entries` | List entries |
| GET | `/users/me/workspace/entries/{entry_id}` | Retrieve an entry |
| PUT | `/users/me/workspace/entries/{entry_id}` | Update an entry |
| DELETE | `/users/me/workspace/entries/{entry_id}` | Delete an entry |

The list endpoint supports filtering by the `section` query parameter.

### Profile pictures

| Method | Endpoint | Description |
|---|---|---|
| PUT | `/users/me/profile-picture` | Upload or update profile picture |
| GET | `/users/me/profile-picture` | Retrieve profile picture |
| DELETE | `/users/me/profile-picture` | Delete profile picture |

### Workspace images

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/me/workspace/entries/{entry_id}/image` | Upload an entry image |
| GET | `/users/me/workspace/entries/{entry_id}/image` | Retrieve an entry image |
| DELETE | `/users/me/workspace/entries/{entry_id}/image` | Delete an entry image |

## Testing

Run the automated test suite:

```powershell
python -m pytest -q
```

Run tests with more detailed output:

```powershell
python -m pytest -v
```

Run Ruff checks:

```powershell
python -m ruff check .
```

## Database migrations

Create a new migration:

```powershell
python -m alembic revision --autogenerate -m "describe your change"
```

Review the generated migration before applying it.

Apply migrations:

```powershell
python -m alembic upgrade head
```

View migration history:

```powershell
python -m alembic history
```

Check the current database revision:

```powershell
python -m alembic current
```

Do not use `alembic stamp` as a substitute for applying migrations to a new database. Stamping is appropriate only when intentionally aligning an existing schema with a migration revision.

## Deployment on Vercel

The project is configured to deploy the FastAPI application through `vercel.json`, using `@vercel/python`.

### Required production environment variables

Configure these in Vercel Project Settings:

- `SECRET_KEY`: A securely generated secret used for signing access tokens.
- `DATABASE_URL`: A connection string for a reachable hosted PostgreSQL database.

Use a managed PostgreSQL provider with SSL enabled and appropriate backups.

### Deployment steps

1. Push the project to GitHub.
2. Import the repository into Vercel.
3. Configure the production environment variables.
4. Deploy the project.
5. Apply database migrations to the production database using a securely configured deployment environment.
6. Verify the deployment and API documentation.

Redeploy when deployment configuration or environment variables change.

Never commit production credentials or expose database connection strings.

## License

Add a license before redistributing this project. Unless a license is specified, all rights are reserved by the copyright holder.
