# Notes App

A simple and elegant note-taking web application built with Flask and SQLite. This application allows users to create, read, update, and delete notes with user authentication and session management.

## Features

- User registration and authentication
- Create, read, update, and delete notes
- User profile management
- Admin panel for managing notes
- Session-based authentication with Flask-Login
- SQLite database with SQLAlchemy ORM
- Responsive web interface with Jinja2 templates
- Note validation (minimum title and content length)
- Failed login attempt tracking

## Technology Stack

- **Backend Framework**: Flask 3.1.2
- **Database**: SQLite3
- **ORM**: SQLAlchemy (Flask-SQLAlchemy 3.1.1)
- **Authentication**: Flask-Login
- **Template Engine**: Jinja2
- **Python Version**: 3.13

## Project Structure

```
notesApp/
├── app.py                  # Main application file and entry point
├── config.py               # Configuration settings
├── requirements.txt        # Project dependencies
├── notes.sqlite           # SQLite database file
├── models/
│   └── models.py          # Database models (User, Note)
├── routers/
│   ├── notes.py           # Note-related routes
│   └── users.py           # User-related routes
├── auth/
│   └── routes.py          # Authentication routes
└── templates/
    ├── base_template.html # Base template
    ├── index.html         # Landing page
    ├── home.html          # User home page
    ├── login.html         # Login page
    ├── register.html      # Registration page
    ├── profile.html       # User profile page
    ├── create-note.html   # Create note form
    ├── edit-note.html     # Edit note form
    ├── view-note.html     # View single note
    ├── notes.html         # List all notes
    ├── confirmation.html  # Action confirmation page
    └── delete_note_warning.html  # Delete confirmation
```

## Database Models

### User Model

Located in `models/models.py:24`

| Field          | Type         | Constraints                |
|----------------|--------------|----------------------------|
| user_id        | Integer      | Primary Key                |
| username       | String(50)   | Unique, Not Null           |
| email          | String(120)  | Unique, Not Null           |
| phone_number   | String(20)   | Unique, Nullable           |
| password_hash  | String(128)  | Not Null                   |
| is_admin       | Boolean      | Default: False, Not Null   |
| created_at     | DateTime     | Default: UTC Now, Not Null |

### Note Model

Located in `models/models.py:10`

| Field       | Type         | Constraints                |
|-------------|--------------|----------------------------|
| note_id     | Integer      | Primary Key                |
| title       | String(100)  | Not Null                   |
| content     | Text         | Not Null                   |
| created_at  | DateTime     | Default: UTC Now, Not Null |

## Installation

### Prerequisites

- Python 3.13 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd notesApp
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv notes
   source notes/bin/activate  # On Linux/Mac
   # OR
   notes\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   If Flask-Login is not in requirements.txt, install it manually:
   ```bash
   pip install Flask-Login
   ```

4. **Configure the application**

   Edit `config.py:14` to set a secure secret key:
   ```python
   SECRET_KEY = "your_secure_random_secret_key_here"
   ```

5. **Initialize the database**
   ```bash
   python app.py
   ```

   The database will be automatically created at startup.

## Running the Application

### Development Mode

```bash
python app.py
```

The application will run on `http://localhost:5000` with debug mode enabled.

### Alternative Run Methods

```bash
# Using Flask CLI
flask run

# With custom host and port
flask run -h localhost -p 5000 --debugger
```

## API Routes

### Application Routes (app.py)

| Route      | Method | Description                  | Authentication |
|------------|--------|------------------------------|----------------|
| `/`        | GET    | Landing page                 | No             |
| `/home`    | GET    | User home with notes list    | Yes (Session)  |
| `/about`   | GET    | Application info (JSON)      | No             |
| `/login`   | GET    | Redirect to login page       | Yes            |
| `/time`    | GET    | Current server time (JSON)   | No             |

### Notes Blueprint (/notes)

Located in `routers/notes.py`

| Route                        | Method    | Description                    |
|------------------------------|-----------|--------------------------------|
| `/notes/homepage/<role>/<name>` | GET    | User homepage                  |
| `/notes/notes/<note_id>`     | GET       | Get note by ID (JSON)          |
| `/notes/confirmation`        | GET, POST | Confirmation page              |
| `/notes/view-note/<note_id>` | GET       | View single note               |
| `/notes/create-note`         | GET, POST | Create new note                |
| `/notes/edit-note/<note_id>` | GET, POST | Edit existing note             |
| `/notes/delete-note/<note_id>` | POST    | Delete note                    |
| `/notes/delete-note-warning/<note_id>` | GET, POST | Delete confirmation |

### Users Blueprint (/users)

Located in `routers/users.py`

| Route                      | Method    | Description                   |
|----------------------------|-----------|-------------------------------|
| `/users/home`              | GET       | User home page                |
| `/users/profile/<username>` | GET      | User profile page             |
| `/users/panel`             | GET, POST | Admin panel (authenticated)   |
| `/users/register`          | GET, POST | User registration             |
| `/users/login`             | GET, POST | User login                    |
| `/users/logout`            | GET       | User logout                   |

### Auth Blueprint (/auto)

Located in `auth/routes.py`

| Route         | Method    | Description                    |
|---------------|-----------|--------------------------------|
| `/auto/`      | GET, POST | Auto route                     |
| `/auto/login` | GET, POST | Redirect to user login         |

## Usage

### User Registration

1. Navigate to `/users/register`
2. Fill in the registration form:
   - Username (required)
   - Email (required)
   - Phone number (optional)
   - Password (required)
3. Submit to create a new account

### User Login

1. Navigate to `/users/login`
2. Enter username and password
3. Upon successful login:
   - Admin users: Redirected to `/users/panel`
   - Regular users: Redirected to `/users/profile/<username>`
4. Failed login attempts are tracked in the session

### Creating Notes

Located in `routers/notes.py:58`

1. Navigate to `/notes/create-note`
2. Enter note details:
   - **Title**: Minimum 10 characters (validated at `routers/notes.py:66`)
   - **Content**: Minimum 200 characters (validated at `routers/notes.py:71`)
3. Submit to save the note
4. Redirected to confirmation page

### Editing Notes

Located in `routers/notes.py:88`

1. Navigate to `/notes/edit-note/<note_id>`
2. Modify title and/or content
3. Submit to update the note
4. Redirected to confirmation page

### Deleting Notes

Located in `routers/notes.py:103`

1. Navigate to `/notes/delete-note-warning/<note_id>`
2. Confirm deletion
3. Note is permanently deleted
4. Redirected to home page

## Configuration

### Database Configuration (config.py)

```python
SQLALCHEMY_DATABASE_URI = f"sqlite:///{DB_FILE_PATH}"
SQLALCHEMY_TRACK_MODIFICATIONS = False
```

### Session Configuration

```python
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
PERMANENT_SESSION_LIFETIME = 86400  # 1 day in seconds
```

### File Upload Configuration

```python
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB limit
```

## Security Considerations

1. **Secret Key**: Change the default secret key in `config.py:14` to a secure random string
2. **Password Hashing**: Currently passwords are stored as plain text. Implement proper password hashing using `werkzeug.security` or `bcrypt`
3. **HTTPS**: Enable `SESSION_COOKIE_SECURE = True` when deploying with HTTPS
4. **SQL Injection**: Using SQLAlchemy ORM provides protection against SQL injection
5. **CSRF Protection**: Consider adding Flask-WTF for CSRF protection on forms

## Authentication Flow

Located in `routers/users.py:59`

1. User submits login credentials
2. Application queries database for user by username
3. Password is compared (plain text - should be hashed)
4. On success:
   - Flask-Login creates user session
   - Invalid attempt counter is reset
   - User redirected based on role
5. On failure:
   - Invalid attempt counter incremented
   - Error message displayed
   - User remains on login page

## Development

### Testing Configuration

A test configuration is available in `config.py:29`:

```python
class TestConfig:
    SQLALCHEMY_DATABASE_URI = "sqlite:///testnote.db"
    SECRET_KEY = "no_a_real_secret_just_4_test"
    TESTING = True
```

### Running Tests

```bash
python test_model.py
```

## Troubleshooting

### Database Issues

If you encounter database errors:

```bash
# Remove the existing database
rm notes.sqlite

# Restart the application to recreate the database
python app.py
```

### Import Errors

Ensure all dependencies are installed:

```bash
pip install -r requirements.txt
pip install Flask-Login
```

### Port Already in Use

If port 5000 is already in use:

```bash
flask run -p 5001
```

## Future Improvements

- Implement password hashing with bcrypt or werkzeug
- Add CSRF protection with Flask-WTF
- Implement note ownership (link notes to users)
- Add search functionality for notes
- Implement pagination for note lists
- Add rich text editor for note content
- Email verification for user registration
- Password reset functionality
- Export notes to PDF or Markdown
- Add tags and categories for notes
- Implement note sharing between users

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is open source and available for educational purposes.

## Contact

For questions or support, please open an issue in the repository.

## Acknowledgments

Built with Flask, SQLAlchemy, and Flask-Login.
