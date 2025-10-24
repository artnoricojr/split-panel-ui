"""
JSON Viewer Component - Displays JSON files in a tree/text view with editing capabilities.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from pathlib import Path
from datetime import datetime
import shutil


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
        self.has_unsaved_changes = False
        self.edit_mode = False

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        # Title
        title_frame = ttk.Frame(self)
        title_frame.pack(fill=tk.X, padx=5, pady=5)

        self.title_label = ttk.Label(title_frame, text="JSON Viewer", font=("Arial", 12, "bold"))
        self.title_label.pack(side=tk.LEFT)

        self.modified_label = ttk.Label(title_frame, text="", foreground="red", font=("Arial", 10, "bold"))
        self.modified_label.pack(side=tk.LEFT, padx=5)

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

        # Edit and save controls
        ttk.Separator(control_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)

        self.edit_button = ttk.Button(control_frame, text="✏️ Edit", command=self._toggle_edit_mode)
        self.edit_button.pack(side=tk.LEFT, padx=2)

        self.save_button = ttk.Button(control_frame, text="💾 Save", command=self._save, state=tk.DISABLED)
        self.save_button.pack(side=tk.LEFT, padx=2)

        self.save_as_button = ttk.Button(control_frame, text="Save As...", command=self._save_as, state=tk.DISABLED)
        self.save_as_button.pack(side=tk.LEFT, padx=2)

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

        # Track text changes
        self.text.bind('<<Modified>>', self._on_text_modified)

        # Keyboard shortcuts
        self.text.bind('<Control-s>', lambda e: self._save())
        self.text.bind('<Control-S>', lambda e: self._save())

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

            # Reset edit mode and unsaved changes
            self.has_unsaved_changes = False
            self.edit_mode = False
            self._update_ui_state()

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

        # Set to read-only or editable based on edit mode
        if self.edit_mode:
            self.text.config(state=tk.NORMAL)
        else:
            self.text.config(state=tk.DISABLED)

        # Reset modified flag after initial population
        self.text.edit_modified(False)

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

    def _toggle_edit_mode(self):
        """Toggle between view and edit modes."""
        if self.edit_mode:
            # Switching to view mode - check for unsaved changes
            if self.has_unsaved_changes:
                response = messagebox.askyesnocancel(
                    "Unsaved Changes",
                    "You have unsaved changes. Do you want to save before switching to view mode?"
                )
                if response is None:  # Cancel
                    return
                elif response:  # Yes - save
                    if not self._save():
                        return  # Don't switch if save failed

            self.edit_mode = False
            self.edit_button.config(text="✏️ Edit")
            self.text.config(state=tk.DISABLED)
        else:
            # Switching to edit mode
            if not self.file_path:
                messagebox.showwarning("No File", "Please load a JSON file first.")
                return

            self.edit_mode = True
            self.edit_button.config(text="👁️ View")
            self.text.config(state=tk.NORMAL)

        self._update_ui_state()

    def _update_ui_state(self):
        """Update UI elements based on current state."""
        # Update modified indicator
        if self.has_unsaved_changes:
            self.modified_label.config(text="● Modified")
        else:
            self.modified_label.config(text="")

        # Update save buttons
        if self.edit_mode and self.file_path:
            self.save_button.config(state=tk.NORMAL)
            self.save_as_button.config(state=tk.NORMAL)
        else:
            self.save_button.config(state=tk.DISABLED)
            self.save_as_button.config(state=tk.DISABLED)

    def _on_text_modified(self, event=None):
        """Handle text modification events."""
        if self.text.edit_modified() and self.edit_mode:
            if not self.has_unsaved_changes:
                self.has_unsaved_changes = True
                self._update_ui_state()

    def _create_backup(self, file_path):
        """
        Create a backup of the original file.

        Args:
            file_path: Path to the file to backup

        Returns:
            Path: Path to the backup file, or None if backup failed
        """
        try:
            file_path = Path(file_path)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = file_path.parent / f"{file_path.stem}_backup_{timestamp}{file_path.suffix}"

            shutil.copy2(file_path, backup_path)
            return backup_path

        except Exception as e:
            messagebox.showerror("Backup Error", f"Failed to create backup: {str(e)}")
            return None

    def _validate_json(self, text):
        """
        Validate JSON text.

        Args:
            text: JSON text to validate

        Returns:
            tuple: (is_valid, data_or_error)
        """
        try:
            data = json.loads(text)
            return True, data
        except json.JSONDecodeError as e:
            return False, str(e)

    def _save(self):
        """
        Save changes to the current file.

        Returns:
            bool: True if save was successful, False otherwise
        """
        if not self.file_path:
            messagebox.showwarning("No File", "No file is currently loaded.")
            return False

        if not self.edit_mode:
            messagebox.showinfo("Not in Edit Mode", "Switch to edit mode to make changes.")
            return False

        # Get text content
        content = self.text.get(1.0, tk.END).strip()

        # Validate JSON
        is_valid, result = self._validate_json(content)
        if not is_valid:
            response = messagebox.askyesno(
                "Invalid JSON",
                f"The JSON is invalid:\n\n{result}\n\nDo you want to continue editing?",
                icon=messagebox.ERROR
            )
            return False

        # Create backup
        backup_path = self._create_backup(self.file_path)
        if not backup_path:
            response = messagebox.askyesno(
                "Backup Failed",
                "Failed to create backup. Do you want to save anyway?"
            )
            if not response:
                return False
        else:
            # Show backup confirmation
            messagebox.showinfo(
                "Backup Created",
                f"Backup saved to:\n{backup_path.name}",
                parent=self.winfo_toplevel()
            )

        # Save to file
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)

            # Update internal data
            self.json_data = result

            # Update tree view
            self._populate_tree()

            # Reset modified state
            self.has_unsaved_changes = False
            self.text.edit_modified(False)
            self._update_ui_state()

            messagebox.showinfo("Saved", f"Changes saved to:\n{self.file_path.name}")
            return True

        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save file: {str(e)}")
            return False

    def _save_as(self):
        """Save the JSON to a new file."""
        if not self.edit_mode:
            messagebox.showinfo("Not in Edit Mode", "Switch to edit mode to make changes.")
            return False

        # Get text content
        content = self.text.get(1.0, tk.END).strip()

        # Validate JSON
        is_valid, result = self._validate_json(content)
        if not is_valid:
            messagebox.showerror("Invalid JSON", f"The JSON is invalid:\n\n{result}")
            return False

        # Ask for new file path
        initial_dir = self.file_path.parent if self.file_path else Path.home()
        initial_file = f"{self.file_path.stem}_edited{self.file_path.suffix}" if self.file_path else "edited.json"

        new_file_path = filedialog.asksaveasfilename(
            title="Save JSON As",
            initialdir=initial_dir,
            initialfile=initial_file,
            defaultextension=".json",
            filetypes=[("JSON Files", "*.json"), ("All Files", "*.*")]
        )

        if not new_file_path:
            return False

        # Save to new file
        try:
            with open(new_file_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)

            # Update current file path and data
            self.file_path = Path(new_file_path)
            self.json_data = result

            # Update tree view
            self._populate_tree()

            # Reset modified state
            self.has_unsaved_changes = False
            self.text.edit_modified(False)
            self._update_ui_state()

            messagebox.showinfo("Saved", f"File saved as:\n{self.file_path.name}")
            return True

        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save file: {str(e)}")
            return False

    def clear(self):
        """Clear the current JSON data."""
        # Check for unsaved changes
        if self.has_unsaved_changes:
            response = messagebox.askyesnocancel(
                "Unsaved Changes",
                "You have unsaved changes. Do you want to save before clearing?"
            )
            if response is None:  # Cancel
                return False
            elif response:  # Yes - save
                if not self._save():
                    return False

        self.json_data = None
        self.file_path = None
        self.has_unsaved_changes = False
        self.edit_mode = False

        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Clear text
        self.text.config(state=tk.NORMAL)
        self.text.delete(1.0, tk.END)
        self.text.config(state=tk.DISABLED)

        self._update_ui_state()
        return True
