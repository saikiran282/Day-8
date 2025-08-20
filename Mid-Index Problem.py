n = int(input())
li= list(map(int, input().split()))
pos = []
for i in range(n):
    if li[i] >= 0:
        pos.append(li[i])
length = len(pos)
if length % 2 == 0:
    mid = (length // 2) - 1
else:
    mid= length // 2
print(pos[mid])
