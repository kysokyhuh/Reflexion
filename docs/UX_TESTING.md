# UX Improvements Testing Checklist

## Pre-Flight Checks

```bash
# 1. Verify no syntax errors in templates
cd /Users/jasperadrada/code/reflexion

# 2. Start the server
python -m uvicorn app.main:app --port 8000
```

Expected output: `Uvicorn running on http://127.0.0.1:8000`

## Page-by-Page Testing

### 1. Today Page (`/today`)

**First Visit (No Reflection):**

- [ ] See intro text: "Reflexion helps you do a quick 2-minute check-in..."
- [ ] See first-time guidance: "This is your first check-in..."
- [ ] Do NOT see "Done for today" banner
- [ ] See "Today" section with Q1, Q2
- [ ] See "Tomorrow" section with Q3, Q4
- [ ] See micro-guidance under each textarea
  - Q1: "A couple of bullets or one short sentence is enough."
  - Q2: "Think of any small win, not just big milestones."
  - Q3: "Be honest with yourself – this is just for you."
  - Q4: "Be honest with yourself – this is just for you."
- [ ] Form submits without errors

**After Submission:**

- [ ] See emerald "Done for today" banner
- [ ] Banner shows: "Reflection saved. Nice work showing up today."
- [ ] Banner has green link: "Review this week so far →" pointing to `/weekly`
- [ ] See returning user message: "Welcome back. You can update today's answers or leave them as is."

**Return Visit:**

- [ ] Previous answers are pre-filled in textareas
- [ ] See returning user message (not first-time message)
- [ ] See emerald banner
- [ ] Can update and re-submit

### 2. Weekly Review Page (`/weekly`)

**State 1: Empty Week (No Reflections)**

- [ ] See heading: "Weekly review"
- [ ] See centered empty state box
- [ ] Message: "No reflections recorded for this week yet."
- [ ] Green link: "Go back to today's reflection →"
- [ ] Navigation works (previous/next week)

**State 2: Pre-Digest (Reflections exist, no summary)**

- [ ] See heading: "Weekly review"
- [ ] See count: "You've checked in X times this week."
- [ ] If count is 1: "time" (not "times")
- [ ] If count is >1: "times"
- [ ] See green button: "✨ Generate weekly summary"
- [ ] Button is clickable and generates summary

**State 3: Post-Digest (Summary exists)**

- [ ] See heading: "Weekly review"
- [ ] See two-column layout (desktop) or stacked (mobile)
- [ ] Left column: "Edit summary" header + textarea
- [ ] Right column: "Preview" header + rendered content
- [ ] Textarea is editable
- [ ] "Save edits" button appears below textarea
- [ ] If stub warning exists: amber banner shows warning
- [ ] If generated_at exists: shows "Generated: [date time] UTC"

**Navigation:**

- [ ] Week navigation at top shows date range
- [ ] Previous/Next week links work
- [ ] Date format is readable (e.g., "Feb 14 – Feb 20, 2024")

### 3. History Days Page (`/history/days`)

**Empty State (No Reflections):**

- [ ] See heading: "Reflection history"
- [ ] See subtitle: "All your daily check-ins, newest first."
- [ ] See centered empty state box
- [ ] Message: "No reflections yet. Every day is a good day to start."
- [ ] Green link: "Begin today's check-in →"

**With Reflections:**

- [ ] See list of cards (not table)
- [ ] Each card shows:
  - [ ] Date formatted as "Mon, Feb 19, 2024"
  - [ ] Preview text (first 100 chars of Q2 or Q1 wins)
  - [ ] Text is truncated with "…" if over 100 chars
  - [ ] Green arrow on right side
- [ ] Cards are clickable (hover shows darker background, border changes to emerald)
- [ ] Cards display newest first
- [ ] Clicking card navigates to detail page

### 4. History Weeks Page (`/history/weeks`)

**Empty State (No Summaries):**

- [ ] See heading: "Weekly reviews"
- [ ] See subtitle: "All generated weekly digests, newest first."
- [ ] See centered empty state box
- [ ] Message: "No weekly summaries yet."
- [ ] Green link: "Generate your first weekly digest →"

**With Summaries:**

- [ ] See list of cards (not table)
- [ ] Each card shows:
  - [ ] Heading: "Weekly review for Feb 14 – Feb 20, 2024"
  - [ ] Timestamp: "Created February 19, 2024 at 14:32"
  - [ ] Green arrow on right side
- [ ] Cards are clickable (hover shows darker background, border changes to emerald)
- [ ] Cards display newest first
- [ ] Clicking card navigates to weekly review for that week

### 5. Accessibility Testing

**Keyboard Navigation:**

- [ ] Tab through all interactive elements (links, buttons, textareas)
- [ ] Tab order makes sense (left to right, top to bottom)
- [ ] Shift+Tab navigates backwards
- [ ] Can submit forms using keyboard (Tab to button, Enter to submit)

**Focus Indicators:**

- [ ] When using keyboard Tab, all interactive elements show:
  - [ ] Links: 2px solid emerald outline
  - [ ] Buttons: 2px solid emerald outline
  - [ ] Textareas: 2px solid emerald outline
  - [ ] Input fields: 2px solid emerald outline
- [ ] Focus indicators are clearly visible (not white text on white background)

**Color Contrast:**

- [ ] All text is readable on dark backgrounds
- [ ] Links are distinguishable from regular text
- [ ] Button text is readable on emerald background
- [ ] Warning/error messages are readable

### 6. Responsive Design (Mobile)

**Small Screens (< 768px):**

- [ ] Weekly review: columns stack vertically (not side-by-side)
- [ ] Cards are full-width
- [ ] Navigation is accessible
- [ ] Form fields are touch-friendly
- [ ] No horizontal scrolling needed

**Medium/Large Screens (> 768px):**

- [ ] Weekly review: columns display side-by-side
- [ ] Proper spacing maintained
- [ ] Layout is centered with max-width

### 7. Form Submission

**Today Page:**

- [ ] All 4 fields are required (can't submit empty)
- [ ] Submitting shows confirmation
- [ ] Redirects back to `/today` with `saved=1` parameter
- [ ] Can see the "Done for today" banner

**Weekly Page:**

- [ ] Edit form submits changes
- [ ] Redirects back to `/weekly` with `saved=1` parameter
- [ ] Changes persist after refresh

## Browser Testing

Test in:

- [ ] Chrome (desktop)
- [ ] Firefox (desktop)
- [ ] Safari (desktop)
- [ ] Chrome mobile (or devtools mobile emulation)
- [ ] Safari iOS (if available)

## Data Validation

Create test data:

```python
# Using the database scripts
python /Users/jasperadrada/code/reflexion/scripts/test_db.py
```

Verify:

- [ ] Multiple reflections appear in history
- [ ] Weekly summaries display correctly
- [ ] Dates are formatted properly
- [ ] Navigation between weeks works

## Performance Checks

- [ ] Pages load quickly (< 1 second)
- [ ] No console errors in browser DevTools
- [ ] No 404s for CSS or assets
- [ ] No missing images or broken links

## Edge Cases

**Test Scenarios:**

- [ ] User with 1 reflection in a week
- [ ] User with 7 reflections (full week)
- [ ] Very long reflection text (500+ chars)
- [ ] Empty weekly summary (just generated)
- [ ] Stub warning on old summary
- [ ] Navigating to future weeks (no data)
- [ ] Navigating to past weeks

## Sign-Off Checklist

Before considering this phase complete:

- [ ] All 5 pages render without errors
- [ ] All state transitions work correctly
- [ ] Mobile layout is responsive
- [ ] Keyboard navigation works
- [ ] Focus indicators are visible
- [ ] No broken links or 404s
- [ ] Form submissions work
- [ ] Empty states show appropriate messaging
- [ ] Micro-guidance text is helpful and visible
- [ ] Date formatting is consistent

---

**Testing Time Estimate:** 20-30 minutes for full coverage

**Issues Found:** [Document any here]

**Date Tested:** [Add date when completed]

**Tested By:** [Add name/initials]
