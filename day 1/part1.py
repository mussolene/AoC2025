with open("day 1/input.txt", mode="r") as input:
    array = [row for row in input.read().split("\n")]

state = 50
print(f"Init State: {state}")
count = 0
for i in array:
    cur = int(i.replace(i[0], ""))
    if cur > 100:
        cur = cur % 100
    if i[0] == "R":
        state = cur + state - 100 if state + cur > 99 else state + cur
    if i[0] == "L":
        state = state - cur + 100 if state - cur < 0 else state - cur
    if state == 0:
        count += 1
print(f"Code count 1: {count}")


state = 50
print(f"Init State: {state}")
count = 0
for i in array:
    cur = int(i.replace(i[0], ""))
    if cur > 100:
        count += cur // 100
        cur = cur % 100

    if i[0] == "R":

        if state + cur > 100:
            count += 1

        state = cur + state - 100 if state + cur > 99 else state + cur
    if i[0] == "L":

        if not state == 0 and state - cur < 0:
            count += 1

        state = state - cur + 100 if state - cur < 0 else state - cur
    if state == 0:
        count += 1
print(f"Code count 2: {count}")
