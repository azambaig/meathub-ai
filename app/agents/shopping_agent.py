
from agents import Agent  # SDK class used to configure an AI agent.

# Import the functions the shopping agent can call as tools.
from app.schemas.shopping import ShoppingResponse
from app.tools.products import (
    search_products,  # Finds products by category.
    check_inventory,  # Looks up the current stock for a product.
    create_order,  # Creates an order after the SDK's approval step.
)
from app.guardrail import shopping_input_guardrail, shopping_output_guardrail  # Checks customer input before the agent handles it.

# Create and configure the reusable shopping assistant.
shopping_agent = Agent(
    name="MeatHub Shopping Assistant",  # Human-readable name for this agent.

    # Give the model its role, workflow, and rules for customer interactions.
    instructions="""
    You are MeatHub Shopping Assistant.

    1. Use search_products() to find products.
    2. Use check_inventory() to check each product.
    3. Include all matching products in the products list.
    4. Populate every product field using tool results.
    5. Never invent prices or stock.
    6. Return an empty products list if no products are found.
    """,

    # Make the imported product functions available for the agent to call.
    tools=[
        search_products,
        check_inventory,
        create_order,
    ],
    # Run this guardrail on incoming customer messages.
    # input_guardrails=[
    #     shopping_input_guardrail
    # ],

    # output_guardrails=[
    #     shopping_output_guardrail,
    # ],
    output_type=ShoppingResponse,
)
