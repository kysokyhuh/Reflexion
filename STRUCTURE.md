# Project Structure Guide

## Organized Folder Structure

```
reflexion/
├── app/                          # Application Code Package
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # FastAPI app & 11 routes
│   ├── models.py                # SQLModel database models
│   ├── schemas.py               # Pydantic data validation
│   ├── database.py              # Database initialization & session
│   ├── utils.py                 # Helper functions
│   ├── llm_client.py            # OpenAI API integration
│   └── summarizer.py            # Rules-based fallback summarizer
│
├── config/                       # Configuration & Dependencies
│   ├── .env                     # Environment variables (API keys)
│   ├── .env.example             # Example environment template
│   └── requirements.txt         # Python package dependencies
│
├── docs/                         # Documentation (14 guides)
│   ├── FINAL_STATUS.md          # Current status & how to use ⭐
│   ├── PROJECT_OVERVIEW.md      # Complete feature list
│   ├── START_HERE.md            # Guided setup
│   ├── QUICK_START.md           # 5-minute quick start
│   ├── STATUS.md                # Architecture & design
│   ├── SMOKE_TEST_GUIDE.md      # Verification tests
│   ├── TESTING_README.md        # Testing methodology
│   ├── TESTING_CHECKLIST.md     # QA checklist
│   ├── IMPLEMENTATION_COMPLETE.md # Implementation details
│   ├── COMPLETION_SUMMARY.md    # Executive summary
│   ├── DOCS_GUIDE.md            # Documentation navigation
│   ├── README_FINAL.md          # Final summary
│   ├── DOCUMENTATION_INDEX.md   # Complete index
│   └── README.md                # Project intro
│
├── scripts/                      # Utility Scripts
│   ├── create_db.py             # Initialize database
│   ├── test_db.py               # Verify database
│   └── verify_setup.py          # Check environment
│
├── static/                       # Frontend Static Assets
│   └── css/
│       └── styles.css           # Dark-mode professional styling (350+ lines)
│
├── templates/                    # HTML Templates (Jinja2)
│   ├── base.html                # Master layout + navbar
│   ├── today.html               # Daily reflection form
│   ├── weekly_review.html       # Summary editor
│   ├── history_days.html        # Browse daily reflections
│   ├── history_weeks.html       # Browse weekly summaries
│   ├── day_detail.html          # Single day detail view
│   └── about.html               # About page
│
├── main.py                       # Entry point for uvicorn
├── reflexion.db                 # SQLite database
├── server.log                   # Server logs
│
├── .git/                        # Git repository
├── .gitignore                   # Git ignore rules
├── .venv/                       # Python virtual environment
│
└── __pycache__/                 # Python cache (ignored)
```

## Directory Purposes

### `/app` - Application Code

Contains all the FastAPI application code organized logically:

- **main.py** - FastAPI routes and main application
- **models.py** - SQLModel ORM models for database
- **schemas.py** - Pydantic validators for request/response data
- **database.py** - Database setup and session management
- **llm_client.py** - OpenAI API integration
- **summarizer.py** - Fallback summarizer
- **utils.py** - Utility functions

### `/config` - Configuration

- **.env** - Sensitive configuration (API keys)
- **requirements.txt** - Python dependencies list
- **.env.example** - Template for environment setup

### `/docs` - Documentation

14 comprehensive markdown guides for users, developers, DevOps, and QA teams.

### `/scripts` - Utility Scripts

One-off scripts for database initialization and verification.

### `/static` - Frontend Assets

CSS, images, and other static files served to clients.

### `/templates` - HTML Templates

Jinja2 templates for all pages, extending from base.html.

## Running the Application

### From New Location

```bash
cd /Users/jasperadrada/code/reflexion

# Option 1: Using uvicorn directly
python -m uvicorn main:app --port 8000

# Option 2: Using the entry point
python main.py

# Option 3: With reload (development)
python -m uvicorn main:app --reload --port 8000
```

## File Locations for Configuration

The application now looks for configuration files in:

- `.env` → `config/.env`
- Templates → `templates/` (relative to root)
- Static files → `static/` (relative to root)

The `main.py` entry point automatically handles path resolution.

## Import Paths in `/app`

Files in `/app` use relative imports:

```python
from .models import DailyReflection
from .database import get_session
from .llm_client import generate_weekly_summary_llm
```

## Benefits of This Structure

✅ **Clear Separation** - Code, config, docs, and assets separated  
✅ **Scalability** - Easy to add new modules under `/app`  
✅ **Maintainability** - Related files grouped together  
✅ **Professional** - Industry-standard Python project layout  
✅ **Documentation** - Guides organized in `/docs`  
✅ **Scripts** - Utilities isolated in `/scripts`  
✅ **Configuration** - All config in one place

## Quick Reference

| Need                | Location                  |
| ------------------- | ------------------------- |
| Add Python code     | `/app/`                   |
| Add HTML template   | `/templates/`             |
| Add CSS             | `/static/css/`            |
| Add documentation   | `/docs/`                  |
| Manage dependencies | `config/requirements.txt` |
| API keys            | `config/.env`             |
| Database            | `reflexion.db`            |
| Run scripts         | `/scripts/`               |

## Next Steps

1. Start the server: `python -m uvicorn main:app --port 8000`
2. Application available at: http://127.0.0.1:8000/today
3. Read documentation in `/docs` for detailed information

---

**Structure organized on:** December 9, 2025  
**Status:** ✅ Production Ready
