top = input()
sides = input()
n = int(input())

# numéro du gobelet (base 1) où se trouve la balle
ball = sides.index("o") // 4 + 1

for _ in range(n):
    a, b = map(int, input().split())
    if ball == a:
        ball = b
    elif ball == b:
        ball = a

# reconstruit la ligne des côtés : on efface l'ancienne balle, on place la nouvelle
chars = list(sides.replace("o", " "))
chars[4 * (ball - 1) + 1] = "o"

print(top)
print("".join(chars))