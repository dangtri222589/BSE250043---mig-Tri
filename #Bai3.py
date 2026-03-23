#Bai3 
def sum_numbers():
    numbers = input("Nhập một danh sách số, cách nhau bằng dấu phẩy: ")
    num_list = [int(num.strip()) for num in numbers.split(",")]
    
    even_numbers = [num for num in num_list if num % 2 == 0]
    even_sum = sum(even_numbers)
    
    print("Các số chẵn:", even_numbers)
    print("Tổng của các số chẵn:", even_sum)

if __name__ == "__main__":
    sum_numbers()