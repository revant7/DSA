n = 4
sol = [-2 for i in range(n)]


def nQueen(i, j, sol):
    sol[i] = j
    for k in range(i):
        if sol[k] == j or abs(sol[k] - j) == abs(k - i):
            if j < n - 1:
                nQueen(i, j + 1, sol)
            else:
                nQueen(i - 1, sol[i - 1] + 1, sol)

    return sol


for i in range(n):
    sol = nQueen(i, 0, sol)
