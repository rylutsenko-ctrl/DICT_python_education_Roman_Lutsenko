def parse_num(token):
    return float(token) if "." in token else int(token)

def read_matrix(prompt_size, prompt_mat):
    n, m = map(int, input(prompt_size).split())
    print(prompt_mat)
    mat = [[parse_num(x) for x in input().split()] for _ in range(n)]
    return n, m, mat

def print_matrix(mat):
    print("The result is:")
    for row in mat:
        print(*row)

def get_minor(mat, r, c):
    return [row[:c] + row[c + 1:] for i, row in enumerate(mat) if i != r]

def determinant(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    return sum(((-1) ** j) * mat[0][j] * determinant(get_minor(mat, 0, j)) for j in range(n))

def inverse_matrix(mat):
    det = determinant(mat)
    if det == 0:
        return None
    n = len(mat)
    if n == 1:
        val = int((1 / mat[0][0]) * 100) / 100
        return [[0 if val == 0 else val]]
    cofactors = [[((-1) ** (i + j)) * determinant(get_minor(mat, i, j)) for j in range(n)] for i in range(n)]
    adj = [[cofactors[j][i] for j in range(n)] for i in range(n)]
    res = []
    for i in range(n):
        row = []
        for j in range(n):
            val = int((adj[i][j] / det) * 100) / 100
            row.append(0 if val == 0 else val)
        res.append(row)
    return res

while True:
    print("1. Add matrices")
    print("2. Multiply matrix by a constant")
    print("3. Multiply matrices")
    print("4. Transpose matrix")
    print("5. Calculate a determinant")
    print("6. Inverse matrix")
    print("0. Exit")
    choice = input("Your choice: ")
    if choice == "0":
        break
    elif choice == "1":
        n1, m1, A = read_matrix("Enter size of first matrix: ", "Enter first matrix:")
        n2, m2, B = read_matrix("Enter size of second matrix: ", "Enter second matrix:")
        if n1 != n2 or m1 != m2:
            print("The operation cannot be performed.")
        else:
            print_matrix([[A[i][j] + B[i][j] for j in range(m1)] for i in range(n1)])
    elif choice == "2":
        n, m, A = read_matrix("Enter size of matrix: ", "Enter matrix:")
        c = parse_num(input("Enter constant: "))
        print_matrix([[A[i][j] * c for j in range(m)] for i in range(n)])
    elif choice == "3":
        n1, m1, A = read_matrix("Enter size of first matrix: ", "Enter first matrix:")
        n2, m2, B = read_matrix("Enter size of second matrix: ", "Enter second matrix:")
        if m1 != n2:
            print("The operation cannot be performed.")
        else:
            print_matrix([[sum(A[i][k] * B[k][j] for k in range(m1)) for j in range(m2)] for i in range(n1)])
    elif choice == "4":
        print()
        print("1. Main diagonal")
        print("2. Side diagonal")
        print("3. Vertical line")
        print("4. Horizontal line")
        t_choice = input("Your choice: ")
        n, m, A = read_matrix("Enter matrix size: ", "Enter matrix:")
        if t_choice == "1":
            res = [[A[j][i] for j in range(n)] for i in range(m)]
        elif t_choice == "2":
            res = [[A[n - 1 - j][m - 1 - i] for j in range(n)] for i in range(m)]
        elif t_choice == "3":
            res = [row[::-1] for row in A]
        elif t_choice == "4":
            res = A[::-1]
        print_matrix(res)
    elif choice == "5":
        n, m, A = read_matrix("Enter matrix size: ", "Enter matrix:")
        if n != m:
            print("The operation cannot be performed.")
        else:
            det = determinant(A)
            if isinstance(det, float) and det.is_integer():
                det = int(det)
            print("The result is:")
            print(det)
    elif choice == "6":
        n, m, A = read_matrix("Enter matrix size: ", "Enter matrix:")
        if n != m:
            print("The operation cannot be performed.")
        else:
            inv = inverse_matrix(A)
            if inv is None:
                print("This matrix doesn't have an inverse.")
            else:
                print_matrix(inv)
    print()
