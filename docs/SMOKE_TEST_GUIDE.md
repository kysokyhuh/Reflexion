# Reflexion V1 Smoke Test Guide

This guide walks you through verifying the complete v1 loop: Daily reflections → Weekly summaries → History browsing.

## Prerequisites

✅ **Already done:**

- `.env` file exists with `OPENAI_API_KEY` configured
- `requirements.txt` includes `openai>=1.14.0`
- `llm_client.py` is fully implemented
- `main.py` has all routes wired up
- `summarizer.py` has stub fallback
- All templates extend `base.html` with active page navigation
- Database models are defined in `models.py`

## Step 1: Start the Server

```bash
cd /Users/jasperadrada/code/reflexion
uvicorn main:app --reload
```

You should see output like:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Using OPENAI_API_KEY prefix (llm_client): sk-proj-...
```

Keep this terminal open. The `--reload` flag will auto-restart when you change files.

---

## Step 2: Smoke Test the Daily Reflection Form

### 2.1 Fill in Today's Reflection

1. Open browser: `http://127.0.0.1:8000/today`

   - You should see the Today page with 4 textarea fields:
     1. "What did you work on today?"
     2. "What went well?"
     3. "What felt hard or draining?"
     4. "What's one tiny experiment for tomorrow?"

2. Fill in all four fields with some test data:

   ```
   Q1: Implemented the weekly summary feature and refactored templates
   Q2: Got the whole v1 loop working end-to-end, database is solid
   Q3: Spent too long debugging template whitespace issues
   Q4: Tomorrow I'll add proper CSS styling to make it look like a real app
   ```

3. Click **"Save reflection"**

4. **Verify:** After submission, the page should:
   - Reload (or stay on `/today`)
   - Show the "Reflection saved. Nice work showing up today." message (flash)
   - Display your entered text still in the textareas (prefilled)

✅ **This confirms:**

- Form submission works
- Database insert/update works
- Page reload preserves data

---

## Step 3: Check Daily History

1. Open: `http://127.0.0.1:8000/history/days`

   - You should see a list of dates
   - Today's date should be listed (e.g., `2025-12-09 – Implemented the weekly...`)

2. Click on today's date

   - You should see the detail view (`/history/days/2025-12-09`)
   - All four answers should display

3. Click "← Back to all days"
   - Returns to the history list

✅ **This confirms:**

- Daily reflection listing works
- Individual reflection detail view works
- Database queries work

---

## Step 4: Verify Weekly Review Page Structure

1. Open: `http://127.0.0.1:8000/weekly`
   - You should see:
     - Week start/end dates (e.g., "Week of 2025-12-08 – 2025-12-14")
     - Your reflection listed under "Daily reflections in this week"
     - A button that says **"Generate weekly summary"** (since no summary exists yet)

✅ **This confirms:**

- Weekly page queries the week bounds correctly
- Reflections for the week are fetched
- UI shows "Generate" button when no summary exists

---

## Step 5: Generate Summary (Stub Fallback Test)

### 5.1 Generate Without API Key (Stub Fallback)

If you want to test the stub summarizer first (to ensure fallback works):

1. **Temporarily disable the API key** by commenting out the line in `.env`:

   ```env
   # OPENAI_API_KEY=sk-...
   REFLEXION_MODEL=gpt-4o-mini
   ```

2. **Restart uvicorn** (`Ctrl+C` and re-run `uvicorn main:app --reload`)

   - You should see: `WARNING: OPENAI_API_KEY is not set – LLM summaries will fall back to the stub.`

3. Go to `/weekly` and click **"Generate weekly summary"**

4. **Verify:**
   - You're redirected back to `/weekly`
   - You see a yellow "Heads up: this summary was generated using the fallback" banner
   - Below that is a summary with sections like "## Highlights", "## Challenges", etc.
   - The summary textarea is now visible with the generated text

✅ **This confirms:**

- Fallback to stub summarizer works
- Summary is stored in the database
- Redirect + query params work

5. **Re-enable the API key** in `.env`:
   ```env
   OPENAI_API_KEY=sk-...
   ```

---

## Step 6: Generate Summary (Real AI)

### 6.1 Generate with OpenAI API

1. **Restart uvicorn** again so `.env` is reloaded:

   ```bash
   Ctrl+C
   uvicorn main:app --reload
   ```

   - You should see: `Using OPENAI_API_KEY prefix (llm_client): sk-proj-...`
   - And: `Using model: gpt-4o-mini`

2. Go to `/weekly`

3. Click **"Regenerate summary"** (since we already have a stub one)

   - You might see the server console log:
     ```
     [llm_client] Calling OpenAI for weekly summary (2025-12-08 → 2025-12-14)...
     [llm_client] LLM summary generated successfully.
     ```

4. **Verify:**
   - Page redirects back to `/weekly`
   - The yellow "Heads up" banner is **gone** (no stub was used)
   - The summary is now longer, more narrative, and AI-generated
   - Generation timestamp is shown: "Generated at 2025-12-09 12:34 (UTC)"

✅ **This confirms:**

- OpenAI API call works
- LLM response is correctly parsed and stored
- Fallback warning only shows when stub is used

---

## Step 7: Edit and Save Summary

1. On `/weekly`, with your generated summary visible:

   - You should see a textarea with the markdown summary
   - Below it is a **"Save edits"** button

2. **Edit the summary:**

   - Change a word or add a bullet point
   - Click "Save edits"

3. **Verify:**
   - Page redirects back to `/weekly`
   - Green message appears: **"Summary saved."**
   - Your edited text is still there (not overwritten by LLM)

✅ **This confirms:**

- `/weekly/update` route works
- Database update works
- Query param `?saved=1` triggers the success message

---

## Step 8: Check Weekly History

1. Open: `http://127.0.0.1:8000/history/weeks`

   - You should see a list of weeks with summaries
   - This week should be listed (e.g., "2025-12-08 → 2025-12-14")

2. Click on the week
   - Returns to `/weekly` for that week

✅ **This confirms:**

- Weekly history listing works
- Navigation between weeks works

---

## Step 9: Verify Navigation

1. Check that the navbar at the top works:

   - **Today** → Takes you to `/today`
   - **Weekly Review** → Takes you to `/weekly`
   - **Daily History** → Takes you to `/history/days`
   - **Weekly History** → Takes you to `/history/weeks`
   - **About** → Takes you to `/about` (basic info page)

2. Check that active page highlighting works:
   - When on `/today`, the "Today" link should be bold/highlighted
   - When on `/weekly`, the "Weekly Review" link should be highlighted
   - Etc.

✅ **This confirms:**

- Navigation is wired correctly
- Active page highlighting works

---

## Step 10: Test Multiple Days (Optional)

If you want a more realistic weekly summary, add reflections for a few more days:

1. Go to `/today`
2. Change the date in your URL bar to yesterday (manually edit):
   - This won't work because the app uses `dt.date.today()` in most routes
   - **Instead:** Use the database directly or modify the route temporarily to test

Or, just add today + 1 day manually:

1. Go to `/today`
2. Fill in reflection for today
3. Stop uvicorn (`Ctrl+C`)
4. Open a Python REPL:

   ```python
   import datetime as dt
   from database import create_db_and_tables, get_session
   from models import DailyReflection
   from sqlmodel import Session, insert

   # Manually add a reflection for yesterday
   # (This is just for testing; in production, users add one per day)
   ```

Or simpler: just test with the one reflection you have. The stub and AI both work fine with 1 reflection.

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'openai'"

**Solution:**

```bash
pip install "openai>=1.14.0"
```

### Issue: OpenAI API error (401, 429, etc.)

**Solution:**

- Check `.env` has valid `OPENAI_API_KEY`
- Check key hasn't expired or hit rate limit
- The app will automatically fall back to stub summarizer on any error

### Issue: Database is empty / no reflections showing

**Solution:**

```bash
# Recreate database
rm reflexion.db
python create_db.py
# Then fill in a reflection on /today
```

### Issue: Template not updating after edits

**Solution:**

- The `--reload` flag should auto-restart
- If not, stop uvicorn (`Ctrl+C`) and restart it

---

## Success Criteria ✅

You've successfully completed the v1 smoke test if:

1. ✅ Fill in `/today` form, submit, and data persists
2. ✅ `/history/days` lists your reflections
3. ✅ `/history/days/{date}` shows detail view
4. ✅ `/weekly` shows this week's reflections
5. ✅ Click "Generate" and see a summary (AI or stub)
6. ✅ Edit summary and click "Save edits" → see "Summary saved."
7. ✅ `/history/weeks` lists weeks with summaries
8. ✅ Navbar highlights the current page
9. ✅ No errors in the server console

---

## Next Steps

After the smoke test passes:

1. **Light CSS styling** – Make the app look polished (optional but nice)
2. **Previous/next week navigation** – Jump between weeks easily
3. **Mobile responsiveness** – Nice-to-have
4. **Deploy** – Put it on a real server or share locally

The core v1 loop is complete! 🎉
