import data
import sandwich_maker
import cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = sandwich_maker.SandwichMaker(resources)
cashier_instance = cashier.Cashier()




def main():
    is_on = True

    while is_on:
        choice = input(
            "What would you like? (small/ medium/ large/ off/ report): "
        ).lower()

        if choice == "off":
            is_on = False
        elif choice == "report":
            print(f"Bread: {resources['bread']} slice(s)")
            print(f"Ham: {resources['ham']} slice(s)")
            print(f"Cheese: {resources['cheese']} pound(s)")
        elif choice in recipes:
            sandwich = recipes[choice]
            ingredients = sandwich["ingredients"]

            if sandwich_maker_instance.check_resources(ingredients):
                payment = cashier_instance.process_coins()
                if cashier_instance.transaction_result(payment, sandwich["cost"]):
                    sandwich_maker_instance.make_sandwich(choice, ingredients)
        else:
            print(
                "Invalid selection. Please choose small, medium, large, "
                "off, or report."
            )

if __name__ == "__main__":
    main()
