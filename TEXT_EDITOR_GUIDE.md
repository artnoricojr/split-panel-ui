# Text Editor Features Guide

## Overview

The Raw JSON view includes a powerful text editor with line numbers, undo/redo, and find/replace functionality for efficient JSON editing.

## Features at a Glance

✅ **Line Numbers** - Always visible for easy navigation
✅ **Unlimited Undo/Redo** - Never lose your work
✅ **Find Dialog** - Quickly locate text
✅ **Replace Dialog** - Bulk text replacement
✅ **Case Sensitivity** - Optional matching
✅ **Syntax Highlighting** - Color-coded JSON
✅ **Auto-scroll Sync** - Line numbers follow scrolling

---

## Line Numbers

### What It Does
Displays line numbers on the left side of the Raw JSON editor, making it easy to:
- Navigate large JSON files
- Reference specific lines
- Track your position in the document
- Debug JSON syntax errors (error messages show line numbers)

### Visual Example

```
1  {
2    "name": "Alice",
3    "age": 30,
4    "address": {
5      "city": "NYC",
6      "zip": "10001"
7    }
8  }
```

### Features
- **Always visible** - No toggle needed
- **Auto-updates** - Updates as you type
- **Synchronized scrolling** - Scrolls with text
- **Read-only** - Can't accidentally edit line numbers
- **Distinct styling** - Gray background, light gray text

---

## Undo / Redo

### Keyboard Shortcuts

| Action | Windows/Linux | Description |
|--------|---------------|-------------|
| Undo   | `Ctrl+Z`      | Undo last change |
| Redo   | `Ctrl+Y`      | Redo undone change |
| Redo   | `Ctrl+Shift+Z`| Alternative redo |

### How It Works

The editor maintains an **unlimited undo history** for the current editing session.

**Example Workflow:**
1. Type: `"name": "Bob"`
2. Press `Ctrl+Z` → Reverts to previous state
3. Press `Ctrl+Y` → Restores `"name": "Bob"`

### Undo/Redo Stack

```
Initial: {"name": "Alice"}
   ↓ (edit)
{"name": "Bob"}
   ↓ (edit)
{"name": "Charlie"}
   ↓ Ctrl+Z
{"name": "Bob"}      ← Current state
   ↓ Ctrl+Y
{"name": "Charlie"}  ← Restored
```

### Important Notes

- **Session-based**: Undo history clears when you load a new file
- **Edit mode required**: Undo/Redo only work in Edit mode
- **Unlimited stack**: No limit on undo levels (memory permitting)
- **Works with**: Manual typing, paste, cut, delete operations
- **Saved state**: Undo survives after saving (until file reload)

---

## Find Dialog

### Opening Find

**Keyboard**: `Ctrl+F`

**Alternative**: Use the existing "Search" box in control panel (for tree view)

### Find Dialog Features

![Find Dialog]
```
┌─────────────────────────────────┐
│ Find                       [×]  │
├─────────────────────────────────┤
│ Find: [_________________]      │
│                                │
│ ☐ Match case  ☐ Whole word    │
│                                │
│ Status: Found at 3.12          │
│                                │
│ [Find Next]  [Close]           │
└─────────────────────────────────┘
```

### Options

**Match case**
- ☑ Checked: "Name" ≠ "name"
- ☐ Unchecked: "Name" = "name" (default)

**Whole word**
- ☑ Checked: "name" matches only whole words
- ☐ Unchecked: "name" also matches "username"

### Search Behavior

1. **Incremental Search**
   - Starts from current cursor position
   - Finds next occurrence
   - Wraps to beginning when reaching end

2. **Highlighting**
   - Found text highlighted in yellow
   - Automatically scrolls to match
   - Previous highlight removed on new search

3. **Status Messages**
   - "Found at 3.12" (line 3, column 12)
   - "Found at 5.8 (wrapped)" (wrapped around)
   - "Not found" (no matches)

### Example Usage

**Find "age" in JSON:**

```json
{
  "name": "Alice",
  "age": 30,        ← Found here (highlighted)
  "data": {
    "age": 25       ← Press Find Next to find this
  }
}
```

**Steps:**
1. Press `Ctrl+F`
2. Type: `age`
3. Click "Find Next" or press Enter
4. Repeat to find all occurrences

---

## Replace Dialog

### Opening Replace

**Keyboard**: `Ctrl+H`

### Replace Dialog Features

```
┌─────────────────────────────────┐
│ Replace                    [×]  │
├─────────────────────────────────┤
│ Find:    [_________________]   │
│ Replace: [_________________]   │
│                                │
│ ☐ Match case  ☐ Whole word    │
│                                │
│ Status: Replaced 3 occurrences │
│                                │
│ [Find Next] [Replace]          │
│ [Replace All] [Close]          │
└─────────────────────────────────┘
```

### Replace Modes

#### 1. Replace (Single)

**What it does**: Replaces current selection and finds next

**Workflow:**
1. Opens with Find dialog behavior
2. Finds first occurrence
3. Click "Replace" to replace current match
4. Automatically finds next occurrence
5. Repeat as needed

**Example:**
```json
Before: {"name": "Bob"}
Find: Bob
Replace: Alice
Click Replace
After: {"name": "Alice"}
```

#### 2. Replace All

**What it does**: Replaces all occurrences at once

**Workflow:**
1. Enter find and replace terms
2. Click "Replace All"
3. All matches replaced simultaneously
4. Status shows count: "Replaced 5 occurrences"

**Example:**
```json
Before:
{
  "status": "active",
  "user_status": "active",
  "admin_status": "active"
}

Find: active
Replace: enabled
Click Replace All

After:
{
  "status": "enabled",
  "user_status": "enabled",
  "admin_status": "enabled"
}
```

### Case-Insensitive Replace

With "Match case" unchecked:

```json
Before:
{
  "Name": "Alice",
  "name": "Bob",
  "NAME": "Charlie"
}

Find: name (case-insensitive)
Replace: username

After:
{
  "username": "Alice",
  "username": "Bob",
  "username": "Charlie"
}
```

### Important Notes

⚠️ **Auto-Save Not Included**
- Replace modifies text but doesn't auto-save
- You'll see "● Modified" indicator
- Press `Ctrl+S` to save changes
- Unsaved changes warning on exit

⚠️ **Syntax Highlighting Refresh**
- Replace All triggers syntax highlighting refresh
- Large files may have brief delay

⚠️ **Undo Support**
- All replace operations are undoable
- `Ctrl+Z` after Replace All undoes entire operation
- Undo stack preserved

---

## Keyboard Shortcuts Summary

| Shortcut | Action | Notes |
|----------|--------|-------|
| `Ctrl+Z` | Undo | Unlimited levels |
| `Ctrl+Y` | Redo | Alternative: Ctrl+Shift+Z |
| `Ctrl+Shift+Z` | Redo | Same as Ctrl+Y |
| `Ctrl+F` | Find | Opens Find dialog |
| `Ctrl+H` | Replace | Opens Replace dialog |
| `Ctrl+S` | Save | Must be in Edit mode |
| `Enter` | Find Next | When in Find/Replace dialog |
| `Escape` | Close Dialog | When in Find/Replace dialog |

---

## Workflow Examples

### Example 1: Fix Typos with Replace

**Scenario**: Misspelled "recieve" as "receive" throughout JSON

```json
{
  "invoice": {
    "status": "recieve",
    "action": "recieve_payment"
  },
  "note": "Please recieve by Friday"
}
```

**Steps:**
1. Press `Ctrl+H` (Replace)
2. Find: `recieve`
3. Replace: `receive`
4. Click "Replace All"
5. Result: "Replaced 3 occurrence(s)"
6. Press `Ctrl+S` to save

**After:**
```json
{
  "invoice": {
    "status": "receive",
    "action": "receive_payment"
  },
  "note": "Please receive by Friday"
}
```

### Example 2: Using Undo to Experiment

**Scenario**: Try different values, undo if not right

```json
Original: {"price": "100"}

1. Edit to: {"price": "200"}
2. Not right → Ctrl+Z
3. Back to: {"price": "100"}
4. Edit to: {"price": "150"}
5. Perfect! → Ctrl+S
```

### Example 3: Find with Line Numbers

**Scenario**: JSON validator says "error on line 45"

**Steps:**
1. Look at line numbers on left
2. Scroll to line 45
3. Spot the error (missing comma, extra bracket, etc.)
4. Fix it
5. Save

**Visual:**
```
43  "address": {
44    "city": "NYC"
45    "zip": "10001"    ← Error: missing comma after "NYC"
46  }
```

Should be:
```
43  "address": {
44    "city": "NYC",
45    "zip": "10001"
46  }
```

### Example 4: Bulk Rename Fields

**Scenario**: Rename all "id" fields to "userId"

**Before:**
```json
[
  {"id": "1", "name": "Alice"},
  {"id": "2", "name": "Bob"},
  {"id": "3", "name": "Charlie"}
]
```

**Steps:**
1. Press `Ctrl+H`
2. Find: `"id"`
3. Replace: `"userId"`
4. ☑ Check "Match case"
5. Click "Replace All"

**After:**
```json
[
  {"userId": "1", "name": "Alice"},
  {"userId": "2", "name": "Bob"},
  {"userId": "3", "name": "Charlie"}
]
```

---

## Tips & Best Practices

### 1. Use Line Numbers for Navigation

Instead of scrolling randomly:
- Note the line number you want
- Click in the text area
- Press `Ctrl+G` (if supported) or scroll
- Watch line numbers on left as you scroll

### 2. Undo Before Saving

If you make a mistake:
1. `Ctrl+Z` repeatedly until back to good state
2. Or reload file to discard all changes
3. Undo is faster for recent changes

### 3. Test Replace with Find First

Before "Replace All":
1. Use "Find Next" to see all matches
2. Verify they're what you want
3. Then use "Replace All"
4. Can still `Ctrl+Z` if wrong!

### 4. Match Case for Precision

When replacing field names:
- ☑ Check "Match case"
- Prevents accidental matches in values
- More precise control

### 5. Use Whole Word for Safety

Replacing "id"?
- ☑ Check "Whole word"
- Prevents matching "guid", "video", etc.
- Only matches "id" as standalone word

---

## Limitations

### What's NOT Supported

❌ **Regular Expressions**
- Find/Replace uses literal text only
- No regex patterns like `\d+` or `.*`

❌ **Multi-line Search**
- Searches within single lines
- Can't search for text spanning multiple lines

❌ **Go to Line**
- No direct "Go to Line X" command
- Must scroll manually (with line numbers visible)

❌ **Column Selection**
- No rectangular/column selection mode
- Standard text selection only

❌ **Auto-Format**
- No automatic JSON formatting
- Relies on initial formatting from load

---

## Troubleshooting

### Problem: Can't undo

**Solution**: Make sure you're in Edit mode (click "✏️ Edit" button)

### Problem: Find not working

**Check:**
- Correct spelling in search term
- Case sensitivity setting
- Text actually exists in document

### Problem: Replace All replaced too much

**Solution:**
1. Press `Ctrl+Z` immediately
2. Undo reverses entire Replace All
3. Try again with better search term or "Match case"

### Problem: Line numbers not updating

**Solution:**
- Line numbers update automatically
- If stuck, click in text area
- Type a character and delete it to trigger update

### Problem: Can't see line numbers

**Solution:**
- Make sure you're in "Raw JSON" view
- Line numbers not shown in Tree or Table views
- Check window isn't too narrow (line numbers on far left)

---

## Integration with Other Features

### Works With:

✅ **Edit Mode**
- All features require Edit mode
- Read-only mode disables editing (undo/redo disabled)

✅ **Syntax Highlighting**
- Find highlights preserved
- Replace All refreshes highlighting

✅ **Auto-Save**
- Changes marked as "● Modified"
- Unsaved changes warnings still work

✅ **JSON Validation**
- Can make syntax errors while editing
- Validation happens on save
- Fix errors with undo if needed

---

## Quick Reference Card

```
╔═══════════════════════════════════════╗
║ TEXT EDITOR QUICK REFERENCE           ║
╠═══════════════════════════════════════╣
║ LINE NUMBERS                          ║
║ • Always visible on left              ║
║ • Auto-updates on edit                ║
║ • Synced scrolling                    ║
╠═══════════════════════════════════════╣
║ UNDO / REDO                           ║
║ • Ctrl+Z  → Undo                      ║
║ • Ctrl+Y  → Redo                      ║
║ • Unlimited levels                    ║
╠═══════════════════════════════════════╣
║ FIND                                  ║
║ • Ctrl+F  → Open Find dialog          ║
║ • Enter   → Find Next                 ║
║ • Options: Match case, Whole word     ║
╠═══════════════════════════════════════╣
║ REPLACE                               ║
║ • Ctrl+H  → Open Replace dialog       ║
║ • Replace → Replace current & next    ║
║ • Replace All → Replace all at once   ║
║ • Ctrl+Z to undo Replace All          ║
╚═══════════════════════════════════════╝
```

---

**Version:** 0.4.0
**Feature:** Advanced Text Editor
**Updated:** 2024-01-15
