# JSON Editing Guide

This guide explains how to use the JSON editing features in Split Panel Viewer.

## Overview

The JSON Viewer component includes powerful editing capabilities that allow you to:
- Modify extracted JSON data directly
- Correct extraction errors
- Add annotations or metadata
- Export modified versions

**Key Safety Features:**
- ✅ **Automatic backups** before every save
- ✅ **JSON validation** to prevent syntax errors
- ✅ **Unsaved changes warnings**
- ✅ **Read-only by default** (edit mode must be enabled)

## Getting Started with Editing

### 1. Enable Edit Mode

**Option A: Click the Edit Button**
- Load a JSON file
- Click the **"✏️ Edit"** button in the JSON viewer control panel
- The button changes to **"👁️ View"** when in edit mode

**Option B: Keyboard Shortcut**
- Currently in view mode by default
- Click Edit button to toggle

### 2. Making Changes

When in edit mode:
1. Switch to **"Raw JSON"** view (editing only works in text view)
2. Click anywhere in the JSON text
3. Make your modifications
4. Watch for the **"● Modified"** indicator in red

### 3. Saving Changes

**Option A: Save Button**
- Click the **"💾 Save"** button
- Automatic backup is created
- Changes are validated and saved

**Option B: Keyboard Shortcut**
- Press `Ctrl+S` (Windows/Linux) or `Cmd+S` (Mac)
- Same backup and validation process

**Option C: Save As**
- Click **"Save As..."** button
- Choose a new filename
- Original file remains unchanged

## Automatic Backup System

Every time you save, the application automatically creates a backup of the original file.

### Backup File Format

```
original_file.json          → Your original file
original_file_backup_20240115_143022.json  → Automatic backup
```

**Filename Pattern:**
```
{original_name}_backup_{YYYYMMDD}_{HHMMSS}.json
```

**Example:**
```
invoice_data.json
  ↓ (after saving)
invoice_data_backup_20240115_143022.json
```

### Backup Location

Backups are saved in the **same directory** as the original file.

### Backup Confirmation

When you save, you'll see a confirmation message:
```
Backup Created
Backup saved to: invoice_data_backup_20240115_143022.json
```

### Managing Backups

The app does not automatically delete old backups. You can:
- Keep them for safety
- Delete manually when no longer needed
- Use them to restore previous versions

## JSON Validation

Before saving, the app validates your JSON to ensure it's syntactically correct.

### Valid JSON - Save Succeeds

If your JSON is valid:
1. ✅ Validation passes
2. ✅ Backup is created
3. ✅ File is saved
4. ✅ Tree view updates automatically
5. ✅ "Modified" indicator disappears

### Invalid JSON - Save Blocked

If your JSON has errors:
1. ❌ Validation fails
2. ❌ Error message shows the problem
3. ❌ You stay in edit mode to fix it
4. ❌ File is NOT saved (original protected)

**Example Error Message:**
```
Invalid JSON

The JSON is invalid:

Expecting ',' delimiter: line 5 column 3 (char 89)

Do you want to continue editing?
```

### Common JSON Errors

| Error | Cause | Fix |
|-------|-------|-----|
| Expecting ',' | Missing comma between items | Add comma after previous item |
| Expecting ':' | Missing colon in key-value pair | Add `:` between key and value |
| Unterminated string | Missing closing quote | Add closing `"` |
| Invalid escape | Wrong escape sequence | Use `\\`, `\"`, `\n`, etc. |
| Trailing comma | Extra comma at end | Remove last comma |

## Workflow Examples

### Example 1: Fixing Extraction Errors

**Scenario:** PDF extraction incorrectly parsed a date

```json
Before:
{
  "invoice_date": "2024/01/15"  ← Wrong format
}

After:
{
  "invoice_date": "2024-01-15"  ← Corrected
}
```

**Steps:**
1. Load PDF and JSON files
2. Compare and spot the error
3. Click "Edit" button
4. Switch to "Raw JSON" view
5. Find and correct the date format
6. Press `Ctrl+S` to save
7. Backup is created automatically
8. Tree view updates with corrected data

### Example 2: Adding Metadata

**Scenario:** Add review notes to extracted data

```json
Before:
{
  "content": "Extracted text here..."
}

After:
{
  "content": "Extracted text here...",
  "review": {
    "reviewed_by": "John Doe",
    "reviewed_date": "2024-01-15",
    "accuracy": "95%",
    "notes": "Minor formatting issues in table data"
  }
}
```

**Steps:**
1. Enable edit mode
2. Add the new `review` object
3. Validate JSON structure
4. Save with automatic backup
5. Export for documentation

### Example 3: Bulk Corrections

**Scenario:** Multiple fields need correction

```json
Before:
{
  "items": [
    {"price": "10.00USD"},  ← Format inconsistent
    {"price": "$20.00"},
    {"price": "30"}
  ]
}

After:
{
  "items": [
    {"price": 10.00, "currency": "USD"},
    {"price": 20.00, "currency": "USD"},
    {"price": 30.00, "currency": "USD"}
  ]
}
```

**Steps:**
1. Edit mode → Raw JSON view
2. Modify all items for consistency
3. Save (backup created)
4. Use "Save As" to create a cleaned version

## Unsaved Changes Protection

The app protects you from losing work in several ways:

### 1. Visual Indicator

When you modify text:
- **"● Modified"** appears in red next to the title
- Reminds you to save before closing

### 2. Warning on Mode Switch

When switching from Edit to View mode:
```
Unsaved Changes

You have unsaved changes. Do you want to save
before switching to view mode?

[Yes] [No] [Cancel]
```

- **Yes**: Saves and switches to view mode
- **No**: Discards changes and switches
- **Cancel**: Stays in edit mode

### 3. Warning on Clear

When clicking "Clear All" with unsaved changes:
```
Unsaved Changes

You have unsaved changes. Do you want to save
before clearing?

[Yes] [No] [Cancel]
```

### 4. Warning on File Load

When loading a new file with unsaved changes:
- Same prompt as above
- Option to save current work first

## Tips and Best Practices

### 1. Always Review Backups

After making important changes:
- Check that the backup was created
- Verify backup contains original data
- Keep backups until changes are verified

### 2. Use Save As for Experiments

When trying different approaches:
- Use "Save As" to create variants
- Keep original file unchanged
- Compare different versions

### 3. Validate Before Big Changes

Before major edits:
- Make sure JSON is currently valid
- Create a manual backup first
- Test small changes before large ones

### 4. Search Before Edit

Use the search function to:
- Find all instances of a value
- Check what needs changing
- Verify changes were applied everywhere

### 5. Tree View for Verification

After saving:
- Switch to Tree view
- Verify structure is correct
- Check nested values updated properly

## Keyboard Shortcuts for Editing

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save current file |
| `Ctrl+F` | Open search (in text view) |
| `Ctrl+A` | Select all text |
| `Ctrl+Z` | Undo (standard text editing) |
| `Ctrl+Y` | Redo (standard text editing) |

## Troubleshooting

### Problem: Edit button is disabled

**Solution:** Load a JSON file first. The edit button only works when a file is loaded.

### Problem: Can't type in the text view

**Solution:** Make sure you're in edit mode (button should show "👁️ View"). If in view mode, the text is read-only.

### Problem: Save button doesn't work

**Solution:**
1. Check you're in edit mode
2. Make sure you have write permissions for the file
3. Verify the file path still exists

### Problem: Backup wasn't created

**Possible causes:**
- No write permission in the directory
- Disk is full
- File path is invalid

**Solution:** Choose to save anyway (at your own risk) or fix the permission issue first.

### Problem: JSON won't validate

**Solution:**
1. Read the error message carefully
2. Use an online JSON validator (jsonlint.com)
3. Check for common errors: missing commas, quotes, brackets
4. Copy to a text editor with JSON support for syntax highlighting

### Problem: Lost unsaved changes

**Prevention:**
- Save frequently with `Ctrl+S`
- Watch for the "Modified" indicator
- Don't ignore unsaved changes warnings

## Advanced Usage

### Restoring from Backup

If you need to restore a backup:

1. **Option A: Through the App**
   - Use "Load JSON" to open the backup file
   - Use "Save As" to save it with the original name

2. **Option B: Manually**
   - Close the application
   - Delete or rename the current file
   - Rename the backup to the original filename
   - Reopen in the application

### Batch Editing Workflow

For multiple files:

1. Load first PDF and JSON pair
2. Make and save corrections
3. Note backup was created
4. Load next pair
5. Repeat

All backups accumulate in the directory for safety.

### Exporting Cleaned Data

After cleaning extracted data:

1. Make all corrections in edit mode
2. Save (creates backup of messy version)
3. Use "Save As" to export clean version
4. Use clean version for downstream processing
5. Keep backup for audit trail

## Safety Checklist

Before making critical edits:

- [ ] File is loaded successfully
- [ ] Original file is backed up manually (optional extra safety)
- [ ] JSON is currently valid
- [ ] You understand the structure
- [ ] You have write permissions
- [ ] Disk has enough space for backups

After saving:

- [ ] Backup was created successfully
- [ ] Backup filename is noted
- [ ] Changes are visible in tree view
- [ ] JSON is still valid
- [ ] Modified indicator is gone

## Getting Help

If you encounter issues with editing:

1. Check this guide for solutions
2. Verify your JSON syntax
3. Check file permissions
4. Look for backup files
5. Report bugs on GitHub with:
   - What you were trying to do
   - Error messages received
   - File size and structure
   - Whether backup was created

---

**Remember:** The automatic backup system is designed to protect your original data. Every save creates a timestamped backup, so you can always revert if needed!
