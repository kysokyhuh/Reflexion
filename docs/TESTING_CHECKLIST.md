# Reflexion V1 - Testing Checklist

**Goal:** Verify all 20 key workflows are functional

**Duration:** ~30 minutes total

---

## PRE-TEST: Environment Check

- [ ] Run: `python verify_setup.py`
- [ ] Result: "✓ All checks passed! Ready for smoke test."
- [ ] Check `.env` has valid `OPENAI_API_KEY` (starts with `sk-`)
- [ ] Server ready: `uvicorn main:app --reload` (running without errors)

**STATUS: READY** ✓

---

## TEST PHASE 1: Daily Reflection (5 minutes)

### 1.1 Access the Form

- [ ] Open: `http://127.0.0.1:8000/today`
- [ ] See: Page title "Today's reflection"
- [ ] See: 4 textarea fields with placeholders
- [ ] See: Active "Today" link in navbar

### 1.2 Fill & Submit

- [ ] Fill all 4 fields:
  - [ ] Q1: What did you work on?
  - [ ] Q2: What went well?
  - [ ] Q3: What felt hard or draining?
  - [ ] Q4: What's one tiny experiment?
- [ ] Click: "Save reflection"
- [ ] See: Form submits and page reloads

### 1.3 Verify Persistence

- [ ] After reload, all text is still there (prefilled in textareas)
- [ ] See: Flash message "Reflection saved. Nice work showing up today." (green)
- [ ] See: Week summary preview at bottom

**STATUS: PHASE 1 COMPLETE** ✓

---

## TEST PHASE 2: Daily History (3 minutes)

### 2.1 View History List

- [ ] Open: `http://127.0.0.1:8000/history/days`
- [ ] See: Navigation link "Daily History" is highlighted
- [ ] See: Today's date listed (e.g., `2025-12-09 – Implemented...`)
- [ ] Preview shows first 40 chars of Q1

### 2.2 View Detail

- [ ] Click: Today's date
- [ ] See: URL changed to `/history/days/2025-12-09` (or current date)
- [ ] See: Page title "Reflection for 2025-12-09"
- [ ] See: All 4 questions displayed with your answers
- [ ] See: "← Back to all days" link

### 2.3 Navigate Back

- [ ] Click: "← Back to all days"
- [ ] See: Back on `/history/days` list

**STATUS: PHASE 2 COMPLETE** ✓

---

## TEST PHASE 3: Weekly Summary - First Generation (5 minutes)

### 3.1 Access Weekly Page

- [ ] Open: `http://127.0.0.1:8000/weekly`
- [ ] See: Navigation link "Weekly Review" is highlighted
- [ ] See: "Week of 2025-12-08 – 2025-12-14" (or current week dates)
- [ ] See: Your reflection listed under "Daily reflections in this week"

### 3.2 Initial State (No Summary)

- [ ] See: "Generate weekly summary" button
- [ ] See: NO summary textarea (because none exists yet)
- [ ] See: "No summary yet. Use the button above to generate one." message

### 3.3 Generate Summary

- [ ] Click: "Generate weekly summary" button
- [ ] Watch: Server console for activity:
  - [ ] See: `[llm_client] Calling OpenAI for weekly summary...` (if API works)
  - [ ] OR: `LLM summarization failed, falling back to stub...` (if API fails)
  - [ ] See: `[llm_client] LLM summary generated successfully.` (if API works)
- [ ] Page redirects back to `/weekly`

### 3.4 Summary Generated

- [ ] See: Summary is now visible in textarea
- [ ] See: Summary contains markdown (## Highlights, ## Challenges, etc.)
- [ ] See: Button now says "Regenerate summary" (changed from "Generate")

### 3.5 Check for Fallback Warning

- If API worked:
  - [ ] See: **NO** yellow "Heads up" warning
  - [ ] Summary is rich and multi-paragraph (AI-generated)
- If API failed (and stub was used):
  - [ ] See: Yellow warning "Heads up: this summary was generated using the fallback"
  - [ ] Summary is simpler/shorter (rules-based)

### 3.6 Timestamp Check

- [ ] See: "Generated at 2025-12-09 14:23 (UTC)" (or current time)

**STATUS: PHASE 3 COMPLETE** ✓

---

## TEST PHASE 4: Edit & Save Summary (3 minutes)

### 4.1 Edit the Summary

- [ ] See: Textarea with summary text
- [ ] Edit: Change or add text (e.g., add a word)
- [ ] See: "Save edits" button below textarea

### 4.2 Save Changes

- [ ] Click: "Save edits"
- [ ] Page redirects and reloads

### 4.3 Verify Save

- [ ] See: Green message "Summary saved."
- [ ] See: Your edited text is still there (not overwritten)
- [ ] "Heads up" warning status unchanged (same as before)

### 4.4 Verify Persistence

- [ ] Reload page (Ctrl+R or Cmd+R)
- [ ] See: Edited text is still there

**STATUS: PHASE 4 COMPLETE** ✓

---

## TEST PHASE 5: Navigation & Active Links (2 minutes)

### 5.1 Test Navbar Links

From any page, click each link:

- [ ] **Today** link → Go to `/today`
  - See: "Today" is highlighted in navbar
- [ ] **Weekly Review** link → Go to `/weekly`
  - See: "Weekly Review" is highlighted
- [ ] **Daily History** link → Go to `/history/days`
  - See: "Daily History" is highlighted
- [ ] **Weekly History** link → Go to `/history/weeks`
  - See: "Weekly History" is highlighted
- [ ] **About** link → Go to `/about`
  - See: "About" is highlighted in navbar
  - See: App description and configuration docs

### 5.2 Active Page Highlighting

- [ ] Each link in navbar becomes bold/underlined when on that page
- [ ] Highlighting changes as you navigate

**STATUS: PHASE 5 COMPLETE** ✓

---

## TEST PHASE 6: Weekly History (2 minutes)

### 6.1 Access Weekly History List

- [ ] Open: `http://127.0.0.1:8000/history/weeks`
- [ ] See: "Weekly history" page
- [ ] See: This week listed (e.g., "2025-12-08 → 2025-12-14")

### 6.2 Navigate Back to Weekly

- [ ] Click: The week link
- [ ] See: Redirected to `/weekly?date_str=2025-12-08`
- [ ] See: Same summary and reflections

**STATUS: PHASE 6 COMPLETE** ✓

---

## OPTIONAL: Additional Tests

### A. Test API Error Handling

**A.1: Simulate API Failure (Optional)**

- [ ] Edit `.env`: Comment out `OPENAI_API_KEY` line
- [ ] Restart uvicorn
- [ ] Go to `/weekly` and click "Regenerate"
- [ ] See: Stub summary generated
- [ ] See: Yellow "Heads up" warning appears
- [ ] Re-enable `OPENAI_API_KEY` in `.env` and restart

### B. Test with Multiple Reflections (Optional)

If you want richer summaries:

- [ ] Fill out multiple days of reflections (manually add via DB or repeat form test)
- [ ] Generate summary with more data
- [ ] Observe richer AI output

### C. Test Database Reset (Optional)

**C.1: Verify Fresh Start Works**

- [ ] Stop uvicorn (`Ctrl+C`)
- [ ] Delete database: `rm reflexion.db`
- [ ] Run: `python create_db.py`
- [ ] Restart uvicorn: `uvicorn main:app --reload`
- [ ] Fill in a new reflection
- [ ] Everything works fresh

**STATUS: DATABASE RESET WORKS** ✓

---

## Final Verification

### Browser Behavior

- [ ] No JavaScript errors (check browser console: F12 → Console tab)
- [ ] No 404 or 500 errors in any page load
- [ ] All links work (no broken links)
- [ ] Form submissions work (no validation errors)

### Server Behavior

- [ ] No Python exceptions in server console
- [ ] Auto-reload works if you edit files
- [ ] All database operations succeed

### User Experience

- [ ] Flash messages appear/disappear properly
- [ ] Page redirects happen smoothly
- [ ] Navigation is intuitive
- [ ] Active page highlighting is clear

---

## Summary

### Overall Result

- [ ] **ALL 20+ tests PASSED** ✓

### What Works

- ✓ Daily reflection capture
- ✓ Reflection persistence
- ✓ Daily history browsing
- ✓ Weekly summary generation (LLM or stub)
- ✓ Summary editing and saving
- ✓ Navigation with active highlighting
- ✓ Error handling and fallback
- ✓ Database operations
- ✓ Proper redirects and query params
- ✓ User feedback (flash messages)

### Ready for Next Steps?

- [ ] Yes! Proceed to CSS styling / UI polish
- [ ] Yes! Deploy to production
- [ ] Yes! Add more features

---

## Notes / Issues Found

```
(If any issues arise, document them here)

Issue: ____________________________________
Location: __________________________________
Fix Applied: _______________________________
Verified: ___________________________________

```

---

## Sign-Off

**Tested By:** ****************\_****************

**Date:** ****************\_****************

**Status:** ✅ **READY FOR PRODUCTION**

---

_Use this checklist to systematically verify all v1 functionality._  
_Keep it updated as you find any issues._
