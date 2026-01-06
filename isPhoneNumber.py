```python
def isPhoneNumber(text):
    # Check if the text is 12 characters long (phone number size)
    if len(text) != 12:
        return False  # not phone number-sized
    # Check if the first three characters are digits (area code)
    for i in range(0, 3):
        if not text[i].isdecimal():
            return False  # not an area code
    # Check if the first hyphen exists
    if text[3] != '-':
        return False  # does not have first hyphen
    # Check if the next three characters are digits
    for i in range(4, 7):
        if not text[i].isdecimal():
            return False  # does not have first 3 digits
    # Check if the second hyphen exists
    if text[7] != '-':
        return False  # does not have second hyphen
    # Check if the last four characters are digits
    for i in range(8, 12):
        if not text[i].isdecimal():
            return False  # does not have last 4 digits
    # If all checks pass, it is a phone number
    return True  # "text" is a phone number!

# Test the function
print('415-555-4242 is a phone number:')
print(isPhoneNumber('415-555-4242'))
print('Moshi moshi is a phone number:')
print(isPhoneNumber('Moshi moshi'))
```