"""
JSON Viewer Component - Displays JSON files in tree/text/table views with editing capabilities.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from pathlib import Path
from datetime import datetime
import shutil
import pandas as pd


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
        self.dataframe = None  # Pandas DataFrame for table view
        self.table_data_source = None  # Track which JSON path is being displayed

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
        ttk.Radiobutton(control_frame, text="Table View", variable=self.view_mode,
                       value="table", command=self._switch_view).pack(side=tk.LEFT, padx=5)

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

        # Container for line numbers and text
        text_container = ttk.Frame(text_frame)
        text_container.pack(fill=tk.BOTH, expand=True)

        # Line numbers
        self.line_numbers = tk.Text(text_container,
                                    width=5,
                                    padx=3,
                                    takefocus=0,
                                    border=0,
                                    background='#f0f0f0',
                                    foreground='#666666',
                                    state='disabled',
                                    wrap=tk.NONE,
                                    font=("Courier New", 10))
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

        # Scrollbar for text
        text_scroll = ttk.Scrollbar(text_container, orient=tk.VERTICAL)
        text_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Text widget with undo enabled
        self.text = tk.Text(text_container,
                           wrap=tk.NONE,
                           yscrollcommand=text_scroll.set,
                           font=("Courier New", 10),
                           undo=True,
                           maxundo=-1)
        self.text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        text_scroll.config(command=self._on_text_scroll)

        # Sync line numbers on scroll and content change
        self.text.bind('<KeyRelease>', self._update_line_numbers)
        self.text.bind('<MouseWheel>', self._update_line_numbers)
        self.text.bind('<Button-4>', self._update_line_numbers)  # Linux scroll up
        self.text.bind('<Button-5>', self._update_line_numbers)  # Linux scroll down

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

        # Undo/Redo shortcuts
        self.text.bind('<Control-z>', lambda e: self._undo())
        self.text.bind('<Control-Z>', lambda e: self._undo())
        self.text.bind('<Control-y>', lambda e: self._redo())
        self.text.bind('<Control-Y>', lambda e: self._redo())
        self.text.bind('<Control-Shift-Z>', lambda e: self._redo())

        # Search/Replace shortcuts
        self.text.bind('<Control-f>', lambda e: self._show_search_replace())
        self.text.bind('<Control-F>', lambda e: self._show_search_replace())
        self.text.bind('<Control-h>', lambda e: self._show_search_replace(replace=True))
        self.text.bind('<Control-H>', lambda e: self._show_search_replace(replace=True))

        # Table view tab
        table_frame = ttk.Frame(self.notebook)
        self.notebook.add(table_frame, text="Table View")

        # Scrollbars for table
        table_scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        table_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        table_scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        table_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)

        # Table widget (using Treeview for editable grid)
        self.table = ttk.Treeview(table_frame,
                                  yscrollcommand=table_scroll_y.set,
                                  xscrollcommand=table_scroll_x.set,
                                  show="tree headings")

        self.table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        table_scroll_y.config(command=self.table.yview)
        table_scroll_x.config(command=self.table.xview)

        # Setup for cell editing in table
        self.table.bind('<Double-Button-1>', self._on_table_double_click)

        # Entry widget for editing cells (hidden by default)
        self.edit_entry = tk.Entry(self.table)
        self.edit_entry.bind('<Return>', self._finish_cell_edit)
        self.edit_entry.bind('<Escape>', self._cancel_cell_edit)
        self.edit_entry.bind('<FocusOut>', self._finish_cell_edit)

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
            self._json_to_dataframe()  # Convert JSON to DataFrame
            self._populate_table()      # Populate table view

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

        # Update line numbers
        self._update_line_numbers()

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
        """Switch between tree, text, and table views."""
        view = self.view_mode.get()
        if view == "tree":
            self.notebook.select(0)
        elif view == "text":
            self.notebook.select(1)
        elif view == "table":
            self.notebook.select(2)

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

            # Export to CSV if we have table data
            csv_path = None
            if self.dataframe is not None and not self.dataframe.empty:
                csv_path = self._export_to_csv()

            # Reset modified state
            self.has_unsaved_changes = False
            self.text.edit_modified(False)
            self._update_ui_state()

            # Show save confirmation
            save_msg = f"Changes saved to:\n{self.file_path.name}"
            if csv_path:
                save_msg += f"\n\nCSV exported to:\n{csv_path.name}"
            messagebox.showinfo("Saved", save_msg)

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

    def _json_to_dataframe(self):
        """
        Convert JSON data to pandas DataFrame for table display.
        Handles nested objects by converting them to JSON strings.
        """
        if self.json_data is None:
            self.dataframe = None
            self.table_data_source = None
            return

        try:
            # If JSON is a list of objects (most common case for tabular data)
            if isinstance(self.json_data, list):
                self.dataframe = pd.DataFrame(self.json_data)
                self.table_data_source = "root"

            # If JSON is a dict, look for arrays to convert
            elif isinstance(self.json_data, dict):
                # Find the first array in the dict
                array_found = False
                for key, value in self.json_data.items():
                    if isinstance(value, list) and len(value) > 0:
                        self.dataframe = pd.DataFrame(value)
                        self.table_data_source = key
                        array_found = True
                        break

                if not array_found:
                    # If no array, create a single-row DataFrame from the dict
                    self.dataframe = pd.DataFrame([self.json_data])
                    self.table_data_source = "root"

            else:
                # Scalar value - create single cell DataFrame
                self.dataframe = pd.DataFrame([{"value": self.json_data}])
                self.table_data_source = "root"

            # Convert nested objects/arrays to JSON strings
            for col in self.dataframe.columns:
                self.dataframe[col] = self.dataframe[col].apply(
                    lambda x: json.dumps(x) if isinstance(x, (dict, list)) else str(x)
                )

        except Exception as e:
            messagebox.showwarning("Table Conversion",
                                 f"Could not convert to table format: {str(e)}\n\n"
                                 "Table view may not be available.")
            self.dataframe = None
            self.table_data_source = None

    def _populate_table(self):
        """Populate the table view with DataFrame data."""
        # Clear existing table
        for item in self.table.get_children():
            self.table.delete(item)

        # Clear existing columns
        self.table['columns'] = ()

        if self.dataframe is None or self.dataframe.empty:
            return

        try:
            # Get columns
            columns = list(self.dataframe.columns)

            # Configure tree column (row numbers)
            self.table.column('#0', width=50, anchor='center')
            self.table.heading('#0', text='Row')

            # Set up columns
            self.table['columns'] = columns

            # Configure each column
            for col in columns:
                self.table.column(col, width=150, anchor='w')
                self.table.heading(col, text=str(col))

            # Add rows
            for idx, row in self.dataframe.iterrows():
                values = [str(row[col]) for col in columns]
                self.table.insert('', tk.END, text=str(idx), values=values, tags=(str(idx),))

        except Exception as e:
            messagebox.showerror("Table Display Error", f"Failed to display table: {str(e)}")

    def _on_table_double_click(self, event):
        """Handle double-click on table cell to enable editing."""
        if not self.edit_mode:
            messagebox.showinfo("Edit Mode", "Please enable Edit mode to modify table data.")
            return

        # Get the region clicked
        region = self.table.identify_region(event.x, event.y)
        if region != "cell":
            return

        # Get column and row
        column_id = self.table.identify_column(event.x)
        row_id = self.table.identify_row(event.y)

        if not row_id or column_id == '#0':  # Skip row number column
            return

        # Get column index (column_id is like '#1', '#2', etc.)
        col_index = int(column_id.replace('#', '')) - 1

        # Get cell value
        values = self.table.item(row_id, 'values')
        if col_index >= len(values):
            return

        cell_value = values[col_index]

        # Get cell bounding box
        bbox = self.table.bbox(row_id, column_id)
        if not bbox:
            return

        # Position entry widget over the cell
        x, y, width, height = bbox
        self.edit_entry.place(x=x, y=y, width=width, height=height)
        self.edit_entry.delete(0, tk.END)
        self.edit_entry.insert(0, cell_value)
        self.edit_entry.focus_set()
        self.edit_entry.select_range(0, tk.END)

        # Store current edit context
        self.current_edit = {
            'row_id': row_id,
            'col_index': col_index,
            'column_id': column_id
        }

    def _finish_cell_edit(self, event=None):
        """Finish editing a cell and update the data."""
        if not hasattr(self, 'current_edit'):
            self.edit_entry.place_forget()
            return

        # Get new value
        new_value = self.edit_entry.get()

        # Get edit context
        row_id = self.current_edit['row_id']
        col_index = self.current_edit['col_index']

        # Get current values
        values = list(self.table.item(row_id, 'values'))
        old_value = values[col_index]

        # Update value
        values[col_index] = new_value
        self.table.item(row_id, values=values)

        # Update DataFrame
        row_number = int(self.table.item(row_id, 'text'))
        col_name = list(self.dataframe.columns)[col_index]
        self.dataframe.at[row_number, col_name] = new_value

        # Mark as modified if value changed
        if new_value != old_value:
            if not self.has_unsaved_changes:
                self.has_unsaved_changes = True
                self._update_ui_state()

            # Update JSON view in real-time
            self._update_json_from_dataframe()
            self._populate_text()
            self._populate_tree()

        # Hide entry widget
        self.edit_entry.place_forget()
        delattr(self, 'current_edit')

    def _cancel_cell_edit(self, event=None):
        """Cancel cell editing without saving."""
        self.edit_entry.place_forget()
        if hasattr(self, 'current_edit'):
            delattr(self, 'current_edit')

    def _update_json_from_dataframe(self):
        """Update JSON data from DataFrame after table edits."""
        if self.dataframe is None:
            return

        try:
            # Convert DataFrame back to list of dicts
            data_list = self.dataframe.to_dict('records')

            # Try to parse JSON strings back to objects
            for record in data_list:
                for key, value in record.items():
                    try:
                        # Try to parse as JSON
                        parsed = json.loads(value)
                        record[key] = parsed
                    except (json.JSONDecodeError, TypeError):
                        # Keep as string
                        record[key] = value

            # Update json_data based on original structure
            if self.table_data_source == "root":
                if isinstance(self.json_data, list):
                    self.json_data = data_list
                elif isinstance(self.json_data, dict):
                    if len(data_list) == 1:
                        self.json_data = data_list[0]
                    else:
                        self.json_data = data_list
            else:
                # Update the specific array in the dict
                self.json_data[self.table_data_source] = data_list

        except Exception as e:
            messagebox.showerror("Update Error", f"Failed to update JSON from table: {str(e)}")

    def _export_to_csv(self):
        """Export DataFrame to CSV file."""
        if self.dataframe is None or self.dataframe.empty:
            messagebox.showwarning("No Data", "No table data to export.")
            return None

        try:
            # Determine CSV filename
            if self.file_path:
                csv_path = self.file_path.with_suffix('.csv')
            else:
                csv_path = Path("exported_data.csv")

            # Export to CSV (all as strings)
            self.dataframe.to_csv(csv_path, index=False, encoding='utf-8')

            return csv_path

        except Exception as e:
            messagebox.showerror("CSV Export Error", f"Failed to export CSV: {str(e)}")
            return None

    def _export_json_from_dataframe(self):
        """
        Export DataFrame back to JSON file.
        Creates a new JSON file alongside the original.
        """
        if self.dataframe is None or self.dataframe.empty:
            messagebox.showwarning("No Data", "No table data to export.")
            return None

        try:
            # Update JSON from DataFrame first
            self._update_json_from_dataframe()

            # Determine JSON filename
            if self.file_path:
                json_export_path = self.file_path
            else:
                json_export_path = Path("exported_data.json")

            # Create backup first
            if json_export_path.exists():
                backup_path = self._create_backup(json_export_path)
                if backup_path:
                    messagebox.showinfo("Backup Created",
                                      f"Original backed up to:\n{backup_path.name}")

            # Export to JSON
            with open(json_export_path, 'w', encoding='utf-8') as f:
                json.dump(self.json_data, f, indent=2, ensure_ascii=False)

            return json_export_path

        except Exception as e:
            messagebox.showerror("JSON Export Error", f"Failed to export JSON: {str(e)}")
            return None

    def _update_line_numbers(self, event=None):
        """Update line numbers in the line number widget."""
        # Get the total number of lines
        line_count = int(self.text.index('end-1c').split('.')[0])

        # Generate line numbers
        line_numbers_text = "\n".join(str(i) for i in range(1, line_count + 1))

        # Update line numbers widget
        self.line_numbers.config(state='normal')
        self.line_numbers.delete(1.0, tk.END)
        self.line_numbers.insert(1.0, line_numbers_text)
        self.line_numbers.config(state='disabled')

    def _on_text_scroll(self, *args):
        """Sync scrolling between text and line numbers."""
        self.text.yview(*args)
        self.line_numbers.yview(*args)

    def _undo(self):
        """Undo last change in text editor."""
        try:
            self.text.edit_undo()
        except tk.TclError:
            # Nothing to undo
            pass
        return "break"  # Prevent default behavior

    def _redo(self):
        """Redo last undone change in text editor."""
        try:
            self.text.edit_redo()
        except tk.TclError:
            # Nothing to redo
            pass
        return "break"  # Prevent default behavior

    def _show_search_replace(self, replace=False):
        """Show search/replace dialog."""
        # Create search/replace window
        search_window = tk.Toplevel(self)
        search_window.title("Replace" if replace else "Find")
        search_window.geometry("450x250" if replace else "450x180")
        search_window.resizable(False, False)

        # Make it modal
        search_window.transient(self.winfo_toplevel())
        search_window.grab_set()

        # Search frame
        search_frame = ttk.Frame(search_window, padding=10)
        search_frame.pack(fill=tk.BOTH, expand=True)

        # Find label and entry
        ttk.Label(search_frame, text="Find:").grid(row=0, column=0, sticky=tk.W, pady=5)
        find_var = tk.StringVar()
        find_entry = ttk.Entry(search_frame, textvariable=find_var, width=40)
        find_entry.grid(row=0, column=1, columnspan=2, sticky=tk.EW, pady=5, padx=5)
        find_entry.focus_set()

        # Replace label and entry (only if replace mode)
        if replace:
            ttk.Label(search_frame, text="Replace:").grid(row=1, column=0, sticky=tk.W, pady=5)
            replace_var = tk.StringVar()
            replace_entry = ttk.Entry(search_frame, textvariable=replace_var, width=40)
            replace_entry.grid(row=1, column=1, columnspan=2, sticky=tk.EW, pady=5, padx=5)

        # Options frame
        options_frame = ttk.Frame(search_frame)
        options_frame.grid(row=2 if replace else 1, column=0, columnspan=3, sticky=tk.W, pady=10)

        case_sensitive_var = tk.BooleanVar()
        ttk.Checkbutton(options_frame, text="Match case",
                       variable=case_sensitive_var).pack(side=tk.LEFT, padx=5)

        whole_word_var = tk.BooleanVar()
        ttk.Checkbutton(options_frame, text="Whole word",
                       variable=whole_word_var).pack(side=tk.LEFT, padx=5)

        # Status label
        status_label = ttk.Label(search_frame, text="", foreground="blue")
        status_label.grid(row=3 if replace else 2, column=0, columnspan=3, sticky=tk.W, pady=5)

        # Store search position
        self.search_pos = "1.0"

        def find_next():
            """Find next occurrence."""
            search_term = find_var.get()
            if not search_term:
                status_label.config(text="Please enter search term", foreground="red")
                return

            # Remove previous highlights
            self.text.tag_remove("search_highlight", "1.0", tk.END)

            # Search options
            nocase = 0 if case_sensitive_var.get() else 1

            # Find next match
            pos = self.text.search(search_term, self.search_pos, tk.END, nocase=nocase)

            if pos:
                # Highlight match
                end_pos = f"{pos}+{len(search_term)}c"
                self.text.tag_add("search_highlight", pos, end_pos)
                self.text.see(pos)

                # Move search position forward
                self.search_pos = end_pos

                status_label.config(text=f"Found at {pos}", foreground="green")
            else:
                # Wrap around to beginning
                self.search_pos = "1.0"
                pos = self.text.search(search_term, self.search_pos, tk.END, nocase=nocase)

                if pos:
                    end_pos = f"{pos}+{len(search_term)}c"
                    self.text.tag_add("search_highlight", pos, end_pos)
                    self.text.see(pos)
                    self.search_pos = end_pos
                    status_label.config(text=f"Found at {pos} (wrapped)", foreground="green")
                else:
                    status_label.config(text="Not found", foreground="red")

        def replace_current():
            """Replace current selection."""
            if not replace:
                return

            search_term = find_var.get()
            replace_term = replace_var.get()

            if not search_term:
                status_label.config(text="Please enter search term", foreground="red")
                return

            # Check if there's a current selection matching search term
            try:
                selection = self.text.get(tk.SEL_FIRST, tk.SEL_LAST)
                if selection == search_term or (not case_sensitive_var.get() and
                                               selection.lower() == search_term.lower()):
                    # Replace selection
                    self.text.delete(tk.SEL_FIRST, tk.SEL_LAST)
                    self.text.insert(tk.INSERT, replace_term)
                    status_label.config(text="Replaced", foreground="green")

                    # Mark as modified
                    if not self.has_unsaved_changes:
                        self.has_unsaved_changes = True
                        self._update_ui_state()

                    # Find next
                    find_next()
                else:
                    # Find first occurrence
                    find_next()
            except tk.TclError:
                # No selection, find first
                find_next()

        def replace_all():
            """Replace all occurrences."""
            if not replace:
                return

            search_term = find_var.get()
            replace_term = replace_var.get()

            if not search_term:
                status_label.config(text="Please enter search term", foreground="red")
                return

            # Get all text
            content = self.text.get("1.0", tk.END)

            # Count and replace
            if case_sensitive_var.get():
                count = content.count(search_term)
                new_content = content.replace(search_term, replace_term)
            else:
                import re
                pattern = re.compile(re.escape(search_term), re.IGNORECASE)
                count = len(pattern.findall(content))
                new_content = pattern.sub(replace_term, content)

            if count > 0:
                # Replace content
                self.text.delete("1.0", tk.END)
                self.text.insert("1.0", new_content)

                # Reapply syntax highlighting
                self._apply_syntax_highlighting()

                # Mark as modified
                if not self.has_unsaved_changes:
                    self.has_unsaved_changes = True
                    self._update_ui_state()

                status_label.config(text=f"Replaced {count} occurrence(s)", foreground="green")
            else:
                status_label.config(text="Not found", foreground="red")

        # Buttons frame
        button_frame = ttk.Frame(search_frame)
        button_frame.grid(row=4 if replace else 3, column=0, columnspan=3, pady=10)

        ttk.Button(button_frame, text="Find Next",
                  command=find_next).pack(side=tk.LEFT, padx=5)

        if replace:
            ttk.Button(button_frame, text="Replace",
                      command=replace_current).pack(side=tk.LEFT, padx=5)
            ttk.Button(button_frame, text="Replace All",
                      command=replace_all).pack(side=tk.LEFT, padx=5)

        ttk.Button(button_frame, text="Close",
                  command=search_window.destroy).pack(side=tk.LEFT, padx=5)

        # Bind Enter key
        find_entry.bind('<Return>', lambda e: find_next())
        if replace:
            replace_entry.bind('<Return>', lambda e: replace_current())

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
        self.dataframe = None
        self.table_data_source = None

        # Clear tree
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Clear text
        self.text.config(state=tk.NORMAL)
        self.text.delete(1.0, tk.END)
        self.text.config(state=tk.DISABLED)

        # Clear table
        for item in self.table.get_children():
            self.table.delete(item)
        self.table['columns'] = ()

        self._update_ui_state()
        return True
