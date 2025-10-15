# MayLang Language Reference

**Version:** 1.0  
**Last Updated:** October 14, 2025

---

## Table of Contents

1. [Philosophy](#1-philosophy)
2. [Basic Syntax](#2-basic-syntax)
3. [Data Types](#3-data-types)
4. [Functions](#4-functions)
5. [Control Flow](#5-control-flow)
6. [Collections](#6-collections)
7. [Error Handling](#7-error-handling)
8. [Imports and Modules](#8-imports-and-modules)
9. [Classes and Objects](#9-classes-and-objects)
10. [Advanced Features](#10-advanced-features)

---

## 1. Philosophy

### 1.1 Core Principles

MayLang follows the **Natural Narrative Principle**: code should read like a developer thinking through a problem.

**Good MayLang**:
```maylang
When processing a payment:
    First, validate the credit card details
    Then check if the user has sufficient funds
    If everything looks good, charge the card
    Otherwise, show an error message to the user
```

**Avoid**:
```maylang
Process payment with card and amount
Call validate function
Call charge function
```

### 1.2 Writing Style

- **Use narrative flow**: "First", "Then", "After that"
- **Be specific**: "charge the card" not "do payment"
- **Think in actions**: What happens, in what order
- **Natural language**: How you'd explain to a colleague

---

## 2. Basic Syntax

### 2.1 Comments

```maylang
# This is a single-line comment

When calculating tax:
    # Comments can appear anywhere
    Multiply the price by the tax rate
```

### 2.2 Variables

Multiple ways to declare variables:

```maylang
# Assignment style
Set the total to 100
Let the username be "Alice"
Store the result as 42

# Descriptive style
The price is $99.99
User's age is 25
```

### 2.3 Basic Operations

```maylang
# Arithmetic
Add 5 to the counter
Subtract tax from the total
Multiply price by quantity
Divide the sum by the count
Get the remainder when dividing value by 10

# Comparison
If the age is greater than 18
When the count equals zero
Check if the price is less than 100

# Logical
If the user is logged in AND has admin privileges
When the cart is empty OR the checkout is disabled
```

---

## 3. Data Types

### 3.1 Numbers

```maylang
The price is 99.99
Set the count to 5
The temperature is -10
Store pi as 3.14159

# Operations
Add 10 to the price
Multiply count by 2
Round the temperature to nearest integer
```

### 3.2 Strings

```maylang
The name is "Alice"
Set the greeting to 'Hello, World!'
The message is """
    This is a
    multi-line string
"""

# String operations
Combine first_name and last_name with a space
Make the text uppercase
Get the length of the message
Check if the email contains "@"
Split the sentence by spaces
```

### 3.3 Booleans

```maylang
The user is authenticated: yes
Set is_admin to false
The cart is empty: true

# Boolean operations
If the flag is true
When the condition is false
Toggle the visibility
```

### 3.4 None/Null

```maylang
The result is nothing
Set the user to none
If the value is null or empty
```

### 3.5 Lists/Arrays

```maylang
The numbers are [1, 2, 3, 4, 5]
Create an empty list for the results
The fruits are ["apple", "banana", "orange"]

# List operations
Add "grape" to fruits
Remove the first item from numbers
Get the third element from the list
Check if numbers contains 7
Sort the fruits alphabetically
```

### 3.6 Dictionaries/Objects

```maylang
The user is:
    - name: "Alice"
    - email: "alice@example.com"
    - age: 30

The config has:
    - debug mode: true
    - port: 8080
    - host: "localhost"

# Dictionary operations
Get the user's email
Set the config's port to 3000
Check if user has a "phone" field
```

---

## 4. Functions

### 4.1 Defining Functions

```maylang
When calculating discount for a cart:
    Look at the total amount
    If it's over $100:
        Give them 10% off
    Otherwise:
        Give them 5% off
    Return the discount amount

# With parameters
When greeting a person with their name:
    Create a message saying "Hello, {name}!"
    Return the message

# Multiple parameters
When creating a user with name, email, and password:
    Validate the email format
    Hash the password
    Store them in the database
    Return the new user
```

### 4.2 Calling Functions

```maylang
Calculate discount for shopping_cart
The message is greeting person with "Alice"
Create a user with "Bob", "bob@example.com", and "secret123"
```

### 4.3 Return Values

```maylang
When finding maximum of two numbers:
    If first is greater than second:
        Return the first number
    Otherwise:
        Return the second number

# Multiple returns
When dividing a by b:
    If b is zero:
        Return error: "Cannot divide by zero"
    Return a divided by b

# Early returns
When processing order:
    If the order is invalid:
        Return early with error
    Continue processing the order
```

---

## 5. Control Flow

### 5.1 If/Else Statements

```maylang
If the user is logged in:
    Show the dashboard
Otherwise:
    Redirect to login page

# If-else if-else
If the score is above 90:
    Assign grade "A"
Otherwise if score is above 80:
    Assign grade "B"
Otherwise if score is above 70:
    Assign grade "C"
Otherwise:
    Assign grade "F"

# Nested conditions
If the user exists:
    If their password is correct:
        Log them in
    Otherwise:
        Show error "Wrong password"
Otherwise:
    Show error "User not found"
```

### 5.2 Loops

```maylang
# For each loop
For each item in the shopping cart:
    Calculate the item's total price
    Add it to the grand total

# While loop
While there are more pages to load:
    Fetch the next page
    Add the results to our list
    Move to the next page

# Counted loop
Repeat 10 times:
    Print "Hello"

For numbers from 1 to 100:
    If the number is even:
        Add it to the sum
```

### 5.3 Loop Control

```maylang
For each user in the database:
    If the user is inactive:
        Skip to the next user
    
    Process the user's data
    
    If we've processed 100 users:
        Stop the loop

# Using continue/break naturally
While searching for a file:
    Get the next file
    
    If it's a directory:
        Move on to the next one
    
    If it matches our criteria:
        We found it, stop searching
```

---

## 6. Collections

### 6.1 Working with Lists

```maylang
The numbers are [1, 2, 3, 4, 5]

# Iteration
For each number in numbers:
    Print the number

# Filtering
Get all even numbers from the list
Find items where price is less than 50
Keep only active users

# Mapping
Convert each number to its square
Get all user emails
Make everything uppercase

# Reducing
Sum all the numbers
Find the maximum value
Combine all strings with commas
```

### 6.2 Working with Dictionaries

```maylang
The user data is:
    - name: "Alice"
    - age: 30
    - email: "alice@example.com"

# Accessing
Get the user's name
Look up the email address

# Iteration
For each key and value in user data:
    Print the key and value

# Updating
Set the user's age to 31
Add phone number "555-1234" to user data
Remove the email field
```

### 6.3 List Comprehensions (Natural Form)

```maylang
# Create a list of...
Create a list of all numbers squared
Get all names from the users list
Make a list of even numbers from 1 to 100

# With conditions
Get all users where age is over 18
Find prices that are less than $50
List all files that end with ".txt"
```

---

## 7. Error Handling

### 7.1 Try/Catch

```maylang
Try to:
    Load the configuration file
    Parse the JSON data
    Apply the settings
If that fails:
    Print "Configuration error"
    Use default settings instead

# With specific errors
Try to:
    Divide the numbers
If we get a division by zero error:
    Return infinity
If we get any other error:
    Log the error and return null
```

### 7.2 Raising Errors

```maylang
If the age is negative:
    Raise an error: "Age cannot be negative"

When the file doesn't exist:
    Throw an error saying "File not found"
```

### 7.3 Finally Blocks

```maylang
Try to:
    Open the database connection
    Execute the query
    Get the results
If that fails:
    Log the error
Always do this afterwards:
    Close the database connection
```

---

## 8. Imports and Modules

### 8.1 Importing

```maylang
# Import MayLang modules
Import the database utilities
Use the email validation module

# Import Python packages
Import requests for HTTP calls
Use pandas for data analysis

# Specific imports
From the user module, import create_user and delete_user
Import only the JSON parser from utils
```

### 8.2 Creating Modules

```maylang
# In users.my
When creating a new user with email and password:
    Validate the email
    Hash the password
    Save to database
    Return the user

Export: create_new_user, delete_user, update_user

# In main.my
Import user functions from users
Create a new user with "test@example.com" and "password123"
```

---

## 9. Classes and Objects

### 9.1 Defining Classes

```maylang
Define a User class that represents a person in our system:
    
    It has these properties:
        - name (text)
        - email (text)
        - age (number)
        - is_active (yes/no)
    
    When creating a new User with name and email:
        Store the name
        Store the email
        Set age to 0
        Set is_active to yes
    
    To get the user's full info:
        Combine name and email into a string
        Return it
    
    To deactivate the user:
        Set is_active to no
        Log the deactivation
```

### 9.2 Using Classes

```maylang
Create a new User named "Alice" with email "alice@example.com"
Store it as alice

Get alice's full info
Deactivate the user alice
```

### 9.3 Inheritance

```maylang
Define an Admin class that extends User:
    
    It has these additional properties:
        - permissions (list)
        - role (text)
    
    When creating an Admin with name, email, and role:
        Create the User part with name and email
        Set the role
        Set permissions to an empty list
    
    To grant a permission:
        Add the permission to the permissions list
```

---

## 10. Advanced Features

### 10.1 Async/Await

```maylang
When fetching user data (this happens in the background):
    Make an API call to get user info
    Wait for the response
    Parse the JSON
    Return the user data

To get all users asynchronously:
    Start fetching user 1 in the background
    Start fetching user 2 in the background
    Start fetching user 3 in the background
    
    Wait for all of them to complete
    Combine the results
```

### 10.2 Context Managers

```maylang
Using the database connection:
    Execute the query
    Get the results
    # Connection automatically closes afterwards

Open the file "data.txt" for reading:
    Read all the lines
    Process each line
    # File automatically closes
```

### 10.3 Decorators

```maylang
Mark this function as requiring authentication:
When getting user profile:
    Fetch the user data
    Return the profile

Log execution time for this function:
When processing large dataset:
    Do the heavy computation
```

### 10.4 Type Hints

```maylang
When calculating total (takes numbers: list of integers) and returns an integer:
    Sum all the numbers
    Return the sum

The username must be text
The age must be a whole number
The prices are a list of decimal numbers
```

### 10.5 Generators

```maylang
To generate fibonacci numbers:
    Start with a=0 and b=1
    
    Forever:
        Yield the value of a
        Calculate next: a+b
        Update a to b and b to next

# Using generators
For each fibonacci number (stop at 100):
    Print the number
```

---

## Language Keywords Reference

### Action Keywords
- `When`, `To`, `Define`
- `Create`, `Make`, `Build`
- `Get`, `Fetch`, `Retrieve`
- `Set`, `Store`, `Save`
- `Add`, `Remove`, `Update`
- `Calculate`, `Process`, `Handle`

### Control Flow
- `If`, `Otherwise`, `Else`
- `For each`, `While`, `Repeat`
- `Skip`, `Continue`
- `Stop`, `Break`
- `Return`, `Give back`

### Logic
- `And`, `Or`, `Not`
- `Is`, `Equals`, `Matches`
- `Greater than`, `Less than`
- `Contains`, `In`, `Has`

### Special
- `Try to`, `If that fails`, `Always`
- `Import`, `From`, `Export`
- `This`, `It`, `That`
- `The`, `A`, `An`

---

## Best Practices

### ✅ Do

```maylang
When processing a payment for a user:
    First, validate the payment method
    Then check for sufficient funds
    If everything is valid:
        Process the transaction
        Send confirmation email
        Update the order status
    Otherwise:
        Log the error
        Notify the user
```

### ❌ Don't

```maylang
def process_payment(user):
    validate(payment_method)
    if check_funds():
        process()
```

---

**See [EXAMPLES.md](./EXAMPLES.md) for more real-world examples!**
