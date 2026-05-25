# 📁 File System Size Calculator

A command-line tool built in Python that recursively calculates the size of folders and files on your system.

---

## ✨ Features

- 📂 List all files and subfolders inside any directory
- 📄 Get the size of a specific file
- 📦 Get the total size of a full folder (including all subfolders recursively)
- 🔒 Handles permission errors gracefully — skips protected files
- 🖥️ Works on Windows, Mac, and Linux

---

## 🗂️ Project Structure

```
file-size-calculator/
│
├── main.py          # Entry point — menu-driven interface
├── calculator.py    # Core logic — recursion and file operations
├── utils.py         # Helper function — converts bytes to KB/MB
│
├── README.md
├── .gitignore
└── pyproject.toml
```

---

## ▶️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/AMMARKHALID2004/File-System-Size-Calculator.git
cd file-size-calculator
```

**2. Run the program**
```bash
python main.py
```

> No external libraries needed — only Python standard library is used!

---

## 🖥️ Sample Output

```
Welcome to the File System Size Calculator

    1. List all the files and folders in your directory
    2. Get the size of a specific file
    3. Get the size of a full folder
    4. Exit

Enter your choice: 1
Enter the full path of your directory: C:\Users\YourName\Documents

The files and subfolders in your directory are the following:
File   --> notes.txt
File   --> report.pdf
Folder --> projects
Folder --> images

Enter your choice: 3
Enter the full path of the folder: C:\Users\YourName\Documents

The total size of your folder is 24.57 MB
```

---

## 📋 Requirements

- Python 3.8+
- No external libraries required

---

## 👤 Author

**Muhammad Ammar Khalid**

[![GitHub](https://img.shields.io/badge/GitHub-AMMARKHALID2004-black?logo=github)](https://github.com/AMMARKHALID2004)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-ammarprogrammer-blue?logo=linkedin)](https://www.linkedin.com/in/ammarprogrammer/)
