# LINDIWE SORA
"R253610H"

"""1"""

def classify_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# Repeatedly prompt the user until a valid integer is entered
while True:
    user_input = input("Enter a integer: ")
    try:
        number = int(user_input)
        result = classify_number(number)
        print("Classification:", result)
        break  # Exit loop after successful classification
    except ValueError:
        print("Invalid input. Please enter another number.")

        #2

        def calculate_average(*args):
            """
            Calculates the average of a variable number of numeric arguments.

            Parameters:
                *args (float or int): A variable number of numeric values.

            Returns:
                float: The average of the input numbers.
                None: If no arguments are provided.

            Example:
                >>> calculate_average(10, 20, 30)
                20.0
            """
            if not args:
                return None  # Avoid division by zero

            total = sum(args)
            count = len(args)
            return total / count

        "3"

        while True:
            user_input = input("Hey use may ypu please enter anumber: ")
            try:
                number = float(user_input)  # You can use int() if you want only integers
                print(f"You entered a correct number: {number}")
                break  # Exit the loop once a valid number is entered
            except ValueError:
                print("❌ Input unacceptable. Please enter a numeric value.")

                # 4

                # List of names to write
                names = ["Lindiwe", "Winnie", "Taku", "Pit", "Roy"]

                # Write names to names.txt, each on a new line
                with open("names.txt", "w") as file:
                    for name in names:
                        file.write(name + "\n")

                # Read and print each name from names.txt
                with open("names.txt", "r") as file:
                    print("Names in the file:")
                    for line in file:
                        print(line.strip())  # .strip() removes the newline character


                        #5
                        # Sample list of temperatures in Celsius
                        celsius_temps = [1, 21, 47, 10, -11]

                        # Convert to Fahrenheit using lambda and map
                        fahrenheit_temps = list(map(lambda c: c * 9 / 5 + 32, celsius_temps))

                        # Print the converted list
                        print("Celsius temperatures:", celsius_temps)
                        print("Fahrenheit temperatures:", fahrenheit_temps)

                        #6

                        def divide_numbers(numerator, denominator):
                            """
                            Divides the numerator by the denominator and handles common exceptions.

                            Parameters:
                                numerator (int or float): The number to be divided.
                                denominator (int or float): The number to divide by.

                            Returns:
                                float: The result of the division if successful.
                                None: If an exception occurs.
                            """
                            try:
                                result = numerator / denominator
                                return result
                            except ZeroDivisionError:
                                print("❌ Error: Cant divide by zero.")
                            except TypeError:
                                print("❌ Wrong: Both inputs must be numbers (int or float).")


                        # Example usage
                        print(divide_numbers(10, 2))  # Output: 5.0
                        print(divide_numbers(10, 0))  # Error: Cannot divide by zero.
                        print(divide_numbers("10", 2))  # Error: Both inputs must be numbers.


                        #7
                        # Define a custom exception
                        class NegativeNumberError(Exception):
                            """Exception raised when a negative number is encountered."""
                            pass


                        # Function to check if a number is positive
                        def check_positive(number):
                            if number < 0:
                                raise NegativeNumberError("Error: Negative numbers arent acceptable, try again.")
                            else:
                                print(f"{number} is positive.")


                        # Example usage
                        try:
                            check_positive(15)  # ✅ Will print "15 is positive."
                            check_positive(-15)  # ⚠ Will raise NegativeNumberError
                        except NegativeNumberError as e:
                            print(e)


# 8

 import random


    # Function to generate a list of random integers
    def generate_random_numbers(count, start, end):
        return [random.randint(start, end) for _ in range(count)]


    # Function to calculate the average of a list
    def calculate_average(numbers):
        return sum(numbers) / len(numbers)


    # Main program
    random_numbers = generate_random_numbers(10, 1, 100)
    average = calculate_average(random_numbers)

    print("Generated numbers:", random_numbers)
    print("Average:", average)

    "9"

import re

def extract_emails(text):
    """Extract all email addresses from the given text."""
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(email_pattern, text)

def validate_date(date):
    """Validate a date in the format YYYY-MM-DD."""
    date_pattern = r'^\d{4}-\d{2}-\d{2}$'
    return bool(re.match(date_pattern, date))

def replace_word(text, old_word, new_word):
    """Replace all occurrences of a word with another word in a string."""
    word_pattern = r'\b' + re.escape(old_word) + r'\b'
    return re.sub(word_pattern, new_word, text)

def split_string(text):
    """Split a string by all non-alphanumeric characters."""
    return re.split(r'\W+', text)

# Example usage:
if __name__ == "__main__":
    sample_text = """
    Here are some emails: john.doe@example.com, jane_smith123@mail.net.
    The date formats include 2023-09-14 and 2022-12-31.
    Let's replace the word 'apple' with 'orange' in this sentence: I like apple pie.
    And split this string: Hello, World! This is a test.
    """

    # I. Extract emails
    emails = extract_emails(sample_text)
    print(" Emails:", emails)

    # II. Validate dates
    dates = ["2023-09-14", "2022-12-31", "2023-15-01"]
    for date in dates:
        print(f"Is '{date}' a valid date?:", validate_date(date))

    # III. Replace a word
    replaced_text = replace_word(sample_text, 'apple', 'orange')
    print("Replaced Txt:\n", replaced_text)

    # IV. Split a string
    split_result = split_string(sample_text)
    print("Split Result:", split_result)

    #10

    import socket


    def start_server():
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind(('localhost', 65432))  # Bind to localhost on port 65432
        server_socket.listen()

        print("Server is  a listening for incoming connections...")

        while True:
            try:
                client_socket, address = server_socket.accept()
                print(f"Connection from {address} has been established.")
                message = "Hello this is the  server!"
                client_socket.sendall(message.encode('utf-8'))
                client_socket.close()
            except Exception as e:
                print(f"Error just happened: {e}")


    if __name__ == "__main__":
        start_server()

        ("""An API (Application Programming Interface) is a set of rules and protocols that allows different software applications to communicate with each other. It defines :"
         the methods and data formats that applications can use to request and exchange
          information""")
        #Making a GET Request using the requests Library
"""To make a GET request to an API using the requests library in Python, 
follow these steps:"""

"""Step 1: Import the requests Library

import requests"""


#Step 2: Specify the API URL

#url = "https://api.example.com/endpoint"


#Step 3: Make the GET Request

#response = requests.get(url)


"Step 4: Check the Response Status Code"

if response.status_code == 200:
    print("Request successful")
else:
    print("Request failed with status code", response.status_code)


#Step 5: Parse the Response Content

data = response.json()
print(data)


#Example Code

import requests

def make_get_request(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.RequestException as e:
        print("Request failed:", e)
        return None

url = "https://jsonplaceholder.typicode.com/posts"
data = make_get_request(url)
print(data)


"""Explanation
- The requests.get() function sends a GET request to the specified URL.
- The response object contains information about the server's response, including the status code and content.
- The response.json() method parses the response content as JSON.
- Error handling is essential to ensure your code can handle potential issues, such as network errors or invalid responses.

By following these steps, you can make a GET request to an API using the requests library in Python."""


"How to connect python to sql step by step"
"""Summary of Each Step
1 Import: Load the sqlite3 module for database operations.
2 Connect: Create a connection to the database file (creates one if it doesn't exist).
3 Cursor: Create a cursor object for executing SQL commands.
4 Execute: Run SQL commands to manipulate the database (create tables, insert data).
5 Commit: Save changes to the database to ensure they persist.
6 Fetch: Retrieve data from the database using SELECT queries.
7 Close: Clean up by closing the cursor and the connection."""


