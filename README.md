# Autopsy-CSV-Filesystem-Tree-Generator
Overview

This script reconstructs a readable filesystem hierarchy from multiple Autopsy directory export CSV files.

Digital forensics tools (like Autopsy) often let you export directory listings, but they don’t provide an easy way to visualize the entire folder structure across many exports.
This script solves that problem by merging all exported CSVs and producing a clean text-based tree view.

The output is similar to the Linux tree command and is ideal for:

Quickly understanding user activity

Spotting suspicious files

Identifying hidden persistence

Seeing alternate data streams

Reporting in DFIR write-ups

Documenting evidence structure

How It Works

You export directories from Autopsy as CSV files

Place all CSVs in one folder

Run the script

The script merges them into a single hierarchical filesystem tree

The script reconstructs relationships using the Location field in the CSV.

Requirements

Python 3.8+

No external libraries required

Autopsy Export Instructions

For each directory you want included:

In Autopsy → Data Sources

Navigate to a folder

Switch to Table View

Click Export → CSV

Save the file

Repeat for as many folders as needed.

Important: Save ALL exported CSV files into the SAME directory.

Example:

case_exports/
    users.csv
    public.csv
    appdata.csv
    downloads.csv

Usage
python build_tree.py <input_csv_folder> <output_tree.txt>

Example
python build_tree.py case_exports evidence_tree.txt

Output

The script produces a human-readable hierarchy:

Filesystem Root
└── Users
    ├── Tomas
    │   ├── AppData
    │   ├── Documents
    │   └── NTUSER.DAT
    ├── Barry Jones
    │   ├── Pictures
    │   │   └── hawaiibirds
    │   └── Downloads
    └── Public
        └── Videos
            └── Sample Videos
                └── oops.txt.bat

What the Script Merges

The script intelligently combines multiple exports:

Exported Folder	Result
Users	Included
AppData	Linked to user
Downloads	Linked to user
Subfolders	Nested automatically
Separate CSVs	Unified tree

You do not need to export the whole disk — partial exports work.

Notes About the Output
Alternate Data Streams

Files like:

file.jpg:Zone.Identifier


will appear in the tree because they are real NTFS artifacts.

Windows Junction Folders

Folders such as:

Application Data
Local Settings
My Documents


may appear even though they are compatibility links in Windows.

This is expected because Autopsy exports logical paths.

Why This Is Useful in Forensics

The generated tree helps investigators quickly see:

Hidden persistence locations

Suspicious double-extension files

User activity areas

Program execution traces

Staging directories

Data hoarding patterns

Instead of manually browsing thousands of entries, you get a high-level mental map instantly.

Typical Workflow
1. Mount image in Autopsy
2. Export key directories (Users, AppData, Downloads, Public, etc.)
3. Place CSVs into one folder
4. Run script
5. Open the tree output
6. Identify interesting locations
7. Pivot investigation

Limitations

Reconstructs logical paths, not physical NTFS structures

Does not interpret timestamps

Does not parse file contents

Does not detect malware automatically

This tool is for structure visualization, not artifact parsing.
