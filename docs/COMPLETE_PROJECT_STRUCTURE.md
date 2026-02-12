# Complete Project Directory Structure

## 📁 Full Directory Layout

```
your-ecommerce-project/
│
├── 📂 src/                                    # Your application source code
│   ├── 📂 ui/                                 # UI components
│   │   ├── search_button.py                   # @component: SearchButton_UI
│   │   ├── product_list.py                    # @component: ProductList_UI
│   │   ├── cart_page.py                       # @component: CartPage_UI
│   │   ├── cart_count.py                      # @component: CartCount_UI
│   │   ├── checkout_button.py                 # @component: CheckoutButton_UI
│   │   ├── payment_form.py                    # @component: PaymentForm_UI
│   │   └── order_confirmation.py              # @component: OrderConfirmation_UI
│   │
│   └── 📂 api/                                # API services
│       ├── search_api.py                      # @component: SearchAPI
│       ├── cart_api.py                        # @component: CartAPI
│       ├── checkout_api.py                    # @component: CheckoutAPI
│       ├── payment_api.py                     # @component: PaymentAPI
│       ├── inventory_api.py                   # @component: InventoryAPI
│       └── email_notification_api.py          # @component: EmailNotificationAPI
│
├── 📂 tests/                                  # Test files
│   ├── test_search.py                         # @tests: SearchAPI, SearchButton_UI
│   ├── test_cart_api.py                       # @tests: CartAPI, CartPage_UI, CartCount_UI
│   ├── test_checkout.py                       # @tests: CheckoutAPI, CheckoutButton_UI
│   ├── test_payment_api.py                    # @tests: PaymentAPI, PaymentForm_UI
│   │
│   └── 📂 integration/                        # Integration tests
│       ├── test_cart_to_checkout.py           # @tests: CartAPI, CheckoutAPI
│       └── test_end_to_end.py                 # @tests: SearchAPI, CartAPI, PaymentAPI
│
├── 📂 .github/                                # GitHub configuration
│   └── 📂 workflows/
│       └── impact-prediction.yml              # GitHub Actions workflow
│
├── 📂 config/                                 # Configuration files
│   ├── deployment_windows.json                # Deployment time restrictions
│   └── failures.json                          # Recent failure tracking
│
├── 📂 ai-impact-prediction/                   # AI system (core)
│   ├── ecommerce_impact_prediction.py         # ML model & dependency graph
│   ├── github_integration.py                  # Main integration script
│   ├── intelligent_test_runner.py             # Smart test execution
│   └── requirements.txt                       # Python dependencies
│
├── 📂 docs/                                   # Documentation
│   ├── START_HERE.md
│   ├── GITHUB_INTEGRATION_GUIDE.md
│   ├── INTELLIGENT_GATING_GUIDE.md
│   ├── QUICK_REFERENCE.md
│   └── CONFUSION_MATRIX_EXPLAINED.md
│
├── .gitignore                                 # Git ignore file
├── README.md                                  # Project README
└── setup.py                                   # Optional: package setup
```

---

## 📝 Minimal Required Structure (Start Here)

If you're starting fresh, you need AT MINIMUM:

```
my-project/
├── src/
│   ├── api/
│   │   └── cart_api.py                        # At least 1 annotated file
│   └── ui/
│       └── search_button.py                   # At least 1 annotated file
│
├── tests/
│   └── test_cart_api.py                       # At least 1 test file
│
├── .github/
│   └── workflows/
│       └── impact-prediction.yml              # GitHub Actions workflow
│
├── ecommerce_impact_prediction.py             # ML model
├── github_integration.py                      # Main script
├── intelligent_test_runner.py                 # Test runner (NEW!)
├── deployment_windows.json                    # Config
├── failures.json                              # Failure log
└── requirements.txt                           # Dependencies
```

---

## 📋 File-by-File Checklist

### ✅ Core AI System Files (Required)

- [ ] `ecommerce_impact_prediction.py` - ML model, dependency graph
- [ ] `github_integration.py` - Git commit analyzer, context gathering
- [ ] `intelligent_test_runner.py` - Smart test execution (NEW!)
- [ ] `requirements.txt` - Python dependencies

### ✅ Configuration Files (Required)

- [ ] `deployment_windows.json` - When deployments are allowed
- [ ] `failures.json` - Recent component failures
- [ ] `.github/workflows/impact-prediction.yml` - GitHub Actions workflow

### ✅ Your Application Code (You create these)

- [ ] At least 1 file in `src/` with `@component:` annotation
- [ ] At least 1 file in `tests/` with `@tests:` annotation

### ✅ Documentation (Helpful)

- [ ] `START_HERE.md` - Getting started guide
- [ ] `GITHUB_INTEGRATION_GUIDE.md` - Full setup instructions
- [ ] `INTELLIGENT_GATING_GUIDE.md` - Test gating explanation
- [ ] `README.md` - Project overview

---

## 🎯 Quick Setup Commands

### Option 1: Use the Sample Repo (Easiest)

```bash
# 1. Extract the zip file you downloaded
unzip github-integration-complete.zip -d my-project
cd my-project

# 2. You already have everything! The sample-ecommerce-repo folder
#    contains a complete working example

# 3. Move sample repo contents up one level (optional)
mv sample-ecommerce-repo/* .
mv sample-ecommerce-repo/.github .

# 4. Initialize git
git init
git add .
git commit -m "Initial commit"

# 5. Test it
python run_demo.py
```

### Option 2: Create From Scratch

```bash
# 1. Create directory structure
mkdir -p my-project/{src/{api,ui},tests,.github/workflows,docs}
cd my-project

# 2. Copy the AI system files from the zip
cp /path/to/extracted/ecommerce_impact_prediction.py .
cp /path/to/extracted/github_integration.py .
cp /path/to/extracted/intelligent_test_runner.py .
cp /path/to/extracted/requirements.txt .
cp /path/to/extracted/.github/workflows/impact-prediction.yml .github/workflows/
cp /path/to/extracted/deployment_windows.json .
cp /path/to/extracted/failures.json .

# 3. Create your first annotated source file
cat > src/api/cart_api.py << 'EOF'
"""
Shopping Cart API
@component: CartAPI

Handles cart operations
"""

class CartAPI:
    def add_to_cart(self, user_id, product_id):
        pass
EOF

# 4. Create your first test file
cat > tests/test_cart_api.py << 'EOF'
"""
Cart API Tests
@tests: CartAPI

Tests for cart functionality
"""

import unittest

class TestCartAPI(unittest.TestCase):
    def test_add_to_cart(self):
        self.assertTrue(True)
EOF

# 5. Install dependencies
pip install -r requirements.txt

# 6. Initialize git
git init
git add .
git commit -m "Initial commit"

# 7. Test locally
python github_integration.py --commit HEAD --repo .
```

---

## 📦 What Each Directory Contains

### `src/` - Your Application Code

**Purpose:** Your actual application source code

**Requirements:**
- Files must have `@component: ComponentName` annotation
- Can be organized however you want (ui/, api/, services/, etc.)

**Example:**
```python
# src/api/cart_api.py
"""
@component: CartAPI
"""

class CartAPI:
    def add_to_cart(self, user_id, product_id):
        # Your implementation
        pass
```

### `tests/` - Your Test Files

**Purpose:** Test files that validate your components

**Requirements:**
- Files must have `@tests: Component1, Component2` annotation
- Tests should actually run with pytest

**Example:**
```python
# tests/test_cart_api.py
"""
@tests: CartAPI, CartPage_UI

Tests for cart functionality
"""

import unittest
from src.api.cart_api import CartAPI

class TestCartAPI(unittest.TestCase):
    def test_add_to_cart(self):
        cart = CartAPI()
        result = cart.add_to_cart("user123", "prod456")
        self.assertTrue(result['success'])
```

### `.github/workflows/` - CI/CD Configuration

**Purpose:** GitHub Actions workflow that runs on every commit

**File:** `impact-prediction.yml`

**What it does:**
- Triggered on push or PR
- Checks out your code
- Runs `github_integration.py`
- Posts results to PR
- Sets commit status

### `config/` or root - Configuration Files

**`deployment_windows.json`** - When deployments are allowed
```json
{
  "restricted_windows": [
    {
      "name": "Peak Hours",
      "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "hours": [9, 17]
    }
  ]
}
```

**`failures.json`** - Recent component failures
```json
[
  {
    "component": "PaymentAPI",
    "timestamp": 1707609600,
    "error": "Timeout error"
  }
]
```

### Root - AI System Files

**`ecommerce_impact_prediction.py`** - The ML model
- Defines dependency graph
- Trains prediction model
- Predicts cascade risk

**`github_integration.py`** - Main orchestration
- Analyzes Git commits
- Extracts component annotations
- Gathers real-time context
- Runs predictions
- Posts to GitHub

**`intelligent_test_runner.py`** - Smart test execution (NEW!)
- Finds tests for affected components
- Runs targeted tests
- Makes evidence-based decisions

**`requirements.txt`** - Python dependencies
```
networkx==3.2.1
matplotlib==3.8.2
pandas==2.1.4
numpy==1.26.3
scikit-learn==1.4.0
seaborn==0.13.1
requests==2.31.0
pytest==7.4.3
pytest-json-report==1.5.0
```

---

## 🎓 For Your Bootcamp Students

Give them this exact structure:

```
bootcamp-project/
├── src/
│   ├── api/
│   │   └── example_api.py              # They fill this in
│   └── ui/
│       └── example_ui.py               # They fill this in
│
├── tests/
│   └── test_example.py                 # They write tests
│
├── ecommerce_impact_prediction.py      # You provide
├── github_integration.py               # You provide
├── intelligent_test_runner.py          # You provide
├── deployment_windows.json             # You provide
├── failures.json                       # You provide
├── requirements.txt                    # You provide
└── .github/
    └── workflows/
        └── impact-prediction.yml       # You provide

Student Exercise:
1. Add @component:annotations to src/ files
2. Add @tests: annotations to test files
3. Make a commit
4. Run: python github_integration.py --commit HEAD
5. See the risk prediction!
```

---

## 🚀 Ready-to-Use Package

I'll create a new updated zip with the intelligent test runner included:
