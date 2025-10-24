# Table View & CSV Export Guide

## Overview

The Table View feature provides a spreadsheet-like interface for editing JSON data with automatic CSV export capabilities.

## Key Features

✅ **Spreadsheet-style editing** - Double-click cells to edit
✅ **Real-time JSON sync** - Changes update Tree and Raw JSON views instantly
✅ **Automatic CSV export** - Saves CSV file when you save changes
✅ **Automatic backups** - Original JSON backed up before saving
✅ **String-based** - All data treated as strings (no type conversion)
✅ **No add/delete rows** - Edit existing data only

## Getting Started

### 1. Load JSON Data

```bash
python -m split_panel_viewer data.json
```

Or load through the GUI:
- Click "Load JSON" button
- Select your JSON file

### 2. Switch to Table View

- Click the **"Table View"** radio button in the control panel
- Or select the "Table View" tab

### 3. Enable Edit Mode

- Click the **"✏️ Edit"** button
- Button changes to **"👁️ View"**

### 4. Edit Cells

- **Double-click** any cell to edit
- Type your changes
- Press **Enter** to save or **Escape** to cancel
- Changes sync to JSON views in real-time!

### 5. Save Changes

- Press **Ctrl+S** or click **"💾 Save"**
- Automatic backup created: `data_backup_20240115_143022.json`
- JSON file saved: `data.json`
- CSV file exported: `data.csv`

## How Table View Works

### JSON to Table Conversion

The viewer converts JSON to a table using these rules:

#### Case 1: JSON is a List of Objects (Most Common)

**JSON:**
```json
[
  {"id": "1", "name": "Alice", "role": "Developer"},
  {"id": "2", "name": "Bob", "role": "Designer"}
]
```

**Table:**
| Row | id | name  | role      |
|-----|-----|-------|-----------|
| 0   | 1   | Alice | Developer |
| 1   | 2   | Bob   | Designer  |

#### Case 2: JSON is an Object with Arrays

**JSON:**
```json
{
  "users": [
    {"name": "Alice", "age": "30"},
    {"name": "Bob", "age": "25"}
  ],
  "metadata": {"version": "1.0"}
}
```

**Table:** (Shows first array found - "users")
| Row | name  | age |
|-----|-------|-----|
| 0   | Alice | 30  |
| 1   | Bob   | 25  |

#### Case 3: JSON is a Single Object

**JSON:**
```json
{
  "title": "My Document",
  "author": "John Doe",
  "year": "2024"
}
```

**Table:**
| Row | title       | author   | year |
|-----|-------------|----------|------|
| 0   | My Document | John Doe | 2024 |

### Handling Nested Objects

Nested objects are converted to JSON strings in cells:

**JSON:**
```json
[
  {
    "name": "Alice",
    "details": {"city": "NYC", "country": "USA"}
  }
]
```

**Table:**
| Row | name  | details                              |
|-----|-------|--------------------------------------|
| 0   | Alice | {"city": "NYC", "country": "USA"}    |

You can edit the JSON string directly in the cell!

## Editing Workflow

### Example: Correcting Extraction Errors

1. **Load files:**
   ```bash
   python -m split_panel_viewer invoice.pdf invoice.json
   ```

2. **Compare PDF (left) with Table (right):**
   - PDF shows: "Total: $1,234.56"
   - Table shows: "1234.56USD"

3. **Fix in table:**
   - Switch to Table View
   - Click Edit button
   - Double-click the cell
   - Change to: "1234.56"
   - Press Enter

4. **Verify JSON updated:**
   - Switch to Raw JSON view
   - See change reflected immediately

5. **Save:**
   - Press Ctrl+S
   - Backup: `invoice_backup_20240115_143022.json`
   - JSON: `invoice.json` (updated)
   - CSV: `invoice.csv` (created)

## Save Behavior

When you click Save (or press Ctrl+S):

### Files Created/Updated:

1. **Backup File** (created first)
   - Format: `filename_backup_YYYYMMDD_HHMMSS.json`
   - Contains original JSON before changes
   - Never overwritten

2. **JSON File** (updated)
   - Your original filename (e.g., `data.json`)
   - Contains updated data from table edits
   - Validated before saving

3. **CSV File** (created/overwritten)
   - Same name as JSON with `.csv` extension
   - Contains current table data
   - All values as strings
   - UTF-8 encoding

### Example:

**Before save:**
```
folder/
  └── data.json
```

**After first save:**
```
folder/
  ├── data.json              ← Updated
  ├── data.csv               ← NEW
  └── data_backup_20240115_143022.json  ← NEW
```

**After second save:**
```
folder/
  ├── data.json              ← Updated again
  ├── data.csv               ← Overwritten
  ├── data_backup_20240115_143022.json
  └── data_backup_20240115_145530.json  ← NEW
```

## Data Type Handling

**Important:** All data is treated as **strings**.

### Why Strings Only?

Per your requirements, the CSV export treats everything as strings to:
- Avoid type conversion errors
- Preserve exact formatting
- Maintain consistency

### Examples:

| JSON Value       | Table Display | CSV Value    | Back to JSON  |
|------------------|---------------|--------------|---------------|
| `123`            | "123"         | "123"        | "123" (string)|
| `true`           | "true"        | "true"       | "true" (string)|
| `null`           | "null"        | "null"       | "null" (string)|
| `"hello"`        | "hello"       | "hello"      | "hello"       |
| `{"a": 1}`       | "{"a": 1}"    | "{"a": 1}"   | {"a": 1} (object)|

**Note:** Nested objects/arrays are shown as JSON strings and parsed back correctly.

## Real-Time Synchronization

Changes in Table View automatically update other views:

```
User edits cell in Table View
         ↓
DataFrame updated
         ↓
JSON data updated from DataFrame
         ↓
     ┌────┴────┐
     ↓         ↓
Tree View  Raw JSON View
updated    updated
```

**Try it:**
1. Split your screen to see Table and Raw JSON tabs
2. Edit a cell in table
3. Press Enter
4. Switch to Raw JSON tab
5. See your change immediately!

## Limitations

### What You CANNOT Do:

❌ **Add rows** - Row count is fixed
❌ **Delete rows** - Cannot remove data
❌ **Add columns** - Column structure from JSON
❌ **Delete columns** - Structure preserved
❌ **Load CSV directly** - JSON files only
❌ **Type conversion** - All values are strings

### What You CAN Do:

✅ **Edit cell values** - Any cell can be modified
✅ **Edit nested JSON** - Edit JSON strings in cells
✅ **Real-time preview** - See changes in other views
✅ **Export to CSV** - Automatic on save
✅ **Undo edits** - Before saving, reload the file
✅ **Multiple saves** - Each creates a new backup

## Tips & Best Practices

### 1. Use Table View For:

- **Tabular data** - Lists of objects with consistent structure
- **Quick edits** - Changing values in multiple records
- **Comparing rows** - Side-by-side data review
- **CSV export** - When you need spreadsheet format

### 2. Use Raw JSON View For:

- **Structural changes** - Adding/removing fields
- **Complex nesting** - Deep object hierarchies
- **Type-specific edits** - When types matter

### 3. Before Large Edits:

- Manual backup (copy file first)
- Test on small dataset
- Verify JSON structure after save

### 4. Working with Nested Data:

If you have complex nested structures:
1. Edit in Table View (shows as JSON string)
2. Or switch to Raw JSON for easier editing
3. Use search to find specific nested values

### 5. CSV Export Tips:

- CSV is created automatically - don't manually create it
- CSV is overwritten each save
- Use CSV for downstream processing
- Use JSON for accurate data preservation

## Troubleshooting

### Problem: Table view is empty

**Cause:** JSON structure not convertible to table

**Solutions:**
- Check if JSON contains arrays
- Use Tree or Raw JSON view instead
- Restructure JSON to have array of objects

### Problem: Can't edit cells

**Solution:** Enable Edit mode first (click "✏️ Edit" button)

### Problem: Changes not saving

**Check:**
- Edit mode is enabled
- JSON is valid (check Raw JSON view)
- File path has write permissions

### Problem: Nested object hard to edit

**Solutions:**
- Copy cell value to text editor
- Edit the JSON string
- Paste back into cell
- Or use Raw JSON view instead

### Problem: Lost changes after switching views

**Note:** Changes are saved! Switching views is safe when in edit mode. If you see old data, try:
- Click away and back to cell
- Switch to another view and back
- Save and reload file

### Problem: CSV not created

**Causes:**
- Table view not populated (JSON not convertible)
- Save operation failed
- Permission issues

**Solution:** Check status messages and error dialogs

## Keyboard Shortcuts

| Shortcut       | Action                                    |
|----------------|-------------------------------------------|
| Double-click   | Start editing cell (in edit mode)        |
| Enter          | Save cell edit                            |
| Escape         | Cancel cell edit                          |
| Ctrl+S         | Save all changes (JSON + CSV)             |
| Tab            | Move to next cell (standard navigation)   |

## Example Workflows

### Workflow 1: Data Correction

**Scenario:** Fix typos in extracted data

1. Load JSON with extraction results
2. Switch to Table View
3. Enable Edit mode
4. Scan through rows
5. Double-click cells with errors
6. Make corrections
7. Press Enter after each edit
8. Save when done (Ctrl+S)
9. Both JSON and CSV updated

### Workflow 2: Bulk Export to CSV

**Scenario:** Need CSV for Excel/Sheets

1. Load JSON file
2. Verify data in Table View
3. No editing needed? Just save once
4. CSV created automatically
5. Open CSV in Excel/Sheets

### Workflow 3: Round-trip Editing

**Scenario:** Edit in Excel, import back

**Current limitation:** Cannot load CSV back into viewer

**Workaround:**
1. Export JSON to CSV (save in viewer)
2. Edit CSV in Excel
3. Use external tool to convert CSV back to JSON
4. Load new JSON in viewer
5. Verify and save

### Workflow 4: Progressive Review

**Scenario:** Review and correct page by page

1. Load PDF + JSON
2. Table View on right, PDF on left
3. Enable Edit mode
4. Check row 0 against PDF page 1
5. Edit if needed
6. Move to row 1, PDF page 2
7. Continue through dataset
8. Save when complete
9. All backups preserved for audit

## Advanced: Understanding the Data Flow

```
JSON File (on disk)
      ↓
Load into viewer
      ↓
JSON Data (in memory)
      ↓
Convert to pandas DataFrame
      ├─→ Tree View (read-only)
      ├─→ Raw JSON View (editable)
      └─→ Table View (editable)

When you edit in Table:
      ↓
DataFrame updated
      ↓
JSON Data updated (in memory)
      ├─→ Tree View refreshed
      └─→ Raw JSON refreshed

When you Save:
      ↓
1. Backup original → data_backup_TIMESTAMP.json
2. Save JSON → data.json
3. Export CSV → data.csv
```

## Getting Help

If you encounter issues:

1. Check JSON structure is compatible
2. Verify edit mode is enabled
3. Look for error messages
4. Check file permissions
5. Review backup files if needed
6. See [EDITING_GUIDE.md](EDITING_GUIDE.md) for general editing help

---

**Version:** 0.3.0
**Feature:** Table View with CSV Export
**Updated:** 2024-01-15
