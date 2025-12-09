"""
Reflexion - Entry point for the application
This file is used to start the FastAPI server with uvicorn.

Usage:
    python -m uvicorn main:app --port 8000
    or
    uvicorn main:app --port 8000
"""

from app.main import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
