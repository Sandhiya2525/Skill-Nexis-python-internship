def check_even_odd(number):
    if number % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")


def check_prime(number):
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


print("EVEN, ODD & PRIME NUMBER CHECKER")

num = int(input("Enter a number: "))

check_even_odd(num)

if check_prime(num):
    print("The number is Prime")
else:
    print("The number is Not Prime")
