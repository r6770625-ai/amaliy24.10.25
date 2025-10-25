# double_char("String") ➞ "SSttrriinngg"

def double_char(text):
    result = ""
    for char in text:
        result += char * 2
    return result


print(double_char("String"))

print(double_char("Hello World!"))  

print(double_char("1234!_ "))        
