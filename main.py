
import json
from pathlib import Path
from openai import OpenAI

client = OpenAI()

MODEL = "gpt-6.3-astra"

# Step 1: Create a function to search products
def lookup_product_price(product_name):

    file_path = Path(__file__).with_name("products.json")

    with open(file_path, "r", encoding="utf-8") as file:
        products = json.load(file)

    for product in products:
        if product["name"].lower() == product_name.lower():
            return {
                "found": True,
                "name": product["name"],
                "price": product["price"],
                "currency": product["currency"]
            }

    return {
        "found": False,
        "message": "Product not found."
    }


# Step 2: Tell the AI which function it can use
tools = [
    {
        "type": "function",
        "name": "lookup_product_price",
        "description": "Find the price of a product in the local products file.",
        "parameters": {
            "type": "object",
            "properties": {
                "product_name": {
                    "type": "string",
                    "description": "Name of the product"
                }
            },
            "required": ["product_name"],
            "additionalProperties": False
        },
        "strict": True
    }
]


# Step 3: Get a question from the user
question = input("Ask about a product price: ")

input_list = [
    {"role": "user", "content": question}
]

instructions = """
You are a store assistant.
For questions about product prices, use the
lookup_product_price function.
Never guess a product price.
If a product is not found, tell the user.
"""


# Step 4: Send the question and available tool to AI
response = client.responses.create(
    model=MODEL,
    instructions=instructions,
    input=input_list,
    tools=tools
)

# Save the AI response
input_list += response.output

tool_used = False

# Step 5: Check whether AI requested the function
for item in response.output:

    if item.type == "function_call":

        if item.name == "lookup_product_price":

            import json
            arguments = json.loads(item.arguments)

            # Execute our Python function
            result = lookup_product_price(
                arguments["product_name"]
            )

            print("Tool executed:", result)

            # Send function result back to AI
            input_list.append({
                "type": "function_call_output",
                "call_id": item.call_id,
                "output": json.dumps(result)
            })

            tool_used = True


# Step 6: AI generates the final answer
if tool_used:

    final_response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=input_list,
        tools=tools
    )

    print("\nAI:", final_response.output_text)

else:
    print("\nAI:", response.output_text)
