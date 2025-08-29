colors = ["red" , "orange" , "yellow" , "green", "blue", "purple"]
c = input("Enter a color:")

found = False

for i in range(0,len(colors)):
    if c == colors[i]:
        print(i)
        found = True

if not found:
    print(-1)


