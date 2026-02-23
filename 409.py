n = int(input())

def powers_of_two(limit):
    value = 1
    while value <= 2 ** limit:
        yield value
        value *= 2

print(" ".join(str(x) for x in powers_of_two(n)))
