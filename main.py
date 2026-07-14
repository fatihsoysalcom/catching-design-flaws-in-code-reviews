from abc import ABC, abstractmethod

# --- Scenario 1: Design Flaw (Harder to catch in bug-focused review) ---

class Order:
    def __init__(self, order_id, order_type, amount):
        self.order_id = order_id
        self.order_type = order_type # e.g., "standard", "premium", "international"
        self.amount = amount

def process_order_v1(order: Order):
    """
    Processes an order. This design works for current types but has a design flaw
    regarding extensibility (violates Open/Closed Principle).
    A bug-focused review might pass this, as it works correctly for existing types.
    A design-focused review would flag it for maintainability/scalability.
    """
    print(f"Processing order {order.order_id} (Type: {order.order_type}, Amount: ${order.amount:.2f})")
    if order.order_type == "standard":
        # Standard processing logic
        shipping_cost = 5.00
        discount = 0.0
        print(f"  -> Standard order: No special discounts.")
    elif order.order_type == "premium":
        # Premium processing logic
        shipping_cost = 0.00
        discount = order.amount * 0.10
        print(f"  -> Premium order: Free shipping, 10% discount.")
    elif order.order_type == "international":
        # International processing logic
        shipping_cost = 25.00
        discount = 0.0
        print(f"  -> International order: Higher shipping, no discount.")
    else:
        print(f"  -> WARNING: Unknown order type '{order.order_type}'. Defaulting to standard.")
        shipping_cost = 5.00
        discount = 0.0

    final_amount = order.amount - discount + shipping_cost
    print(f"  -> Calculated: Discount=${discount:.2f}, Shipping=${shipping_cost:.2f}, Final=${final_amount:.2f}\n")

# --- Scenario 2: Improved Design (After a design-focused review) ---

class OrderProcessor(ABC):
    """Abstract base class for order processing."""
    @abstractmethod
    def process(self, order: Order):
        pass

class StandardOrderProcessor(OrderProcessor):
    def process(self, order: Order):
        shipping_cost = 5.00
        discount = 0.0
        print(f"  -> Standard order: No special discounts.")
        return shipping_cost, discount

class PremiumOrderProcessor(OrderProcessor):
    def process(self, order: Order):
        shipping_cost = 0.00
        discount = order.amount * 0.10
        print(f"  -> Premium order: Free shipping, 10% discount.")
        return shipping_cost, discount

class InternationalOrderProcessor(OrderProcessor):
    def process(self, order: Order):
        shipping_cost = 25.00
        discount = 0.0
        print(f"  -> International order: Higher shipping, no discount.")
        return shipping_cost, discount

# A factory to get the correct processor
class OrderProcessorFactory:
    _processors = {
        "standard": StandardOrderProcessor(),
        "premium": PremiumOrderProcessor(),
        "international": InternationalOrderProcessor(),
    }

    @classmethod
    def get_processor(cls, order_type: str) -> OrderProcessor:
        return cls._processors.get(order_type, StandardOrderProcessor()) # Default to standard

def process_order_v2(order: Order):
    """
    Processes an order using a design that adheres to the Open/Closed Principle.
    Adding new order types requires adding new classes, not modifying this function.
    This design is more robust and maintainable, a key outcome of design-focused reviews.
    """
    print(f"Processing order {order.order_id} (Type: {order.order_type}, Amount: ${order.amount:.2f})")
    processor = OrderProcessorFactory.get_processor(order.order_type)
    shipping_cost, discount = processor.process(order)

    final_amount = order.amount - discount + shipping_cost
    print(f"  -> Calculated: Discount=${discount:.2f}, Shipping=${shipping_cost:.2f}, Final=${final_amount:.2f}\n")


if __name__ == "__main__":
    orders_to_process = [
        Order("ORD001", "standard", 100.00),
        Order("ORD002", "premium", 250.00),
        Order("ORD003", "international", 150.00),
        Order("ORD004", "unknown", 50.00) # Will default to standard in both cases
    ]

    print("--- Using Design V1 (with potential design flaw) ---")
    for order in orders_to_process:
        process_order_v1(order)

    print("\n--- Using Design V2 (improved after design review) ---")
    for order in orders_to_process:
        process_order_v2(order)

    print("\n--- Demonstrating extensibility: Adding a 'Wholesale' order type ---")
    print("In V1, you'd modify 'process_order_v1' directly (violating OCP).")
    print("In V2, you just add a new class and register it (adhering to OCP).")

    # To add a new type in V2:
    class WholesaleOrderProcessor(OrderProcessor):
        def process(self, order: Order):
            shipping_cost = 50.00 # Bulk shipping
            discount = order.amount * 0.25 # Large discount
            print(f"  -> Wholesale order: Bulk shipping, 25% discount.")
            return shipping_cost, discount

    OrderProcessorFactory._processors["wholesale"] = WholesaleOrderProcessor()
    new_wholesale_order = Order("ORD005", "wholesale", 1000.00)

    print("\nProcessing new 'Wholesale' order with Design V2:")
    process_order_v2(new_wholesale_order)
