# Restaurant Cashier Program (Python)

## Description
This project is a simple console-based cashier application for a restaurant built using Python.  
The program is **intended for beginner-level Python learners** to practice basic programming concepts such as dictionaries, lists, functions, loops, and user input.

## Purpose
- Learn how to use dictionaries to store product data
- Practice lists for managing shopping carts
- Understand functions and program flow
- Learn conditional statements and loops
- Practice basic arithmetic operations
- Display formatted output in the console

## Features
- Display food and drink menus
- Add items to a shopping cart
- Calculate total payment automatically
- Handle customer payment and change
- Print a simple receipt with date and time

## Program Explanation

### 1. Product Data
Products are stored in a dictionary where:
- Key = menu number
- Value = product name, price, and category (Food or Drink)

### 2. Menu Display
The `menu()` function displays the main menu options:
- View drinks
- View food
- Add order
- Payment
- Exit program

### 3. Food and Drink Lists
- `daftar_minuman()` displays drink items
- `daftar_makanan()` displays food items  
Both functions filter products based on category.

### 4. Shopping Cart
The shopping cart uses a list to store:
- Item name
- Price
- Quantity
- Total price per item

### 5. Order Process
Users can:
- Select menu category
- Choose items by number
- Input quantity
- Add multiple items to the cart

### 6. Payment System
The payment process:
- Calculates total cost
- Accepts customer payment
- Calculates change
- Displays a receipt if payment is sufficient

### 7. Receipt (`struk`)
The receipt shows:
- Restaurant information
- Purchase date and time
- Item list with totals
- Total payment, cash received, and change

## How to Run
1. Clone or download this repository
2. Run the program using Python:
   ```bash
   python main.py

## Notes
1. No input validation for incorrect numeric input
2. Data is stored only during program execution
3. Designed for learning purposes, not production use

## Learning Level
Beginner
Recommended for students learning basic Python programming and console applications.
