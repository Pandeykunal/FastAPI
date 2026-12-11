from fastapi import FastAPI

# Create FastAPI application instance
app = FastAPI()


# Sample product data (currently stored in Python list)
# In real-world applications, this data usually comes from a database.
products = [
    {"id": 1, "name": "Laptop", "category": "electronics", "price": 50000},
    {"id": 2, "name": "Mobile", "category": "electronics", "price": 25000},
    {"id": 3, "name": "Keyboard", "category": "accessories", "price": 2000},
    {"id": 4, "name": "Mouse", "category": "accessories", "price": 1000},
    {"id": 5, "name": "Monitor", "category": "electronics", "price": 15000}
]


# BASIC GET ENDPOINT
# Handles requests made to the root URL.
@app.get("/")
def home():
    return {"message": "Welcome to Product Search API"}


# QUERY PARAMETERS:
# category and max_price are optional query parameters.
# Example: /products?category=electronics&max_price=30000
#
# If no values are provided, both parameters default to None.
@app.get("/products")
def get_products(
    category: str = None,
    max_price: int = None
):

    # Initially, result contains all products.
    # We will gradually filter this list based on user input.
    result = products

    # CATEGORY FILTER:
    # If the user provides a category, keep only products
    # whose category matches the requested category.
    if category:
        result = [
            product for product in result
            if product["category"] == category
        ]

    # PRICE FILTER:
    # If max_price is provided, keep products whose price
    # is less than or equal to the specified maximum price.
    if max_price:
        result = [
            product for product in result
            if product["price"] <= max_price
        ]

    # Return the number of matching products and the filtered list.
    return {
        "total_products": len(result),
        "products": result
    }