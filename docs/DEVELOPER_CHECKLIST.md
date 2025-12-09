# UX Phase 10 - Developer Checklist

## Pre-Testing Verification

### Step 1: Verify File Changes

```bash
cd /Users/jasperadrada/code/reflexion

# Check modified templates exist
ls -la templates/today.html
ls -la templates/weekly_review.html
ls -la templates/history_days.html
ls -la templates/history_weeks.html

# Check CSS updated
grep "focus-visible" static/css/styles.css

# Check documentation created
ls -la docs/UX_*.md
```

Expected: All files should exist with recent timestamps

### Step 2: Start Server

```bash
cd /Users/jasperadrada/code/reflexion
python -m uvicorn app.main:app --port 8000
```

Expected output:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### Step 3: Quick Smoke Test

```bash
# Open these URLs in browser:
http://127.0.0.1:8000/today
http://127.0.0.1:8000/weekly
http://127.0.0.1:8000/history/days
http://127.0.0.1:8000/history/weeks
```

Expected: All pages load without 404 or 500 errors

---

## Template Syntax Verification

### Check 1: Template Rendering

```bash
# Look at browser console (F12 → Console)
# Should see NO errors like:
# ❌ "UndefinedError: 'request' is undefined"
# ❌ "Jinja2 syntax error"
# ❌ "Template not found"
```

### Check 2: Conditional Logic

**On `/today` (first visit):**

- [✓] See intro text: "Reflexion helps you..."
- [✓] See first-time message: "This is your first check-in"
- [✓] Do NOT see "Done for today" banner
- [✓] Do NOT see returning user message

**On `/today` (after submission):**

- [✓] See "Done for today" banner
- [✓] See returning user message: "Welcome back"
- [✓] See previous answers pre-filled

### Check 3: Jinja2 Template Expressions

Verify these expressions work:

**today.html:**

```jinja2
{{ reflection.q1_work if reflection else "" }}  ← Works
{{ today }}                                       ← Works
{{ request.query_params.get("saved") }}          ← Works
```

**weekly_review.html:**

```jinja2
{{ week_start.strftime("%b %d") }}               ← Works
{{ reflections|length }}                         ← Works
{{ weekly_summary.raw_summary | safe }}          ← Works
```

**history_days.html:**

```jinja2
{{ r.entry_date.isoformat() }}                   ← Works
{{ r.entry_date.strftime("%a, %b %d, %Y") }}    ← Works
{{ (r.q2_wins or r.q1_work)[:100] }}            ← Works
```

### Check 4: CSS Classes

Verify Tailwind classes are recognized:

```
✓ text-xl, text-sm, text-xs        (font sizes)
✓ font-semibold, font-medium       (font weights)
✓ mb-1, mb-3, mb-4, mb-6          (margins)
✓ p-4, p-6                          (padding)
✓ text-gray-400, text-gray-500     (colors)
✓ text-emerald-400, text-emerald-300 (emerald)
✓ border-gray-700, border-emerald-700 (borders)
✓ bg-gray-900/50, bg-emerald-900/40 (backgrounds)
✓ rounded-lg, rounded-md           (border radius)
✓ flex, grid, space-y-3            (layout)
✓ hover:border-emerald-700         (hover states)
✓ focus-visible                    (focus states)
```

---

## Feature Testing

### Feature 1: Today Page Intro + Guidance

**Test Code:**

```python
# browser console
document.querySelector('h1').textContent
# Should return: "Today's reflection"

document.querySelector('p').textContent
# Should include: "Reflexion helps you"

# Check for guidance text
Array.from(document.querySelectorAll('p')).filter(
  p => p.textContent.includes('A couple of bullets')
)[0]
# Should exist and be visible
```

**Visual Check:**

- [✓] Intro visible at top
- [✓] Guidance text under Q1
- [✓] Guidance text under Q2
- [✓] Guidance text under Q3
- [✓] Guidance text under Q4

### Feature 2: Question Grouping

**Test Code:**

```python
# Check for "TODAY" label
Array.from(document.querySelectorAll('div'))
  .filter(d => d.textContent.includes('TODAY'))[0]
# Should exist

# Check for "TOMORROW" label
Array.from(document.querySelectorAll('div'))
  .filter(d => d.textContent.includes('TOMORROW'))[0]
# Should exist
```

**Visual Check:**

- [✓] "TODAY" section label visible
- [✓] Q1 under TODAY
- [✓] Q2 under TODAY
- [✓] "TOMORROW" section label visible
- [✓] Q3 under TOMORROW
- [✓] Q4 under TOMORROW

### Feature 3: "Done for Today" Banner

**Test Code:**

```python
# Check banner exists
document.querySelector('[style*="emerald"]')
# OR
document.querySelector('.bg-emerald-900')

# Check link
document.querySelector('a[href*="/weekly"]').href
# Should include: /weekly?date_str=
```

**Visual Check (After Submit):**

- [✓] Emerald banner visible
- [✓] Text: "Reflection saved. Nice work showing up today."
- [✓] Green link: "Review this week so far →"
- [✓] Link points to `/weekly` with date parameter

### Feature 4: Weekly Page States

**Empty State (no reflections):**

- [✓] See centered box
- [✓] Text: "No reflections recorded for this week yet."
- [✓] Link: "Go back to today's reflection →"

**Pre-Digest State (reflections exist, no summary):**

- [✓] See reflection count
- [✓] Button: "✨ Generate weekly summary"
- [✓] Button is clickable

**Post-Digest State (summary exists):**

- [✓] Left column: "Edit summary" heading
- [✓] Left column: Textarea with summary
- [✓] Right column: "Preview" heading
- [✓] Right column: Rendered summary content
- [✓] Stub warning visible (if applicable)
- [✓] Timestamp visible

### Feature 5: History Pages Card Layout

**Daily History:**

```python
# Check for card elements
document.querySelectorAll('a.block.rounded-lg').length
# Should be > 0 if there are reflections
```

**Visual Check:**

- [✓] Cards instead of table
- [✓] Each card shows date
- [✓] Each card shows preview text
- [✓] Each card has arrow (→)
- [✓] Cards have hover effect (border color changes)
- [✓] Empty state shows when no data

**Weekly History:**

- [✓] Cards instead of table
- [✓] Each card shows "Weekly review for [dates]"
- [✓] Each card shows created timestamp
- [✓] Cards have hover effect
- [✓] Empty state shows when no data

### Feature 6: Accessibility Focus Outlines

**Test Code:**

```python
# Check CSS loaded
const css = window.getComputedStyle(document.querySelector('a'));
css.outline
# Should show focus rules in styles.css

# Or manually:
# 1. Press Tab key repeatedly
# 2. Should see green outline around interactive elements
```

**Keyboard Navigation Test:**

1. Open page in Firefox or Chrome
2. Press Tab key repeatedly
3. Observe:
   - [✓] Links get green outline
   - [✓] Buttons get green outline
   - [✓] Form fields get green outline
   - [✓] Outline is 2px solid
   - [✓] Outline color is emerald (#22c55e)
   - [✓] Tab order makes sense

---

## Mobile Responsiveness Testing

### Setup

```bash
# Option 1: DevTools
F12 → Device Toolbar → Select mobile size

# Option 2: Physical device
1. Get machine IP: ipconfig getifaddr en0
2. Visit: http://<IP>:8000/today
```

### Tests at 375px (iPhone SE)

**Weekly Page - Post-Digest:**

- [✓] Edit and Preview columns stack vertically
- [✓] Edit section above Preview section
- [✓] Both sections full-width
- [✓] No horizontal scrolling

**History Pages:**

- [✓] Cards are full-width
- [✓] Card content is readable
- [✓] Arrow (→) is visible on right
- [✓] No truncation issues

**Forms:**

- [✓] Textarea is full-width
- [✓] Buttons are full-width or touchable
- [✓] Guidance text is readable

---

## CSS Verification

### Check Focus Styles Loaded

```bash
grep -n "focus-visible" /Users/jasperadrada/code/reflexion/static/css/styles.css
```

Expected output (4 rules):

```
Line X: a:focus-visible {
Line X: button:focus-visible {
Line X: textarea:focus-visible {
Line X: input:focus-visible {
```

### Check CSS Syntax

```bash
# Use an online CSS validator or check for:
# ✓ All properties end with semicolon
# ✓ All curly braces match
# ✓ All selectors valid CSS
```

### Test Focus Styles Work

```python
# In browser console, type:
document.querySelector('a').focus()

# Then look at element
# Should see green outline appear
```

---

## Form Submission Testing

### Today Page

1. Clear all textareas (or keep filled)
2. Click "Save today's reflection"
3. Expected:
   - [✓] Form submits (POST to /today)
   - [✓] Page redirects to /today with `saved=1`
   - [✓] Green banner appears
   - [✓] Previous answers are pre-filled

### Weekly Page

1. Fill or modify summary textarea
2. Click "Save edits"
3. Expected:
   - [✓] Form submits (POST to /weekly/update)
   - [✓] Page redirects to /weekly with `saved=1`
   - [✓] Green banner appears
   - [✓] Changes persist on page

### Generate Button

1. On weekly page (with reflections, no summary)
2. Click "✨ Generate weekly summary"
3. Expected:
   - [✓] Form submits (POST to /weekly/generate)
   - [✓] Summary is generated
   - [✓] Page shows post-digest state

---

## Error Checking

### Browser Console (F12 → Console)

Should be CLEAR of:

- [✗] "Uncaught TypeError"
- [✗] "Uncaught SyntaxError"
- [✗] "Failed to load resource: 404"
- [✗] "UndefinedError" (Jinja2)
- [✗] "Template not found"
- [✗] "CORS error"

### Network Tab (F12 → Network)

All requests should be:

- [✓] Status 200 or 304
- [✓] No 404s for CSS
- [✓] No 404s for HTML
- [✓] Reasonable load times (< 500ms)

### Python Server Log

Should see:

```
GET /today HTTP/1.1 → 200 OK
GET /static/css/styles.css HTTP/1.1 → 200 OK
POST /today HTTP/1.1 → 307 (redirect)
```

Should NOT see:

- [✗] 404 errors
- [✗] 500 errors
- [✗] Exceptions/tracebacks

---

## Data Integrity Testing

### Before Testing

```bash
cd /Users/jasperadrada/code/reflexion
python scripts/test_db.py
# Creates test data
```

### Check Database Contents

```bash
sqlite3 reflexion.db
> SELECT COUNT(*) FROM daily_reflection;
# Should return: 7 (or whatever test_db.py creates)

> SELECT COUNT(*) FROM weekly_summary;
# Should return some summaries
```

### Verify Data Displays

1. Visit `/history/days`

   - [✓] All reflections appear as cards
   - [✓] Dates are formatted correctly
   - [✓] Preview text shows

2. Visit `/history/weeks`

   - [✓] All summaries appear as cards
   - [✓] Date ranges are correct
   - [✓] Timestamps show

3. Visit `/weekly?date_str=2024-02-19`
   - [✓] Shows reflections from that week
   - [✓] Shows summary if exists
   - [✓] Navigation works for prev/next week

---

## Browser Testing Matrix

### Browsers to Test

- [ ] Chrome (v120+)
- [ ] Firefox (v121+)
- [ ] Safari (v17+)

### Per Browser, Check:

- [ ] All pages render
- [ ] No console errors
- [ ] Focus outlines visible
- [ ] Colors display correctly
- [ ] Responsive at 375px
- [ ] Forms submit

### Known Compatibility

- ✅ focus-visible: All modern browsers
- ✅ Tailwind utilities: All modern browsers
- ✅ Jinja2 templates: Server-side, always works
- ⚠️ grid (CSS Grid): IE 11 doesn't support, but that's old

---

## Sign-Off Checklist

Complete before marking "ready for QA":

- [ ] All 5 templates render without errors
- [ ] Today page has intro, grouping, guidance
- [ ] Weekly page has 3-state system
- [ ] History pages have card layout
- [ ] CSS focus styles are visible
- [ ] Mobile view is responsive
- [ ] Forms submit correctly
- [ ] Empty states show appropriate messaging
- [ ] No console errors
- [ ] No 404s or 500s
- [ ] Keyboard navigation works
- [ ] All dates format correctly
- [ ] Links navigate correctly
- [ ] Hover states work on desktop
- [ ] Preview text is readable
- [ ] Colors meet contrast requirements

---

## Quick Rollback (If Needed)

If something goes wrong and needs rollback:

```bash
cd /Users/jasperadrada/code/reflexion

# Revert templates to previous state
git checkout HEAD -- templates/

# Revert CSS to previous state
git checkout HEAD -- static/css/styles.css

# Restart server
python -m uvicorn app.main:app --port 8000
```

---

## Success Criteria

✅ **Phase 10 is successful if:**

1. All 5 pages load without errors
2. Today page shows intro + grouping + guidance
3. Weekly page shows appropriate state for current data
4. History pages show modern card layout
5. Focus outlines visible when using Tab key
6. Mobile layout is fully responsive
7. All forms submit and save data
8. No console errors
9. No network errors (404, 500)
10. User journey makes sense (new → today → weekly → history)

---

## Common Issues & Fixes

### Issue: Page loads but no styling

**Fix:** Check CSS loaded

```bash
# In browser DevTools:
# Network tab → look for styles.css
# Should be 200 OK, not 404
```

### Issue: Focus outlines not visible

**Fix:** Check CSS rule exists

```bash
grep "focus-visible" static/css/styles.css
# Should find 4 rules
```

### Issue: Form won't submit

**Fix:** Check all required fields filled

```bash
# All 4 textareas on today page are required
# Try submitting with all filled
```

### Issue: Empty state doesn't show

**Fix:** Check conditional logic

```python
# For /weekly:
# If no reflections AND no summary → empty state
# If has reflections AND no summary → pre-digest
# If has summary → post-digest
```

---

**Developer Checklist Complete!**
Use this to systematically verify all Phase 10 changes.

Time to Complete: 30-45 minutes
Ready for QA when all boxes are checked ✓
