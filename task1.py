import statistics

class AdvancedCalculator:
    def __init__(self, precision=2):
        self.precision = precision

    def calculate(self, operation, *args, **kwargs):
        # Валідація вхідних даних (окрім операції power, де base/exponent окремо)
        if operation != "power":
            self.validate_numbers(*args)

        if operation == "add":
            result = self._add_numbers(*args)
        elif operation == "multiply":
            result = self._multiply_numbers(*args)
        elif operation == "power":
            result = self._power_operation(*args, **kwargs)
        elif operation == "statistics":
            result = self._statistics(*args, **kwargs)
        else:
            raise ValueError(f"Unknown operation: {operation}")

        return self.format_result(result)

    def _add_numbers(self, *numbers):
        return sum(numbers)

    def _multiply_numbers(self, *numbers):
        res = 1
        for n in numbers:
            res *= n
        return res

    def _power_operation(self, base, exponent=2):
        return base ** exponent

    def _statistics(self, *numbers, operation="mean"):
        if not numbers:
            return 0
        if operation == "mean":
            return statistics.mean(numbers)
        elif operation == "median":
            return statistics.median(numbers)
        return 0

    @staticmethod
    def validate_numbers(*args):
        for arg in args:
            if not isinstance(arg, (int, float)):
                raise TypeError(f"Аргумент {arg} не є числом")

    def format_result(self, result):
        return round(result, self.precision)

# Тестування
calc = AdvancedCalculator(precision=3)
print(f"Додавання: {calc.calculate('add', 1, 2, 3, 4, 5)}")
print(f"Множення: {calc.calculate('multiply', 2, 3, 4)}")
print(f"Степінь: {calc.calculate('power', 2, exponent=3)}")
print(f"Статистика (медіана): {calc.calculate('statistics', 1, 2, 3, 4, 5, operation='median')}")