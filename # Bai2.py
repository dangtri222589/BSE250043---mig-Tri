# Bai2

from encodings.punycode import insertion_sort


def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            right = mid - 1
        else:
            left = mid + 1
    return -1
if __name__ == "__main__":
    strings = []
    for _ in range(5):
        s = input("Nhập một chuỗi: ")
        strings.append(s)
    insertion_sort(strings)
    
    target_string = input("Nhập chuỗi cần tìm kiếm: ")
    index = binary_search(strings, target_string)
    
    if index != -1:
        print(f"Chuỗi '{target_string}' được tìm thấy tại vị trí: {index}")
    else:
        print(f"Chuỗi '{target_string}' không được tìm thấy trong danh sách.")