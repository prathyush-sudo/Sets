# Intersection of two sets in Python
setx = {"a", "b", "c"}
sety = {"b", "c", "d"}
print("Original sets:")
print(setx)
print(sety)
setz = setx.intersection(sety)  # Intersection of setx and sety
print("Intersection of setx and sety:", setz)  # Output: {'b', 'c'}