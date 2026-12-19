class CircuitBreaker:
    def __init__(self, breaker_id, rated_current, operating_current):
        self.breaker_id = breaker_id
        self.rated_current = rated_current
        self.operating_current = operating_current

    def check_limit(self):
        if self.operating_current <= self.rated_current:
            return "Operating within rated current limit"
        else:
            return "Operating above rated current limit"


breaker_id = input("Enter breaker ID: ")
rated_current = float(input("Enter rated current (A): "))
operating_current = float(input("Enter operating current (A): "))

breaker = CircuitBreaker(breaker_id, rated_current, operating_current)

print("Breaker ID:", breaker.breaker_id)
print(breaker.check_limit())
