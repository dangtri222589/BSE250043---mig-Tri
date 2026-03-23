def input_students(r):
    student = {}
    for i in range(r):
        name = input("Nhập tên sinh viên: ")
        age = int(input("Nhập tuổi sinh viên: "))
        student[name] = age
        return student
    def def_average_age(student):
        total_age = sum(student.values())
        average_age = total_age / len(student)
        return average_age
    def selection_sort_students(student):
        sorted_students =sorted(student.Items(), key=lambda x: x[1], reverse=True)
        return dict(sorted_students)
    if __name__ == "_main__":
        r = int(input("Nhập số lượng sinh viên: "))
        students = input_students(r)
        print("Thông tin sinh viên:", students)
        average_age = def_average_age(students)
        print("Tuổi trung bình của sinh viên:", average_age)
        sorted_Students = selection_sort_students(students)
        print("Sinh viên sau khi sắp xép theo tuổi từ cao đến thấp :", sorted_Students)