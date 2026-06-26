# Command-Line Task Manager in Python

**Course:** CS 8 — Introduction to Computer Science, UC Santa Barbara  
**Author:** Ryan Park

---

## Overview

A command-line task manager built in Python that allows users to create, view, update, and delete tasks interactively. The program features a menu-driven interface with full input validation, date checking, and priority ranking.

---

## Features

- **List all tasks** — display every task including completed ones
- **List unfinished tasks** — filter to show only pending tasks
- **Add a task** — create a new task with name, details, priority, due date, and completion status
- **Update a task** — modify any field of an existing task
- **Delete a task** — remove a single task or clear all tasks
- **Input validation** — checks for valid dates (including leap years), valid priority ranks (Fibonacci: 1, 2, 3, 5, 8), and required field formats

---

## Files

| File | Description |
|------|-------------|
| `main.py` | Entry point; runs the interactive menu loop |
| `functions.py` | All helper functions for printing, validation, and task operations |
| `tests.py` | Unit tests using `assert` statements to verify function behavior |

---

## How to Run

```bash
python3 main.py
```

Then follow the on-screen menu prompts.

---

## Example Menu

```
What would you like to do?
 A - List all tasks
 L - List unfinished tasks
 D - Delete a task
 N - Add a new task
 U - Update a task
 Q - Quit this program
```

---

## Tools

- **Language:** Python 3
- **Concepts:** Dictionaries, lists, functions, input validation, Boolean logic, date parsing
