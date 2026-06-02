# # Variables in action
# name    = "Alice"       # str
# age     = 21            # int
# gpa     = 3.85          # float
# is_enrolled = True      # bool
# # Python infers the type
# print(type(name))       # <class 'str'>
# print(type(age))        # <class 'int'>
# # Type conversion
# age_str = str(age)      # "21"
# gpa_int = int(gpa)      # 3  (truncated!)




fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")
# Output:
# I like apple
# I like banana
# I like cherry