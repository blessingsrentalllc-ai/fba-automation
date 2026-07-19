# fba_profit_calculator.py
# Calculate profit for each FBA product

def calculate_profit(product_name, cost, selling_price):
    """Calculate profit for one product"""
    
    # Amazon referral fee (15% for most categories)
    amazon_fee = selling_price * 0.15
    
    # FBA fulfillment fee (approx $4-5 for most items)
    fulfillment_fee = 4.50
    
    # Your cost to source + ship to Amazon
    total_cost = cost
    
    # Calculate profit
    profit = selling_price - amazon_fee - fulfillment_fee - total_cost
    
    # Calculate margin percentage
    margin_percent = (profit / selling_price) * 100 if selling_price > 0 else 0
    
    return {
        "product": product_name,
        "selling_price": selling_price,
        "amazon_fee": amazon_fee,
        "fulfillment_fee": fulfillment_fee,
        "cost": total_cost,
        "profit": profit,
        "margin_percent": margin_percent
    }

def print_result(result):
    """Display profit calculation nicely"""
    print(f"\n{'='*50}")
    print(f"Product: {result['product']}")
    print(f"{'='*50}")
    print(f"Selling Price:        ${result['selling_price']:.2f}")
    print(f"Amazon Fee (15%):      -${result['amazon_fee']:.2f}")
    print(f"FBA Fulfillment:      -${result['fulfillment_fee']:.2f}")
    print(f"Your Cost:            -${result['cost']:.2f}")
    print(f"{'-'*50}")
    print(f"NET PROFIT:           ${result['profit']:.2f}")
    print(f"MARGIN:               {result['margin_percent']:.1f}%")
    print(f"{'='*50}\n")

def main():
    """Run profit calculator"""
    print("\n" + "="*50)
    print("FBA PROFIT CALCULATOR")
    print("="*50)
    
    # Your Products
    products = [
        {"name": "Water Bottle 16oz", "cost": 4.00, "price": 22.99},
        {"name": "Retinol Lotion 8oz", "cost": 3.50, "price": 24.99},
        {"name": "Collagen Caps 60ct", "cost": 2.15, "price": 18.99},
    ]
    
    total_profit = 0
    
    # Calculate for each product
    for product in products:
        result = calculate_profit(
            product["name"],
            product["cost"],
            product["price"]
        )
        print_result(result)
        total_profit += result["profit"]
    
    # Summary
    print(f"\nSUMMARY:")
    print(f"Total profit per unit sold: ${total_profit:.2f}")
    print(f"If you sell 100 units: ${total_profit * 100:.2f}")
    print(f"If you sell 1,000 units: ${total_profit * 1000:.2f}")

if __name__ == "__main__":
    main()