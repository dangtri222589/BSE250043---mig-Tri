def main():
    int_list = []
    n = int(input("Nhập số lượng phần tử: "))
    for i in range(n):
        num = int(input("Nhập số nguyên: "))
        int_list.append(num)
        k = int(input("Nhập giá trị k: "))
        count_k = int_list.count(k)
        print(f"Số{k} xuất hiện {count_k} lần trong danh sách.")
        prime_sum=sum(num for num in int_list if is_prime(num))
        print(f"Tổng số các số nguyên tố trong danh sách: {prime_sum}")
        int_list.sort()
        print("Danh sách sau khi sắp xếp:", int_list)
        int_list.clear()
        print("Danh sách sau khi xoá:", int_list)
        def is_prime(num):
            if num < 2: 
                return False
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    return False
            return True
if __name__ == "__main__":
    main()