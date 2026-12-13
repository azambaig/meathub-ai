import asyncio
from unittest import result
from unittest.mock import Mock
import json

from app.agents.shopping_agent import shopping_agent  # The configured MeatHub agent.
from dotenv import load_dotenv

from guardrails.order_guardrails import validate_order_input  # Loads environment variables from a .env file.

load_dotenv()  # Make local environment settings available to the SDK.
async def test_insufficient_stock():

    arguments = {
        "product_id": 1,
        "quantity_kg": 100
    }

    context = Mock()
    context.context.tool_arguments = json.dumps(arguments)

    result = await validate_order_input.run(context)

    print("\nGuardrail result:", result)
    print("Behaviour:", result.behavior)

    assert result.behavior["type"] == "reject_content"
    print("PASS: 100 kg order rejected")


async def test_valid_quantity():

    arguments = {
        "product_id": 1,
        "quantity_kg": 1
    }

    context = Mock()
    context.context.tool_arguments = json.dumps(arguments)

    result = await validate_order_input.run(context)

    assert result.behavior["type"] == "allow"

    print("PASS: 1 kg order allowed")


if __name__ == "__main__":
    asyncio.run(test_insufficient_stock())
    asyncio.run(test_valid_quantity())