# First Non-Repeating Character

A Python solution to find the first character that does not repeat anywhere in a given string.

## Problem Statement
Given a string, find the first character that does not repeat anywhere in the string. Return None if all characters repeat.

## Examples
- Input: "Hello" → Output: "H"
- Input: "Swiss" → Output: "w"
- Input: "aabbcc" → Output: None
- Input: "" → Output: None

## Usage
```python
from first_non_repeating import first_non_repeating_char

result = first_non_repeating_char("Hello")
print(result)  # Output: H
```

## Running the Code
```bash
python3 first_non_repeating.py
```

## Features
- Case-insensitive counting with case-sensitive return
- Handles edge cases (empty strings, all repeating characters)
- Clean, readable implementation
- Comprehensive test cases included
