# Task Tracker CLI

A simple **Command-Line Interface (CLI)** project to manage your tasks. This app lets you add, update, delete, and mark tasks as done or in-progress, all stored locally in a JSON file.

---

## 🚀 Features

* Add new tasks
* Update existing tasks
* Delete tasks
* Mark tasks as `todo`, `in-progress`, or `done`
* List all tasks, or filter by status
* Stores data in `tasks.json` automatically

---

## 📦 Setup

### 1. Prerequisites

* Python 3 installed
* A terminal (Command Prompt, PowerShell, Bash, etc.)

### 2. Clone or Create Project Directory

```bash
mkdir task-tracker-cli
cd task-tracker-cli
```

### 3. Add the Script

Save the provided script as `task-cli.py` in your project folder.

### 4. Make it Executable (optional, Linux/Mac)

```bash
chmod +x task-cli.py
```

---

## 🖥️ Usage

Run commands with:

```bash
python task-cli.py <command> [arguments]
```

### Commands

#### ➕ Add a task

```bash
python task-cli.py add "Buy groceries"
# Output: Task added successfully (ID: 1)
```

#### ✏️ Update a task

```bash
python task-cli.py update 1 "Buy groceries and cook dinner"
```

#### ❌ Delete a task

```bash
python task-cli.py delete 1
```

#### 🔄 Mark task as in-progress

```bash
python task-cli.py mark-in-progress 1
```

#### ✅ Mark task as done

```bash
python task-cli.py mark-done 1
```

#### 📋 List tasks

```bash
python task-cli.py list
```

#### 📂 List tasks by status

```bash
python task-cli.py list todo
python task-cli.py list in-progress
python task-cli.py list done
```

#### ❓ Help

```bash
python task-cli.py help
```

---

## 📂 Data Storage

* Tasks are stored in a file named `tasks.json` in the same directory.
* Each task has:

  * `id`: unique number
  * `description`: text description
  * `status`: `todo`, `in-progress`, or `done`
  * `createdAt`: timestamp of creation
  * `updatedAt`: timestamp of last update

---

## ⚡ Example Session

```bash
python task-cli.py add "Read a book"
python task-cli.py add "Write report"
python task-cli.py list
python task-cli.py mark-in-progress 1
python task-cli.py mark-done 2
python task-cli.py list done
```

---

## 📝 Notes

* The `tasks.json` file is created automatically.
* If the file is corrupted, it will be backed up, and a new one will be created.
* Works cross-platform (Linux, Mac, Windows).

---

## 📖 License

Free to use and modify for learning purposes.


https://roadmap.sh/projects/task-tracker
