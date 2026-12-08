# A set stores unique values.
colors = {"red", "blue", "red"}
print(len(colors))       # 2
print("red" in colors)   # True

warm = {"red", "orange"}
cool = {"blue", "orange"}
print(warm | cool)       # union: all unique values
print(warm & cool)       # intersection: values in both sets
