n = int(input())
a = input().split()
cnt = 0
for i in range(n):
    x = int(a[i])
    c = 0
    while x%2 == 0:
        x = x//2
        c += 1
    if i == 0 or c < cnt:
        cnt = c
print(cnt)