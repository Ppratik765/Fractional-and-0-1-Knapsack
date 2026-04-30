
import random

def fractional_knapsack(capacity, items):
    # Calculate profit-to-weight ratio for each item and store as (ratio, weight, profit)
    for i in range(len(items)):
        weight, profit = items[i]
        items[i] = (profit / weight, weight, profit)

    # Sort items by profit-to-weight ratio in descending order
    items.sort(key=lambda x: x[0], reverse=True)

    max_profit = 0.0
    selected_items = []
    current_capacity = capacity

    for ratio, weight, profit in items:
        if current_capacity >= weight:
            # Take the whole item
            max_profit += profit
            selected_items.append((weight, ratio, 1.0)) # (weight, profit_per_unit, fraction_taken)
            current_capacity -= weight
        else:
            # Take a fraction of the item
            fraction = current_capacity / weight
            max_profit += profit * fraction
            selected_items.append((current_capacity, ratio, fraction)) # (weight, profit_per_unit, fraction_taken)
            current_capacity = 0
            break  # Knapsack is full

    return max_profit, selected_items


try:
    num_items = int(input("Enter the number of items: "))
    knapsack_capacity = int(input("Enter the knapsack capacity: "))

    if num_items <= 0 or knapsack_capacity <= 0:
        print("Number of items and knapsack capacity must be positive integers.")
    else:
        # Generate random profits and weights
        generated_items = []
        print("\nGenerated Items:")
        print("-----------------")
        for i in range(num_items):
            weight = random.randint(1, 50)  
            profit = random.randint(10, 200) 
            generated_items.append((weight, profit))
            print(f"Item {i + 1}: Weight = {weight}, Profit = {profit}")

        max_profit, chosen_items = fractional_knapsack(knapsack_capacity, generated_items)

        print("\nKnapsack Result:")
        print("----------------")
        if not chosen_items:
            print("No items were selected.")
        else:
            total_weight_selected = 0.0
            print("Selected Items:")
            for weight_taken, ratio, fraction in chosen_items:
                original_weight = weight_taken / fraction if fraction > 0 else 0
                original_profit = ratio * original_weight
                print(f"  - Item (original W:{original_weight:.2f}, original P:{original_profit:.2f}): Weight Taken = {weight_taken:.2f}, Fraction = {fraction:.2f}")
                total_weight_selected += weight_taken

            print(f"\nTotal Weight of Items Selected: {total_weight_selected:.2f}")
            print(f"Maximum Profit Achieved: {max_profit:.2f}")

except ValueError:
    print("Invalid input. Please enter integer values for the number of items and knapsack capacity.")

