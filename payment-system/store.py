from abc import ABC, abstractmethod


# =====================================================================
# DESIGN PATTERN: STRATEGY
#
# Problem: each payment method has a different rule to calculate the total.
# Solution: each rule becomes a separate class (a "strategy"), and the
# Order uses the chosen strategy without any if/elif.
# =====================================================================

# --- Strategy (interface): the contract every payment method follows
class PaymentStrategy(ABC):

    @abstractmethod
    def calculate_total(self, amount: float) -> float:
        pass

    @abstractmethod
    def description(self) -> str:
        pass


# --- Concrete strategies: each one implements its own rule
class PixPayment(PaymentStrategy):

    def calculate_total(self, amount: float) -> float:
        return amount * 0.95  # 5% discount

    def description(self) -> str:
        return "Pix (5% discount)"


class CreditCardPayment(PaymentStrategy):

    def __init__(self, installments: int):
        self.__installments = installments

    def calculate_total(self, amount: float) -> float:
        if self.__installments <= 3:
            return amount  # up to 3 installments: no interest
        return amount * 1.10  # more than 3 installments: 10% interest

    def description(self) -> str:
        return f"Credit card ({self.__installments} installments)"


class BankSlipPayment(PaymentStrategy):

    FEE = 3.50

    def calculate_total(self, amount: float) -> float:
        return amount + self.FEE  # fixed fee

    def description(self) -> str:
        return f"Bank slip (R$ {self.FEE:.2f} fee)"


# =====================================================================
# System classes
# =====================================================================

class Product:

    def __init__(self, name: str, price: float):
        self.__name = name
        self.__price = price

    @property
    def name(self) -> str:
        return self.__name

    @property
    def price(self) -> float:
        return self.__price


# --- Context: the Order USES a payment strategy
class Order:

    def __init__(self, customer: str):
        self.__customer = customer
        self.__products = []
        self.__payment = None

    def add_product(self, product: Product):
        self.__products.append(product)

    def subtotal(self) -> float:
        return sum(product.price for product in self.__products)

    def set_payment(self, payment: PaymentStrategy):
        self.__payment = payment  # swaps the strategy

    def checkout(self):
        total = self.__payment.calculate_total(self.subtotal())  # uses the strategy
        print(f"Customer: {self.__customer}")
        for product in self.__products:
            print(f"  - {product.name}: R$ {product.price:.2f}")
        print(f"Subtotal: R$ {self.subtotal():.2f}")
        print(f"Payment: {self.__payment.description()}")
        print(f"Total: R$ {total:.2f}")
        print("-" * 30)


# =====================================================================
# Running the example
# =====================================================================
if __name__ == "__main__":
    order = Order("Davi")
    order.add_product(Product("Keyboard", 150.00))
    order.add_product(Product("Mouse", 50.00))

    # The same order with different strategies
    order.set_payment(PixPayment())
    order.checkout()

    order.set_payment(CreditCardPayment(6))
    order.checkout()

    order.set_payment(BankSlipPayment())
    order.checkout()
