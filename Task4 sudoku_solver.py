import tkinter as tk

def solve(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                for n in range(1, 10):
                    if valid(grid, r, c, n):
                        grid[r][c] = n
                        if solve(grid):
                            return True
                        grid[r][c] = 0
                return False
    return True

def valid(grid, r, c, n):
    return all([
        n not in grid[r],
        n not in [grid[i][c] for i in range(9)],
        n not in [grid[r//3*3+i][c//3*3+j] for i in range(3) for j in range(3)]
    ])

def solve_gui():
    grid = [[int(c.get() or 0) for c in row] for row in cells]
    solve(grid)
    for r in range(9):
        for c in range(9):
            cells[r][c].set(grid[r][c])

app = tk.Tk()
app.title("Sudoku Solver")

cells = [[tk.StringVar() for _ in range(9)] for _ in range(9)]

for r in range(9):
    for c in range(9):
        tk.Entry(app, width=2, textvariable=cells[r][c]).grid(row=r, column=c)

tk.Button(app, text="Solve", command=solve_gui).grid(row=9, column=4)
app.mainloop()
