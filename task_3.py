class EvenNumError(Exception):
    def __init__(self, num):
        self.num = num
        super().__init__(f"Получено четное число = {num}")

class NegativeNumError(Exception):
    def __init__(self, num):
        self.num = num
        super().__init__(f"Полученое отрицательное число = {num}")


nums = [1, 3, 5, 7, -2]

try:
    for n in nums:
        if n < 0:
            raise NegativeNumError(n)
        if n % 2 == 0:
            raise EvenNumError(n)
    
    print("Сумма чисел", sum(nums))

except (EvenNumError, NegativeNumError) as err:
    print("Ошибка:", err)
