# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Split Panel Viewer                           │
│                     (SplitPanelApp)                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────────────┐    ┌──────────────────────────┐   │
│  │                        │    │                          │   │
│  │    PDF Viewer          │    │     JSON Viewer          │   │
│  │    (PDFViewer)         │    │     (JSONViewer)         │   │
│  │                        │    │                          │   │
│  ├────────────────────────┤    ├──────────────────────────┤   │
│  │                        │    │                          │   │
│  │ • Page Navigation      │    │ • Tree View              │   │
│  │ • Zoom Controls        │    │ • Text View              │   │
│  │ • PDF Rendering        │    │ • Syntax Highlighting    │   │
│  │ • Scroll Support       │    │ • Search Function        │   │
│  │                        │    │                          │   │
│  └────────────────────────┘    └──────────────────────────┘   │
│           │                              │                      │
│           ├──────────────┬───────────────┤                     │
│           ▼              ▼               ▼                      │
│  ┌─────────────┐  ┌───────────┐  ┌────────────┐              │
│  │  PyMuPDF    │  │  Tkinter  │  │   JSON     │              │
│  │   (fitz)    │  │  Canvas   │  │  Parser    │              │
│  │             │  │  Widgets  │  │            │              │
│  └─────────────┘  └───────────┘  └────────────┘              │
└─────────────────────────────────────────────────────────────────┘
```

## Component Hierarchy

```
SplitPanelApp (app.py)
│
├── Menu Bar
│   ├── File Menu
│   │   ├── Open PDF
│   │   ├── Open JSON
│   │   ├── Open Both
│   │   └── Exit
│   ├── View Menu
│   │   └── Reset Panels
│   └── Help Menu
│       └── About
│
├── Toolbar
│   ├── File Path Labels
│   │   ├── PDF Path
│   │   └── JSON Path
│   └── Action Buttons
│       ├── Load PDF
│       ├── Load JSON
│       ├── Load Both
│       └── Clear All
│
├── Split Paned Window
│   ├── Left Panel: PDFViewer
│   │   ├── Title Frame
│   │   ├── Control Panel
│   │   │   ├── Navigation Buttons
│   │   │   ├── Page Label
│   │   │   └── Zoom Controls
│   │   └── Canvas (with scrollbars)
│   │
│   └── Right Panel: JSONViewer
│       ├── Title Frame
│       ├── Control Panel
│       │   ├── View Mode Selector
│       │   └── Search Box
│       └── Notebook (Tabbed Views)
│           ├── Tree View Tab
│           │   └── Treeview Widget
│           └── Raw JSON Tab
│               └── Text Widget
│
└── Status Bar
```

## Data Flow

### Loading PDF File

```
User Action (Browse/Click)
    ↓
SplitPanelApp._browse_pdf()
    ↓
SplitPanelApp.load_pdf(file_path)
    ↓
PDFViewer.load_pdf(file_path)
    ↓
PyMuPDF (fitz.open())
    ↓
PDFViewer._render_page()
    ↓
Page → PIL Image → ImageTk → Canvas
    ↓
Display to User
```

### Loading JSON File

```
User Action (Browse/Click)
    ↓
SplitPanelApp._browse_json()
    ↓
SplitPanelApp.load_json(file_path)
    ↓
JSONViewer.load_json(file_path)
    ↓
json.load() → Parse JSON
    ↓
├─→ JSONViewer._populate_tree() → Tree View
└─→ JSONViewer._populate_text() → Text View
    ↓
Display to User
```

## Class Relationships

```
┌─────────────────────┐
│  SplitPanelApp      │
│  (Main App)         │
└─────────────────────┘
         │
         │ has-a
         ├──────────────┬──────────────┐
         ▼              ▼              ▼
┌───────────────┐ ┌──────────┐ ┌─────────────┐
│  PDFViewer    │ │ JSONView │ │ File Dialogs│
│  (Component)  │ │ (Comp.)  │ │  (tkinter)  │
└───────────────┘ └──────────┘ └─────────────┘
         │              │
         │ uses         │ uses
         ▼              ▼
┌───────────────┐ ┌─────────────┐
│   PyMuPDF     │ │ json module │
│   Pillow      │ │             │
└───────────────┘ └─────────────┘
```

## Design Patterns

### 1. **Component Pattern**
- `PDFViewer` and `JSONViewer` are reusable components
- Inherit from `ttk.Frame`
- Self-contained with their own UI and logic
- Can be used independently or together

### 2. **Observer Pattern** (Implicit)
- UI events trigger callbacks
- Button clicks → methods
- Keyboard shortcuts → handlers
- File loading → status updates

### 3. **Model-View Pattern**
- **Model**: PDF document, JSON data
- **View**: Canvas rendering, Tree/Text display
- Separation of data from presentation

## Module Dependencies

```
split_panel_viewer/
│
├── __init__.py
│   └── exports: SplitPanelApp
│
├── app.py
│   ├── imports: tkinter, filedialog
│   ├── imports: PDFViewer, JSONViewer
│   └── exports: SplitPanelApp, main()
│
├── components/
│   ├── __init__.py
│   │   └── exports: PDFViewer, JSONViewer
│   │
│   ├── pdf_viewer.py
│   │   ├── imports: tkinter, PIL, fitz
│   │   └── exports: PDFViewer
│   │
│   └── json_viewer.py
│       ├── imports: tkinter, json
│       └── exports: JSONViewer
│
└── utils/
    └── __init__.py
```

## External Dependencies

```
┌──────────────────────┐
│  Split Panel Viewer  │
└──────────────────────┘
          │
          ├─── PyMuPDF (fitz)
          │    • PDF file opening
          │    • Page rendering
          │    • Image extraction
          │
          ├─── Pillow (PIL)
          │    • Image format conversion
          │    • RGB processing
          │    • ImageTk for display
          │
          └─── Tkinter
               • GUI framework
               • Widgets (Frame, Canvas, etc.)
               • Event handling
               • File dialogs
```

## Event Flow

### User Interaction Flow

```
┌──────────────┐
│ User Action  │
└──────┬───────┘
       │
       ├─── Button Click ──→ Command Callback
       │                     └─→ Update UI
       │
       ├─── Keyboard ──→ Binding Handler
       │               └─→ Execute Action
       │
       ├─── Menu Select ──→ Menu Command
       │                  └─→ Open Dialog
       │
       └─── Mouse Events ──→ Canvas/Tree Events
                           └─→ Scroll/Select
```

## File Processing Pipeline

### PDF Processing

```
File Path
   ↓
fitz.open() → PyMuPDF Document Object
   ↓
Select Page → Page Object
   ↓
Apply Zoom → Transformation Matrix
   ↓
Render → Pixmap (pixel data)
   ↓
Convert → PIL Image
   ↓
Create → ImageTk.PhotoImage
   ↓
Display → Canvas Widget
```

### JSON Processing

```
File Path
   ↓
Read File → Text Content
   ↓
json.load() → Python Dict/List
   ↓
   ├─→ Tree View Path
   │   └─→ Recursive Tree Building
   │       └─→ Treeview Widget
   │
   └─→ Text View Path
       └─→ json.dumps(indent=2)
           └─→ Syntax Highlighting
               └─→ Text Widget
```

## Error Handling Strategy

```
User Action
    ↓
Try: Operation
    ├─→ Success → Update UI → Status Message
    │
    └─→ Exception
        ├─→ Catch Specific Errors
        │   ├─→ FileNotFoundError
        │   ├─→ JSONDecodeError
        │   └─→ fitz.Error
        │
        └─→ Show Error Dialog
            └─→ Return to Safe State
```

## State Management

### Application State

```python
SplitPanelApp:
    - root: Tk()
    - pdf_file_path: Path | None
    - json_file_path: Path | None
    - pdf_viewer: PDFViewer
    - json_viewer: JSONViewer
```

### PDFViewer State

```python
PDFViewer:
    - pdf_document: fitz.Document | None
    - current_page: int
    - total_pages: int
    - zoom_level: float
```

### JSONViewer State

```python
JSONViewer:
    - json_data: dict | list | None
    - file_path: Path | None
    - view_mode: "tree" | "text"
```

## Extension Points

### 1. Adding New Viewers

```python
# Create new viewer component
class XMLViewer(ttk.Frame):
    def load_xml(self, file_path):
        pass

# Add to SplitPanelApp
self.xml_viewer = XMLViewer(panel)
```

### 2. Adding New Features

```python
# Add export functionality
class PDFViewer:
    def export_current_page(self):
        # Export as image
        pass

# Add comparison mode
class JSONViewer:
    def compare_with(self, other_json):
        # Show differences
        pass
```

### 3. Custom Themes

```python
# Create theme configuration
class Theme:
    def apply(self, root):
        style = ttk.Style(root)
        style.configure(...)
```

## Performance Considerations

### PDF Rendering
- **Lazy Loading**: Pages rendered on demand
- **Caching**: Could add page cache for faster navigation
- **Resolution**: Zoom affects render time

### JSON Display
- **Tree Building**: Recursive, O(n) complexity
- **Large Files**: May be slow for very large JSON
- **Search**: Linear search, could be optimized

## Security Considerations

1. **File Validation**
   - Check file extensions
   - Validate file sizes
   - Handle malformed files

2. **Path Safety**
   - Use `pathlib.Path`
   - Validate file paths
   - Prevent directory traversal

3. **Resource Limits**
   - Limit PDF page count
   - Limit JSON file size
   - Timeout for operations

## Future Architecture Enhancements

1. **Plugin System**
   ```
   plugins/
   ├── viewers/
   ├── exporters/
   └── validators/
   ```

2. **Event Bus**
   ```
   Central event system for component communication
   ```

3. **Configuration System**
   ```
   YAML/JSON based configuration
   User preferences
   Theme settings
   ```

4. **Async Operations**
   ```
   Background file loading
   Progressive rendering
   Non-blocking UI
   ```

---

Last Updated: 2024-01-15
