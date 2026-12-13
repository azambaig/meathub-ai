from app.agents.shopping_agent import shopping_agent  # The configured MeatHub agent.
from agents import (
    Runner,
)
from dotenv import load_dotenv  # Loads environment variables from a .env file.

load_dotenv()  # Make local environment settings available to the SDK.


async def main():

    result = await Runner.run(
        shopping_agent, "Find all available chicken products and check their inventory."
    )

    response = result.final_output

    print("\nAI Response:", response)
    print("\nMessage:", response.message)

    for product in response.products:
        print("\nProduct:", product.product_name)
        print("Price:", product.price_per_kg)
        print("Stock:", product.available_stock_kg)
        print("Available:", product.available)

    print("\nConfirmation required:", response.requires_confirmation)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
