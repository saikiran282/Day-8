string = int(input())
for _ in range(string):
    sen = input()
    count = 0
    for check in sen:
        if check.isupper():
            count += 1
    print(count)





