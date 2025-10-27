from random import randint as r 

x = list(range(1, 10_000_000))
jump = 1
isk = r(1, 10_000_000)
print(isk)
index = 0
is_found = False
i = 0
n = len(x)


while jump < n and x[jump] <= isk:
        jump *= 2

left = jump // 2
right = min(jump, n - 1)
while left <= right:
        mid = left + (right - left) // 2
        if x[mid] == isk:
            index = mid
            is_found = True
            break
        elif x[mid] < isk:
            left = mid + 1
        else:
            right = mid - 1

if is_found is True:
    print(index)
else:
    print("Not found")