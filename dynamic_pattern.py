# Dynamic Pattern Program

symbol = input("Enter symbol: ")
rows = int(input("Enter number of rows: "))

print("\nInverted Right Half Pyramid:\n")

for i in range(rows, 0, -1):
    for j in range(i):
        print(symbol, end=" ")
    print()

print("\nFull Pyramid:\n")

for i in range(1, rows + 1):
    for j in range(i):
        print(symbol, end=" ")
    print()
    
    