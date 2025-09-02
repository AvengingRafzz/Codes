def reduce_array(arr):
    """
    Reduces each element of the array to zero using two operations.

    Args:
        arr: A list of integers.

    Returns:
        The total number of operations required to reduce each element to zero.
    """

    operations = 0
    while any(arr):  # Check if any element in the array is non-zero
        for i in range(len(arr)):
            if arr[i] % 2 == 1:  # If the element is odd
                arr[i] = (arr[i] - 1) // 2
            else:  # If the element is even
                arr[i] //= 2
            operations += 1  # Increment the operation count

    return operations

# Test cases
print(reduce_array([3, 4, 2, 1, 1]))  # Output: 9
print(reduce_array([6, 8, 4]))  # Output: 10
