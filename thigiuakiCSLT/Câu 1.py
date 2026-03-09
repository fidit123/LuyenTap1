#CÂU1

#TÌM MAX MIN 3 SỐ

a = float(input("Nhập hệ số a: "))
b = float(input("Nhập hệ số b: "))
c = float(input("Nhập hệ số c: "))

print("\nBa số đã nhập:", a, b, c)

max_value = max(a, b, c)
min_value = min(a, b, c)

print("Số lớn nhất:", max_value)
print("Số nhỏ nhất :", min_value)

 #GIẢI PHƯƠNG TRÌNH

if a == 0:
        print("Đây không phải phương trình bậc hai!")
        if b != 0:
            x = -c / b
            print("Phương trình bậc nhất: x =", round(x, 4))
        else:
            if c == 0:
                print("Phương trình có vô số nghiệm.")
            else:
                print("Phương trình vô nghiệm.")
else:

        delta = b ** 2 - 4 * a * c

        print("Delta =", delta)

        if delta > 0:
            print("Phương trình có hai nghiệm phân biệt:")
            x1 = (-b + delta ** 0.5) / (2 * a)
            x2 = (-b - delta ** 0.5) / (2 * a)
            print("x1 =", round(x1, 4))
            print("x2 =", round(x2, 4))

        elif delta == 0:
            print("Phương trình có nghiệm kép:")
            x = -b / (2 * a)
            print("x =", round(x, 4))

        else:
            print("Phương trình vô nghiệm thực (delta < 0)")











