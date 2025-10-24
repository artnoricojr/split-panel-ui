# Quick Start Guide

Get up and running with Split Panel Viewer in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- PyMuPDF (for PDF rendering)
- Pillow (for image processing)

## Step 2: Run the Application

### Option A: Simple run script

```bash
python run.py
```

### Option B: Run as module

```bash
python -m split_panel_viewer
```

### Option C: With example files

```bash
# First, place a PDF file in the examples/ folder
python run.py examples/sample.pdf examples/sample.json
```

## Step 3: Load Files

Once the application opens:

1. **Click "Load PDF"** to select a PDF file
2. **Click "Load JSON"** to select a JSON file

Or use **"Load Both"** to load matching files automatically!

## Step 4: Navigate and Review

### PDF Panel (Left)
- Use **Previous/Next** buttons to navigate pages
- Use **Zoom +/-** to adjust size
- Scroll to view large pages

### JSON Panel (Right)
- Switch between **Tree View** and **Raw JSON**
- Click nodes to expand/collapse in tree view
- Use **Search** to find specific content
- Click **Edit** button to modify JSON data
- Press **Ctrl+S** to save changes
- **Automatic backup** created before every save

## Example Usage

Here's a typical workflow:

```python
# Using as a Python library
from split_panel_viewer import SplitPanelApp

# Create the app
app = SplitPanelApp()

# Load your files
app.load_pdf("my_document.pdf")
app.load_json("extracted_data.json")

# Start the interface
app.run()
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+P` | Open PDF file |
| `Ctrl+J` | Open JSON file |
| `Ctrl+B` | Open both files |
| `Ctrl+S` | Save JSON changes |
| `Ctrl+L` | Clear all |
| `Ctrl+Q` | Quit |

## Common Use Cases

### 1. Validating PDF Extraction

```bash
python run.py invoice.pdf invoice_data.json
```

Review the extracted invoice data against the original PDF.

### 2. Reviewing Document Processing

Load a document and its extracted metadata to verify:
- Text extraction accuracy
- Table detection
- Image identification
- Structural analysis

### 3. Debugging Data Extraction

Compare what your extraction tool produced (JSON) against the source (PDF) to identify:
- Missing content
- Incorrect parsing
- Formatting issues

### 4. Editing Extracted Data

Fix errors directly in the viewer:

1. **Load your files** (PDF + JSON)
2. **Spot an error** while comparing
3. **Click "Edit"** button in JSON viewer
4. **Make corrections** in the text view
5. **Press Ctrl+S** to save
6. **Automatic backup** is created (e.g., `data_backup_20240115_143022.json`)
7. **Validation** ensures JSON is still valid

See [EDITING_GUIDE.md](EDITING_GUIDE.md) for detailed editing instructions.

## Tips

1. **Auto-detection**: If your JSON file has the same name as your PDF (e.g., `doc.pdf` and `doc.json`), the app will find it automatically when you use "Load Both"

2. **Resizable panels**: Drag the divider between panels to adjust the view

3. **Search in JSON**: Use the search box to quickly find specific keys or values

4. **Tree navigation**: In tree view, double-click to expand/collapse all children

## Troubleshooting

**Problem**: PDF doesn't display
- **Solution**: Make sure PyMuPDF is installed: `pip install PyMuPDF`

**Problem**: JSON shows as "Invalid JSON"
- **Solution**: Validate your JSON file at jsonlint.com

**Problem**: Application won't start
- **Solution**: Check Python version (need 3.8+): `python --version`

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the code in `split_panel_viewer/` to customize
- Create your own viewers by extending the components

## Need Help?

- Check the [README.md](README.md) for more details
- Look at example code in `examples/`
- Open an issue on GitHub

---

Happy reviewing! 🎉
