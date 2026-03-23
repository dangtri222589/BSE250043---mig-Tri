
def kiemtra_khoa_trong_dict():
    my_dict = {
        "tên": "Tri",
        "tuổi": 19,
        "thành phố ": "Hà Nội",
        "khoá" : "value"
    }
    
    key_to_check = input("Nhập khoá cần kiểm tra: ")
    
    if key_to_check in my_dict:
        print(f"Key '{key_to_check}' tồn tại trong dictionary.")
    else:
        print(f"Key '{key_to_check}' không tồn tại trong dictionary.")
if __name__ == "__main__":
    kiemtra_khoa_trong_dict()
