#!/usr/bin/env python3
"""
Simple script to run the Split Panel Viewer application.
"""

import sys
from pathlib import Path

# Add the package to the path if running from source
package_dir = Path(__file__).parent
sys.path.insert(0, str(package_dir))

from split_panel_viewer.app import main

if __name__ == "__main__":
    main()
