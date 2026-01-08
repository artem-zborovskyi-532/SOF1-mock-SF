INGREDIENTS = {}
RECIPES = {}

COUNT_ITEMS = ["eggs", "lemons"]
LIQUID_ITEMS = ["milk"]

def import_files(ingredients_file:str, recipes_file:str) -> None:
    INGREDIENTS.clear()
    RECIPES.clear()

    try:
        with open(ingredients_file, "r") as f1:
            for line in f1:
                line = line.strip("\n")
                # Skip empty lines if any
                if not line: continue
                
                parts = line.split(",")
                name = parts[0]
                cost = parts[1]
                quantity = parts[2]

                cost = int(round(float(cost) * 100))
                quantity = float(quantity)

                if name in COUNT_ITEMS:
                    quantity = int(quantity)
                elif name in LIQUID_ITEMS:
                    quantity = int(round(quantity * 1000))
                else:
                    quantity = int(round(quantity * 1000))
                    
                INGREDIENTS[name] = (cost, quantity)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {ingredients_file}")
    except Exception:
        raise FileNotFoundError(f"File not found or invalid: {ingredients_file}")
    
    try:
        with open(recipes_file, "r") as f2:
            for line in f2:
                line = line.strip("\n")
                if not line: continue
                
                data = line.split(",")
                name, number_of_muffins, ingredients = data[0], data[1], data[2:]

                number_of_muffins = int(number_of_muffins)
                ingredients_dict = {}

                for i in range(0, len(ingredients), 2):
                    ingredient_name = ingredients[i]
                    ingredient_quantity = float(ingredients[i + 1])

                    if ingredient_name in COUNT_ITEMS:
                        ingredient_quantity = int(ingredient_quantity)
                    elif ingredient_name in LIQUID_ITEMS:
                        ingredient_quantity = int(round(ingredient_quantity * 1000))
                    else:
                        ingredient_quantity = int(round(ingredient_quantity * 1000))
                    ingredients_dict[ingredient_name] = ingredient_quantity
                RECIPES[name] = (number_of_muffins, ingredients_dict)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {recipes_file}")
    except Exception:
        raise FileNotFoundError(f"File not found or invalid: {recipes_file}")

def export_data() -> list:
    return [INGREDIENTS, RECIPES]

def total_ingredients(orders: list) -> dict:
    if not isinstance(orders, list) or len(orders) % 2 != 0:
        raise TypeError("The list of orders is malformed")
    
    if len(orders) == 0:
        raise ValueError("Invalid order/orders.")

    total_ingredients_dict = {}

    for i in range(0, len(orders), 2):
        order_name = orders[i]
        quantity = orders[i + 1]

        if not isinstance(order_name, str) or order_name not in RECIPES:
            raise TypeError("The list of orders is malformed")

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise ValueError("Invalid order/orders.")

        production_quantity, recipe_ingredients = RECIPES[order_name]

        if (
            production_quantity <= 0
            or quantity <= 0
            or quantity % production_quantity != 0
        ):
            raise ValueError("Invalid order/orders.")

        factor = quantity // production_quantity

        for ingredient, amount in recipe_ingredients.items():
            total_ingredients_dict[ingredient] = (
                total_ingredients_dict.get(ingredient, 0)
                + amount * factor
            )

    return total_ingredients_dict

def total_cost(ingredients_dict:dict) -> list:
    total_price = 0
    total_dict = {}

    for ingredient_name, ingredient_quantity in ingredients_dict.items(): 
        if ingredient_name not in INGREDIENTS:
            continue

        pack_price = INGREDIENTS[ingredient_name][0]
        pack_quantity = INGREDIENTS[ingredient_name][1]

        packs_needed = (ingredient_quantity + pack_quantity - 1) // pack_quantity

        price = packs_needed * pack_price
        total_price += price

        total_dict[ingredient_name] = (packs_needed, price)
        
    return [total_price, total_dict]

def shopping_list(ingredients_file: str, recipes_file: str, order: list) -> str:
    import_files(ingredients_file, recipes_file)

    ingredients_needed = total_ingredients(order)
    receipt = total_cost(ingredients_needed)
    total_price = receipt[0] / 100
    receipt_details = receipt[1]

    output = f"{'Ingredient':<12}{'Qty':>4}{'Cost':>8}\n"

    for ingredient, (quantity, cost) in receipt_details.items():
        cost = cost / 100
        output += f"{ingredient:<12}{quantity:>4}{'£'+format(cost, '.2f'):>8}\n"

    output += f"{'Total Cost:':<16}{'£'+format(total_price, '.2f'):>8}\n"
    return output