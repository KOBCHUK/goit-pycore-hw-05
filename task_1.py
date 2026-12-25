def caching_fibonacci():
    # Створюємо порожній словник для зберігання вже обчислених значень - кеш
    cache = {}

    def fibonacci(n):
        # Базові випадки рекурсії
        if n <= 0:
            return 0
        if n == 1:
            return 1
        # Якщо значення вже є в кеші — одразу повертаємо його
        if n in cache:
            return cache[n]

        # Якщо в кеші немає — обчислюємо рекурсивно і зберігаємо в словник
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повертаємо саму функцію, щоб її можна було викликати пізніше
    return fibonacci



fib = caching_fibonacci()

print(fib(10))
print(fib(15))
