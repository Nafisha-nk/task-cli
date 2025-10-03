#!/usr/bin/env python3
"""
Task Tracker CLI

Usage examples:
  python3 task-cli.py add "Buy groceries"
  python3 task-cli.py update 1 "Buy groceries and cook dinner"
  python3 task-cli.py delete 1
  python3 task-cli.py mark-in-progress 1
  python3 task-cli.py mark-done 1
  python3 task-cli.py list
  python3 task-cli.py list done
  python3 task-cli.py list todo
  python3 task-cli.py list in-progress

This is a single-file CLI that stores tasks in a JSON file named `tasks.json` in the
current working directory. It uses only Python's standard library and positional
command-line arguments (no external libraries).

Task properties stored in JSON for each task:
  - id: integer unique id
  - description: string
  - status: one of ["todo", "in-progress", "done"]
  - createdAt: ISO8601 timestamp string
  - updatedAt: ISO8601 timestamp string

Notes:
  - The JSON file is created automatically if it does not exist.
  - If the JSON file exists but is corrupted, it will be backed up and a new one will be created.

Supported commands (positional args):
  add <description>
  update <id> <new description>
  delete <id>
  mark-in-progress <id>
  mark-done <id>
  list [status]
  help

"""

import sys
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"
ALLOWED_STATUSES = {"todo", "in-progress", "done"}


def now_iso():
    return datetime.now().replace(microsecond=0).isoformat()


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise ValueError("tasks.json does not contain a list")
        return data
    except Exception as e:
        # graceful recovery: back up corrupt file and start fresh
        bak_name = f"{TASKS_FILE}.bak.{datetime.now().strftime('%Y%m%d%H%M%S')}"
        try:
            os.rename(TASKS_FILE, bak_name)
            print(f"Warning: failed to read {TASKS_FILE}: {e}")
            print(f"Backed up the file as {bak_name} and starting with an empty task list.")
        except Exception:
            print(f"Error reading {TASKS_FILE}: {e}")
            print("Unable to back up the file; starting with an empty task list.")
        return []


def save_tasks(tasks):
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Failed to save tasks: {e}")
        sys.exit(1)


def next_id(tasks):
    if not tasks:
        return 1
    max_id = max((t.get("id", 0) for t in tasks), default=0)
    return max_id + 1


def find_task(tasks, id_):
    for idx, t in enumerate(tasks):
        if t.get("id") == id_:
            return idx, t
    return None, None


def normalize_status(s):
    if s is None:
        return None
    s = s.strip().lower()
    if s in ("todo", "to-do", "to_do"):
        return "todo"
    if s in ("in-progress", "inprogress", "in_progress"):
        return "in-progress"
    if s in ("done", "completed"):
        return "done"
    return s


def cmd_add(args):
    if not args:
        print("Error: missing description. Usage: add \"Buy groceries\"")
        return
    description = " ".join(args).strip()
    if not description:
        print("Error: empty description")
        return
    tasks = load_tasks()
    tid = next_id(tasks)
    ts = now_iso()
    task = {
        "id": tid,
        "description": description,
        "status": "todo",
        "createdAt": ts,
        "updatedAt": ts,
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {tid})")


def cmd_update(args):
    if len(args) < 2:
        print("Error: usage: update <id> <new description>")
        return
    try:
        tid = int(args[0])
    except ValueError:
        print("Error: id must be an integer")
        return
    new_description = " ".join(args[1:]).strip()
    if not new_description:
        print("Error: empty description")
        return
    tasks = load_tasks()
    idx, task = find_task(tasks, tid)
    if task is None:
        print(f"Error: no task with ID {tid}")
        return
    task["description"] = new_description
    task["updatedAt"] = now_iso()
    tasks[idx] = task
    save_tasks(tasks)
    print(f"Task {tid} updated successfully")


def cmd_delete(args):
    if len(args) != 1:
        print("Error: usage: delete <id>")
        return
    try:
        tid = int(args[0])
    except ValueError:
        print("Error: id must be an integer")
        return
    tasks = load_tasks()
    idx, task = find_task(tasks, tid)
    if task is None:
        print(f"Error: no task with ID {tid}")
        return
    tasks.pop(idx)
    save_tasks(tasks)
    print(f"Task {tid} deleted successfully")


def cmd_mark(args, status):
    if len(args) != 1:
        print(f"Error: usage: { 'mark-in-progress' if status=='in-progress' else 'mark-done' } <id>")
        return
    try:
        tid = int(args[0])
    except ValueError:
        print("Error: id must be an integer")
        return
    if status not in ALLOWED_STATUSES:
        print(f"Error: invalid status '{status}'")
        return
    tasks = load_tasks()
    idx, task = find_task(tasks, tid)
    if task is None:
        print(f"Error: no task with ID {tid}")
        return
    task["status"] = status
    task["updatedAt"] = now_iso()
    tasks[idx] = task
    save_tasks(tasks)
    print(f"Task {tid} marked as {status}")


def cmd_list(args):
    status = None
    if args:
        status = normalize_status(args[0])
        if status and status not in ALLOWED_STATUSES:
            print(f"Error: unknown status '{args[0]}'. Use one of: todo, in-progress, done")
            return
    tasks = load_tasks()
    filtered = tasks
    if status:
        filtered = [t for t in tasks if t.get("status") == status]
    if not filtered:
        print("No tasks found.")
        return

    # Prepare table-like output
    # determine column widths
    idw = max(2, max((len(str(t.get("id"))) for t in filtered), default=2))
    stw = max(6, max((len(t.get("status", "")) for t in filtered), default=6))
    # short timestamps
    created = [t.get("createdAt", "")[:19] for t in filtered]
    updated = [t.get("updatedAt", "")[:19] for t in filtered]
    ctw = max(10, max((len(c) for c in created), default=10))
    utw = max(10, max((len(u) for u in updated), default=10))
    descw = 60  # cap description width when printing

    header = f"{'ID'.rjust(idw)}  {'STATUS'.ljust(stw)}  {'CREATED'.ljust(ctw)}  {'UPDATED'.ljust(utw)}  DESCRIPTION"
    print(header)
    print("-" * len(header))
    for t, c, u in zip(filtered, created, updated):
        tid = str(t.get("id")).rjust(idw)
        st = t.get("status", "").ljust(stw)
        c_ts = c.ljust(ctw)
        u_ts = u.ljust(utw)
        desc = t.get("description", "")
        if len(desc) > descw:
            desc = desc[:descw-3] + "..."
        print(f"{tid}  {st}  {c_ts}  {u_ts}  {desc}")


def print_help():
    print("Usage: task-cli.py <command> [args]\n")
    print("Commands:")
    print("  add <description>                 Add a new task (status will be 'todo')")
    print("  update <id> <new description>     Update an existing task's description")
    print("  delete <id>                       Delete a task")
    print("  mark-in-progress <id>             Mark a task as in-progress")
    print("  mark-done <id>                    Mark a task as done")
    print("  list [status]                     List tasks. status is optional: todo, in-progress, done")
    print("  help                               Show this help message")


def main():
    if len(sys.argv) < 2:
        print_help()
        return
    cmd = sys.argv[1].strip().lower()
    args = sys.argv[2:]

    if cmd == "add":
        cmd_add(args)
    elif cmd == "update":
        cmd_update(args)
    elif cmd == "delete":
        cmd_delete(args)
    elif cmd == "mark-in-progress":
        cmd_mark(args, "in-progress")
    elif cmd == "mark-done":
        cmd_mark(args, "done")
    elif cmd == "list":
        cmd_list(args)
    elif cmd in ("help", "-h", "--help"):
        print_help()
    else:
        print(f"Unknown command: {cmd}\n")
        print_help()


if __name__ == "__main__":
    main()
