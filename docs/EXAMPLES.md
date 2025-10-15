# MayLang Examples

Real-world examples showing how to build applications with MayLang.

---

## Table of Contents

1. [Hello World](#1-hello-world)
2. [Algorithm Examples](#2-algorithm-examples)
3. [Web API Development](#3-web-api-development)
4. [Database Operations](#4-database-operations)
5. [Full-Stack Application](#5-full-stack-application)
6. [LeetCode Solutions](#6-leetcode-solutions)
7. [Data Processing](#7-data-processing)
8. [Real-World Projects](#8-real-world-projects)

---

## 1. Hello World

### Basic Hello World

**File: `hello.my`**
```maylang
When starting the program:
    Print "Hello, World!"
```

**Run:**
```bash
maylang run hello.my
```

**Generated Python:**
```python
def main():
    """Main entry point for the program."""
    print("Hello, World!")

if __name__ == "__main__":
    main()
```

---

### Interactive Greeting

**File: `greet.my`**
```maylang
When starting the program:
    Ask the user for their name
    Store their answer as name
    
    Create a greeting message: "Hello, {name}! Welcome to MayLang!"
    Print the greeting
```

---

## 2. Algorithm Examples

### 2.1 Fibonacci Sequence

**File: `fibonacci.my`**
```maylang
When calculating fibonacci number at position n:
    If n is 0 or 1:
        Return n
    
    Get fibonacci at position n-1
    Get fibonacci at position n-2
    Add them together
    Return the sum

When starting the program:
    For numbers from 0 to 10:
        Calculate fibonacci number at that position
        Print it
```

**Output:**
```
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55
```

---

### 2.2 Binary Search

**File: `binary_search.my`**
```maylang
When searching for target in sorted array:
    Set left pointer to 0
    Set right pointer to last index of array
    
    While left is less than or equal to right:
        Calculate middle as (left + right) / 2
        Get the middle element
        
        If middle element equals target:
            We found it! Return the middle position
        
        If middle element is less than target:
            Search the right half
            Move left pointer to middle + 1
        Otherwise:
            Search the left half
            Move right pointer to middle - 1
    
    Target not found, return -1

When testing the search:
    The numbers are [1, 3, 5, 7, 9, 11, 13, 15]
    Search for 7 in numbers
    Print "Found at index: {result}"
```

---

### 2.3 Quick Sort

**File: `quicksort.my`**
```maylang
When sorting an array:
    If the array has 1 or fewer elements:
        It's already sorted, return it
    
    Pick the middle element as pivot
    
    Create three groups:
        - Elements less than pivot
        - Elements equal to pivot  
        - Elements greater than pivot
    
    For each element in array:
        If element is less than pivot:
            Add it to the less group
        Otherwise if element equals pivot:
            Add it to equals group
        Otherwise:
            Add it to greater group
    
    Sort the less group recursively
    Sort the greater group recursively
    
    Combine: sorted less + equals + sorted greater
    Return the result

When testing the sort:
    The numbers are [64, 34, 25, 12, 22, 11, 90]
    Print "Before: {numbers}"
    
    Sort the numbers
    Print "After: {sorted_numbers}"
```

---

## 3. Web API Development

### 3.1 Simple REST API

**File: `api.my`**
```maylang
Import the web framework

Create a new web application

When someone visits the home page:
    Return a JSON response:
        - message: "Welcome to MayLang API"
        - version: "1.0"

When someone sends a GET request to "/users":
    Fetch all users from database
    Convert them to JSON
    Return the list

When someone sends a POST request to "/users":
    Get the JSON data from request body
    Extract name and email
    
    Validate that email is in correct format
    If validation fails:
        Return error 400: "Invalid email"
    
    Create a new user with name and email
    Save to database
    
    Return success response with user data

When someone sends a GET request to "/users/{user_id}":
    Look up user by the id
    
    If user doesn't exist:
        Return error 404: "User not found"
    
    Return the user data as JSON

Start the web server on port 8000
```

**Run:**
```bash
maylang run api.my
```

**Test:**
```bash
curl http://localhost:8000/users
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com"}'
```

---

### 3.2 Authentication API

**File: `auth.my`**
```maylang
Import the web framework
Import JWT token utilities
Import password hashing

Create a web application

When someone registers at "/register":
    Get email and password from request
    
    Check if email already exists in database
    If it does:
        Return error: "Email already registered"
    
    Hash the password securely
    Create new user with email and hashed password
    Save to database
    
    Generate a JWT token for the user
    Return success with token

When someone logs in at "/login":
    Get email and password from request
    
    Find user by email
    If user doesn't exist:
        Return error: "Invalid credentials"
    
    Check if password matches the hash
    If it doesn't match:
        Return error: "Invalid credentials"
    
    Generate a JWT token
    Return success with token

When someone accesses protected route "/profile":
    First, verify the JWT token from request header
    If token is invalid:
        Return error 401: "Unauthorized"
    
    Get user id from token
    Fetch user data from database
    Return user profile

Start the server on port 8000
```

---

## 4. Database Operations

### 4.1 User Management

**File: `database.my`**
```maylang
Define a User in the database with:
    - id (auto-generated)
    - username (unique text)
    - email (unique text)
    - created_at (timestamp)
    - is_active (boolean, default true)

When creating a new user with username and email:
    Check if username already exists
    If it does:
        Raise error: "Username taken"
    
    Create the user record
    Set created_at to current time
    Save to database
    Return the new user

When getting user by username:
    Search database for user where username matches
    If not found:
        Return null
    Return the user

When updating user email for user_id with new email:
    Find user by id
    If not found:
        Raise error: "User not found"
    
    Update their email
    Save changes
    Return updated user

When deleting user with user_id:
    Find user by id
    Instead of deleting, set is_active to false
    Save changes
    Log the deactivation

When listing all active users:
    Query database for users where is_active is true
    Order by created_at descending
    Return the list
```

---

### 4.2 Blog System

**File: `blog.my`**
```maylang
Define a Post in the database with:
    - id (auto-generated)
    - title (text)
    - content (long text)
    - author_id (links to User)
    - published_at (timestamp, nullable)
    - tags (list of text)

Define a Comment in the database with:
    - id (auto-generated)
    - post_id (links to Post)
    - author_id (links to User)
    - content (text)
    - created_at (timestamp)

When creating a blog post with title, content, and author:
    Create new post record
    Set title and content
    Link to author
    Leave published_at as null (draft)
    Return the post

When publishing a post with post_id:
    Find post by id
    Set published_at to current time
    Save changes

When adding comment to post with post_id by user with content:
    Verify post exists
    Create comment record
    Link to post and user
    Set created_at to now
    Save to database

When getting post with comments for post_id:
    Fetch post by id
    Fetch all comments for this post
    Include author info for each comment
    Return post with nested comments

When searching posts by tag:
    Query posts where tags contains the tag
    Only include published posts
    Order by published_at descending
    Return the results
```

---

## 5. Full-Stack Application

### 5.1 E-commerce Backend

**Project Structure:**
```
ecommerce/
├── database.my     # Data models
├── api.my          # API routes
├── business.my     # Business logic
├── auth.my         # Authentication
└── payments.my     # Payment processing
```

**File: `database.my`**
```maylang
Define a Product with:
    - id (auto-generated)
    - name (text)
    - description (long text)
    - price (decimal)
    - stock (integer)
    - category (text)
    - image_url (text)

Define a Cart with:
    - id (auto-generated)
    - user_id (links to User)
    - created_at (timestamp)

Define a CartItem with:
    - id (auto-generated)
    - cart_id (links to Cart)
    - product_id (links to Product)
    - quantity (integer)

Define an Order with:
    - id (auto-generated)
    - user_id (links to User)
    - total_amount (decimal)
    - status (text: pending, paid, shipped, delivered)
    - payment_id (text)
    - created_at (timestamp)

Define an OrderItem with:
    - id (auto-generated)
    - order_id (links to Order)
    - product_id (links to Product)
    - quantity (integer)
    - price_at_time (decimal)
```

**File: `business.my`**
```maylang
When adding product to cart for user with product_id and quantity:
    Get or create cart for user
    
    Check if product is already in cart
    If it is:
        Update the quantity
    Otherwise:
        Create new cart item
    
    Verify product has enough stock
    If not enough stock:
        Return error: "Insufficient stock"
    
    Save cart item
    Return updated cart

When calculating cart total for user:
    Get user's cart
    Set total to 0
    
    For each item in cart:
        Get the product details
        Calculate: product price × quantity
        Add to total
    
    Return the total

When creating order from cart for user:
    Get user's cart
    Calculate cart total
    
    Start a database transaction
    Try to:
        Create new order for user
        
        For each item in cart:
            Check product stock
            If insufficient:
                Rollback and return error
            
            Reduce product stock by quantity
            Create order item
        
        Clear the cart
        Commit transaction
        
        Return the order
    If that fails:
        Rollback everything
        Return error
```

**File: `payments.my`**
```maylang
Import Stripe payment library

When processing payment for order with payment_method:
    Get order details
    Calculate total amount
    
    Try to:
        Create Stripe payment intent with:
            - amount: order total
            - payment method: payment_method
            - description: "Order #{order.id}"
        
        Confirm the payment
        
        If payment succeeds:
            Update order status to "paid"
            Store payment_id
            Send confirmation email to user
            Return success
        
        If payment fails:
            Update order status to "failed"
            Return error with reason
    
    If any error occurs:
        Log the error
        Return error: "Payment processing failed"
```

**File: `api.my`**
```maylang
Import web framework
Import authentication utilities
Import business logic
Import payment processing

Create web application

# Product routes
When someone gets "/products":
    Fetch all products from database
    Return as JSON

When someone gets "/products/{id}":
    Find product by id
    If not found:
        Return 404 error
    Return product data

# Cart routes (require auth)
When someone posts to "/cart/add" (requires authentication):
    Get user from auth token
    Get product_id and quantity from request
    
    Add product to cart for user
    Return updated cart

When someone gets "/cart" (requires authentication):
    Get user from auth token
    Get user's cart
    Calculate total
    Return cart with total

# Order routes (require auth)
When someone posts to "/orders" (requires authentication):
    Get user from auth token
    Get payment_method from request
    
    Create order from user's cart
    Process payment for order
    
    If payment successful:
        Return order confirmation
    Otherwise:
        Return payment error

When someone gets "/orders/{id}" (requires authentication):
    Get user from auth token
    Find order by id
    
    Verify order belongs to user
    If not:
        Return 403 forbidden
    
    Return order details

Start server on port 8000
```

---

## 6. LeetCode Solutions

### 6.1 Two Sum

**Problem:** Find two numbers in array that sum to target.

```maylang
When finding two numbers that sum to target in array:
    Create an empty map to remember numbers we've seen
    
    For each number at index in array:
        Calculate what we need: target minus current number
        
        Check if we've seen that number before
        If yes:
            Get its index from the map
            Return both indices
        
        Store current number and its index in map
    
    If we get here, no solution exists
    Return empty result
```

---

### 6.2 Valid Parentheses

**Problem:** Check if string has valid matching brackets.

```maylang
When checking if brackets are valid in text:
    Create an empty stack
    
    Define matching pairs:
        - "(": ")"
        - "[": "]"
        - "{": "}"
    
    For each character in text:
        If character is opening bracket:
            Push it onto stack
        
        Otherwise if character is closing bracket:
            If stack is empty:
                Return false (no matching opener)
            
            Pop from stack
            Check if it matches current closer
            If not:
                Return false
    
    After checking all characters:
        If stack is empty:
            Return true (all matched)
        Otherwise:
            Return false (some unmatched)
```

---

### 6.3 Longest Substring Without Repeating Characters

**Problem:** Find length of longest substring with unique characters.

```maylang
When finding longest unique substring in text:
    Set max_length to 0
    Set start position to 0
    Create a map for character positions
    
    For each character at index in text:
        If character is in map and its position >= start:
            Move start to position after last occurrence
        
        Update character's position in map
        
        Calculate current length: index - start + 1
        Update max_length if current is longer
    
    Return max_length
```

---

### 6.4 Merge K Sorted Lists

**Problem:** Merge k sorted linked lists into one.

```maylang
When merging k sorted lists:
    If no lists provided:
        Return null
    
    While we have more than one list:
        Create an empty list for merged pairs
        
        Take lists two at a time:
            Merge the two lists
            Add result to merged pairs
        
        If odd number of lists, add the last one as-is
        
        Replace our lists with merged pairs
    
    Return the single remaining list

When merging two sorted lists, first and second:
    Create a dummy head node
    Set current to dummy head
    
    While both lists have nodes:
        If first's value <= second's value:
            Attach first to current
            Move first forward
        Otherwise:
            Attach second to current
            Move second forward
        Move current forward
    
    Attach whichever list has remaining nodes
    
    Return dummy head's next
```

---

## 7. Data Processing

### 7.1 CSV Processing

```maylang
Import CSV utilities

When processing sales data from file:
    Open the CSV file "sales.csv"
    
    Create empty lists for:
        - total sales
        - sales by category
        - top products
    
    For each row in CSV:
        Extract product, category, quantity, price
        
        Calculate sale amount: quantity × price
        Add to total sales
        
        Update sales by category
        Track product performance
    
    Calculate statistics:
        - Total revenue
        - Average sale
        - Best performing category
        - Top 10 products
    
    Generate report with all stats
    Save report to "sales_report.txt"
```

---

### 7.2 JSON API Data Processing

```maylang
Import HTTP request library
Import JSON utilities

When fetching and analyzing GitHub repos for user:
    Make GET request to "https://api.github.com/users/{user}/repos"
    Parse the JSON response
    
    Create analysis:
        - total repos count
        - languages used (with counts)
        - stars summary
        - most active repo
    
    For each repo in response:
        Count the language
        Add up stars
        Check last update date
    
    Find repo with most stars
    Find most used language
    Calculate average stars
    
    Return detailed analysis
```

---

## 8. Real-World Projects

### 8.1 URL Shortener

```maylang
Import web framework
Import database
Import random string generator

Define a ShortURL with:
    - id (auto-generated)
    - short_code (unique 6-character text)
    - original_url (long text)
    - clicks (integer, default 0)
    - created_at (timestamp)

When generating short code:
    Create 6-character random alphanumeric code
    Check if it already exists
    If yes, try again
    Return the code

When shortening a URL:
    Get original_url from request
    
    Check if URL already shortened
    If yes:
        Return existing short code
    
    Generate new short code
    Create ShortURL record
    Save to database
    
    Return the short URL

When redirecting from short code:
    Find URL by short code
    
    If not found:
        Return 404 error
    
    Increment click counter
    Save updated count
    
    Redirect to original URL

When getting stats for short code:
    Find URL by short code
    Return:
        - original URL
        - total clicks
        - created date

Start web server on port 8000
```

---

### 8.2 Real-time Chat Application

```maylang
Import web framework with WebSocket support
Import database

Define a Message with:
    - id (auto-generated)
    - room_id (text)
    - user_id (text)
    - content (text)
    - timestamp (datetime)

Create a web application
Create a WebSocket manager

When user connects to chat:
    Generate unique connection ID
    Get room_id from request
    
    Add connection to room
    
    Fetch last 50 messages for room
    Send them to user
    
    Broadcast to room: "User joined"

When user sends message:
    Get message content
    Get user info
    Get room_id
    
    Create message record:
        - room_id
        - user_id
        - content
        - timestamp: now
    
    Save to database
    
    Broadcast message to all users in room

When user disconnects:
    Remove from active connections
    Get their room_id
    
    Broadcast to room: "User left"

Start server on port 8000
```

---

### 8.3 Task Queue Worker

```maylang
Import task queue library
Import email service

Create task queue

When sending welcome email (as background task):
    Get user_id from task data
    
    Fetch user from database
    
    Create email with:
        - to: user's email
        - subject: "Welcome to our platform!"
        - body: personalized welcome message
    
    Try to send email
    If it fails:
        Retry up to 3 times with delay
    
    Log success or failure

When processing uploaded image (as background task):
    Get file_path from task data
    
    Load the image
    
    Create thumbnails:
        - small (100x100)
        - medium (300x300)
        - large (800x800)
    
    Optimize for web
    Upload to cloud storage
    
    Update database with new URLs

When generating report (as background task):
    Get report parameters
    
    Fetch data from database
    Apply filters
    Calculate statistics
    
    Generate PDF report
    
    Send email with report attached
    Mark as complete

Start worker listening for tasks
```

---

## More Examples

For more examples, check out:

- [GitHub Repository](https://github.com/maylang/examples)
- [Tutorial](./TUTORIAL.md)
- [Community Examples](https://maylang.dev/examples)

---

**Ready to write your own?** Start with `maylang init my-project`!
