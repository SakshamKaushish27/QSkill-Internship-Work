import numpy as np

def get_matrix(rows, cols):
    print(f"Enter the elements for a {rows}x{cols} matrix (row by row, space-separated):")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            raise ValueError("Invalid number of elements.")
        matrix.append(row)
    return np.array(matrix)

def display_menu():
    print("\n--- Matrix Operations Tool ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

def main():
    while True:
        display_menu()
        choice = input("Select an option (1-6): ")

        if choice == '6':
            break

        try:
            if choice in ['1', '2', '3']:
                r1, c1 = map(int, input("Enter rows and columns for Matrix A (e.g., 2 2): ").split())
                a = get_matrix(r1, c1)
                r2, c2 = map(int, input("Enter rows and columns for Matrix B (e.g., 2 2): ").split())
                b = get_matrix(r2, c2)

                if choice == '1':
                    print("\nResult (A + B):\n", a + b)
                elif choice == '2':
                    print("\nResult (A - B):\n", a - b)
                elif choice == '3':
                    print("\nResult (A * B):\n", np.dot(a, b))

            elif choice == '4':
                r1, c1 = map(int, input("Enter rows and columns for Matrix: ").split())
                a = get_matrix(r1, c1)
                print("\nTranspose:\n", a.T)

            elif choice == '5':
                n = int(input("Enter size of square matrix (n): "))
                a = get_matrix(n, n)
                det = np.linalg.det(a)
                print(f"\nDeterminant: {det:.2f}")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()