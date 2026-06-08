
def sortedSquares(growthPercentages):
    # Step 1: Sort the input (if not already sorted)
    growthPercentages.sort()
    
    n = len(growthPercentages)
    result = [0] * n
    
    left, right = 0, n - 1
    pos = n - 1
    
    while left <= right:
        if abs(growthPercentages[left]) > abs(growthPercentages[right]):
            result[pos] = growthPercentages[left] ** 2
            left += 1
        else:
            result[pos] = growthPercentages[right] ** 2
            right -= 1
        
        pos -= 1
    
    return result


# Example Test Cases
if __name__ == "__main__":
    # Example 1
    growthPercentages1 = [-5, -2, 0, 3, 10]
    print("Input:", growthPercentages1)
    print("Output:", sortedSquares(growthPercentages1))
    print()

    # Example 2
    growthPercentages2 = [-8, -3, 2, 4, 12]
    print("Input:", growthPercentages2)
    print("Output:", sortedSquares(growthPercentages2))
    print()

    # Example 3 (unsorted input)
    growthPercentages3 = [3, -1, -4, 2]
    print("Input:", growthPercentages3)
    print("Output:", sortedSquares(growthPercentages3))
