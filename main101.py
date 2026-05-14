text = "Python is a powerful programming language for data analysis"

result = sorted([word.upper() for word in text.split() if len(word) > 4])

print(result)