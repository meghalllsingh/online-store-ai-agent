import json
import logging


# Configure logging
logging.basicConfig(
    filename="agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


# Load orders data
with open(
    "sample_data/orders.json",
    "r"
) as f:

    orders = json.load(f)


# Load products data
with open(
    "sample_data/products.json",
    "r"
) as f:

    products = json.load(f)



def get_order(order_id):

    logging.info(
        f"get_order({order_id})"
    )

    for order in orders:

        if (
            order[
                "order_id"
            ]
            ==
            order_id
        ):

            return order

    return None



def get_product(product_id):

    logging.info(
        f"get_product({product_id})"
    )

    for product in products:

        if (
            product[
                "product_id"
            ]
            ==
            product_id
        ):

            return product

    return None



def search_products(query):

    logging.info(
        f"search_products({query})"
    )

    result = []

    for product in products:

        if (
            query.lower()
            in
            product[
                "name"
            ]
            .lower()
        ):

            result.append(
                product
            )

    return result