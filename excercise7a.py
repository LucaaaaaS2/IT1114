colors = ["red" , "orange" , "yellow" , "green", "blue", "purple"]
i = int(input("Enter an index:"))
if i >0 and i > len(colors) - 1:
    print("invalid index")
else:
    print(colors[i])
