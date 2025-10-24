# Changelog

All notable changes to the Split Panel Viewer project will be documented in this file.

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
