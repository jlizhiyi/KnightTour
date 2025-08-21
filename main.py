from knight_tour import KnightTour

n, start_x, start_y = 8, 0, 0  # Example values for n and starting position

knight_tour = KnightTour(n, start_x, start_y)

print("Starting Knight's Tour...")

solution = knight_tour.solve()

for i in range(n * n):
    if solution is not None and i < len(solution):
        print(f"Move {i + 1}: {solution[i]}")
    else:
        print(f"Move {i + 1}: No solution found")