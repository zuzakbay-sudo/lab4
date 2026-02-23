n = int(input())

def fibonacci(count):
    a, b = 0, 1
    for i in range(count):
        yield a
        a, b = b, a + b

if n > 0:
    print(",".join(str(num) for num in fibonacci(n)))
