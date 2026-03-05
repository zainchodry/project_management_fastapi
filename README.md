# Project Management FastAPI

A FastAPI-based project management application that allows users to create and manage projects, assign tasks, track progress, and collaborate through comments.

## Features

- **User Management**: Register, login, and manage user profiles with JWT authentication.
- **Project Management**: Create, update, and delete projects with member assignments.
- **Task Management**: Create tasks within projects, assign to users, and track status.
- **Comments**: Add comments to tasks for collaboration.
- **Activity Logging**: Log activities for auditing and tracking changes.
- **RESTful API**: Fully documented API with automatic Swagger UI.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite (configurable via environment)
- **Authentication**: JWT tokens
- **ORM**: SQLAlchemy
- **Validation**: Pydantic

## Setup Instructions

1. **Clone the Repository**:

   ```bash
   git clone <repository-url>
   cd project_management_fastapi
   ```

2. **Create Virtual Environment**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

   _Note: If `requirements.txt` doesn't exist, install core packages manually:_

   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic pydantic-settings python-jose[cryptography] passlib[bcrypt]
   ```

4. **Environment Configuration**:
   - Copy `.env.example` to `.env` (if available) or create a `.env` file in the root directory.
   - Set the following variables:
     ```
     SQLALCHEMY_DATABASE_URI=sqlite:///project.db
     SECRET_KEY=your-secret-key-here
     ALGORITHM=HS256
     ACCESS_TOKEN_EXPIRE_MINUTES=1440
     ```

5. **Run Database Migrations** (if using Alembic or similar):
   - Initialize and run migrations if applicable.

6. **Start the Server**:

   ```bash
   uvicorn app.main:app --reload
   ```

7. **Access the Application**:
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs (Swagger UI)
   - Alternative Docs: http://localhost:8000/redoc

## API Endpoints

- **Authentication**: `/auth/login`, `/auth/register`
- **Users**: `/users/`
- **Projects**: `/projects/`
- **Tasks**: `/tasks/`
- **Comments**: `/comments/`

Refer to the Swagger documentation for detailed endpoint information.

## Project Structure

```
app/
├── config.py          # Application configuration
├── database.py        # Database setup
├── main.py            # FastAPI app instance
├── models/            # SQLAlchemy models
├── routes/            # API route handlers
├── schemas/           # Pydantic schemas
└── utils/             # Utility functions (JWT, etc.)
```

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes and add tests.
4. Submit a pull request.

## License

This project is licensed under the MIT License.
