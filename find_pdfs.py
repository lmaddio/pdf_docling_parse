#!/usr/bin/env python3
"""
Script to find all PDF files in a directory (including nested folders).
"""

import os
import sys
from pathlib import Path


def find_pdf_files(directory_path: str) -> list[str]:
    """
    Recursively find all PDF files in the given directory.

    Args:
        directory_path: Path to the directory to search

    Returns:
        List of absolute paths to PDF files
    """
    pdf_files = []

    # Convert to Path object for easier handling
    root_path = Path(directory_path)

    # Check if the path exists and is a directory
    if not root_path.exists():
        raise FileNotFoundError(f"Directory not found: {directory_path}")

    if not root_path.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {directory_path}")

    # Recursively iterate over all files using rglob
    for file_path in root_path.rglob("*.pdf"):
        if file_path.is_file():
            pdf_files.append(str(file_path.resolve()))

    return pdf_files


def main():
    # Check if a path argument was provided
    if len(sys.argv) < 2:
        print("Usage: python find_pdfs.py <directory_path>")
        print("Example: python find_pdfs.py /path/to/documents")
        sys.exit(1)

    directory_path = sys.argv[1]

    try:
        pdf_files = find_pdf_files(directory_path)

        if pdf_files:
            print(f"Found {len(pdf_files)} PDF file(s):\n")
            for pdf_path in pdf_files:
                print(pdf_path)
        else:
            print(f"No PDF files found in: {directory_path}")

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except NotADirectoryError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
