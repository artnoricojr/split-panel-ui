# Installation Guide

Complete installation instructions for the Split Panel Viewer package.

## Prerequisites

- **Python 3.8 or higher**
- **pip** (Python package installer)
- **tkinter** (usually included with Python)

### Verify Python Installation

```bash
python --version
# Should show Python 3.8.0 or higher
```

### Verify tkinter Installation

```bash
python -m tkinter
# Should open a small test window
```

If tkinter is not installed:
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **macOS**: Included with Python from python.org
- **Windows**: Included with Python installer

## Installation Methods

### Method 1: Quick Start (Development)

For immediate use without installation:

```bash
# 1. Navigate to the project directory
cd split-panel-ui

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python run.py
```

**Dependencies installed**:
- PyMuPDF (≥1.23.0) - PDF rendering
- Pillow (≥10.0.0) - Image processing

### Method 2: Install as Package (Development Mode)

For development and testing:

```bash
# 1. Navigate to the project directory
cd split-panel-ui

# 2. Install in editable mode
pip install -e .

# 3. Run from anywhere
split-panel-viewer
```

**Benefits**:
- Can run from anywhere on your system
- Changes to code take effect immediately
- Proper package installation

### Method 3: Full Installation

For production use:

```bash
# 1. Navigate to the project directory
cd split-panel-ui

# 2. Install the package
pip install .

# 3. Run from anywhere
split-panel-viewer
```

### Method 4: Virtual Environment (Recommended)

Using a virtual environment keeps dependencies isolated:

#### On Windows:

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python run.py
```

#### On macOS/Linux:

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python run.py
```

## Verifying Installation

### Test 1: Import Package

```bash
python -c "from split_panel_viewer import SplitPanelApp; print('Success!')"
```

### Test 2: Check Dependencies

```bash
python -c "import fitz; import PIL; print('Dependencies OK')"
```

### Test 3: Run Application

```bash
python run.py
# Should open the GUI application
```

### Test 4: Check Version

```python
python -c "import split_panel_viewer; print(split_panel_viewer.__version__)"
# Should print: 0.1.0
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'fitz'"

**Solution**: Install PyMuPDF
```bash
pip install PyMuPDF
```

### Issue: "ModuleNotFoundError: No module named 'PIL'"

**Solution**: Install Pillow
```bash
pip install Pillow
```

### Issue: "ModuleNotFoundError: No module named 'tkinter'"

**Solution**: Install tkinter for your OS

**Ubuntu/Debian**:
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

**Fedora/RHEL**:
```bash
sudo dnf install python3-tkinter
```

**macOS**: Reinstall Python from python.org (includes tkinter)

**Windows**: Reinstall Python and check "tcl/tk and IDLE" option

### Issue: "Permission denied" when installing

**Solution**: Use user installation
```bash
pip install --user -r requirements.txt
```

Or use virtual environment (recommended)

### Issue: Old version of dependencies

**Solution**: Upgrade pip and reinstall
```bash
pip install --upgrade pip
pip install --upgrade -r requirements.txt
```

### Issue: Import errors on Windows with PyMuPDF

**Solution**: Install Visual C++ Redistributable
- Download from Microsoft's website
- Or install via: `pip install --upgrade PyMuPDF`

## Platform-Specific Notes

### Windows

- Use `python` command (not `python3`)
- Activate venv with `venv\Scripts\activate`
- May need to run as administrator for system-wide install

### macOS

- Use `python3` command
- May need to install Python from python.org for tkinter
- Activate venv with `source venv/bin/activate`

### Linux

- Use `python3` command
- Need to install python3-tk separately
- May need sudo for system-wide install

## Uninstallation

### If installed with pip:

```bash
pip uninstall split-panel-viewer
```

### If using virtual environment:

```bash
# Just delete the virtual environment folder
rm -rf venv  # macOS/Linux
rmdir /s venv  # Windows
```

### Clean up dependencies:

```bash
pip uninstall PyMuPDF Pillow
```

## Upgrading

### Update dependencies:

```bash
pip install --upgrade -r requirements.txt
```

### Reinstall package:

```bash
pip install --upgrade --force-reinstall .
```

## Development Setup

For contributing or modifying the code:

```bash
# 1. Clone/download the repository
cd split-panel-ui

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 3. Install in development mode with dependencies
pip install -e .

# 4. Install development tools (optional)
pip install pytest black flake8 mypy

# 5. Run tests (when available)
pytest tests/

# 6. Format code
black split_panel_viewer/

# 7. Run linter
flake8 split_panel_viewer/
```

## Docker Installation (Advanced)

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

# Install system dependencies for tkinter
RUN apt-get update && apt-get install -y \
    python3-tk \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy package files
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install package
RUN pip install .

# Run application
CMD ["split-panel-viewer"]
```

Build and run:
```bash
docker build -t split-panel-viewer .
docker run -it --rm split-panel-viewer
```

Note: GUI applications in Docker require X11 forwarding setup.

## Next Steps

After successful installation:

1. Read [QUICKSTART.md](QUICKSTART.md) for usage instructions
2. Check [README.md](README.md) for full documentation
3. Try the example files in `examples/`
4. Explore the code in `split_panel_viewer/`

## Getting Help

If you encounter issues:

1. Check this troubleshooting section
2. Verify Python version: `python --version`
3. Check installed packages: `pip list`
4. Review error messages carefully
5. Open an issue on GitHub with:
   - Error message
   - Python version
   - Operating system
   - Installation method used

---

Last Updated: 2024-01-15
