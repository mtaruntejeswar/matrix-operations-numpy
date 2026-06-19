import numpy as np


def get_matrix(name="A"):
    rows = int(input(f"Enter number of rows for matrix {name}: "))
    cols = int(input(f"Enter number of cols for matrix {name}: "))
    print(f"Enter matrix {name} row by row :")
    data = []
    for r in range(rows):
        row = []
        for c in range(cols):
            row.append(int(input(f'Enter A{r+1}x{c+1}: ')))
        data.append(row)
    return np.array(data)


def display(label, mat):
    print(f"\n{label}:\n")
    for row in mat:
        print(row)



print("=== NumPy Matrix Calculator ===")
print("Operations:")
print("1. Add (A + B)")
print("2. Subtract (A - B)")
print("3. Multiply (A @ B)")
print("4. Element-wise multiply (A * B)")
print("5. Transpose (A)")
print("6. Inverse (A)")
print("7. Determinant (A)")
print("8. Rank (A)")
print("9. Solve linear system (A x = b)")

choice = input("Choose an operation (1-9): ").strip()

if choice in {"1", "2", "3", "4"}:
        A = get_matrix("A")
        B = get_matrix("B")
        if choice == "1":
            display("A + B", A + B)
        elif choice == "2":
            display("A - B", A - B)
        elif choice == "3":
            try:
                display("A @ B (matrix product)", A @ B)
            except ValueError as e:
                print(f"Error: {e} (check matrix dimensions)")
        elif choice == "4":
            try:
                display("A * B (element-wise)", A * B)
            except ValueError as e:
                print(f"Error: {e} (shapes must match)")

elif choice == "5":
        A = get_matrix("A")
        display("Transpose of A", A.T)

elif choice == "6":
        A = get_matrix("A")
        try:
            display("Inverse of A", np.linalg.inv(A))
        except np.linalg.LinAlgError:
            print("Matrix is singular (not invertible).")

elif choice == "7":
        A = get_matrix("A")
        det = np.linalg.det(A)
        print(f"\nDeterminant of A: {det:.4f}\n")

elif choice == "8":
        A = get_matrix("A")
        rank = np.linalg.matrix_rank(A)
        print(f"\nRank of A: {rank}\n")

elif choice == "9":
        A = get_matrix("A")
        print("Enter vector b (space-separated values):")
        b = np.array(list(map(float, input().split())))
        try:
            x = np.linalg.solve(A, b)
            display("Solution x (A x = b)", x)
        except np.linalg.LinAlgError as e:
            print(f"Cannot solve system: {e}")

else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
