"""
Search Button Component
@components: SearchButton_UI

This component handles the search functionality on the homepage
"""


class SearchButton:
    """
    Search button UI component - Demo implementation

    The actual implementation doesn't matter for the impact prediction system.
    Only the @component: annotation is used to identify this component.
    """

    def __init__(self, props=None):
        self.props = props or {}
        self.state = {
            'search_query': '',
            'is_loading': False,
            'results': []
        }

    def handle_input_change(self, event):
        """Handle search input changes"""
        self.state['search_query'] = event.get('value', '')

    def handle_search(self):
        """Trigger search when button is clicked"""
        if not self.state['search_query']:
            return

        self.state['is_loading'] = True

        # In real implementation, this would call SearchAPI
        # For demo, just mock it
        if self.props.get('on_search'):
            self.props['on_search'](self.state['search_query'])

    def render(self):
        """Render the search button component"""
        return {
            'type': 'div',
            'className': 'search-container',
            'children': [
                {
                    'type': 'input',
                    'props': {
                        'type': 'text',
                        'placeholder': 'Search products...',
                        'value': self.state['search_query'],
                        'disabled': self.state['is_loading']
                    }
                },
                {
                    'type': 'button',
                    'props': {
                        'onClick': self.handle_search,
                        'disabled': self.state['is_loading']
                    },
                    'children': 'Search' if not self.state['is_loading'] else 'Searching...'
                }
            ]
        }