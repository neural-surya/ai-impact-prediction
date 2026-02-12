"""
Payment API Service
@components: PaymentAPI

Handles payment processing - CRITICAL COMPONENT
Integrates with payment providers (Stripe, PayPal)
"""

from typing import Dict


class PaymentAPI:
    """
    Payment processing API

    This is a demo/example component.
    The actual implementation doesn't matter - only the @component:annotation matters.
    """

    def __init__(self):
        self.orders = {}  # In-memory storage for demo

    def process_payment(self, user_id: str, payment_method: str, payment_details: Dict) -> Dict:
        """
        Process payment for user's cart

        In real implementation, this would:
        - Validate cart via CartAPI
        - Process payment with Stripe/PayPal
        - Create order record
        - Clear cart
        - Send confirmation email
        """

        # Mock payment processing
        order_id = f"order_{len(self.orders) + 1}"

        self.orders[order_id] = {
            'id': order_id,
            'user_id': user_id,
            'status': 'paid',
            'payment_method': payment_method,
            'amount': 100.00  # Mock amount
        }

        return {
            'success': True,
            'order_id': order_id,
            'charge_id': 'ch_mock_123',
            'amount': 100.00
        }

    def refund_payment(self, order_id: str) -> Dict:
        """Process refund for an order"""

        if order_id not in self.orders:
            return {'success': False, 'error': 'Order not found'}

        self.orders[order_id]['status'] = 'refunded'

        return {
            'success': True,
            'refund_id': 're_mock_123'
        }

    def get_order(self, order_id: str) -> Dict:
        """Get order details"""

        return self.orders.get(order_id, None)