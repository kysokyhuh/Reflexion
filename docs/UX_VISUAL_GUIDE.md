# UX Changes - Visual Guide

## Today Page (`/today`)

### BEFORE

```
[Simple page heading]
[Plain form with 4 textareas]
[No guidance, no grouping]
[Weekly summary card at bottom]
```

### AFTER

```
┌─────────────────────────────────────┐
│ Today's reflection                  │
│ Reflexion helps you do a quick      │
│ 2-minute check-in each day...       │
├─────────────────────────────────────┤
│ ✅ Reflection saved. Nice work      │
│    showing up today.                │
│    [Review this week so far →]      │
├─────────────────────────────────────┤
│ This is your first check-in.        │
│ Don't overthink it...               │
├─────────────────────────────────────┤
│ TODAY                               │
│ ┌─────────────────────────────────┐ │
│ │ 1. What did you work on...?     │ │
│ │ [textarea]                       │ │
│ │ A couple of bullets or one...   │ │
│ │                                 │ │
│ │ 2. What went well...?           │ │
│ │ [textarea]                       │ │
│ │ Think of any small win...       │ │
│ └─────────────────────────────────┘ │
├─────────────────────────────────────┤
│ TOMORROW                            │
│ ┌─────────────────────────────────┐ │
│ │ 3. What felt hard...?           │ │
│ │ [textarea]                       │ │
│ │ Be honest with yourself...      │ │
│ │                                 │ │
│ │ 4. If you could replay...?      │ │
│ │ [textarea]                       │ │
│ │ Be honest with yourself...      │ │
│ └─────────────────────────────────┘ │
├─────────────────────────────────────┤
│ [Save today's reflection]           │
│                                     │
│ ═════════════════════════════════   │
│ This week's digest                  │
│ [preview content...]                │
└─────────────────────────────────────┘
```

**Key Improvements:**

- ✅ Clear intro explaining purpose
- ✅ Conditional first-time/returning messages
- ✅ "Done for today" success state
- ✅ Question grouping with section labels
- ✅ Micro-guidance hints under each question
- ✅ Better visual hierarchy

---

## Weekly Review Page (`/weekly`)

### STATE 1: EMPTY (No reflections)

```
┌─────────────────────────────────────┐
│ Weekly review                       │
│ Week of Feb 14 – Feb 20, 2024       │
├─────────────────────────────────────┤
│          ┌─────────────────────┐    │
│          │ No reflections      │    │
│          │ recorded for this   │    │
│          │ week yet.           │    │
│          │                     │    │
│          │ [Go back to today's │    │
│          │  reflection →]      │    │
│          └─────────────────────┘    │
└─────────────────────────────────────┘
```

### STATE 2: PRE-DIGEST (Reflections exist, no summary)

```
┌─────────────────────────────────────┐
│ Weekly review                       │
│ Week of Feb 14 – Feb 20, 2024       │
├─────────────────────────────────────┤
│ You've checked in 5 times           │
│ this week.                          │
│                                     │
│ [✨ Generate weekly summary]        │
└─────────────────────────────────────┘
```

### STATE 3: POST-DIGEST (Summary exists)

```
┌─────────────────────────────────────────────────────┐
│ Weekly review                                       │
│ Week of Feb 14 – Feb 20, 2024                       │
├─────────────────────────────────────────────────────┤
│ Generated: February 19, 2024 at 14:32 UTC           │
├─────────────────────────────────────────────────────┤
│                                                     │
│ ┌──────────────────┐  ┌──────────────────┐         │
│ │ Edit summary     │  │ Preview          │         │
│ │                  │  │                  │         │
│ │ [textarea]       │  │ Rendered HTML    │         │
│ │                  │  │ content...       │         │
│ │                  │  │                  │         │
│ │ [Save edits]     │  │                  │         │
│ └──────────────────┘  └──────────────────┘         │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Key Improvements:**

- ✅ Three distinct states with appropriate messaging
- ✅ Empty state with link back to daily
- ✅ Pre-digest shows count and generate button
- ✅ Post-digest with 2-column edit/preview layout
- ✅ Stub warning for non-AI summaries
- ✅ Responsive (stacks on mobile)

---

## History Pages

### BEFORE (Table Layout)

```
┌─────────┬──────────────────────┬──────┐
│ Date    │ Quick note           │      │
├─────────┼──────────────────────┼──────┤
│ 2024-02-19 │ Work on project A...  │ View │
│ 2024-02-18 │ Fixed bug in deploy.. │ View │
│ 2024-02-17 │ Team meeting went wel │ View │
└─────────┴──────────────────────┴──────┘
```

### AFTER (Card Layout)

```
┌─────────────────────────────────────┐
│ Reflection history                  │
│ All your daily check-ins...         │
├─────────────────────────────────────┤
│                                     │
│ ┌───────────────────────────────┐   │
│ │ Mon, Feb 19, 2024        [→]  │   │
│ │ Work on project. Fixed bug..  │   │
│ └───────────────────────────────┘   │
│                                     │
│ ┌───────────────────────────────┐   │
│ │ Sun, Feb 18, 2024        [→]  │   │
│ │ Team meeting went well. Made  │   │
│ └───────────────────────────────┘   │
│                                     │
│ ┌───────────────────────────────┐   │
│ │ Sat, Feb 17, 2024        [→]  │   │
│ │ Completed project milestone.  │   │
│ └───────────────────────────────┘   │
│                                     │
└─────────────────────────────────────┘

EMPTY STATE:
┌──────────────────────────────────┐
│  No reflections yet. Every day   │
│  is a good day to start.         │
│                                  │
│  [Begin today's check-in →]      │
└──────────────────────────────────┘
```

**Key Improvements:**

- ✅ Modern card-based layout
- ✅ Full date formatting (Mon, Feb 19, 2024)
- ✅ Preview text from reflection
- ✅ Hover effects and arrow indicators
- ✅ Empty state with friendly message
- ✅ Mobile-friendly cards

---

## Weekly History Page

### BEFORE (Table)

```
┌──────────────────────┬──────────────┬──────┐
│ Week                 │ Created at   │      │
├──────────────────────┼──────────────┼──────┤
│ 2024-02-14 → ... │ 2024-02-19...  │ Open │
│ 2024-02-07 → ... │ 2024-02-12...  │ Open │
└──────────────────────┴──────────────┴──────┘
```

### AFTER (Card Layout)

```
┌─────────────────────────────────────┐
│ Weekly reviews                      │
│ All generated weekly digests...     │
├─────────────────────────────────────┤
│                                     │
│ ┌───────────────────────────────┐   │
│ │ Weekly review for Feb 14 –  [→]│   │
│ │ Feb 20, 2024                    │   │
│ │ Created February 19, 2024 at... │   │
│ └───────────────────────────────┘   │
│                                     │
│ ┌───────────────────────────────┐   │
│ │ Weekly review for Feb 7 –   [→]│   │
│ │ Feb 13, 2024                    │   │
│ │ Created February 12, 2024 at... │   │
│ └───────────────────────────────┘   │
│                                     │
└─────────────────────────────────────┘

EMPTY STATE:
┌──────────────────────────────────┐
│  No weekly summaries yet.        │
│                                  │
│  [Generate your first weekly  →] │
│  [digest]                        │
└──────────────────────────────────┘
```

**Key Improvements:**

- ✅ Modern card-based layout
- ✅ Better naming: "Weekly review for [dates]"
- ✅ Shows creation timestamp
- ✅ Hover effects and arrows
- ✅ Empty state with CTA
- ✅ Mobile-friendly

---

## Accessibility Improvements

### Keyboard Navigation Focus States

**BEFORE:**

```
[Links had no clear focus indicator]
[Buttons had no clear focus indicator]
[Form fields had subtle focus]
```

**AFTER:**

```
When you Tab through the page:

[Link text] ← 2px solid green outline
[Button]   ← 2px solid green outline
[Textarea] ← 2px solid green outline
[Input]    ← 2px solid green outline

Color: #22c55e (Emerald green - matches app)
Style: Solid 2px outline with offset
Compliance: WCAG 2.1 AA
```

---

## Mobile Responsiveness

### Today Page (Mobile View)

```
┌─────────────┐
│ Today's     │
│ reflection  │
│             │
│ Reflexion   │
│ helps you...│
├─────────────┤
│ ✅ Done for │
│ today       │
│ [Review →]  │
├─────────────┤
│ TODAY       │
│ Q1 [text]   │
│ Q2 [text]   │
│ TOMORROW    │
│ Q3 [text]   │
│ Q4 [text]   │
├─────────────┤
│ [Save]      │
│ Weekly... │
│ [summary]   │
└─────────────┘
```

### Weekly Page (Mobile View)

```
┌──────────────┐
│ Weekly       │
│ review       │
├──────────────┤
│ Edit summary │
│ [textarea]   │
│ [Save edits] │
├──────────────┤
│ Preview      │
│ [content]    │
│ [content]    │
│ [content]    │
└──────────────┘
```

**Key:**

- ✅ Columns stack vertically on mobile
- ✅ Cards are full-width
- ✅ Touch targets are 44px+ (WCAG recommendation)
- ✅ No horizontal scrolling needed

---

## Color & Typography

### Emerald Accent Color

Used for:

```
✅ Links: text-emerald-400
✅ Buttons: bg-emerald-green gradient
✅ Borders (hover): border-emerald-700
✅ Focus outlines: 2px #22c55e
✅ Success banners: bg-emerald-900/40, text-emerald-300
```

### Text Hierarchy

```
Headings:     text-xl font-semibold (21px, bold)
Subheadings:  text-sm font-semibold (14px, bold)
Body:         text-sm text-gray-400 (14px)
Meta:         text-xs text-gray-500 (12px)
Guidance:     text-xs text-gray-500 (12px)
```

### Spacing Pattern

```
Top-level sections:  mb-4 (16px margin-bottom)
Section content:     mb-3 (12px margin-bottom)
Form rows:           form-row with gap: 6px
Card padding:        p-4 (16px) or p-6 (24px)
```

---

## Comparison Summary

| Feature              | Before          | After                       |
| -------------------- | --------------- | --------------------------- |
| **Today Page**       | Simple form     | Intro + grouping + guidance |
| **Weekly Page**      | Single layout   | 3 distinct states           |
| **History Layout**   | Tables          | Modern cards                |
| **Mobile**           | Works but basic | Fully responsive            |
| **Empty States**     | No messaging    | Clear CTAs                  |
| **Accessibility**    | Basic           | WCAG 2.1 AA                 |
| **Visual Hierarchy** | Flat            | Clear sections              |
| **Micro-Guidance**   | None            | Under each Q                |
| **Focus Indicators** | Subtle          | Clear green outlines        |

---

## Quick Reference: What to Look For

When testing, verify you can see:

```
✅ Green "Done for today" banner on /today
✅ Question grouping in "Today" and "Tomorrow" sections
✅ Guidance text under each question
✅ Empty state messaging on /weekly, /history/days, /history/weeks
✅ 2-column layout on /weekly when summary exists
✅ Card-based list design on /history/* pages
✅ Date formatting like "Mon, Feb 19, 2024"
✅ Timestamps on weekly history
✅ Green focus outlines when using Tab key
✅ Responsive cards on mobile (full-width)
```

---

**Visual Guide Complete!**
Use this as a reference while testing the UX improvements.
