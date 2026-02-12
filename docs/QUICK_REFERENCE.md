# Quick Reference: GitHub Integration

## 🚀 30-Second Setup

```bash
# 1. Run the demo
python3 run_demo.py

# 2. Test manually
cd demo-repo
echo "# change" >> src/api/cart_api.py
git add . && git commit -m "Update CartAPI"
python3 github_integration.py --commit HEAD --repo .
```

---

## 📝 Annotation Format

### Source Code
```python
"""
Component Name
@component: CartAPI
"""
```

### Test Files
```python
"""
Test Suite
@tests: CartAPI, CartPage_UI, CheckoutAPI
"""
```

---

## 📊 How It Works

```
COMMIT PUSHED
     ↓
1. Git analyzer extracts changed files
     ↓
2. Parser finds @component:annotations
     ↓
3. Test analyzer checks @tests: coverage
     ↓
4. System fetches real-time context:
   • deployment_windows.json
   • failures.json  
   • current load/time
     ↓
5. ML model predicts cascade risk
     ↓
6. Results posted to GitHub PR
```

---

## 🎯 Risk Levels

| Risk | Range | Action |
|------|-------|--------|
| 🚨 HIGH | >70% | BLOCK deployment |
| ⚠️ MEDIUM | 40-70% | Proceed with caution |
| ✅ LOW | <40% | Safe to deploy |

---

## 🔧 Key Files

| File | Purpose |
|------|---------|
| `github_integration.py` | Main orchestrator script |
| `ecommerce_impact_prediction.py` | ML model |
| `deployment_windows.json` | Deployment schedule |
| `failures.json` | Recent failures log |
| `.github/workflows/impact-prediction.yml` | GitHub Actions |

---

## 🐛 Quick Troubleshooting

**No components found?**
→ Check annotation format: `@component: Name` (with colon + space)

**Component not in graph?**
→ Add to `EcommerceComponentGraph._build_graph()`

**All high risk?**
→ Adjust thresholds in `analyze_and_predict()` method

---

## 💡 Real-World Example

```python
# In cart_api.py
"""
@component: CartAPI
"""

def add_to_cart(...):
    # Critical method - affects 12 downstream components
```

**Commit changes CartAPI** → AI predicts 98% cascade risk → **BLOCKS deployment**

Why? Because CartAPI has 12 dependencies:
- CartPage_UI
- CheckoutButton_UI  
- CheckoutAPI
- PaymentAPI
- ... and 8 more!

---

## 🎓 Teaching Points

1. **Dependency graphs reveal hidden risks**
2. **ML learns from historical patterns**
3. **Context (load, time, failures) matters**
4. **Automate risk assessment in CI/CD**
5. **Fail fast, fail safe**

---

## 📞 Files Included

```
sample-ecommerce-repo/
├── src/
│   ├── ui/search_button.py           # Example annotated UI
│   └── api/
│       ├── cart_api.py               # Example annotated API  
│       └── payment_api.py
├── tests/
│   ├── test_cart_api.py              # Example tests
│   └── test_payment_api.py
├── github_integration.py              # Main script
├── ecommerce_impact_prediction.py     # ML model
├── deployment_windows.json            # Config
├── failures.json                      # Failure log
└── .github/workflows/
    └── impact-prediction.yml          # GitHub Actions
```

**Full Guide:** See `GITHUB_INTEGRATION_GUIDE.md`
