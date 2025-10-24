"""
PDF Viewer Component - Displays PDF files in a scrollable widget.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import fitz  # PyMuPDF
from pathlib import Path


class PDFViewer(ttk.Frame):
    """A widget for displaying PDF files with page navigation."""

    def __init__(self, parent, **kwargs):
        """
        Initialize the PDF viewer.

        Args:
            parent: Parent widget
            **kwargs: Additional arguments for ttk.Frame
        """
        super().__init__(parent, **kwargs)

        self.pdf_document = None
        self.current_page = 0
        self.total_pages = 0
        self.zoom_level = 1.0

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        # Title
        title_frame = ttk.Frame(self)
        title_frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(title_frame, text="PDF Viewer", font=("Arial", 12, "bold")).pack(side=tk.LEFT)

        # Control panel
        control_frame = ttk.Frame(self)
        control_frame.pack(fill=tk.X, padx=5, pady=5)

        # Navigation buttons
        self.prev_btn = ttk.Button(control_frame, text="◄ Previous", command=self._previous_page, state=tk.DISABLED)
        self.prev_btn.pack(side=tk.LEFT, padx=2)

        self.page_label = ttk.Label(control_frame, text="No PDF loaded")
        self.page_label.pack(side=tk.LEFT, padx=10)

        self.next_btn = ttk.Button(control_frame, text="Next ►", command=self._next_page, state=tk.DISABLED)
        self.next_btn.pack(side=tk.LEFT, padx=2)

        # Zoom controls
        ttk.Separator(control_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)

        ttk.Button(control_frame, text="Zoom -", command=self._zoom_out).pack(side=tk.LEFT, padx=2)
        self.zoom_label = ttk.Label(control_frame, text="100%")
        self.zoom_label.pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Zoom +", command=self._zoom_in).pack(side=tk.LEFT, padx=2)

        # Canvas with scrollbar for PDF display
        canvas_frame = ttk.Frame(self)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Scrollbars
        v_scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        h_scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)

        # Canvas
        self.canvas = tk.Canvas(canvas_frame, bg="gray",
                               yscrollcommand=v_scrollbar.set,
                               xscrollcommand=h_scrollbar.set)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        v_scrollbar.config(command=self.canvas.yview)
        h_scrollbar.config(command=self.canvas.xview)

        self.canvas_image = None

    def load_pdf(self, file_path):
        """
        Load a PDF file.

        Args:
            file_path: Path to the PDF file (str or Path object)

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                messagebox.showerror("Error", f"File not found: {file_path}")
                return False

            # Close existing document if any
            if self.pdf_document:
                self.pdf_document.close()

            # Open new document
            self.pdf_document = fitz.open(str(file_path))
            self.total_pages = len(self.pdf_document)
            self.current_page = 0
            self.zoom_level = 1.0

            # Update UI
            self._update_page_display()
            self._enable_controls()

            return True

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load PDF: {str(e)}")
            return False

    def _render_page(self):
        """Render the current page to the canvas."""
        if not self.pdf_document:
            return

        try:
            # Get the page
            page = self.pdf_document[self.current_page]

            # Create a transformation matrix for zoom
            mat = fitz.Matrix(self.zoom_level, self.zoom_level)

            # Render page to an image
            pix = page.get_pixmap(matrix=mat)

            # Convert to PIL Image
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(img)

            # Update canvas
            self.canvas.delete("all")
            self.canvas_image = self.canvas.create_image(0, 0, anchor=tk.NW, image=photo)
            self.canvas.image = photo  # Keep a reference

            # Update scroll region
            self.canvas.config(scrollregion=self.canvas.bbox(tk.ALL))

        except Exception as e:
            messagebox.showerror("Error", f"Failed to render page: {str(e)}")

    def _update_page_display(self):
        """Update the page label and render the current page."""
        if self.pdf_document:
            self.page_label.config(text=f"Page {self.current_page + 1} / {self.total_pages}")
            self._render_page()

    def _enable_controls(self):
        """Enable navigation controls."""
        if self.total_pages > 1:
            self.next_btn.config(state=tk.NORMAL if self.current_page < self.total_pages - 1 else tk.DISABLED)
            self.prev_btn.config(state=tk.NORMAL if self.current_page > 0 else tk.DISABLED)

    def _previous_page(self):
        """Navigate to the previous page."""
        if self.current_page > 0:
            self.current_page -= 1
            self._update_page_display()
            self._enable_controls()

    def _next_page(self):
        """Navigate to the next page."""
        if self.current_page < self.total_pages - 1:
            self.current_page += 1
            self._update_page_display()
            self._enable_controls()

    def _zoom_in(self):
        """Increase zoom level."""
        self.zoom_level = min(self.zoom_level + 0.25, 3.0)
        self.zoom_label.config(text=f"{int(self.zoom_level * 100)}%")
        self._render_page()

    def _zoom_out(self):
        """Decrease zoom level."""
        self.zoom_level = max(self.zoom_level - 0.25, 0.5)
        self.zoom_label.config(text=f"{int(self.zoom_level * 100)}%")
        self._render_page()

    def clear(self):
        """Clear the current PDF."""
        if self.pdf_document:
            self.pdf_document.close()
            self.pdf_document = None

        self.canvas.delete("all")
        self.current_page = 0
        self.total_pages = 0
        self.page_label.config(text="No PDF loaded")
        self.prev_btn.config(state=tk.DISABLED)
        self.next_btn.config(state=tk.DISABLED)
