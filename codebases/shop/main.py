from shop.orders import place


def run():
    return place("A-1", 42.0)


if __name__ == "__main__":
    print(run())
