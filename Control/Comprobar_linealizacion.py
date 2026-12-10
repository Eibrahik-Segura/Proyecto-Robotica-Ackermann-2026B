import numpy as np

L = 0.60

def f(X, U):
    x, y, theta, delta = X
    v, nu = U
    return np.array([v * np.cos(theta), v * np.sin(theta), v * np.tan(delta) / L, nu])

def matrices(X, U):
    theta, delta = X[2:]
    v = U[0]
    A = np.zeros((4, 4))
    A[0, 2] = -v * np.sin(theta)
    A[1, 2] = v * np.cos(theta)
    A[2, 3] = v / (L * np.cos(delta)**2)
    B = np.array([[np.cos(theta), 0], [np.sin(theta), 0], [np.tan(delta) / L, 0], [0, 1]])
    return A, B

def diferencias(X, U, h=1e-6):
    A = np.column_stack([(f(X + h * d, U) - f(X - h * d, U)) / (2 * h) for d in np.eye(4)])
    B = np.column_stack([(f(X, U + h * d) - f(X, U - h * d)) / (2 * h) for d in np.eye(2)])
    return A, B

for X, U in [(np.zeros(4), np.zeros(2)), (np.array([1., 2., .7, .2]), np.zeros(2)), (np.array([1., 2., .7, .2]), np.array([.3, .1]))]:
    A, B = matrices(X, U)
    An, Bn = diferencias(X, U)
    assert np.allclose(A, An, atol=1e-8, rtol=0)
    assert np.allclose(B, Bn, atol=1e-8, rtol=0)
    print("X =", X, "U =", U)
    print("A =\n", A, "\nB =\n", B)
    print("Error máximo de jacobianos:", max(np.max(np.abs(A-An)), np.max(np.abs(B-Bn))))
    if np.all(U == 0):
        assert np.allclose(f(X, U), 0)
        C = np.column_stack([np.linalg.matrix_power(A, k) @ B for k in range(4)])
        rango = np.linalg.matrix_rank(C)
        assert rango == 2
        print("Rango de controlabilidad en equilibrio:", rango)
        print("Autovalores:", np.linalg.eigvals(A))
print("Verificación de jacobianos completada.")
