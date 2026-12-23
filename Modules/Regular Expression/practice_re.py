import re

# username = input("Username: ").strip()
# result = re.compile(r'[a-zA-Z]{5,12}')

# print(result.fullmatch(username))

# text = "My roll number is 240102 and my age is 19."
# digits = re.compile(r'[0-9]+')

# print(digits.findall(text))


PIN = input("PIN CODE: ").strip()
isValid = re.compile(r'[0-9]{5}')

print(isValid.findall(PIN))