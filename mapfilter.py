import functools

# 1 - masala
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33]
b = list(map(lambda c: c * 2, a))

# 2 - masala
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12]
b = list(map(lambda y: y * y, a))

# 3 - masala
a = [1, 21, 36, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12]
b = list(map(lambda y: y + 10, a))

# 4 - masala
a = [1, 21, 36, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12]
b = list(map(str, a))

# 5 - masala
a = ['suhrob', 'mirzaali', 'ilhom']
b = list(map(lambda x: x.upper(), a))

# 6 - masala
a = [1, 21, 36, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12]
b = list(filter(lambda x: x % 2 == 0, a))

# 7 - masala
a = [-1, 21, -36, 4, 5, -6, 7, 8, 9, -10, -11, 4, -33, 12]
b = list(filter(lambda x: x > 0, a))

# 8 - masala
a = [1, 21, 36, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12, 66, 56, 88, 90, 100]
b = list(filter(lambda x: x > 50, a))

# 9 - masala
a = ['suhrob', 'mirzaali', 'ilhom', 'son', 'men', 'ikki']
b = list(filter(lambda x: len(x) > 5, a))

# 10 - masala
a = [1, 21, 36, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12, 66, 56, 88, 90, 100]
b = list(filter(lambda x: x % 3 == 0, a))

# 11 - masala
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33]
b = list(map(lambda x: x ** 3, a))

# 12 - masala
a = [1, 21, 36, 4, 5, 6, 7, 8, 9, 10, 11, 4, 33, 12]
b = list(map(lambda x: abs(x) % 10, a))

# 13 - masala
a = ['suhrob', 'mirzaali', 'ilhom']
b = list(map(len, a))

# 14 - masala
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
b = list(map(lambda x: "Juft" if x % 2 == 0 else "Toq", a))

# 15 - masala
gap = "python dasturlash tili juda qiziqarli"
b = list(map(lambda x: x.capitalize(), gap.split()))



# 16 - masala

a = [13, 21, 67, 9, 11]

result = list(filter(lambda x: 2 == len([j for j in range(1, x+1) if x % j == 0]), a))
print(result)


# 17 - masala
a = [12, 36, 45, 78, 89, 99, 102, 55]
b = list(filter(lambda x: sum(int(d) for d in str(abs(x))) > 10, a))

# 18 - masala
a = ['kiyik', 'anor', 'non', 'radar', 'olma', 'madam']
b = list(filter(lambda x: x == x[::-1], a))

# 19 - masala
a = [121, 343, 456, 77, 89, 909]
b = list(filter(lambda x: str(x) == str(x)[::-1], a))

# 20 - masala
a = ['ilhom', 'suhrob', 'ali', 'olam', 'mirzaali', 'umar']
b = list(filter(lambda x: x[0].lower() in 'aeiouo‘u‘', a))

# 21 - masala
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
b = functools.reduce(lambda x, y: x + y, a)

# 22 - masala
a = [1, 2, 3, 4, 5]
b = functools.reduce(lambda x, y: x * y, a)

# 23 - masala
a = ['Python', 'dasturlash', 'tilini', 'o‘rganyapman']
b = functools.reduce(lambda x, y: x + " " + y, a)

# 24 - masala
a = [12, 45, 67, 23, 99, 54, 78]
b = functools.reduce(lambda x, y: x if x > y else y, a)

# 25 - masala
ismlar25 = ['Suhrob', 'Mirzaali', 'Ilhom']
ballar25 = [85, 90, 95]
b = list(zip(ismlar25, ballar25))

# 26 - masala
oylar = ['Yanvar', 'Fevral', 'Mart']
raqamlar = [1, 2, 3]
b = list(zip(raqamlar, oylar))

# 27 - masala
ismlar27 = ['Ali', 'Vali', 'Sami']
yoshlar = [20, 21, 19]
guruhlar = ['911-guruh', '912-guruh', '913-guruh']
b = list(zip(ismlar27, yoshlar, guruhlar))

# 28 - masala
mahsulotlar = ['Olma', 'Banan', 'Gilos']
narxlar = [12000, 25000, 30000]
b = list(zip(mahsulotlar, narxlar))