# Project Structure

## Overview

This document describes the structure and organization of the Split Panel Viewer package.

## Directory Tree

```
split-panel-ui/
│
├── split_panel_viewer/          # Main package directory
│   ├── __init__.py              # Package initialization, exports SplitPanelApp
│   ├── app.py                   # Main application with split-screen layout
│   │
│   ├── components/              # Reusable UI components
│   │   ├── __init__.py          # Component exports
│   │   ├── pdf_viewer.py        # PDF display component with navigation
│   │   └── json_viewer.py       # JSON display with tree/text views
│   │
│   └── utils/                   # Utility functions (extensible)
│       └── __init__.py
│
├── examples/                    # Example files for testing
│   └── sample.json              # Sample JSON file
│
├── tests/                       # Unit tests (future)
│
├── __main__.py                  # Module entry point (python -m split_panel_viewer)
├── run.py                       # Simple run script
├── setup.py                     # Package installation configuration
├── requirements.txt             # Python dependencies
│
├── README.md                    # Main documentation
├── QUICKSTART.md               # Quick start guide
├── PROJECT_STRUCTURE.md        # This file
├── LICENSE                      # MIT License
└── .gitignore                  # Git ignore patterns
```

## Module Descriptions

### Core Package (`split_panel_viewer/`)

#### `__init__.py`
- Package initialization
- Version information
- Exports main `SplitPanelApp` class

#### `app.py` (Main Application)
- **Class**: `SplitPanelApp`
- Manages the main application window
- Creates split-paned layout
- Handles file loading and menu system
- Implements keyboard shortcuts
- Coordinates PDF and JSON viewers

**Key Methods**:
- `__init__(root, pdf_file, json_file)` - Initialize app
- `load_pdf(file_path)` - Load PDF file
- `load_json(file_path)` - Load JSON file
- `run()` - Start main event loop

### Components (`split_panel_viewer/components/`)

#### `pdf_viewer.py`
- **Class**: `PDFViewer(ttk.Frame)`
- Displays PDF files with navigation controls
- Uses PyMuPDF for rendering
- Supports zoom and page navigation

**Key Methods**:
- `load_pdf(file_path)` - Load and display PDF
- `_render_page()` - Render current page
- `_next_page()` / `_previous_page()` - Navigation
- `_zoom_in()` / `_zoom_out()` - Zoom controls
- `clear()` - Clear current PDF

**Features**:
- Page-by-page navigation
- Zoom levels from 50% to 300%
- Scrollable canvas
- Page counter display

#### `json_viewer.py`
- **Class**: `JSONViewer(ttk.Frame)`
- Displays JSON data in multiple views
- Tree view for hierarchical data
- Text view with syntax highlighting

**Key Methods**:
- `load_json(file_path)` - Load and display JSON
- `_populate_tree()` - Build tree view
- `_populate_text()` - Build text view with highlighting
- `_search()` - Search functionality
- `clear()` - Clear current JSON

**Features**:
- Tree view with expandable nodes
- Raw JSON with syntax highlighting
- Search in both views
- Toggle between views

### Utilities (`split_panel_viewer/utils/`)

Currently empty but ready for:
- File validation utilities
- Custom data transformers
- Export/import helpers
- Configuration management

## Entry Points

### 1. Module Entry (`__main__.py`)
```bash
python -m split_panel_viewer [pdf_file] [json_file]
```

### 2. Run Script (`run.py`)
```bash
python run.py [pdf_file] [json_file]
```

### 3. Installed Command (after `pip install`)
```bash
split-panel-viewer [pdf_file] [json_file]
```

### 4. Python Library
```python
from split_panel_viewer import SplitPanelApp
app = SplitPanelApp(pdf_file="...", json_file="...")
app.run()
```

## Dependencies

### Required
- **PyMuPDF** (≥1.23.0): PDF rendering
- **Pillow** (≥10.0.0): Image processing
- **tkinter**: GUI framework (included with Python)

### Python Version
- Requires Python 3.8 or higher

## Configuration Files

### `setup.py`
- Package metadata
- Dependencies
- Entry points
- Installation configuration

### `requirements.txt`
- Development dependencies
- Version specifications

### `.gitignore`
- Python bytecode
- Virtual environments
- IDE files
- OS-specific files

## Data Flow

```
User Action
    ↓
SplitPanelApp (app.py)
    ↓
┌─────────────────┬─────────────────┐
│                 │                 │
PDFViewer         JSONViewer
    ↓                   ↓
PyMuPDF           json module
    ↓                   ↓
Canvas Display    Tree/Text View
```

## Extension Points

### Adding New Viewers

Create new viewer components in `components/`:

```python
# components/xml_viewer.py
class XMLViewer(ttk.Frame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        # Your implementation

    def load_xml(self, file_path):
        # Load and display XML
        pass
```

### Adding Utilities

Add helper functions in `utils/`:

```python
# utils/validators.py
def validate_json(file_path):
    # Validation logic
    pass
```

### Custom Themes

Modify the UI styling:

```python
# In app.py or a new theme module
style = ttk.Style()
style.theme_use('clam')  # or 'alt', 'default', 'classic'
```

## Testing Structure (Future)

```
tests/
├── __init__.py
├── test_pdf_viewer.py
├── test_json_viewer.py
├── test_app.py
└── fixtures/
    ├── sample.pdf
    └── sample.json
```

## Build and Distribution

### Development Installation
```bash
pip install -e .
```

### Building Distribution
```bash
python setup.py sdist bdist_wheel
```

### Installation from Package
```bash
pip install dist/split-panel-viewer-0.1.0.tar.gz
```

## Code Style

- **Docstrings**: Google style
- **Line length**: ~100 characters
- **Imports**: Standard library, third-party, local
- **Type hints**: Optional but encouraged

## Version History

- **0.1.0** (Current)
  - Initial release
  - PDF viewer with navigation and zoom
  - JSON viewer with tree and text modes
  - Split-screen interface
  - File loading dialogs
  - Keyboard shortcuts

## Future Enhancements

Planned additions to the structure:

1. `tests/` - Unit and integration tests
2. `docs/` - Sphinx documentation
3. `utils/validators.py` - File validation
4. `utils/exporters.py` - Export functionality
5. `components/diff_viewer.py` - Compare JSON files
6. `config/` - Configuration management
7. `themes/` - Custom UI themes

---

Last Updated: 2024-01-15
