# isPhoneNumber.py

**Phone Number Validation Function**
=====================================

The provided Python code defines a function called `isPhoneNumber` that takes a string `text` as input and returns `True` if the string represents a valid phone number and `False` otherwise.

**Functionality**
----------------

The function uses a series of conditional checks to verify that the input string matches the format of a US-style phone number, which typically consists of:

1.  A 3-digit area code
2.  A hyphen
3.  A 3-digit exchange code
4.  A hyphen
5.  A 4-digit line number

The checks are performed in the following order:

1.  **Length check**: The input string must be exactly 12 characters long.
2.  **Area code check**: The first 3 characters must be digits.
3.  **First hyphen check**: The 4th character must be a hyphen.
4.  **Exchange code check**: