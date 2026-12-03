import csv
import datetime


def read_dictionary(filename, key_column_index):
    dictionary = {}
    with open(filename, "rt") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)
        for row in reader:
            key = row[key_column_index]
            dictionary[key] = row
    return dictionary


def main():
    try:
        products_dict = read_dictionary("products.csv", 0)
        print("Super Supermarket Receipt")

        with open("request.csv", "rt") as csv_file:
            reader = csv.reader(csv_file)
            next(reader)
            quantity_products = 0
            subtotal = 0.0

            for row in reader:
                product_number = row[0]
                quantity = int(row[1])

                product_info = products_dict[product_number]
                product_name = product_info[1]
                product_price = float(product_info[2])
                total_price = product_price * quantity

                print(f"{product_name}: {quantity} for ${product_price:.2f} each, Total: ${total_price:.2f}")
                quantity_products += quantity
                subtotal += total_price

        sales_tax = subtotal * 0.06
        total = subtotal + sales_tax

        print(f"Number of items: {quantity_products}")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Sales Tax: ${sales_tax:.2f}")
        print(f"Total: ${total:.2f}")

        date = datetime.datetime.now()
        print(f"Thanks for shopping with us! {date:%c}")

    except FileNotFoundError as file_error:
        print("Error: missing file")
        print(file_error)
    except PermissionError as perm_error:
        print("Error: permission denied")
        print(perm_error)
    except KeyError as key_error:
        print("Error: unknown product ID in the request.csv file")
        print(key_error)


if __name__ == "__main__":
    main()
