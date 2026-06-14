# Smart File Organizer

A Python program that automatically organizes files in a folder based on file type.

## Features
- Organizes files into categories (Documents, Images, Videos, Music, Archives, Others)
- Automatically detects file extensions
- Moves files into appropriate folders
- Generates a summary report of organized files

## How It Works
The program scans a folder, checks each file's extension, determines its category using a dictionary mapping, and moves it into the correct folder.

## Technologies Used
- Python
- os module
- shutil module

## How to Run
1. Open terminal in project folder
2. Run:

3. Enter the folder path when prompted

## Example Output

Moved cat.jpg -> Images
Moved resume.pdf -> Documents

===== Summary =====

Documents: 5
Images: 10
Videos: 2
Music: 1
Archives: 1
Others: 0

Total Files: 19


## What I Learned
- File handling in Python
- Working with directories
- Using dictionaries for mapping
- Breaking code into functions