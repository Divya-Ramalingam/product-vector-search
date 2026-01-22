import csv
import random

# Product categories
electronics = [
    "Apple iPhone 14",
    "Apple iPhone 14 Pro",
    "Samsung Galaxy S21",
    "Samzung Galaxy S21",  # typo
    "Apple MacBook Air",
    "Apple MacBook Pro",
    "Sony WH-1000XM4 Headphones"
]

fashion = [
    "Nike Air Max 90",
    "Nike Air Max90",  # similar name
    "Adidas Ultraboost",
    "Puma Running Shoes",
    "Levi's 501 Jeans"
]

groceries = [
    "Organic Whole Milk",
    "Whole Milk",
    "Brown Eggs",
    "White Eggs",
    "Fresh Bananas",
    "Organic Bananas"
]

all_products = electronics + fashion + groceries

def generate_products(count=500):
    products = []
    for i in range(count):
        product_name = random.choice(all_products)
        products.append((i + 1, product_name))
    return products

if __name__ == "__main__":
    products = generate_products()

    with open("products.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["product_id", "product_name"])
        writer.writerows(products)

    print("✅ products.csv created with 500 products")
