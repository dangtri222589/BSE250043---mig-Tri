def add_matrices():
    n = int(input("Nhập số hằng của ma trận:"))
    matrix1 = []
    matrix2 = []
    print("Nhập ma trận thứ nhất :")
    for i in range(n):
        row =list(map(int, input().split()))
        matrix1.append(row)
        print("Nhập ma trận thứ hai :")
        for i in range(n):
            row=list(map(int,input().split()))
            matrix2.append(row)
            result = [[matrix1[i][j] + matrix2[i][j] for i in range(n)] for i in range(n)]
            print("Kết quả của phép cộng ma trận:")
            for row in result :
                print(row)