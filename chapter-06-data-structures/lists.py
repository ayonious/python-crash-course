# A list keeps items in order and can grow or shrink.
colors = ["red", "blue", "white"]
print(colors[0])       # red: indexes start at zero
colors.append("green")
print(colors)          # ['red', 'blue', 'white', 'green']
colors.remove("blue")
print(len(colors))     # 3
