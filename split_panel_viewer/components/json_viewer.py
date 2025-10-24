"""
JSON Viewer Component - Displays JSON files in a tree/text view.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path


class JSONViewer(ttk.Frame):
    """A widget for displaying JSON files with tree and text views."""

    def __init__(self, parent, **kwargs):
        """
        Initialize the JSON viewer.

        Args:
            parent: Parent widget
            **kwargs: Additional arguments for ttk.Frame
        """
        super().__init__(parent, **kwargs)

        self.json_data = None
        self.file_path = None

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        # Title
        title_frame = ttk.Frame(self)
        title_frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(title_frame, text="JSON Viewer", font=("Arial", 12, "bold")).pack(side=tk.LEFT)

        # View mode selector
        control_frame = ttk.Frame(self)
        control_frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(control_frame, text="View:").pack(side=tk.LEFT, padx=5)

        self.view_mode = tk.StringVar(value="tree")
        ttk.Radiobutton(control_frame, text="Tree View", variable=self.view_mode,
                       value="tree", command=self._switch_view).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(control_frame, text="Raw JSON", variable=self.view_mode,
                       value="text", command=self._switch_view).pack(side=tk.LEFT, padx=5)

        # Search functionality
        ttk.Separator(control_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)
        ttk.Label(control_frame, text="Search:").pack(side=tk.LEFT, padx=5)

        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(control_frame, textvariable=self.search_var, width=20)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        self.search_entry.bind('<Return>', lambda e: self._search())

        ttk.Button(control_frame, text="Find", command=self._search).pack(side=tk.LEFT, padx=2)

        # Notebook for different views
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Tree view tab
        tree_frame = ttk.Frame(self.notebook)
        self.notebook.add(tree_frame, text="Tree View")

        # Scrollbars for tree
        tree_scroll_y = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        tree_scroll_x = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        # Tree widget
        self.tree = ttk.Treeview(tree_frame,
                                 yscrollcommand=tree_scroll_y.set,
                                 xscrollcommand=tree_scroll_x.set,
                                 columns=("value",),
                                 show="tree headings")

        self.tree.heading("#0", text="Key")
        self.tree.heading("value", text="Value")
        self.tree.column("#0", width=300)
        self.tree.column("value", width=400)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        tree_scroll_y.config(command=self.tree.yview)
        tree_scroll_x.config(command=self.tree.xview)

        # Text view tab
        text_frame = ttk.Frame(self.notebook)
        self.notebook.add(text_frame, text="Raw JSON")

        # Scrollbar for text
        text_scroll = ttk.Scrollbar(text_frame, orient=tk.VERTICAL)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Text widget
        self.text = tk.Text(text_frame,
                           wrap=tk.NONE,
                           yscrollcommand=text_scroll.set,
                           font=("Courier New", 10))
        self.text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        text_scroll.config(command=self.text.yview)

        # Configure text tags for syntax highlighting
        self.text.tag_configure("key", foreground="#0066CC")
        self.text.tag_configure("string", foreground="#009900")
        self.text.tag_configure("number", foreground="#CC6600")
        self.text.tag_configure("boolean", foreground="#CC00CC")
        self.text.tag_configure("null", foreground="#999999")
        self.text.tag_configure("search_highlight", background="#FFFF00")

        # Set default view
        self.notebook.select(0)

    def load_json(self, file_path):
        """
        Load a JSON file.

        Args:
            file_path: Path to the JSON file (str or Path object)

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                messagebox.showerror("Error", f"File not found: {file_path}")
                return False

            # Read and parse JSON
            with open(file_path, 'r', encoding='utf-8') as f:
                self.json_data = json.load(f)

            self.file_path = file_path

            # Update displays
            self._populate_tree()
            self._populate_text()

            return True

        except json.JSONDecodeError as e:
            messagebox.showerror("Error", f"Invalid JSON: {str(e)}")
            return False
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load JSON: {str(e)}")
            return False

    def _populate_tree(self):
        """Populate the tree view with JSON data."""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)

        if self.json_data is None:
            return

        # Add root items
        if isinstance(self.json_data, dict):
            for key, value in self.json_data.items():
                self._add_tree_item("", key, value)
        elif isinstance(self.json_data, list):
            for idx, value in enumerate(self.json_data):
                self._add_tree_item("", f"[{idx}]", value)
        else:
            self.tree.insert("", tk.END, text="value", values=(str(self.json_data),))

    def _add_tree_item(self, parent, key, value):
        """
        Recursively add items to the tree.

        Args:
            parent: Parent tree item
            key: Item key/name
            value: Item value
        """
        if isinstance(value, dict):
            item = self.tree.insert(parent, tk.END, text=key, values=("{...}",))
            for k, v in value.items():
                self._add_tree_item(item, k, v)
        elif isinstance(value, list):
            item = self.tree.insert(parent, tk.END, text=key, values=(f"[...] ({len(value)} items)",))
            for idx, v in enumerate(value):
                self._add_tree_item(item, f"[{idx}]", v)
        else:
            value_str = json.dumps(value) if value is not None else "null"
            self.tree.insert(parent, tk.END, text=key, values=(value_str,))

    def _populate_text(self):
        """Populate the text view with formatted JSON."""
        self.text.delete(1.0, tk.END)

        if self.json_data is None:
            return

        # Format JSON with indentation
        formatted_json = json.dumps(self.json_data, indent=2, ensure_ascii=False)

        # Insert text
        self.text.insert(1.0, formatted_json)

        # Apply basic syntax highlighting
        self._apply_syntax_highlighting()

        # Make read-only
        self.text.config(state=tk.NORMAL)

    def _apply_syntax_highlighting(self):
        """Apply basic syntax highlighting to JSON text."""
        import re

        content = self.text.get(1.0, tk.END)

        # Highlight keys (simplified regex)
        for match in re.finditer(r'"([^"]+)"(?=\s*:)', content):
            start_idx = f"1.0 + {match.start()} chars"
            end_idx = f"1.0 + {match.end()} chars"
            self.text.tag_add("key", start_idx, end_idx)

        # Highlight string values
        for match in re.finditer(r':\s*"([^"]*)"', content):
            start_idx = f"1.0 + {match.start(1) - 1} chars"
            end_idx = f"1.0 + {match.end(1) + 1} chars"
            self.text.tag_add("string", start_idx, end_idx)

        # Highlight numbers
        for match in re.finditer(r':\s*(-?\d+\.?\d*)', content):
            start_idx = f"1.0 + {match.start(1)} chars"
            end_idx = f"1.0 + {match.end(1)} chars"
            self.text.tag_add("number", start_idx, end_idx)

        # Highlight booleans
        for match in re.finditer(r':\s*(true|false)', content):
            start_idx = f"1.0 + {match.start(1)} chars"
            end_idx = f"1.0 + {match.end(1)} chars"
            self.text.tag_add("boolean", start_idx, end_idx)

        # Highlight null
        for match in re.finditer(r':\s*(null)', content):
            start_idx = f"1.0 + {match.start(1)} chars"
            end_idx = f"1.0 + {match.end(1)} chars"
            self.text.tag_add("null", start_idx, end_idx)

    def _switch_view(self):
        """Switch between tree and text views."""
        if self.view_mode.get() == "tree":
            self.notebook.select(0)
        else:
            self.notebook.select(1)

    def _search(self):
        """Search for text in the JSON data."""
        search_term = self.search_var.get()
        if not search_term:
            return

        # Remove previous highlights
        self.text.tag_remove("search_highlight", 1.0, tk.END)

        if self.view_mode.get() == "text":
            # Search in text view
            start_pos = "1.0"
            while True:
                start_pos = self.text.search(search_term, start_pos, tk.END, nocase=True)
                if not start_pos:
                    break
                end_pos = f"{start_pos}+{len(search_term)}c"
                self.text.tag_add("search_highlight", start_pos, end_pos)
                start_pos = end_pos

            # Scroll to first match
            first_match = self.text.search(search_term, 1.0, tk.END, nocase=True)
            if first_match:
                self.text.see(first_match)
            else:
                messagebox.showinfo("Search", f"'{search_term}' not found")
        else:
            # Search in tree view
            self._search_tree("", search_term)

    def _search_tree(self, item, search_term):
        """
        Recursively search tree items.

        Args:
            item: Tree item to start search from
            search_term: Term to search for
        """
        children = self.tree.get_children(item)
        found = False

        for child in children:
            text = self.tree.item(child, "text")
            values = self.tree.item(child, "values")

            if search_term.lower() in text.lower() or \
               any(search_term.lower() in str(v).lower() for v in values):
                self.tree.selection_set(child)
                self.tree.see(child)
                found = True
                break

            if self._search_tree(child, search_term):
                found = True
                break

        return found

    def clear(self):
        """Clear the current JSON data."""
        self.json_data = None
        self.file_path = None

        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Clear text
        self.text.delete(1.0, tk.END)
