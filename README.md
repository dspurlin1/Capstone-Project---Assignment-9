# Temperature Converter — MVC PySide6 App

## Description

A desktop GUI application that converts temperatures from **Celsius to Fahrenheit**.  
Built with Python and PySide6, following the **Model–View–Controller (MVC)** architectural pattern.  
The UI was designed using **Qt Designer** and converted to Python with `pyside6-uic`.

---

## MVC Overview

| Layer | File | Responsibility |
|---|---|---|
| **Model** | `model.py` | Stores the temperature value; performs conversion math and input validation. Has zero Qt imports. |
| **View** | `view.ui` / `view.py` | Declares all UI widgets (QLabel, QLineEdit, QPushButton). Contains no business logic. |
| **Controller** | `controller.py` | Instantiates the Model and View, connects button signals to handler slots, and updates the View with results from the Model. |

---

## Project Structure

```
mvc_temp_converter/
│
├── main.py          # Entry point: creates QApplication and Controller, starts event loop
├── model.py         # Business logic: conversion formula, input validation, state
├── controller.py    # Glue layer: signal–slot wiring, calls model, updates view
├── view.ui          # Qt Designer source file (XML)
├── view.py          # Auto-generated Python UI (pyside6-uic output)
└── README.md        # This file
```

---

## How to Run

### 1. Install dependencies

```bash
pip install PySide6
```

### 2. (Optional) Regenerate view.py from the .ui file

```bash
pyside6-uic view.ui -o view.py
```

### 3. Launch the app

```bash
python main.py
```


