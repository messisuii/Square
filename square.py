start = int(input("Enter a number: "))
end = int(input("Enter a number: "))
square = []
for i in range(start,end + 1):
    square.append(i*i)
print(square)