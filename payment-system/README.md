# Sistema de Pagamento de uma Loja — POO + Design Pattern Strategy

## Problema

Uma loja aceita várias formas de pagamento, e cada uma tem uma regra diferente:

| Forma de pagamento | Classe | Regra |
|---|---|---|
| Pix | `PixPayment` | 5% de desconto |
| Cartão de crédito | `CreditCardPayment` | até 3x sem juros; acima de 3x, 10% de juros |
| Boleto | `BankSlipPayment` | taxa fixa de R$ 3,50 |

Sem POO, isso vira uma sequência de `if/elif` dentro do pedido. Para adicionar uma nova forma de pagamento (por exemplo, débito), seria preciso mexer no código que já funciona.

## Solução

Cada forma de pagamento virou **uma classe própria**, e todas seguem o mesmo "contrato" (`PaymentStrategy`). O pedido (`Order`) não sabe qual é a regra: ele só chama `calculate_total()` na forma de pagamento escolhida.

## Design Pattern: Strategy

O **Strategy** separa uma regra que pode variar em classes intercambiáveis.

| Papel no Strategy | Classe no código |
|---|---|
| Strategy (interface) | `PaymentStrategy` |
| Concrete Strategies | `PixPayment`, `CreditCardPayment`, `BankSlipPayment` |
| Context (quem usa a estratégia) | `Order` |

Para criar uma nova forma de pagamento, basta criar uma nova classe que herda de `PaymentStrategy`. O `Order` não muda.

## Diagrama de Classes

```mermaid
classDiagram
    class PaymentStrategy {
        <<abstract>>
        +calculate_total(amount) float
        +description() str
    }
    class PixPayment {
        +calculate_total(amount) float
        +description() str
    }
    class CreditCardPayment {
        -installments: int
        +calculate_total(amount) float
        +description() str
    }
    class BankSlipPayment {
        +FEE: float
        +calculate_total(amount) float
        +description() str
    }
    class Product {
        -name: str
        -price: float
        +name() str
        +price() float
    }
    class Order {
        -customer: str
        -products: list
        -payment: PaymentStrategy
        +add_product(product)
        +subtotal() float
        +set_payment(payment)
        +checkout()
    }

    PaymentStrategy <|-- PixPayment
    PaymentStrategy <|-- CreditCardPayment
    PaymentStrategy <|-- BankSlipPayment
    Order o-- Product : tem vários
    Order --> PaymentStrategy : usa
```

## Pilares de POO usados

- **Abstração:** `PaymentStrategy` é uma classe abstrata (`ABC`) que define só o que toda forma de pagamento precisa ter.
- **Herança:** `PixPayment`, `CreditCardPayment` e `BankSlipPayment` herdam de `PaymentStrategy`.
- **Polimorfismo:** o `Order` chama `calculate_total()`, e cada classe responde do seu jeito.
- **Encapsulamento:** os atributos são privados (`__name`, `__price`, `__installments`...). Em `Product`, eles são lidos por `@property`, o jeito padrão do Python.

## Como executar

```bash
cd payment-system
python store.py
```

Saída: o mesmo pedido de R$ 200,00 calculado com as três formas de pagamento (Pix R$ 190,00, cartão em 6x R$ 220,00, boleto R$ 203,50).
