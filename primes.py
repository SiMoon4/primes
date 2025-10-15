def nth_smallest_prime_divisor(num, index):
    try:
        n = 2
        prime_list = []
        is_on = True
        while is_on == True:
            if num % n == 0:
                prime_list.append(n)
                num = int(num / n)
                if num == 1:
                    is_on = False
            else:
                n += 1

        if index < 1:
            return None
        return prime_list[index - 1]
    except IndexError:
        return None

a = int(input("Number: "))
b = int(input("Which prime devisor: "))

primes = nth_smallest_prime_divisor(a,b)
print(primes)
