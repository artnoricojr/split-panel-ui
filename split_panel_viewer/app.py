"""
Main application module for Split Panel Viewer.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from .components import PDFViewer, JSONViewer


class SplitPanelApp:
    """Main application class for the split panel PDF/JSON viewer."""

    def __init__(self, root=None, pdf_file=None, json_file=None):
        """
        Initialize the application.

        Args:
            root: Tkinter root window (optional, will create if not provided)
            pdf_file: Initial PDF file to load (optional)
            json_file: Initial JSON file to load (optional)
        """
        self.root = root if root else tk.Tk()
        self.root.title("Split Panel Viewer - PDF & JSON")
        self.root.geometry("1400x800")

        self.pdf_file_path = None
        self.json_file_path = None

        self._setup_ui()
        self._setup_menu()

        # Load initial files if provided
        if pdf_file:
            self.load_pdf(pdf_file)
        if json_file:
            self.load_json(json_file)

    def _setup_ui(self):
        """Set up the main user interface."""
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True)

        # Toolbar
        toolbar = ttk.Frame(main_container)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        # File path displays
        path_frame = ttk.Frame(toolbar)
        path_frame.pack(fill=tk.X, pady=5)

        # PDF path
        pdf_path_frame = ttk.Frame(path_frame)
        pdf_path_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        ttk.Label(pdf_path_frame, text="PDF:", font=("Arial", 9, "bold")).pack(side=tk.LEFT)
        self.pdf_path_label = ttk.Label(pdf_path_frame, text="No file loaded",
                                        foreground="gray", font=("Arial", 9))
        self.pdf_path_label.pack(side=tk.LEFT, padx=5)

        # JSON path
        json_path_frame = ttk.Frame(path_frame)
        json_path_frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        ttk.Label(json_path_frame, text="JSON:", font=("Arial", 9, "bold")).pack(side=tk.LEFT)
        self.json_path_label = ttk.Label(json_path_frame, text="No file loaded",
                                         foreground="gray", font=("Arial", 9))
        self.json_path_label.pack(side=tk.LEFT, padx=5)

        # Buttons
        button_frame = ttk.Frame(toolbar)
        button_frame.pack(fill=tk.X, pady=5)

        ttk.Button(button_frame, text="📄 Load PDF",
                  command=self._browse_pdf).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="📋 Load JSON",
                  command=self._browse_json).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="📂 Load Both",
                  command=self._browse_both).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="🔄 Clear All",
                  command=self._clear_all).pack(side=tk.LEFT, padx=5)

        # Separator
        ttk.Separator(main_container, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=5)

        # Split paned window for PDF and JSON viewers
        self.paned_window = ttk.PanedWindow(main_container, orient=tk.HORIZONTAL)
        self.paned_window.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Left panel - PDF Viewer
        left_panel = ttk.Frame(self.paned_window, relief=tk.SOLID, borderwidth=1)
        self.pdf_viewer = PDFViewer(left_panel)
        self.pdf_viewer.pack(fill=tk.BOTH, expand=True)
        self.paned_window.add(left_panel, weight=1)

        # Right panel - JSON Viewer
        right_panel = ttk.Frame(self.paned_window, relief=tk.SOLID, borderwidth=1)
        self.json_viewer = JSONViewer(right_panel)
        self.json_viewer.pack(fill=tk.BOTH, expand=True)
        self.paned_window.add(right_panel, weight=1)

        # Status bar
        self.status_bar = ttk.Label(self.root, text="Ready", relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def _setup_menu(self):
        """Set up the application menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)

        file_menu.add_command(label="Open PDF...", command=self._browse_pdf, accelerator="Ctrl+P")
        file_menu.add_command(label="Open JSON...", command=self._browse_json, accelerator="Ctrl+J")
        file_menu.add_command(label="Open Both...", command=self._browse_both, accelerator="Ctrl+B")
        file_menu.add_separator()
        file_menu.add_command(label="Clear All", command=self._clear_all, accelerator="Ctrl+L")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit, accelerator="Ctrl+Q")

        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)

        view_menu.add_command(label="Reset Panel Sizes", command=self._reset_panels)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)

        help_menu.add_command(label="About", command=self._show_about)

        # Keyboard shortcuts
        self.root.bind('<Control-p>', lambda e: self._browse_pdf())
        self.root.bind('<Control-j>', lambda e: self._browse_json())
        self.root.bind('<Control-b>', lambda e: self._browse_both())
        self.root.bind('<Control-l>', lambda e: self._clear_all())
        self.root.bind('<Control-q>', lambda e: self.root.quit())

    def _browse_pdf(self):
        """Browse and load a PDF file."""
        file_path = filedialog.askopenfilename(
            title="Select PDF File",
            filetypes=[("PDF Files", "*.pdf"), ("All Files", "*.*")]
        )

        if file_path:
            self.load_pdf(file_path)

    def _browse_json(self):
        """Browse and load a JSON file."""
        file_path = filedialog.askopenfilename(
            title="Select JSON File",
            filetypes=[("JSON Files", "*.json"), ("All Files", "*.*")]
        )

        if file_path:
            self.load_json(file_path)

    def _browse_both(self):
        """Browse and load both PDF and JSON files from the same directory."""
        # Ask for PDF first
        pdf_path = filedialog.askopenfilename(
            title="Select PDF File",
            filetypes=[("PDF Files", "*.pdf"), ("All Files", "*.*")]
        )

        if not pdf_path:
            return

        # Try to find corresponding JSON file
        pdf_path_obj = Path(pdf_path)
        json_path = pdf_path_obj.with_suffix('.json')

        if json_path.exists():
            # Ask if user wants to use the auto-detected JSON file
            response = messagebox.askyesno(
                "JSON File Found",
                f"Found corresponding JSON file:\n{json_path.name}\n\nUse this file?"
            )

            if response:
                self.load_pdf(pdf_path)
                self.load_json(json_path)
                return

        # Ask for JSON file manually
        json_path = filedialog.askopenfilename(
            title="Select JSON File",
            initialdir=pdf_path_obj.parent,
            filetypes=[("JSON Files", "*.json"), ("All Files", "*.*")]
        )

        if pdf_path:
            self.load_pdf(pdf_path)
        if json_path:
            self.load_json(json_path)

    def load_pdf(self, file_path):
        """
        Load a PDF file into the viewer.

        Args:
            file_path: Path to the PDF file (str or Path object)

        Returns:
            bool: True if successful, False otherwise
        """
        if self.pdf_viewer.load_pdf(file_path):
            self.pdf_file_path = Path(file_path)
            self.pdf_path_label.config(
                text=str(self.pdf_file_path.name),
                foreground="black"
            )
            self.status_bar.config(text=f"Loaded PDF: {self.pdf_file_path.name}")
            return True
        return False

    def load_json(self, file_path):
        """
        Load a JSON file into the viewer.

        Args:
            file_path: Path to the JSON file (str or Path object)

        Returns:
            bool: True if successful, False otherwise
        """
        if self.json_viewer.load_json(file_path):
            self.json_file_path = Path(file_path)
            self.json_path_label.config(
                text=str(self.json_file_path.name),
                foreground="black"
            )
            self.status_bar.config(text=f"Loaded JSON: {self.json_file_path.name}")
            return True
        return False

    def _clear_all(self):
        """Clear both viewers."""
        self.pdf_viewer.clear()
        self.json_viewer.clear()

        self.pdf_file_path = None
        self.json_file_path = None

        self.pdf_path_label.config(text="No file loaded", foreground="gray")
        self.json_path_label.config(text="No file loaded", foreground="gray")

        self.status_bar.config(text="Cleared all")

    def _reset_panels(self):
        """Reset panel sizes to equal width."""
        # This is a bit of a hack, but it works
        self.root.update_idletasks()
        total_width = self.paned_window.winfo_width()
        self.paned_window.sashpos(0, total_width // 2)

    def _show_about(self):
        """Show about dialog."""
        about_text = """Split Panel Viewer
Version 0.1.0

A modular application for viewing PDF files
alongside their extracted JSON content.

Features:
• Side-by-side PDF and JSON viewing
• PDF page navigation and zoom
• JSON tree and raw text views
• Search functionality
• Keyboard shortcuts

Developed with Python and Tkinter"""

        messagebox.showinfo("About Split Panel Viewer", about_text)

    def run(self):
        """Start the application main loop."""
        self.root.mainloop()


def main():
    """Main entry point for the application."""
    import sys

    pdf_file = None
    json_file = None

    # Parse command line arguments
    if len(sys.argv) > 1:
        pdf_file = sys.argv[1]
    if len(sys.argv) > 2:
        json_file = sys.argv[2]

    # Create and run the application
    app = SplitPanelApp(pdf_file=pdf_file, json_file=json_file)
    app.run()


if __name__ == "__main__":
    main()
