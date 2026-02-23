lst = input().split()
n = int(input())

def limited_cycle(lst, times):
    for _ in range(times):
        for item in lst:
            yield item

for item in limited_cycle(lst, n):
    print(item, end=" ")
