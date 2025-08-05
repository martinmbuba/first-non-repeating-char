#!/usr/bin/env python3

def first_non_repeating_char(s):
    """
    Find the first character that does not repeat anywhere in the string.
    
    Args:
        s (str): Input string to analyze
        
    Returns:
        str or None: First non-repeating character, or None if all repeat
    """
    s_lower = s.lower()
    
    char_count = {}
    for char in s_lower:
        char_count[char] = char_count.get(char, 0) + 1
    
    for i, char in enumerate(s):
        if char_count[char.lower()] == 1:
            return char
    
    return None

if __name__ == "__main__":
    test_cases = [
        "Hello",
        "Swiss",
        "aabbcc",
        "abcabc",
        "a",
        "",
        "AaBbCc"
    ]
    
    for test in test_cases:
        result = first_non_repeating_char(test)
        print(f"Input: '{test}' -> Output: {result}")
