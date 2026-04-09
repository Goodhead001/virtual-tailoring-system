def suggest_size(chest, waist=None):
    sizes = {
        "S": {"chest": (80, 90)},
        "M": {"chest": (91, 100)},
        "L": {"chest": (101, 110)},
    }
    for size, meas in sizes.items():
        if meas["chest"][0] <= chest <= meas["chest"][1]:
            return size
    return "Custom"