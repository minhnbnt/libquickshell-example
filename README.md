# QuickShell Backed by PySide6 Usage Guide

Make sure PySide6 is installed in your environment.

## 1. Generate build files with CMake

```bash
cmake -GNinja -B build -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCRASH_REPORTER=OFF
```

## 2. Build the project

```bash
cmake --build build
```

## 3. Update the plugin path

Make sure line 10 in your Python script points to `qml_modules` in build directory.

## 4. Run the script

```bash
python3 main.py
```
