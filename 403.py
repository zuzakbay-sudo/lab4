n = int(input())

def my_generator(n):
    for i in range(0, n + 1):
        if i % 3 == 0 and i % 4 == 0:
            yield i

for number in my_generator(n):
    print(number, end=" ")
