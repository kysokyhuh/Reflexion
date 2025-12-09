# Reflexion V1 Quick Start

## All Systems Go! ✓

Your Reflexion v1 app is fully configured and ready for testing.

### Verification Results

- ✓ All dependencies installed (FastAPI, SQLModel, OpenAI, python-dotenv)
- ✓ All core files present (main.py, models.py, llm_client.py, etc.)
- ✓ All templates created and extending base.html
- ✓ .env configured with OPENAI_API_KEY
- ✓ Database models defined
- ✓ Routes wired up

---

## Start the App

```bash
cd /Users/jasperadrada/code/reflexion
uvicorn main:app --reload
```

**Expected output:**

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Using OPENAI_API_KEY prefix (llm_client): sk-proj-...
```

Then open your browser:
👉 **http://127.0.0.1:8000/today**

---

## Test Checklist

Follow these steps in order (detailed guide in `SMOKE_TEST_GUIDE.md`):

### Phase 1: Daily Reflection (5 min)

1. [ ] Fill in the 4 questions on `/today`
2. [ ] Click "Save reflection"
3. [ ] Verify the form data persists after reload

### Phase 2: History (3 min)

4. [ ] Visit `/history/days` → See today's entry
5. [ ] Click the date → See detail view
6. [ ] Navigate back

### Phase 3: Weekly Summary - Stub (5 min)

7. [ ] Visit `/weekly` → See reflection listed
8. [ ] Click "Generate weekly summary"
9. [ ] See stub summary (rules-based, no AI)
10. [ ] Verify "Heads up" warning appears (fallback used)

### Phase 4: Weekly Summary - Real AI (5 min)

11. [ ] Regenerate the summary
12. [ ] See AI-generated version (richer, longer)
13. [ ] Verify "Heads up" warning is GONE
14. [ ] Edit the text and click "Save edits"
15. [ ] See green "Summary saved." message

### Phase 5: Navigation (2 min)

16. [ ] Check that navbar links work (Today, Weekly, History)
17. [ ] Verify active page highlighting works
18. [ ] Visit `/about` page

### Phase 6: Weekly History (2 min)

19. [ ] Visit `/history/weeks` → See this week listed
20. [ ] Click the week → Go back to `/weekly`

---

## Expected Behavior

### Successful AI Summary Generation

- Server logs show: `[llm_client] Calling OpenAI...` + `[llm_client] LLM summary generated successfully.`
- Page shows rich markdown with multiple sections
- NO yellow "Heads up" warning

### Successful Stub Fallback

- If API key is invalid or network fails, server logs: `LLM summarization failed, falling back to stub`
- Page shows yellow warning: "Heads up: this summary was generated using the fallback"
- Summary still appears (rules-based version)

### Database Persistence

- Reflections survive page reloads
- Summaries are saved and can be edited
- History pages show all entries

---

## Troubleshooting

### Server won't start

```bash
# Make sure you're in the right directory
cd /Users/jasperadrada/code/reflexion

# Check dependencies are installed
pip install -r requirements.txt

# Check port 8000 is free
lsof -i :8000  # If busy, kill with: kill -9 <PID>

# Restart
uvicorn main:app --reload
```

### OpenAI API errors

- Check `.env` has a valid `OPENAI_API_KEY`
- Check you haven't hit rate limits or exhausted credits
- App will automatically fall back to stub summarizer on any error

### Database errors

```bash
# Reset database if corrupted
rm reflexion.db
python create_db.py

# Then fill in a reflection on /today
```

### Templates not updating

- The `--reload` flag auto-restarts on file changes
- If it doesn't work, stop (`Ctrl+C`) and manually restart

---

## Success = Green Light 🟢

When you've completed all 20 checklist items, your v1 loop is **complete and working**!

**Your app can now:**

- ✓ Capture daily reflections (4 questions)
- ✓ Store them in a database
- ✓ Generate weekly summaries with AI (or fallback to rules-based)
- ✓ Let users edit and save summaries
- ✓ Show history of daily and weekly entries
- ✓ Navigate between views with active page highlighting

---

## Next Steps (After Smoke Test)

1. **CSS Styling** – Make it look polished (optional)
2. **Mobile Responsiveness** – Nice-to-have
3. **Previous/Next Week Nav** – Quick win for UX
4. **Deploy** – Share with others or deploy to a server

---

## Questions?

Refer to:

- `SMOKE_TEST_GUIDE.md` for detailed step-by-step instructions
- `verify_setup.py` to re-check the environment
- Code comments in `main.py` for route details
