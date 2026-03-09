#CÂU 2


print("IN SỐ LẺ")
for i in range(111, 16, -1):
            if i % 2 != 0:
                print(i, end="  ")


print("n\nIN SỐ NGUYÊN TỐ")
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

so_nguyen_to = []
for num in range(17, 112):
        if la_so_nguyen_to(num):
            so_nguyen_to.append(num)
        print(so_nguyen_to)


