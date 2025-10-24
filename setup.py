"""
Setup configuration for Split Panel Viewer package.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="split-panel-viewer",
    version="0.3.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A modular split-screen viewer for PDF and JSON files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/split-panel-viewer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyMuPDF>=1.23.0",
        "Pillow>=10.0.0",
        "pandas>=2.0.0",
    ],
    entry_points={
        "console_scripts": [
            "split-panel-viewer=split_panel_viewer.app:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
