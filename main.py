import time


# замеряем время с помощью декоратора
def execution_time_logger(func):


    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        print(f"[{func.__name__}] выполнена за {execution_time:.6f} сек")
        return result

    return wrapper


# итеративная
@execution_time_logger
def fib_iterative(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# рекурсия
def _fib_recursive_logic(n):
    if n <= 1:
        return n
    return _fib_recursive_logic(n - 1) + _fib_recursive_logic(n - 2)


@execution_time_logger
def fib_recursive_wrapper(n):
    return _fib_recursive_logic(n)


# рекурсивная функция подсчета суммы
def deep_sum_list(data):
    total = 0
    for element in data:
        if isinstance(element, list):
            # Если элемент список то снова вызываем функцию
            total += deep_sum_list(element)
        elif isinstance(element, (int, float)):
            # если элемент число то прибавляем
            total += element
    return total


# запускаем
if __name__ == "__main__":
    print("числа фибоначчи")

    # итеративный
    print(f"Итеративный метод для N=50")
    result_iter = fib_iterative(50)
    print(f"Результат: {result_iter}")

    # рекурсия
    print(f"Запуск рекурсивного метода для N=30")
    result_rec = fib_recursive_wrapper(30)
    print(f"Результат (Rec): {result_rec}")

    print("Сумма вложенных списков")
    my_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
    print(f"Исходный список: {my_list}")

    list_sum = deep_sum_list(my_list)
    print(f"Сумма всех элементов: {list_sum}")

