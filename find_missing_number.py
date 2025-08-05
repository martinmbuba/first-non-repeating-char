#!/usr/bin/env python3

def find_missing_number(nums):
    """
    Find the missing number from a list containing n distinct numbers from 0 to n.
    
    Args:
        nums (list): List of distinct integers from 0 to n with one missing
    
    Returns:
        int: The missing number
    
    Examples:
        >>> find_missing_number([3, 0, 1])
        2
        >>> find_missing_number([0, 1])
        2
        >>> find_missing_number([0])
        1
    """
    # Method 1: Using sum formula (most efficient)
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum

    # Alternative methods (for reference):
    
    # Method 2: Using XOR
    # n = len(nums)
    # xor_all = 0
    # xor_nums = 0
    # for i in range(n + 1):
    #     xor_all ^= i
    # for num in nums:
    #     xor_nums ^= num
    # return xor_all ^ xor_nums
    
    # Method 3: Using set difference
    # n = len(nums)
    # full_set = set(range(n + 1))
    # return (full_set - set(nums)).pop()

def test_missing_number():
    """Test the find_missing_number function with various test cases."""
    test_cases = [
        ([3, 0, 1], 2),
        ([0, 1], 2),
        ([0], 1),
        ([1], 0),
        ([0, 1, 2, 3, 5], 4),
        ([0, 1, 2, 3, 4, 5, 6, 7, 9], 8),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100], 101)
    ]
    
    for nums, expected in test_cases:
        result = find_missing_number(nums)
        print(f"Input: {nums} -> Output: {result} (Expected: {expected})")
        assert result == expected, f"Test failed for {nums}"
    
    print("✅ All tests passed!")

if __name__ == "__main__":
    test_missing_number()
