# ✅ Design Sprint Verification Checklist

Use this to verify the redesign is working correctly.

---

## 🔍 Visual Verification (What to Look For)

### Colors

- [ ] Page background is deep navy (#050816) – not pure black
- [ ] Cards are slightly lighter (#0f172a)
- [ ] Textareas are darkest (#0a0f1f)
- [ ] All buttons and accents are teal (#2dd4bf)
- [ ] Text is almost white (#f9fafb), not harsh white
- [ ] Muted text is readable gray (#6b7280)

### Layout

- [ ] Page is centered with max-width (960px)
- [ ] Cards have generous padding (32px)
- [ ] Border radius on cards is soft (20px)
- [ ] Border radius on inputs is 16px
- [ ] Spacing between sections is consistent
- [ ] Nothing touches the edge on desktop

### Today Page

- [ ] Header shows title, date, and status badge
- [ ] Status badge changes: "Not done yet" (gray) → "✓ Done for today" (teal)
- [ ] Intro text explains the purpose
- [ ] Form has two sections: "WHAT HAPPENED" and "WHAT YOU'LL CARRY INTO TOMORROW"
- [ ] Each question has a label and textarea with placeholder text
- [ ] Textareas have rounded corners and light borders
- [ ] Teal focus outline appears when clicking textareas
- [ ] Save button is teal and rounded
- [ ] After saving: done banner appears (teal background, check icon)
- [ ] Done banner has link to weekly page
- [ ] Weekly summary preview shows at bottom if it exists

### Weekly Review Page

**Empty State (no reflections):**

- [ ] Centered message: "No reflections recorded for this week yet"
- [ ] Friendly CTA: "Start today's reflection →"

**Pre-Digest State (reflections exist, no summary):**

- [ ] Shows count: "You've checked in 5 times this week"
- [ ] Button: "✨ Generate weekly summary" is teal
- [ ] Button is clickable and generates summary

**Post-Digest State (summary exists):**

- [ ] Left column: "Edit summary" heading + textarea
- [ ] Right column: "Preview" heading + rendered content
- [ ] Two columns side-by-side on desktop
- [ ] Columns stack on mobile (375px width)
- [ ] Stub warning appears if using fallback summarizer
- [ ] Generated timestamp shows: "Generated Dec 09, 2024 at 14:32 UTC"
- [ ] "Save changes" button saves edits
- [ ] Preview updates when you type

### Mobile Responsive (DevTools at 375px)

- [ ] Page background fills entire screen
- [ ] Cards are full-width with padding
- [ ] Two columns stack to one column
- [ ] Text is readable (not too small)
- [ ] Buttons are touch-friendly (48px+)
- [ ] Form elements are easy to interact with
- [ ] No horizontal scrolling

---

## 🎨 CSS Verification

### Check Design Tokens Exist

```bash
# Run this in your terminal:
grep -A 50 "^:root {" /Users/jasperadrada/code/reflexion/static/css/styles.css | head -40
```

Should show:

```
--bg-page: #050816
--bg-card: #0f172a
--accent: #2dd4bf
--text-primary: #f9fafb
```

### Check New Components Exist

```bash
grep "\.card-header\|\.card-intro\|\.form-section\|\.empty-state\|\.done-banner\|\.two-column" /Users/jasperadrada/code/reflexion/static/css/styles.css
```

Should find all these classes defined.

---

## 🖼️ Template Verification

### today.html

```bash
grep "class=\"app-card\"" /Users/jasperadrada/code/reflexion/templates/today.html
```

Should find: `<div class="app-card">`

### weekly_review.html

```bash
grep "class=\"two-column\"" /Users/jasperadrada/code/reflexion/templates/weekly_review.html
```

Should find: `<div class="two-column">`

---

## ⚙️ Functional Testing

### Test: Create a new reflection

1. Go to http://127.0.0.1:8000/today
2. Fill in all 4 questions
3. Click "Save reflection"
4. Verify:
   - [ ] Form submits without error
   - [ ] Page reloads or redirects
   - [ ] Status badge changes to "✓ Done for today"
   - [ ] Done banner appears with link to weekly

### Test: View weekly summary

1. After saving a reflection, go to http://127.0.0.1:8000/weekly
2. If this is the first reflection of the week:
   - [ ] Should see pre-digest state with reflection count
   - [ ] Generate button should be present
3. Click "Generate weekly summary"
   - [ ] Button shows spinner or loading state
   - [ ] Summary appears in post-digest layout

### Test: Edit summary

1. With a summary displayed
2. Modify the text in the left column (Edit summary)
3. Click "Save changes"
   - [ ] Summary saves without error
   - [ ] Success banner appears
   - [ ] Right column (preview) updates

### Test: Responsive

1. Open DevTools (F12)
2. Click device toolbar (top-left icon)
3. Select iPhone SE (375px)
4. Test each page:
   - [ ] Today page is readable
   - [ ] Weekly page columns stack
   - [ ] Buttons are clickable
   - [ ] No horizontal scrolling

---

## 🔧 Troubleshooting

### Issue: Colors look different than expected

**Fix:** Clear browser cache (Ctrl+Shift+Delete or Cmd+Shift+Delete)

### Issue: Form has no borders or looks broken

**Fix:** Check that `styles.css` has `--radius-md: 16px` and `--bg-input: #0a0f1f`

### Issue: Teal color doesn't match

**Fix:** Verify `--accent: #2dd4bf` in CSS (not the old green #22c55e)

### Issue: Layout is too wide on desktop

**Fix:** Check `.app-shell` has `max-width: 960px`

### Issue: Mobile layout doesn't stack

**Fix:** Verify `.two-column` has `@media (max-width: 768px)` rule

### Issue: Done banner doesn't appear

**Fix:** Check form actually saves (database update happens)

---

## 📊 Success Criteria

Check off all these boxes:

**Design**

- [ ] Color palette is correct (navy + teal)
- [ ] Cards have proper shadows and radius
- [ ] Typography is readable
- [ ] Spacing is generous (not cramped)

**Layout**

- [ ] Max-width is 960px (centered)
- [ ] Responsive at 768px breakpoint
- [ ] Mobile is fully functional
- [ ] No horizontal scrolling anywhere

**Functionality**

- [ ] Today page saves reflections
- [ ] Weekly page shows correct state
- [ ] Summary editor works
- [ ] Navigation links work
- [ ] All buttons are clickable

**User Experience**

- [ ] Status badges clearly show state
- [ ] Done banner is celebratory (teal, check icon)
- [ ] Empty states have helpful messages
- [ ] Placeholder text guides users
- [ ] Focus outlines are visible (teal)

**Accessibility**

- [ ] All text is readable
- [ ] Contrast is good (light text on dark)
- [ ] Form labels are present
- [ ] Buttons are keyboard accessible
- [ ] Focus states are visible

---

## ✅ Sign-Off

When ALL boxes are checked:

```
Date Tested: _____________
Tested By: _____________
Status: ✅ READY FOR PRODUCTION
```

---

## 🚀 What's Next?

If everything checks out:

1. Commit changes to git
2. Deploy to production server
3. Get feedback from users
4. Plan polish passes (icons, animations, etc.)

If issues found:

1. Document the issue below
2. Check troubleshooting section
3. Make the fix
4. Re-test the affected area

---

## 🐛 Issues Found

_(List any issues found during testing)_

1. Issue: ********\_\_\_********
   - How to reproduce: ********\_\_\_********
   - Expected behavior: ********\_\_\_********
   - Actual behavior: ********\_\_\_********
   - Fix applied: ********\_\_\_********

---

**Design Sprint Complete!** 🎉
