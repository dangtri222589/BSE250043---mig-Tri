def print_student_info(student) :
    name, age, gpa = student
    print(f"Tên: {name}")
    print(f"Tuổi: {age}")
    print(f"Điểm trung bình: {gpa}")
    if __name__ == "__main__":
        student = ("Alice", 20, 8.5)
        print_student_info(student)