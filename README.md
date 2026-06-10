# CodeAlpha Internship – Task 3: Task Automation with Python Scripts

A collection of three real-world automation scripts demonstrating core Python
skills: `os`, `shutil`, `re`, `requests`, and file handling.

---

## Project Structure

```
task_automation/
├── main.py                          ← Run all tasks from here
│
├── task1_move_jpg/
│   └── move_jpg.py                  ← Move .jpg files to a new folder
│
├── task2_extract_emails/
│   └── extract_emails.py            ← Extract emails from a .txt file
│
├── task3_scrape_title/
│   └── scrape_title.py              ← Scrape & save webpage titles
│
├── sample_data/
│   ├── images/                      ← Mixed files (jpg + others) for Task 1
│   └── emails_input/
│       └── contacts.txt             ← Sample text file for Task 2
│
└── outputs/                         ← All generated output files land here
    ├── jpg_files/                   ← Moved JPGs (Task 1)
    ├── task1_log.txt
    ├── extracted_emails.txt         ← Unique email list (Task 2)
    ├── task2_log.txt
    ├── scraped_titles.txt           ← Human-readable scrape report (Task 3)
    └── scraped_titles.json          ← Machine-readable scrape data (Task 3)
```

---

## Setup

```bash
# 1. Clone or download the project
git clone https://github.com/<your-username>/CodeAlpha_TaskAutomation

# 2. Install the only external dependency
pip install requests

# 3. Run everything
python main.py

# Run a single task
python main.py --task 1   # Move JPGs
python main.py --task 2   # Extract emails
python main.py --task 3   # Scrape titles
```

---

## Task Details

### Task 1 – Move .jpg Files (`os`, `shutil`)
Scans a source folder, finds every `.jpg` / `.jpeg` file, and moves them into
a dedicated destination folder.  
- Creates the destination folder if it doesn't exist  
- Handles filename collisions by appending a timestamp  
- Leaves non-JPG files untouched  
- Writes a full move log to `outputs/task1_log.txt`

### Task 2 – Extract Email Addresses (`re`)
Reads a `.txt` file line-by-line, extracts every valid email address using a
regex pattern, and writes the results to a new file.  
- Case-insensitive matching  
- Reports duplicates and which line each email appeared on  
- Outputs: `outputs/extracted_emails.txt` and `outputs/task2_log.txt`

### Task 3 – Scrape Webpage Title (`requests`)
Fetches a list of URLs, parses the `<title>` tag using regex (no external HTML
parser needed), and saves results in both human-readable and JSON formats.  
- Graceful error handling for timeouts, connection errors, and non-200 responses  
- Outputs: `outputs/scraped_titles.txt` and `outputs/scraped_titles.json`

---

## Key Concepts Used

| Module    | Where Used               |
|-----------|--------------------------|
| `os`      | All tasks – path & dir ops |
| `shutil`  | Task 1 – file moves      |
| `re`      | Task 2 & 3 – regex       |
| `requests`| Task 3 – HTTP fetching   |
| `json`    | Task 3 – JSON export     |

---

## Author
CodeAlpha Python Internship  
GitHub: `CodeAlpha_TaskAutomation`
