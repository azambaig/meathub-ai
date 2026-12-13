
from agents import function_tool  # Decorator that exposes Python functions as agent-callable tools.
from guardrails.order_guardrails import validate_order_input
from app.tools.catalog import PRODUCTS

# Register this function as a tool the agent can invoke.
@function_tool
def search_products(category: str) -> list[dict]:
    """Return available products whose category matches the requested category."""

    # Build a customer-facing result for matching, available catalogue entries.
    return [
        {
            "id": product["id"],  # Include the ID so other tools can use this product.
            "name": product["name"],  # Product name for the agent's response.
            "price": product["price"],  # Per-kilogram price for the agent's response.
            "category": product["category"],  # Matched category.
        }
        for product in PRODUCTS
        # Compare without case sensitivity and omit products marked unavailable.
        if product["category"].lower() == category.lower()
        and product["available"]
    ]


# Register this function as a tool the agent can invoke.
@function_tool
def check_inventory(product_id: int) -> dict:
    """Check available inventory for a product."""

    # Find the catalogue entry with the requested identifier.
    for product in PRODUCTS:
        if product["id"] == product_id:
            # Return just the identifying information and current stock amount.
            return {
                "product_id": product["id"],  # ID of the product that was checked.
                "product_name": product["name"],  # Name corresponding to that ID.
                "available_stock_kg": product["stock_kg"],  # Current quantity on hand.
            }

    # Report an explicit error when no catalogue entry has that ID.
    return {"error": "Product not found"}


@function_tool(
    needs_approval=True,
    tool_input_guardrails=[validate_order_input],
)
def create_order(product_id: int, quantity_kg: float) -> dict:
    """Create an order after human approval."""

    print("\nCREATE_ORDER EXECUTED")

    for product in PRODUCTS:
        if product["id"] == product_id:

            # Repeat business validation inside the function
            if quantity_kg <= 0:
                return {"error": "Invalid quantity"}

            if not product["available"]:
                return {"error": "Product unavailable"}

            if quantity_kg > product["stock_kg"]:
                return {"error": "Insufficient stock"}

            total_price = product["price"] * quantity_kg

            product["stock_kg"] -= quantity_kg

            return {
                "status": "created",
                "product_id": product["id"],
                "product": product["name"],
                "quantity_kg": quantity_kg,
                "total_price": total_price,
                "remaining_stock_kg": product["stock_kg"],
            }

    return {"error": "Product not found"}
