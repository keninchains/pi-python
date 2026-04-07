from random import random
from math import sqrt

N = 100000000
RADIUS = 1.0

def inside_or_outside(x, y):
    distance = sqrt(x * x + y * y)
    return distance <= RADIUS

def main():
    times_inside = 0
    times_outside = 0

    for i in range(0, N):
        x_i = random()
        y_i = random()
        
        inside = inside_or_outside(x_i, y_i)

        if inside:
            times_inside += 1
        else:
            times_outside += 1
    
    assert(N == (times_inside + times_outside))

    print(f"total: {N} | inside: {times_inside} | outside: {times_outside}")

if __name__ == "__main__":
    main()