#!/usr/bin/env python3
"""
Quick verification script to ensure all v1 components are in place.
Run this before starting the smoke test.

Usage:
    python verify_setup.py
"""

import os
import sys
from pathlib import Path

def check_file_exists(path: str, description: str) -> bool:
    """Check if a file exists and print status."""
    exists = Path(path).exists()
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {path}")
    return exists

def check_file_contains(path: str, text: str, description: str) -> bool:
    """Check if a file contains specific text."""
    if not Path(path).exists():
        print(f"✗ {description}: File not found")
        return False
    
    with open(path, 'r') as f:
        content = f.read()
        found = text in content
    
    status = "✓" if found else "✗"
    print(f"{status} {description}")
    return found

def main():
    print("=" * 60)
    print("Reflexion V1 Setup Verification")
    print("=" * 60)
    print()
    
    all_good = True
    
    # Check Python environment
    print("Python & Environment:")
    print(f"✓ Python {sys.version.split()[0]}")
    print()
    
    # Check dependencies
    print("Dependencies:")
    try:
        import fastapi
        print(f"✓ FastAPI {fastapi.__version__}")
    except ImportError:
        print("✗ FastAPI not installed")
        all_good = False
    
    try:
        import sqlmodel
        print(f"✓ SQLModel installed")
    except ImportError:
        print("✗ SQLModel not installed")
        all_good = False
    
    try:
        import openai
        print(f"✓ OpenAI {openai.__version__}")
    except ImportError:
        print("✗ OpenAI not installed (run: pip install openai>=1.14.0)")
        all_good = False
    
    try:
        import dotenv
        print(f"✓ python-dotenv installed")
    except ImportError:
        print("✗ python-dotenv not installed")
        all_good = False
    
    print()
    
    # Check core files
    print("Core Files:")
    all_good &= check_file_exists("main.py", "main.py")
    all_good &= check_file_exists("database.py", "database.py")
    all_good &= check_file_exists("models.py", "models.py")
    all_good &= check_file_exists("llm_client.py", "llm_client.py")
    all_good &= check_file_exists("summarizer.py", "summarizer.py")
    all_good &= check_file_exists("utils.py", "utils.py")
    print()
    
    # Check templates
    print("Templates:")
    all_good &= check_file_exists("templates/base.html", "base.html")
    all_good &= check_file_exists("templates/today.html", "today.html")
    all_good &= check_file_exists("templates/weekly_review.html", "weekly_review.html")
    all_good &= check_file_exists("templates/history_days.html", "history_days.html")
    all_good &= check_file_exists("templates/history_weeks.html", "history_weeks.html")
    all_good &= check_file_exists("templates/about.html", "about.html")
    print()
    
    # Check configuration
    print("Configuration:")
    all_good &= check_file_exists(".env", ".env file with API key")
    all_good &= check_file_exists(".env.example", ".env.example template")
    all_good &= check_file_exists("requirements.txt", "requirements.txt")
    print()
    
    # Check key implementations
    print("Key Implementations:")
    all_good &= check_file_contains("main.py", "def generate_weekly_summary", "POST /weekly/generate route")
    all_good &= check_file_contains("main.py", "def update_weekly_summary", "POST /weekly/update route")
    all_good &= check_file_contains("llm_client.py", "def generate_weekly_summary_llm", "LLM summarizer function")
    all_good &= check_file_contains("summarizer.py", "def build_stub_weekly_summary", "Stub summarizer function")
    all_good &= check_file_contains("templates/base.html", "{% if active_page", "Active page highlighting in base.html")
    print()
    
    # Check .env setup
    print(".env Configuration:")
    if Path(".env").exists():
        with open(".env", 'r') as f:
            env_content = f.read()
            if "OPENAI_API_KEY" in env_content:
                if "sk-" in env_content:
                    print("✓ OPENAI_API_KEY is set")
                else:
                    print("✗ OPENAI_API_KEY placeholder (needs real key)")
                    all_good = False
            else:
                print("✗ OPENAI_API_KEY not found in .env")
                all_good = False
    print()
    
    # Final status
    print("=" * 60)
    if all_good:
        print("✓ All checks passed! Ready for smoke test.")
        print()
        print("Next steps:")
        print("1. Start the server: uvicorn main:app --reload")
        print("2. Open browser: http://127.0.0.1:8000/today")
        print("3. Follow SMOKE_TEST_GUIDE.md for detailed testing steps")
        return 0
    else:
        print("✗ Some checks failed. Fix issues above before starting smoke test.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
