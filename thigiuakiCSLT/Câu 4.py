

while True:
    try:
        n = int(input("Nhập số lượng phần tử N: "))
        if n > 0:
            break
        else:
            print("N phải là số nguyên dương! Vui lòng nhập lại.")
    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ!")


arr = []
print(f"\nNhập {n} phần tử của mảng:")
for i in range(n):
    while True:
        try:
            x = float(input(f"Phần tử thứ {i + 1}: "))
            arr.append(x)
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


print("\nMảng ban đầu:")
print(" ".join(f"{x:>8.2f}" for x in arr))
print("-" * 50)


for i in range(n - 1):

    max_idx = i
    for j in range(i + 1, n):
        if arr[j] > arr[max_idx]:
            max_idx = j


    if max_idx != i:
        arr[i], arr[max_idx] = arr[max_idx], arr[i]


        print(f"Bước {i + 1}: sau khi chọn và đổi chỗ với vị trí {max_idx}")
        print(" ".join(f"{x:>8.2f}" for x in arr))
        print("-" * 50)

print("\nMẢNG SAU KHI SẮP XẾP GIẢM DẦN:")
print(" ".join(f"{x:>8.2f}" for x in arr))
print("\nKết thúc chương trình.")