# AI-Product-Price-Lookup

# AI Product Price Lookup

## Project Description

This project is a simple AI-powered product price lookup system.

The AI model can call a Python function to search for product prices stored in a local JSON file.

The project demonstrates how AI models use external tools to retrieve information.

## Technologies Used

- Python
- OpenAI API
- JSON
- GitHub

## Project Structure

- main.py: Main Python application.
- products.json: Local product database.
- README.md: Project documentation.

## How the Tool-Use Loop Works

### Step 1: Define the Tool

We define a function called `lookup_product_price`.

This function searches for a product in our local JSON file and returns its price.

### Step 2: Describe the Tool to AI

We provide the AI model with a tool definition.

It contains:
- Function name
- Function description
- Required parameters
- Parameter data type

This helps the AI understand when and how to request the function.

### Step 3: Send User Input

The user asks a question, such as:

"What is the price of a laptop?"

The question and available tool are sent to the AI model through the API.

### Step 4: AI Requests a Tool Call

The AI understands the question and decides to call `lookup_product_price`.

It sends the function name and arguments, such as:

`{"product_name": "Laptop"}`

The AI does not execute the Python function itself.

### Step 5: Execute the Python Function

Our Python application receives the tool call.

It reads the arguments and executes the function.

The function searches the products.json file and returns the matching product price.

### Step 6: Return the Tool Result to AI

Python sends the function result back to the AI model using the function call ID.

This allows the AI to understand which tool request the result belongs to.

### Step 7: Generate the Final Response

The AI receives the tool result and generates a natural-language response.

For example:

"The laptop costs PKR 120,000."

## Testing

Try these questions:

1. What is the price of a laptop?
2. How much does a mouse cost?
3. What is the price of a keyboard?
4. What is the price of an iPhone?

The system should return prices for available products and a not-found message for unavailable products.

## How to Run

1. Install Python.
2. Install the OpenAI library using `pip install openai`.
3. Set your OPENAI_API_KEY environment variable.
4. Run `python main.py`.

## Learning Outcome

This project demonstrates:

- AI function calling
- Python functions
- JSON file handling
- Passing arguments
- Returning tool results
- Communication between an AI model and an external function
