# ==============================
# 📌 PYTHON DICTIONARY METHODS (with Output)
# ==============================

students = {
    "Rafay": 18,
    "Alice": 19,
    "Mike": 20,
    "Ava": 21,
    "Henry Li": 22,
    "Bridget": 20,
    "Kenan": 23
}

print("Original Dictionary:", students)

# ------------------------------
# ACCESSING
# ------------------------------
print("Rafay's Age:", students["Rafay"])        # 18
print("Alice's Age:", students.get("Alice"))    # 19

# ------------------------------
# ADDING / UPDATING
# ------------------------------
students["Kenan"] = 24
print("After updating Kenan:", students)

students["Bridget"] = 21
print("After updating Bridget:", students)

students["New_Student"] = 25
print("After adding New_Student:", students)

# ------------------------------
# REMOVING
# ------------------------------
students.pop("Mike")
print("After removing Mike:", students)

students.popitem()
print("After popitem (last removed):", students)

del students["Ava"]
print("After deleting Ava:", students)

# copy before clear
copy_before_clear = students.copy()
students.clear()
print("After clear (empty dict):", students)
print("Copy before clear:", copy_before_clear)

# ------------------------------
# VIEWING KEYS & VALUES
# ------------------------------
print("Keys:", copy_before_clear.keys())
print("Values:", copy_before_clear.values())
print("Items:", copy_before_clear.items())

# ------------------------------
# COPYING
# ------------------------------
copy_students = copy_before_clear.copy()
print("Copy of dictionary:", copy_students)

# ------------------------------
# MERGING
# ------------------------------
extra = {"Sara": 20, "Ali": 22}
copy_students.update(extra)
print("After merging with extra:", copy_students)
