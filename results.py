from math import pi

RESULTS = [
    {
        "times": 10,
        "inside": 7,
        "outside": 3,
    },
    {
        "times": 100,
        "inside": 85,
        "outside": 15,
    },
    {
        "times": 1000,
        "inside": 791,
        "outside": 209,
    },
    {
        "times": 10000,
        "inside": 7871,
        "outside": 2129,
    },
    {
        "times": 100000,
        "inside": 78549,
        "outside": 21451,
    },
    {
        "times": 1000000,
        "inside": 784657,
        "outside": 215343,
    },
    {
        "times": 100000000,
        "inside": 78543387,
        "outside": 21456613,
    },
]

def main():
    print("      TIMES | PROBABILITY | PROBABILITY * 4 | ACCURACY")
    print("------------------------------------------------------")

    for result in RESULTS:
        inside = result["inside"]
        total = result["times"]

        probability = (inside / total)

        print(f"{total:11,} | {probability:.9f} | {(4 * probability):.9f}     |")

if __name__ == "__main__":
    main()