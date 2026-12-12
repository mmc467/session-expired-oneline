import os

LINE = "Your session expired at checkout, taking your cart, your coupon, and your will to live with it. Please log in again — the coupon, naturally, has also expired."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
