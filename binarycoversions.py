num = int(input("Enter a decimal number: "))
bits = []
while num > 0:
    bits.append(str(num % 2))
    num //= 2
    binary = ""
    for i in range(len(bits) - 1, -1, -1):
        binary += bits[i]
        print("Binary:", binary)