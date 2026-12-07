names = ["Holy", "Lena", "Ana", "Someone"]

###################################
# in checks whether an item exists.
###################################
print("Ana" in names)
# True
print("Bob" in names)
# False

###########################################################################
# index returns the position, but raises ValueError if the item is missing.
###########################################################################
print(names.index("Ana"))
# 2

########################################################################
# next() with a generator finds the first match, or the default if none.
########################################################################
long_name = next((n for n in names if len(n) > 3), None)
print(f"First long name: {long_name}")
# First long name: Holy

############################################################
# any / all answer yes-or-no questions about the whole list.
############################################################
print(any(n.startswith("L") for n in names))
# True
print(all(len(n) >= 3 for n in names))
# True

#########################################
# in also works on strings and dict keys.
#########################################
print("ab" in "abc")
# True
ages = {"Anna": 30, "Bella": 25}
print("Anna" in ages)
# True
print(ages.get("Charlie", "not found"))
# not found
