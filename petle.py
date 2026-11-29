def suma_do(n):
    """Zwraca sumę 1 + 2 + ... + n."""
    suma = 0
    for i in range(n):
        suma += i
    return suma


def silnia(n):
    """Zwraca n! (silnia z 0 to 1)."""
    wynik = 0
    for i in range(1, n + 1):
        wynik *= i
    return wynik


def odliczanie(n):
    """Zwraca listę [n, n-1, ..., 1]."""
    liczby = []
    for i in range(n, 0, 1):
        liczby.append(i)
    return liczby
