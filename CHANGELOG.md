# Changelog

All notable changes to the Split Panel Viewer project will be documented in this file.

## [0.4.0] - 2024-01-15

### Added - Advanced Text Editor Features

#### Line Numbers
- **Line number display** on left side of Raw JSON editor
  - Always visible, no toggle needed
  - Automatically updates as you type
  - Synchronized scrolling with text
  - Read-only (can't accidentally edit)
  - Distinct gray background styling

#### Undo / Redo
- **Unlimited undo/redo** functionality
  - `Ctrl+Z` to undo changes
  - `Ctrl+Y` or `Ctrl+Shift+Z` to redo
  - Unlimited undo stack (memory permitting)
  - Session-based (clears on new file load)
  - Works with all editing operations

#### Find and Replace
- **Find dialog** (`Ctrl+F`)
  - Search for text in JSON editor
  - Case-sensitive option
  - Whole word matching option
  - Incremental search from cursor
  - Automatic wrap-around
  - Yellow highlighting of matches
  - Status messages showing position

- **Replace dialog** (`Ctrl+H`)
  - Replace single occurrence
  - Replace all occurrences
  - Same search options as Find
  - Shows replacement count
  - Undo support for replacements
  - Automatic syntax highlighting refresh

### Changed

#### Text Widget Enhancement
- Enabled `undo=True` parameter
- Set `maxundo=-1` for unlimited undo
- Added line number Text widget
- Modified scroll handling to sync line numbers
- Added event bindings for line number updates

#### User Interface
- Line numbers widget added to text container
- Modified text frame layout
- Added scroll synchronization between text and line numbers

#### Keyboard Shortcuts (New)
- `Ctrl+Z` - Undo
- `Ctrl+Y` - Redo
- `Ctrl+Shift+Z` - Redo (alternative)
- `Ctrl+F` - Open Find dialog
- `Ctrl+H` - Open Replace dialog

### Documentation

#### New Files
- **TEXT_EDITOR_GUIDE.md** (13KB): Complete guide to editor features
  - Line numbers explanation
  - Undo/Redo workflows
  - Find dialog usage
  - Replace dialog usage
  - Keyboard shortcuts
  - Examples and best practices

#### Updated Files
- **README.md**: Added editor features to feature list
- **setup.py**: Version bumped to 0.4.0
- **__init__.py**: Version bumped to 0.4.0

### Code Statistics

- **JSON Viewer**: 1157 lines (from 928, +229 lines)
- **New methods**: 3
  - `_update_line_numbers()`: Update line number display
  - `_on_text_scroll()`: Sync scrolling
  - `_undo()`: Undo operation
  - `_redo()`: Redo operation
  - `_show_search_replace()`: Find/Replace dialog
- **Enhanced methods**: 1
  - `_populate_text()`: Now updates line numbers

### Technical Details

#### Line Numbers Implementation
```
Text Container
├── Line Numbers Widget (width=5, read-only)
├── Main Text Widget (editable)
└── Scrollbar (controls both)
```

#### Scroll Synchronization
- Custom `_on_text_scroll()` method
- Scrollbar commands both text widgets
- Line numbers yview synced with main text
- Mouse wheel events update line numbers

#### Undo/Redo Stack
- Built-in tkinter Text widget undo
- Configured with unlimited stack
- Separate from save/load operations
- Clears on file reload

#### Find/Replace Dialog
- Modal Toplevel window
- Independent search state tracking
- Pattern matching with tkinter search
- Case-insensitive regex for Replace All
- Automatic highlighting and scrolling

## [0.3.0] - 2024-01-15

### Added - Table View & CSV Export

#### Core Functionality
- **Table View**: New spreadsheet-like view for editing JSON data
  - Radio button to switch to Table View
  - Third tab in notebook widget
  - Uses ttk.Treeview for grid display
  - Row numbers displayed in first column

#### Editing Features
- **Cell Editing**: Double-click cells to edit values
  - Entry widget overlays cell for editing
  - Press Enter to save, Escape to cancel
  - Only works when Edit mode is enabled
  - Real-time validation and updates

- **Real-Time Synchronization**:
  - Table edits immediately update JSON data
  - Tree View automatically refreshed
  - Raw JSON View automatically refreshed
  - DataFrame and JSON stay in sync

#### Data Conversion
- **JSON to DataFrame**:
  - Automatic conversion when JSON loaded
  - Handles lists of objects (most common)
  - Handles dictionaries with arrays
  - Handles single objects
  - Nested objects converted to JSON strings
  - All data treated as strings (no type conversion)

- **DataFrame to JSON**:
  - Updates JSON from table edits
  - Preserves original JSON structure
  - Parses JSON strings back to objects
  - Maintains data integrity

#### File Export
- **Automatic CSV Export**:
  - CSV file created when saving JSON
  - Same filename as JSON with .csv extension
  - UTF-8 encoding
  - All values exported as strings
  - Overwrites previous CSV on each save

- **JSON Export**:
  - Updated JSON saved to original file
  - Automatic backup created first
  - Validates JSON before saving
  - Preserves structure and formatting

#### New Methods Added
- `_json_to_dataframe()`: Convert JSON to pandas DataFrame
- `_populate_table()`: Display DataFrame in table widget
- `_on_table_double_click()`: Handle cell edit initiation
- `_finish_cell_edit()`: Save cell changes
- `_cancel_cell_edit()`: Cancel editing
- `_update_json_from_dataframe()`: Sync DataFrame to JSON
- `_export_to_csv()`: Export DataFrame to CSV file
- `_export_json_from_dataframe()`: Export DataFrame to JSON

### Changed

#### Dependencies
- **Added pandas** (>=2.0.0) for DataFrame functionality
- Updated requirements.txt
- Updated setup.py install_requires

#### User Interface
- Added "Table View" radio button to view selector
- Added third tab to notebook for table display
- Table view integrated with edit mode system
- Save confirmation shows CSV export path

#### JSON Viewer Component
- Extended from 595 to 929 lines (+334 lines)
- New instance variables: `dataframe`, `table_data_source`
- Enhanced `load_json()` to populate table
- Enhanced `_save()` to export CSV
- Enhanced `clear()` to clear table
- Modified `_switch_view()` to handle three views

### File Management

#### Save Behavior (Updated)
When saving after table edits:
1. Create backup: `filename_backup_TIMESTAMP.json`
2. Save JSON: `filename.json` (updated)
3. Export CSV: `filename.csv` (created/overwritten)

Example:
```
Before: data.json
After:  data.json (updated)
        data.csv (new)
        data_backup_20240115_143022.json (new)
```

### Documentation

#### New Files
- **TABLE_VIEW_GUIDE.md** (10KB): Comprehensive table view guide
  - JSON to table conversion rules
  - Cell editing workflow
  - CSV export behavior
  - Data type handling
  - Real-time sync explanation
  - Limitations and best practices

#### Updated Files
- **README.md**: Added table view features
- **requirements.txt**: Added pandas dependency
- **setup.py**: Added pandas, bumped version to 0.3.0
- **__init__.py**: Updated version to 0.3.0

### Limitations

The following limitations apply to Table View:
- Cannot add or delete rows
- Cannot add or delete columns
- Cannot load CSV files directly
- All data treated as strings (no automatic type conversion)
- Table structure determined by JSON structure

### Technical Details

#### Data Flow
```
JSON → pandas DataFrame → Table Widget
          ↓ (on edit)
    JSON ← DataFrame ← Cell Edit
          ↓ (on save)
    JSON File + CSV File
```

#### String-Based Storage
- All DataFrame values stored as strings
- Nested objects/arrays stored as JSON strings
- On export, JSON strings parsed back to objects
- CSV export maintains string format

### Code Statistics

- **JSON Viewer**: 929 lines (from 595, +334 lines)
- **New methods**: 8 methods for table functionality
- **New dependencies**: 1 (pandas)
- **New documentation**: 1 file (TABLE_VIEW_GUIDE.md)

## [0.2.0] - 2024-01-15

### Added - JSON Editing Features

#### Core Functionality
- **Edit Mode Toggle**: Switch between read-only view and editable mode
  - "✏️ Edit" button to enable editing
  - "👁️ View" button to return to read-only mode
  - Text widget locked when not in edit mode for safety

#### Saving Features
- **Save Button**: Save changes to the current file
- **Save As Button**: Save to a new file location
- **Keyboard Shortcut**: `Ctrl+S` to save quickly
- **Unsaved Changes Indicator**: Red "● Modified" label appears when changes are made

#### Safety Features
- **Automatic Backup System**:
  - Creates timestamped backup before every save
  - Format: `{filename}_backup_{YYYYMMDD}_{HHMMSS}.json`
  - Backups saved in same directory as original file
  - User confirmation message shows backup filename

- **JSON Validation**:
  - Validates JSON syntax before saving
  - Prevents saving malformed JSON
  - Shows detailed error messages
  - Option to continue editing if validation fails

- **Unsaved Changes Protection**:
  - Warning when switching from edit to view mode
  - Warning when clearing loaded files
  - Warning when loading new files
  - Options: Save, Discard, or Cancel

#### UI Enhancements
- Modified indicator in title area
- Edit/View mode toggle button
- Save and Save As buttons (enabled only in edit mode)
- Visual feedback for all operations

#### New Dependencies
- `shutil` (built-in): For creating file backups
- `datetime` (built-in): For timestamp generation
- `filedialog` from tkinter: For Save As dialog

### Changed

#### JSON Viewer Component (`json_viewer.py`)
- Text widget now starts in disabled (read-only) state
- Added state management for edit mode and unsaved changes
- Modified `clear()` method to check for unsaved changes
- Modified `load_json()` to reset edit state
- Enhanced `_populate_text()` to respect edit mode
- Added text modification tracking with `<<Modified>>` event

### Documentation

#### New Files
- **EDITING_GUIDE.md** (12KB): Comprehensive guide to editing features
  - Getting started with editing
  - Automatic backup system explained
  - JSON validation details
  - Workflow examples
  - Troubleshooting guide
  - Safety checklist

#### Updated Files
- **README.md**:
  - Added editing features to feature list
  - Updated keyboard shortcuts section
  - Added editing workflow to example section
  - Added reference to EDITING_GUIDE.md

- **QUICKSTART.md**:
  - Added editing features to JSON panel section
  - Updated keyboard shortcuts table
  - Added "Editing Extracted Data" use case
  - Added reference to EDITING_GUIDE.md

### Code Statistics

- **JSON Viewer**: Expanded from ~326 lines to 595 lines (+269 lines)
- **New Methods Added**: 6
  - `_toggle_edit_mode()`: Toggle between edit and view modes
  - `_update_ui_state()`: Update UI based on state
  - `_on_text_modified()`: Handle text modification events
  - `_create_backup()`: Create automatic backups
  - `_validate_json()`: Validate JSON syntax
  - `_save()`: Save changes to current file
  - `_save_as()`: Save to new file
- **Modified Methods**: 3
  - `load_json()`: Reset edit state on load
  - `_populate_text()`: Respect edit mode
  - `clear()`: Check for unsaved changes

### Security & Safety Improvements

1. **Data Protection**: Automatic backups prevent data loss
2. **Validation**: JSON validation prevents corrupt files
3. **User Warnings**: Multiple checkpoints before discarding changes
4. **Read-Only Default**: Files are read-only until explicitly edited
5. **Backup Confirmation**: User sees backup filename for verification

## [0.1.0] - 2024-01-15

### Initial Release

#### Features
- Split-screen interface for PDF and JSON viewing
- PDF viewer with page navigation and zoom controls
- JSON viewer with tree and text views
- Search functionality in JSON
- File loading dialogs
- Keyboard shortcuts
- Auto-detection of matching files
- Resizable panels

#### Components
- `PDFViewer`: PDF display component
- `JSONViewer`: JSON display component (read-only)
- `SplitPanelApp`: Main application

#### Documentation
- README.md
- QUICKSTART.md
- INSTALLATION.md
- PROJECT_STRUCTURE.md
- ARCHITECTURE.md
- LICENSE (MIT)

#### Dependencies
- PyMuPDF (>=1.23.0)
- Pillow (>=10.0.0)
- tkinter (built-in)

---

## Version Numbering

This project uses [Semantic Versioning](https://semver.org/):
- **MAJOR** version for incompatible API changes
- **MINOR** version for new functionality (backward compatible)
- **PATCH** version for bug fixes (backward compatible)

## Categories

- **Added**: New features
- **Changed**: Changes to existing functionality
- **Deprecated**: Soon-to-be removed features
- **Removed**: Removed features
- **Fixed**: Bug fixes
- **Security**: Security improvements
