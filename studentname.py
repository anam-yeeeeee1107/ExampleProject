'''Write a function that separates a full name into first name and last name.
Example input:
"Jordan Smith"

1. Create a function called split_name(full_name).

2. Use .split() to separate the name.

3. Return first name and last name as a tuple.
return (first_name, last_name)

4. Call the function and unpack the result:
first, last = split_name("Jordan Smith")

5. Print:
First name: Jordan Last name: Smith'''

full_name = 'Jordan Smith'
first_name = 'Jordan'
last_name = 'Smith'

def split_name(full_name):
    full_name = full_name.lower().split()
    return print(full_name)

def split_first_name(first_name):
    first_name = print(first_name)
