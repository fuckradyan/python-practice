from typing import List


def search(number: int, data: List[int]) -> bool:
    left, right = 0, len(data) - 1

    while left <= right:
        mid = (left + right) // 2
        if data[mid] == number:
            return True
        elif data[mid] < number:
            left = mid + 1
        else:
            right = mid - 1
    return False


nums = [1, 2, 3, 45, 356, 569, 600, 705, 923]

print(search(45, nums))  
print(search(923, nums))  
print(search(100, nums))  
