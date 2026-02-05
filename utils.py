def input_float(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Enter a valid number!")
