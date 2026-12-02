rows = []
sold = {}
kinds = {}

try:
    with open("snacks.txt", "r") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line == "":
                continue

            fields = clean_line.split(",")
          
            try:
                name = fields[0].strip()
                snack = fields[1].strip()
                amount = int(fields[2].strip())
            except ValueError:
                continue

            rows.append((name, snack, amount))
            sold[name] = amount

            if snack not in kinds:
                kinds[snack] = []
            kinds[snack].append(name)

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds.get("chips", [])))

    with open("big.txt", "w") as file:
        for name, snack, amount in rows:
            if amount >= 3:
                file.write(name + "\n")

except FileNotFoundError:
    print("File not found.")
