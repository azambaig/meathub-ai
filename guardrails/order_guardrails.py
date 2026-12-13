
import json

from agents import ToolGuardrailFunctionOutput
from agents import tool_input_guardrail

from app.tools.catalog import PRODUCTS


@tool_input_guardrail
def validate_order_input(data):

    print("\nTOOL GUARDRAIL EXECUTED")

    arguments = json.loads(
        data.context.tool_arguments or "{}"
    )

    print("Tool arguments:", arguments)

    product_id = arguments.get("product_id")
    quantity_kg = arguments.get("quantity_kg")

    # Validate product ID
    if not isinstance(product_id, int) or isinstance(product_id, bool):
        return ToolGuardrailFunctionOutput.reject_content(
            "Invalid product ID."
        )

    product = next(
        (p for p in PRODUCTS if p["id"] == product_id),
        None
    )

    if product is None:
        return ToolGuardrailFunctionOutput.reject_content(
            "Product not found."
        )

    # Validate quantity
    if (
        not isinstance(quantity_kg, (int, float))
        or isinstance(quantity_kg, bool)
        or quantity_kg <= 0
    ):
        return ToolGuardrailFunctionOutput.reject_content(
            "Quantity must be greater than zero."
        )

    # Validate stock
    if quantity_kg > product["stock_kg"]:
        return ToolGuardrailFunctionOutput.reject_content(
            f"Insufficient stock. Only {product['stock_kg']} kg available."
        )

    print("GUARDRAIL PASSED")

    return ToolGuardrailFunctionOutput.allow(
        output_info="Order arguments validated."
    )
