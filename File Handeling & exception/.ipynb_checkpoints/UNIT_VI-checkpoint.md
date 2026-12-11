# Python File Handling, CSV/JSON, and Exception Handling
## Complete Study Notes for Unit VI

**Syllabus**
- **6.1 Reading and writing files**
- **6.2 Handling CSV and JSON files**
- **6.3 Exception handling in Python**

These notes cover the theory, syntax, practical programs, common mistakes, important differences, and exam-focused facts for each topic.

---

# 6.1 Reading and Writing Files

## 1. What is a file?

A **file** is a named collection of data stored on a storage device, such as an SSD, hard drive, or USB drive. Unlike a variable that normally exists in a running program's memory, a file can preserve information after the program ends.

Examples:
- `notes.txt` — plain text
- `students.csv` — tabular data
- `settings.json` — structured data
- `photo.jpg` — image data
- `report.pdf` — document data

**Why files are needed:** A program often needs to save results, load previously saved information, keep records, or exchange data with another program.

### Did you know?
A file is not automatically “a text file” just because Python can open it. Files can contain text encoded as bytes or binary data such as image and audio contents. The correct mode and decoding depend on the file's format.

## 2. The basic file-handling process

A typical file operation follows these steps:

1. **Open** the file.
2. **Read** data from it or **write** data to it.
3. **Close** the file, releasing resources.

Python's recommended approach is to use `with open(...)` because it closes the file automatically, even if an error occurs inside the block.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

Here:
- `open()` opens the file.
- `"notes.txt"` is the file path.
- `"r"` is the mode (read).
- `encoding="utf-8"` specifies how bytes should be decoded into text.
- `file` is a file object used to interact with the open file.
- `with` manages the resource and closes it when the block finishes.

## 3. The `open()` function

**Syntax:**

```python
open(file, mode="r", encoding=None)
```

- `file`: path or name of the file.
- `mode`: determines what operations are permitted and what happens to existing contents.
- `encoding`: used for text files; UTF-8 is a common choice.

### Important file modes

| Mode | Meaning | What happens if the file does not exist? | What happens to existing contents? |
|---|---|---|---|
| `"r"` | Read text | Raises `FileNotFoundError` | Preserved |
| `"w"` | Write text | Creates it | **Erases/truncates** contents |
| `"a"` | Append text at the end | Creates it | Preserved; new data is added |
| `"x"` | Create a new text file exclusively | Creates it | Raises `FileExistsError` if it exists |
| `"rb"` | Read binary | Raises `FileNotFoundError` | Preserved |
| `"wb"` | Write binary | Creates it | **Erases/truncates** contents |
| `"ab"` | Append binary | Creates it | Preserved |
| `"r+"` | Read and write | Raises `FileNotFoundError` | Preserved initially |
| `"w+"` | Read and write | Creates it | **Erases/truncates** contents |
| `"a+"` | Read and append | Creates it | Preserved; writes go to the end |

**Exam fact:** `w` does not mean “write without changing old data.” It truncates an existing file. Use `a` when you want to preserve old contents and add new data.

## 4. Reading a file

Suppose `notes.txt` contains:

```text
Python is useful.
Files store information.
```

### `read()`

Reads the entire remaining content, or up to a specified number of characters in text mode.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

Read only a limited number of characters:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read(6))
```

### `readline()`

Reads one line at a time. A returned line normally includes its ending newline character (`\n`) when one is present.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()
    second_line = file.readline()

print(first_line, end="")
print(second_line, end="")
```

### `readlines()`

Returns a list containing the remaining lines.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
```

Example result:

```python
["Python is useful.\n", "Files store information.\n"]
```

### Looping through a file

For large text files, iteration is often preferable to loading all lines into memory at once.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line, end="")
```

### Difference between `read()`, `readline()`, and `readlines()`

| Method | Result | Best use |
|---|---|---|
| `read()` | One string | Read all content |
| `readline()` | One string for the next line | Read a line at a time manually |
| `readlines()` | List of line strings | Need all lines as a list |
| `for line in file` | One line per iteration | Process a file line by line |

**Did you know?** Calling `read()` a second time on the same file object usually returns an empty string because the file position is already at the end. Reopen the file or move the file position if you need to read it again.

## 5. Writing to a file

### `write()`

Writes a string to a file. It does **not** automatically add a newline.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")
```

The file now contains:

```text
First line
Second line
```

### `writelines()`

Writes each string in an iterable. It does **not** automatically add newlines between strings.

```python
lines = ["Apple\n", "Banana\n", "Mango\n"]

with open("fruits.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
```

### Appending data

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("This line is added at the end.\n")
```

Append mode is useful for logs, activity records, and adding entries without deleting earlier contents.

## 6. Closing a file

A file can be closed manually:

```python
file = open("notes.txt", "r", encoding="utf-8")
content = file.read()
file.close()
```

However, if an exception occurs before `close()`, the file might remain open longer than intended. Prefer:

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

**Key term — context manager:** An object that manages setup and cleanup around a block of code. The `with` statement uses this mechanism to close the file reliably.

## 7. File position: `tell()` and `seek()`

- `tell()` reports the current file position.
- `seek(position)` changes the file position.

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.tell())
    print(file.read(6))
    print(file.tell())
    file.seek(0)
    print(file.read(6))
```

For text files, positions can be opaque markers rather than simple character counts in all encodings. `seek(0)` is a common way to return to the beginning.

## 8. File paths and working directory

A **relative path** is interpreted relative to the program's current working directory.

```python
open("notes.txt", "r", encoding="utf-8")
```

An **absolute path** specifies the full path, such as:

```python
open(r"C:\Users\Student\Documents\notes.txt", "r", encoding="utf-8")
```

On Windows, a raw string (`r"..."`) helps prevent backslashes from being interpreted as escape sequences. Another option is to use forward slashes.

You can check the current working directory:

```python
import os

print(os.getcwd())
```

A safer cross-platform way to build paths is `pathlib`:

```python
from pathlib import Path

path = Path("data") / "notes.txt"

with path.open("r", encoding="utf-8") as file:
    print(file.read())
```

The `data` directory must already exist for reading this file.

## 9. Binary files

Binary files are read and written as `bytes`, not decoded text.

```python
with open("image.jpg", "rb") as file:
    image_data = file.read()
```

Copying a binary file:

```python
with open("source.jpg", "rb") as source:
    data = source.read()

with open("copy.jpg", "wb") as destination:
    destination.write(data)
```

For very large files, copy in chunks rather than reading the entire file into memory.

```python
with open("source.bin", "rb") as source, open("copy.bin", "wb") as destination:
    while chunk := source.read(8192):
        destination.write(chunk)
```

The `:=` operator (assignment expression) requires Python 3.8 or later. A traditional loop can be used for older versions.

## 10. Practical program: count lines, words, and characters

```python
from pathlib import Path

path = Path("notes.txt")

try:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    words = text.split()

    print("Characters:", len(text))
    print("Words:", len(words))
    print("Lines:", len(lines))
except FileNotFoundError:
    print("The file was not found.")
```

Note: `splitlines()` counts logical lines. An empty file gives zero lines; a file ending with a newline does not necessarily create an extra logical line in this count.

## 11. Common file-handling errors

- **`FileNotFoundError`** — the path does not exist, or a directory component is missing.
- **`PermissionError`** — the program lacks permission.
- **`IsADirectoryError`** — a directory was supplied where a file was expected.
- **`UnicodeDecodeError`** — the bytes cannot be decoded using the selected encoding.
- **Data loss** — opening an existing file in `w` mode truncates it.

**Best practices**
1. Use `with open(...)`.
2. Specify `encoding="utf-8"` for ordinary text files.
3. Use the correct mode.
4. Handle expected errors.
5. Validate paths and input.
6. Avoid loading huge files into memory unnecessarily.
7. Do not store passwords or secret keys in plain-text files.

---

# 6.2 Handling CSV and JSON Files

## 1. What is CSV?

**CSV (Comma-Separated Values)** is a text-based format for storing tabular data. Each row represents a record, and fields are separated by a delimiter, commonly a comma.

Example `students.csv`:

```csv
name,age,course
Asha,20,BCSIT
Ravi,21,BBA
Mina,19,BCA
```

CSV is useful for spreadsheets, reports, database imports/exports, and exchanging rows of data between applications.

### Important CSV facts
- CSV is plain text, not an Excel workbook.
- A CSV file does not inherently enforce data types. Values read from a CSV are usually strings.
- Fields may contain commas, quotes, or newlines. Correct CSV software handles these through quoting and escaping rules.
- Some regional spreadsheet settings use semicolons or other delimiters instead of commas.

## 2. Python's `csv` module

Python includes the built-in `csv` module. You do not need to install it separately.

### Reading CSV with `csv.reader()`

```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

Example output:

```python
['name', 'age', 'course']
['Asha', '20', 'BCSIT']
['Ravi', '21', 'BBA']
['Mina', '19', 'BCA']
```

`csv.reader()` returns each row as a list of strings. `newline=""` is the recommended way to open CSV files so the CSV module can handle newline conventions correctly.

### Reading CSV with `csv.DictReader()`

`DictReader` uses the header row as dictionary keys, making the data easier to understand.

```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for student in reader:
        print(student["name"], student["age"], student["course"])
```

A row is represented approximately as:

```python
{"name": "Asha", "age": "20", "course": "BCSIT"}
```

Remember that `"20"` is a string. Convert it if you need numeric operations:

```python
age = int(student["age"])
```

## 3. Writing CSV with `csv.writer()`

```python
import csv

students = [
    ["name", "age", "course"],
    ["Asha", 20, "BCSIT"],
    ["Ravi", 21, "BBA"],
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)
```

- `writerow(row)` writes one row.
- `writerows(rows)` writes multiple rows.

To add a single row to an existing CSV, use append mode (`"a"`) and call `writer.writerow(...)`. Do not write the header again unless that is intended.

## 4. Writing CSV with `csv.DictWriter()`

```python
import csv

students = [
    {"name": "Asha", "age": 20, "course": "BCSIT"},
    {"name": "Ravi", "age": 21, "course": "BBA"},
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["name", "age", "course"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)
```

`fieldnames` determines the column names and order.

## 5. Practical CSV program: find students above age 19

```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for student in reader:
        try:
            age = int(student["age"])
        except (ValueError, KeyError):
            print("Skipping an invalid student record:", student)
            continue

        if age > 19:
            print(student["name"], age)
```

This example combines CSV reading, type conversion, and exception handling.

## 6. What is JSON?

**JSON (JavaScript Object Notation)** is a text format for exchanging structured data. Despite its name, JSON is language-independent and commonly used by APIs, configuration files, and web applications.

Example `student.json`:

```json
{
  "name": "Asha",
  "age": 20,
  "is_student": true,
  "subjects": ["Python", "Database", "OS"],
  "address": null
}
```

### JSON data types

| JSON value | Meaning | Python equivalent |
|---|---|---|
| Object `{}` | Key-value collection | `dict` |
| Array `[]` | Ordered collection | `list` |
| String | Text | `str` |
| Number | Integer or decimal number | `int` or `float` |
| `true` / `false` | Boolean | `True` / `False` |
| `null` | No value | `None` |

**Important:** JSON uses lowercase `true`, `false`, and `null`. Python uses `True`, `False`, and `None`. A valid JSON document is not necessarily valid Python syntax.

## 7. Python's `json` module

Python includes the `json` module.

### Read JSON from a file with `json.load()`

```python
import json

with open("student.json", "r", encoding="utf-8") as file:
    student = json.load(file)

print(student["name"])
print(student["subjects"])
print(student["age"])
```

`json.load(file)` reads JSON text from a file and converts it into Python objects.

### Write JSON to a file with `json.dump()`

```python
import json

student = {
    "name": "Asha",
    "age": 20,
    "is_student": True,
    "subjects": ["Python", "Database", "OS"],
    "address": None
}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4, ensure_ascii=False)
```

- `indent=4` makes the file easier to read.
- `ensure_ascii=False` lets Unicode characters, including Nepali characters, appear directly in the file.
- `json.dump()` writes JSON to a file.

### Convert a Python object to a JSON string: `json.dumps()`

```python
import json

student = {"name": "Asha", "age": 20}

json_text = json.dumps(student)
print(json_text)
```

### Convert a JSON string to a Python object: `json.loads()`

```python
import json

json_text = '{"name": "Asha", "age": 20}'
student = json.loads(json_text)

print(student["name"])
```

## 8. The four JSON functions you must know

| Function | Input | Output | Purpose |
|---|---|---|---|
| `json.load(file)` | File object | Python object | Read JSON from a file |
| `json.dump(obj, file)` | Python object and file | Writes to file | Save JSON to a file |
| `json.loads(text)` | JSON string | Python object | Parse JSON text |
| `json.dumps(obj)` | Python object | JSON string | Convert object to JSON text |

**Memory trick:** `s` means *string*. `load`/`dump` without `s` are used with file objects; `loads`/`dumps` operate on strings.

## 9. Practical JSON program: update a student's marks

```python
import json

student = {
    "name": "Asha",
    "marks": 75
}

student["marks"] = 82

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print(loaded_student)
```

This overwrites the existing `student.json` file. Use the correct path and ensure you do not overwrite important data accidentally.

## 10. CSV vs JSON

| Feature | CSV | JSON |
|---|---|---|
| Main structure | Rows and columns | Objects, arrays, and nested values |
| Best suited for | Tabular records | Structured and nested data |
| Common Python representation | Lists or dictionaries per row | Dictionaries, lists, strings, numbers, booleans, `None` |
| Built-in module | `csv` | `json` |
| Types | Values commonly read as strings | Supports strings, numbers, booleans, arrays, objects, and null |
| Nested data | Awkward | Natural |
| Common uses | Spreadsheet/database exchange | APIs, settings, structured records |

### Did you know?
CSV has no universal standard for data types. A CSV cell containing `20` may represent an integer, a code, or a text label. JSON can represent a number as a number, but the application still needs to validate that the value makes sense.

## 11. Common CSV/JSON errors

- `FileNotFoundError`: file path is wrong or file is missing.
- `PermissionError`: insufficient access.
- `csv.Error`: malformed or problematic CSV input in some circumstances.
- `json.JSONDecodeError`: file/string is not valid JSON.
- `KeyError`: a requested dictionary key is missing.
- `ValueError`: a value cannot be converted as expected, such as `int("twenty")`.

Never parse CSV by simply splitting each line on commas. A valid CSV field can itself contain a comma, such as `"Joshi, Hansh"`. Use `csv.reader()` or `csv.DictReader()`.

Never assume a JSON file is valid or contains every key your program needs. Parse it and validate required fields and types.

### CSV formula-injection caution
When CSV files will be opened in spreadsheet software, untrusted values beginning with characters such as `=`, `+`, `-`, or `@` may be interpreted as formulas by some applications. For exports that contain user-supplied data, consider spreadsheet-safe handling appropriate to the target application.

---

# 6.3 Exception Handling in Python

## 1. What is an exception?

An **exception** is an event during program execution that signals an error or an unusual condition. If it is not handled, it normally interrupts the current flow and produces a traceback.

Example:

```python
print(10 / 0)
```

Python raises:

```text
ZeroDivisionError: division by zero
```

The problem is not a syntax error. The code is syntactically valid, but the operation is invalid at runtime.

## 2. Types of errors

### Syntax error

A violation of Python's grammar. The code cannot be parsed successfully.

```python
if True
    print("Hello")
```

Missing `:` causes a `SyntaxError`.

### Runtime exception

The code parses, but an operation fails during execution.

```python
number = int("hello")
```

This raises `ValueError`.

### Logical error

The program runs but produces the wrong result. Python does not automatically raise an exception for every logical mistake.

```python
length = 5
width = 3
area = length + width  # Wrong formula; should multiply
```

**Exam distinction:** Exception handling helps deal with runtime exceptions. It does not automatically correct syntax errors or wrong algorithms.

## 3. Why exception handling is needed

Exception handling lets a program respond to predictable failure conditions instead of stopping unexpectedly. It can:
- Display a useful error message.
- Ask for input again.
- Continue with other records.
- Close resources properly.
- Log details for debugging.
- Keep an application in a controlled state.

It does not mean hiding every error. Unexpected errors should be investigated rather than silently ignored.

## 4. The `try` and `except` blocks

**Syntax:**

```python
try:
    # Code that may raise an exception
    risky_operation()
except SomeException:
    # How to respond to that exception
    handle_problem()
```

Example:

```python
try:
    number = int(input("Enter an integer: "))
    print("You entered:", number)
except ValueError:
    print("Invalid input. Please enter a whole number.")
```

If the user enters `25`, the conversion succeeds. If the user enters `hello`, `int()` raises `ValueError` and the `except` block handles it.

## 5. Handling multiple exceptions

You can use separate `except` blocks when different failures need different responses.

```python
try:
    a = int(input("Enter the first integer: "))
    b = int(input("Enter the second integer: "))
    print("Result:", a / b)
except ValueError:
    print("Please enter valid integers.")
except ZeroDivisionError:
    print("The second integer cannot be zero.")
```

One `try` block may have multiple `except` clauses, but only the first matching handler runs for a particular exception.

You can group exception types when the response is the same:

```python
except (ValueError, TypeError):
    print("The supplied value has an invalid type or format.")
```

**Best practice:** Catch the specific exceptions you expect. Avoid a bare `except:` because it can catch things such as `KeyboardInterrupt` and hide problems that should not be swallowed.

## 6. The `else` block

The `else` block runs only if the `try` block completes without raising an exception.

```python
try:
    number = int(input("Enter an integer: "))
except ValueError:
    print("That was not a valid integer.")
else:
    print("Conversion succeeded:", number)
```

Use `else` for code that should run only after the risky operation succeeds.

## 7. The `finally` block

The `finally` block runs whether the `try` block succeeds or an exception is handled, and is commonly used for cleanup.

```python
try:
    number = int("50")
    print(number)
except ValueError:
    print("Conversion failed.")
finally:
    print("This cleanup step runs either way.")
```

A `finally` block generally runs even if an exception is not handled before propagating. As with any cleanup code, abrupt process termination can prevent it from running.

**Remember:**
- `try`: attempt an operation.
- `except`: handle a matching exception.
- `else`: run if no exception occurred in `try`.
- `finally`: run cleanup code regardless of ordinary success or failure.

## 8. Complete example using `try`, `except`, `else`, and `finally`

```python
try:
    numerator = int(input("Numerator: "))
    denominator = int(input("Denominator: "))
    result = numerator / denominator
except ValueError:
    print("Enter integers only.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Program section finished.")
```

## 9. Common built-in exceptions

| Exception | Typical cause |
|---|---|
| `ZeroDivisionError` | Dividing by zero |
| `ValueError` | Correct type expected, but value is unsuitable |
| `TypeError` | Operation or function used with an inappropriate type |
| `NameError` | Using a name that is not defined |
| `IndexError` | List/tuple index out of range |
| `KeyError` | Dictionary key not found |
| `FileNotFoundError` | File does not exist at the requested path |
| `PermissionError` | Operation not permitted by access permissions |
| `ImportError` / `ModuleNotFoundError` | Import fails / module cannot be found |
| `AttributeError` | Object lacks the requested attribute |
| `ZeroDivisionError` | Division or modulo by zero |
| `JSONDecodeError` | Invalid JSON input |
| `OSError` | Operating-system-level operation fails |
| `EOFError` | Input operation reaches end-of-file unexpectedly |

`JSONDecodeError` is a subclass of `ValueError`. `FileNotFoundError` and `PermissionError` are subclasses of `OSError`.

## 10. Raising exceptions with `raise`

Use `raise` to signal that an operation cannot proceed or that input violates a rule.

```python
age = int(input("Enter your age: "))

if age < 0:
    raise ValueError("Age cannot be negative.")

print("Age:", age)
```

This example assumes the input can first be converted to an integer. Invalid text will raise `ValueError` during conversion.

To raise an exception intentionally, write `raise ExceptionType("message")`. In application code, choose an appropriate exception type.

## 11. Creating a custom exception

A custom exception gives a specific name to an application-level failure.

```python
class InsufficientBalanceError(Exception):
    pass

balance = 500
withdrawal = 700

if withdrawal > balance:
    raise InsufficientBalanceError("Balance is insufficient.")
```

Custom exceptions normally inherit from `Exception`, not directly from `BaseException`.

## 12. Exception handling with files

```python
try:
    with open("notes.txt", "r", encoding="utf-8") as file:
        content = file.read()
except FileNotFoundError:
    print("The requested file does not exist.")
except PermissionError:
    print("You do not have permission to read this file.")
else:
    print(content)
```

The `with` statement still handles file cleanup. Exception handling provides a useful response if opening or reading fails.

## 13. Practical example: safe division with a loop

```python
while True:
    try:
        numerator = float(input("Enter numerator: "))
        denominator = float(input("Enter denominator: "))

        result = numerator / denominator
    except ValueError:
        print("Please enter numeric values.")
    except ZeroDivisionError:
        print("Denominator cannot be zero.")
    else:
        print("Result:", result)
        break
```

The loop repeats after invalid input and stops after a successful calculation.

## 14. Practical example: read JSON safely

```python
import json

try:
    with open("student.json", "r", encoding="utf-8") as file:
        student = json.load(file)
except FileNotFoundError:
    print("Student file was not found.")
except json.JSONDecodeError:
    print("The file exists, but it does not contain valid JSON.")
else:
    print("Student name:", student.get("name", "Unknown"))
```

This handles a missing file and invalid JSON syntax. In a real application, you should also validate that the parsed JSON is an object and that its fields have the expected types.

## 15. Exception-handling best practices

1. Catch exceptions you can meaningfully handle.
2. Keep the `try` block as small as practical.
3. Give users clear messages without exposing secrets or internal details.
4. Do not use `except: pass` to silence failures.
5. Use `finally` or context managers for cleanup.
6. Validate input where appropriate.
7. Log unexpected failures in production applications.
8. Do not catch an exception merely to raise the same one again without adding value.
9. Do not assume every failure is recoverable.
10. Never use exceptions as a replacement for every ordinary conditional check.

### Did you know?
Python exceptions are objects. They carry information about the failure, and tracebacks show the call path leading to the exception. A traceback is useful for developers; a user-facing message should normally be clearer and less technical.

---

# 4. How the Three Topics Work Together

Consider a program that stores student information:

1. The program receives student details.
2. It validates and converts values, such as age or marks.
3. It writes rows to `students.csv` or structured objects to `student.json`.
4. When the program starts again, it reads the saved data.
5. If a file is missing, JSON is invalid, or a field cannot be converted, exception handling provides a controlled response.

These are separate but connected skills:
- **File handling** provides persistent storage.
- **CSV and JSON** define common ways to organize data in text files.
- **Exception handling** helps the program respond to failures during these operations.

## 5. Quick Revision: Important Differences

| Question | Correct distinction |
|---|---|
| `w` vs `a` | `w` truncates existing content; `a` adds at the end |
| `read()` vs `readline()` | Entire remaining content vs next line |
| `write()` vs `writelines()` | One string vs iterable of strings; neither adds newlines automatically |
| `csv.reader()` vs `csv.DictReader()` | Rows as lists vs rows mapped to header names |
| `csv.writer()` vs `csv.DictWriter()` | Write row sequences vs dictionaries with specified field names |
| `json.load()` vs `json.loads()` | Read from a file object vs parse a string |
| `json.dump()` vs `json.dumps()` | Write to a file object vs return a JSON string |
| Syntax error vs exception | Syntax prevents parsing; runtime exceptions occur during execution |
| `except` vs `finally` | Handle matching failures vs perform cleanup |
| `else` vs `finally` | `else` runs when `try` succeeds; `finally` runs during ordinary success or failure |
| `raise` | Explicitly signals an exception |
| `with open(...)` | Closes the file automatically when the block exits |

---

# 6. Practice Questions

## Theory questions

1. Define a file. Explain why file handling is necessary.
2. Explain the steps involved in file handling in Python.
3. Explain `open()` and its modes with examples.
4. Differentiate between `read()`, `readline()`, and `readlines()`.
5. Differentiate between `write()` and `writelines()`.
6. Explain relative and absolute file paths.
7. What is CSV? Explain reading and writing CSV files in Python.
8. What is JSON? Explain the relationship between JSON types and Python data types.
9. Differentiate between CSV and JSON.
10. Explain `load()`, `loads()`, `dump()`, and `dumps()`.
11. Define an exception. Explain why exception handling is necessary.
12. Differentiate between syntax errors, runtime exceptions, and logical errors.
13. Explain `try`, `except`, `else`, and `finally` with an example.
14. What is the purpose of `raise`? Explain custom exceptions.
15. List common built-in exceptions and their causes.

## Practical programming questions

1. Write a program to create a text file and write three lines.
2. Write a program to read and display the contents of a text file.
3. Write a program to append a new line to an existing file.
4. Write a program to count the number of words in a text file.
5. Write a program to read student records from a CSV file.
6. Write a program to write a list of students to a CSV file.
7. Write a program to read JSON student data and display selected fields.
8. Write a program to store a Python dictionary in a JSON file.
9. Write a program that handles invalid integer input.
10. Write a program for division that handles invalid input and division by zero.
11. Write a program that handles a missing file.
12. Write a program that reads JSON and handles invalid JSON syntax.

## Short exam-ready definitions

- **File handling:** The process of opening, reading, writing, appending, and closing files to store or retrieve data.
- **CSV:** A text format that represents tabular data as records with delimited fields.
- **JSON:** A text format for representing structured data using objects, arrays, strings, numbers, booleans, and null.
- **Exception:** An event represented by an exception object that interrupts the normal flow of execution.
- **Exception handling:** The use of constructs such as `try`, `except`, `else`, and `finally` to respond to exceptions and manage program flow.
- **Context manager:** A mechanism that manages resources around a block of code; `with open(...)` uses one to close the file automatically.
- **`raise`:** A Python statement used to raise an exception explicitly.

---

# 7. Final Checklist

Before the exam or practical, make sure you can:

- [ ] Explain why files are needed and how file handling works.
- [ ] Choose between `r`, `w`, `a`, `x`, and binary modes.
- [ ] Use `with open(...)` and `encoding="utf-8"`.
- [ ] Explain `read()`, `readline()`, `readlines()`, `write()`, and `writelines()`.
- [ ] Read and write CSV with both list-based and dictionary-based methods.
- [ ] Read and write JSON using all four `load`/`dump` functions.
- [ ] Explain CSV versus JSON and their limitations.
- [ ] Distinguish syntax errors, runtime exceptions, and logical errors.
- [ ] Use `try`, multiple `except` blocks, `else`, and `finally`.
- [ ] Recognize common exceptions and use `raise` correctly.
- [ ] Write small working programs without losing data accidentally.

**Most important practical warning:** Always check the file mode before running a program. Opening a valuable file in `"w"` mode can erase its existing contents.
