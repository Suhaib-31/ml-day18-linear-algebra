import numpy as np

print("===== Linear Algebra Basics =====\n")

# ==========================
# Vectors
# ==========================

vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])

print("Vector A:")
print(vector_a)

print("\nVector B:")
print(vector_b)

# Vector Addition
print("\nVector Addition:")
print(vector_a + vector_b)

# Dot Product
print("\nDot Product:")
print(np.dot(vector_a, vector_b))

# ==========================
# Matrices
# ==========================

matrix_a = np.array([
    [1, 2],
    [3, 4]
])

matrix_b = np.array([
    [5, 6],
    [7, 8]
])

print("\nMatrix A:")
print(matrix_a)

print("\nMatrix B:")
print(matrix_b)

# Matrix Addition
print("\nMatrix Addition:")
print(matrix_a + matrix_b)

# Matrix Multiplication
print("\nMatrix Multiplication:")
print(np.matmul(matrix_a, matrix_b))

# Transpose
print("\nTranspose of Matrix A:")
print(matrix_a.T)