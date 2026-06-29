import re

from tools import (
    get_order,
    get_product,
    search_products
)


def run_agent(question: str):

    if not question.strip():

        return (
            "Please enter a question."
        )

    question_lower = (
        question.lower()
    )


    # ORDER STATUS

    if (
        "order" in question_lower
        and "where" in question_lower
    ):

        match = re.search(
            r'ord-\d+',
            question_lower
        )

        if not match:

            return (
                "Please provide an order ID "
                "like ORD-1002."
            )

        order_id = (
            match.group()
            .upper()
        )

        order = (
            get_order(
                order_id
            )
        )

        if order is None:

            return (
                f"I couldn't find "
                f"order {order_id}. "
                f"Please check the ID."
            )

        return (
            f"Your order "
            f"{order_id} is "
            f"currently "
            f"{order['status']}."
        )



    # CHEAPER OPTION

    elif (
        "cheaper"
        in question_lower
    ):

        match = re.search(
            r'ord-\d+',
            question_lower
        )

        if not match:

            return (
                "Please share "
                "your order ID."
            )

        order = (
            get_order(
                match.group()
                .upper()
            )
        )

        if not order:

            return (
                "I could not "
                "locate that order."
            )

        product = (
            get_product(
                order[
                    "product_id"
                ]
            )
        )

        if not product:

            return (
                "The product from "
                "your order is unavailable."
            )

        results = (
            search_products(
                "shoes"
            )
        )

        if not results:

            return (
                "No matching products "
                "were found."
            )

        cheaper = []

        for item in results:

            if (
                item["price"]
                <
                product["price"]
            ):

                cheaper.append(
                    item
                )

        if not cheaper:

            return (
                "There are currently "
                "no cheaper alternatives."
            )

        best = min(
            cheaper,
            key=lambda x:
            x["price"]
        )

        return (

            f"You ordered "
            f"{product['name']} "
            f"(₹{product['price']}). "

            f"A lower-priced option "
            f"is "

            f"{best['name']} "
            f"(₹{best['price']})."

        )



    return (
        "Sorry, I can help with "
        "order tracking and "
        "product questions."
    )