"""
Shopping Cart API
@components: CartAPI

Handles all shopping cart operations: add, remove, update quantity
Critical component - affects checkout, payment, and order confirmation
"""

from typing import Dict, List


class CartAPI:
    """
    Shopping cart API

    This is a demo/example component.
    The actual implementation doesn't matter - only the @component:annotation matters
    for the impact prediction system.
    """

    def __init__(self):
        self.carts = {}  # In-memory storage for demo

    def add_to_cart(self, user_id: str, product_id: str, quantity: int = 1) -> Dict:
        """Add item to user's cart"""

        if user_id not in self.carts:
            self.carts[user_id] = {'items': []}

        # Check if item already in cart
        cart = self.carts[user_id]
        existing_item = next(
            (item for item in cart['items'] if item['product_id'] == product_id),
            None
        )

        if existing_item:
            existing_item['quantity'] += quantity
        else:
            cart['items'].append({
                'product_id': product_id,
                'quantity': quantity
            })

        return {
            'success': True,
            'cart': cart,
            'total_items': sum(item['quantity'] for item in cart['items'])
        }

    def remove_from_cart(self, user_id: str, product_id: str) -> Dict:
        """Remove item from cart"""

        if user_id not in self.carts:
            return {'success': False, 'error': 'Cart not found'}

        cart = self.carts[user_id]
        cart['items'] = [
            item for item in cart['items']
            if item['product_id'] != product_id
        ]

        return {'success': True, 'cart': cart}

    def get_cart(self, user_id: str) -> Dict:
        """Get current cart contents"""

        if user_id not in self.carts:
            return {'items': [], 'total': 0}

        cart = self.carts[user_id]
        # Calculate total (mock price)
        total = sum(item['quantity'] * 10.0 for item in cart['items'])
        cart['total'] = total

        return cart

    def validate_cart(self, user_id: str) -> Dict:
        """Validate cart before checkout"""

        cart = self.get_cart(user_id)

        # Mock validation - always passes in demo
        return {
            'valid': True,
            'errors': [],
            'cart': cart
        }

    def update_quantity(self, user_id: str, product_id: str, new_quantity: int) -> Dict:
        """Update quantity of item in cart"""

        if new_quantity <= 0:
            return self.remove_from_cart(user_id, product_id)

        if user_id not in self.carts:
            return {'success': False, 'error': 'Cart not found'}

        cart = self.carts[user_id]
        item = next(
            (item for item in cart['items'] if item['product_id'] == product_id),
            None
        )

        if not item:
            return {'success': False, 'error': 'Item not in cart'}

        item['quantity'] = new_quantity

        return {
            'success': True,
            'cart': cart,
            'total_items': sum(item['quantity'] for item in cart['items'])
        }# Updated validation logic
