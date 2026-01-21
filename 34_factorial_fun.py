def factorial(n, total):
    if n == 0:
        print('N: ', total)
        return total
    
    sum = n * (n-1)
    total += sum
    n -= 1

    return factorial(n, total)

n = int(input('enter factorial number: '))
factorial(n, 0)