text = "  Hello, Python!  "

print(text.lower())                            # '  hello, python!  '
print(text.upper())                            # '  HELLO, PYTHON!  '
print(text.strip())                            # 'Hello, Python!'
print(text.replace("Python", "World"))         # '  Hello, World!  '
print(text.split(","))                         # ['  Hello', ' Python!  ']
print("-".join(["Hello", "Python"]))           # 'Hello-Python'