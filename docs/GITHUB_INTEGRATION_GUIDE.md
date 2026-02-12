# GitHub Integration Setup Guide
## Real-World AI Impact Prediction from Git Commits

This guide shows you **exactly** how to integrate the AI impact prediction system with your GitHub repository.

---

## 📋 Overview

When a developer commits code, the system will:
1. ✅ Analyze which components changed
2. ✅ Check if those components have tests
3. ✅ Fetch recent system failures
4. ✅ Check current deployment window
5. ✅ Run ML prediction for cascade risk
6. ✅ Post results to GitHub PR as a comment
7. ✅ Set commit status (✅ pass / ❌ fail)

---

## 🚀 Quick Start (5 Minutes)

### Option 1: Test Locally First

```bash
# 1. Clone the sample repository
cd sample-ecommerce-repo

# 2. Initialize as git repo
git init
git add .
git commit -m "Initial commit"

# 3. Make a change to CartAPI
echo "# Updated CartAPI" >> src/api/cart_api.py
git add src/api/cart_api.py
git commit -m "Update CartAPI to handle edge case"

# 4. Run the prediction
python ../github_integration.py --commit HEAD --repo .
```

You'll see a full analysis of your commit's impact!

---

## 📦 Full Setup Instructions

### Step 1: Prepare Your Repository

#### 1.1 Add Component Annotations to Your Code

Every source file should have a `@component:` annotation at the top:

```python
"""
Shopping Cart API
@component: CartAPI

Handles add/remove/update cart operations
"""

class CartAPI:
    # Your code here...
```

**Supported formats:**
- Python: Triple-quote docstring at top of file
- JavaScript: `/** @component: ComponentName */`
- Java: `/** @component: ComponentName */`

#### 1.2 Add Test Annotations

Every test file should declare which components it tests:

```python
"""
Cart API Tests
@tests: CartAPI, CartPage_UI, CartCount_UI

Comprehensive test suite for shopping cart
"""

import unittest
# Your tests here...
```

#### 1.3 File Structure

```
your-repo/
├── src/
│   ├── ui/
│   │   ├── search_button.py         # @component: SearchButton_UI
│   │   ├── cart_page.py             # @component: CartPage_UI
│   │   └── checkout_button.py       # @component: CheckoutButton_UI
│   └── api/
│       ├── search_api.py            # @component: SearchAPI
│       ├── cart_api.py              # @component: CartAPI
│       └── payment_api.py           # @component: PaymentAPI
├── tests/
│   ├── test_cart_api.py             # @tests: CartAPI, CartPage_UI
│   └── test_payment_api.py          # @tests: PaymentAPI
├── github_integration.py            # ← The main script
├── ecommerce_impact_prediction.py   # ← The ML model
├── deployment_windows.json          # ← Configure deployment windows
├── failures.json                    # ← Track recent failures
└── .github/
    └── workflows/
        └── impact-prediction.yml    # ← GitHub Actions workflow
```

---

### Step 2: Configure Deployment Windows

Edit `deployment_windows.json`:

```json
{
  "restricted_windows": [
    {
      "name": "Peak Shopping Hours",
      "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "hours": [9, 17],
      "reason": "High traffic during business hours"
    },
    {
      "name": "Black Friday",
      "days": ["Friday"],
      "hours": [0, 23],
      "reason": "Critical shopping day - no deployments"
    }
  ]
}
```

**hours format:** `[start_hour, end_hour]` in 24-hour format
- `[9, 17]` = 9 AM to 5 PM
- `[0, 23]` = All day

---

### Step 3: Set Up Failure Tracking

The system uses `failures.json` to track recent component failures.

#### Option A: Manual Logging

```python
from github_integration import FailureTracker

tracker = FailureTracker()
tracker.log_failure("PaymentAPI", "Stripe timeout error")
```

#### Option B: Automated (Production)

Integrate with your monitoring system (Datadog, New Relic, etc.):

```python
# In your error handler
@app.errorhandler(500)
def handle_error(error):
    # Extract component from error context
    component = extract_component_from_stacktrace(error)
    
    # Log to failure tracker
    tracker = FailureTracker()
    tracker.log_failure(component, str(error))
    
    return "Internal Server Error", 500
```

---

### Step 4: Install Dependencies

```bash
pip install networkx matplotlib pandas numpy scikit-learn seaborn requests
```

Or use requirements.txt:

```bash
pip install -r requirements.txt
```

---

### Step 5: Test Locally

#### Basic Test

```bash
# Make a commit
git add src/api/cart_api.py
git commit -m "Update cart validation logic"

# Run prediction
python github_integration.py --commit HEAD --repo .
```

#### Test with PR Number (simulates GitHub PR)

```bash
python github_integration.py --commit HEAD --pr 123 --repo .
```

**Expected Output:**

```
================================================================================
🔍 ANALYZING COMMIT: HEAD
================================================================================

📝 Step 1: Analyzing Git commit...
   Commit message: Update cart validation logic
   Components changed: 1
   Lines changed: 45
   Change size: Medium

🧪 Step 2: Checking test coverage...
   Tested components: 5 total
   Changed components with tests: 1/1

🌐 Step 3: Gathering real-time context...
   Current load: high
   Deployment window: restricted
   Recent failures (24h): 1
   Failed components: PaymentAPI

🤖 Step 4: Running AI impact predictions...

================================================================================
📊 IMPACT PREDICTION REPORT
================================================================================

**Highest Risk: 87.3%** (HIGH 🚨)
**Most Risky Component:** CartAPI

### 🚨 RECOMMENDATION: BLOCK DEPLOYMENT

**This deployment carries HIGH RISK of cascade failures.**

**Actions Required:**
- ⏰ Delay until off-peak hours
- 🧪 Run complete end-to-end test suite
- 📋 Prepare rollback plan
...
```

---

### Step 6: Set Up GitHub Actions

#### 6.1 Copy Files to Your Repo

```bash
# Copy the integration scripts
cp github_integration.py your-repo/
cp ecommerce_impact_prediction.py your-repo/

# Copy the GitHub workflow
mkdir -p your-repo/.github/workflows
cp .github/workflows/impact-prediction.yml your-repo/.github/workflows/
```

#### 6.2 Commit and Push

```bash
cd your-repo
git add .
git commit -m "Add AI impact prediction system"
git push origin main
```

#### 6.3 Create a Test PR

```bash
# Create a new branch
git checkout -b test-impact-prediction

# Make a change
echo "# Test change" >> src/api/cart_api.py
git add src/api/cart_api.py
git commit -m "Test: Update CartAPI"
git push origin test-impact-prediction

# Create PR on GitHub
# The workflow will automatically run!
```

---

### Step 7: View Results

#### On GitHub:

1. Go to your PR
2. Check the "Checks" tab - you'll see "AI Impact Prediction" running
3. Once complete, you'll see:
   - ✅ Green check (low risk) or ❌ Red X (high risk)
   - A comment on the PR with full analysis

#### Comment Example:

```markdown
## 🤖 AI Impact Prediction Report

**Commit:** `a1b2c3d4`
**Message:** Update CartAPI validation

---

### 📊 Overall Risk Assessment

**Highest Risk: 87.3%** (HIGH 🚨)
**Most Risky Component:** `CartAPI`

### 🚨 RECOMMENDATION: BLOCK DEPLOYMENT

**This deployment carries HIGH RISK of cascade failures.**

**Actions Required:**
- ⏰ Delay until off-peak hours
- 🧪 Run complete end-to-end test suite
- 📋 Prepare rollback plan
- 👨‍💻 Have senior engineer on standby

---

### 📦 Component Analysis

| Component | Risk | Tests | Downstream |
|-----------|------|-------|------------|
| `CartAPI` | 🚨 87% | ✅ | 12 |

---

### 🌐 Context

- **Load:** high
- **Active Users:** 15,000
- **Time:** Friday, peak
- **Deployment Window:** restricted
- **Recent Failures (24h):** `PaymentAPI`

---

*🤖 Generated by AI Impact Prediction System*
```

---

## 🔧 Advanced Configuration

### Custom Component Graph

If your components don't match the e-commerce example, update the graph in `ecommerce_impact_prediction.py`:

```python
# In EcommerceComponentGraph class
def _build_graph(self):
    components = {
        "YourComponent_UI": {"type": "UI", "criticality": "high"},
        "YourAPI": {"type": "API", "criticality": "critical"},
        # Add all your components...
    }
    
    dependencies = [
        ("YourComponent_UI", "YourAPI"),
        # Add all your dependencies...
    ]
```

### Adjust Risk Thresholds

In `github_integration.py`, modify the `analyze_and_predict` method:

```python
# Change these thresholds
if highest_risk > 0.8:  # Changed from 0.7 - more strict
    recommendation = "BLOCK"
elif highest_risk > 0.5:  # Changed from 0.4 - more cautious
    recommendation = "CAUTION"
```

### Integrate with Slack

Add Slack notifications:

```python
import requests

def send_slack_notification(risk, component):
    webhook_url = "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
    
    message = {
        "text": f"🚨 High-risk deployment detected!",
        "attachments": [{
            "color": "danger" if risk > 0.7 else "warning",
            "fields": [
                {"title": "Component", "value": component, "short": True},
                {"title": "Risk", "value": f"{risk*100:.0f}%", "short": True}
            ]
        }]
    }
    
    requests.post(webhook_url, json=message)
```

---

## 🐛 Troubleshooting

### Issue: "No annotated components found"

**Problem:** The system can't find `@component:` annotations

**Solution:**
1. Check that annotations are in the **first docstring** of the file
2. Verify the exact format: `@component: ComponentName` (with colon and space)
3. Run this to test parsing:
   ```python
   from github_integration import ComponentAnnotationParser
   components = ComponentAnnotationParser.extract_components_from_file("src/api/cart_api.py")
   print(components)  # Should print: {'CartAPI'}
   ```

### Issue: "Component not in dependency graph"

**Problem:** You annotated a component that doesn't exist in the graph

**Solution:**
1. Add the component to `EcommerceComponentGraph._build_graph()`
2. Or use a generic graph that auto-discovers components from annotations

### Issue: GitHub Actions fails

**Problem:** Workflow can't run the script

**Solution:**
1. Check that both Python scripts are in the repo root
2. Verify Python version is 3.8+
3. Check the Actions log for specific errors
4. Make sure `GITHUB_TOKEN` has permissions (Settings → Actions → General → Workflow permissions)

### Issue: All predictions show high risk

**Problem:** Model needs retraining with your data

**Solution:**
1. Collect real historical data from your CI/CD
2. Replace synthetic data generation with real data
3. Retrain the model with your patterns

---

## 📊 Metrics & Monitoring

### Track Prediction Accuracy

Add this to log predictions vs reality:

```python
# After deployment
actual_result = monitor_deployment()  # Did it actually break?

# Log for training
with open('prediction_results.json', 'a') as f:
    json.dump({
        'commit': commit_sha,
        'predicted_risk': risk,
        'actual_failure': actual_result,
        'timestamp': time.time()
    }, f)
```

### Dashboard (Optional)

Create a simple dashboard:

```python
import pandas as pd
import matplotlib.pyplot as plt

# Load prediction history
df = pd.read_json('prediction_results.json', lines=True)

# Plot accuracy over time
df['correct'] = (df['predicted_risk'] > 0.5) == df['actual_failure']
df['correct'].rolling(50).mean().plot()
plt.title('Prediction Accuracy (50-commit moving average)')
plt.show()
```

---

## ✅ Verification Checklist

Before going to production, verify:

- [ ] All source files have `@component:` annotations
- [ ] All test files have `@tests:` annotations
- [ ] `deployment_windows.json` reflects your deployment policy
- [ ] `failures.json` is integrated with your monitoring system
- [ ] Dependency graph matches your actual architecture
- [ ] Risk thresholds align with your risk tolerance
- [ ] GitHub Actions workflow runs successfully
- [ ] Team understands how to interpret the predictions
- [ ] Rollback plan exists for blocked deployments

---

## 🎓 For Your Bootcamp Students

### Exercise 1: Annotate a Codebase
- Give students a small app (5-10 files)
- Have them add component annotations
- Run the system and review predictions

### Exercise 2: Tune Risk Thresholds
- Start with default thresholds
- Simulate 10 commits (5 safe, 5 dangerous)
- Adjust thresholds to minimize false positives/negatives

### Exercise 3: Integration Challenge
- Set up GitHub Actions on a test repo
- Make PRs with different risk levels
- Observe automated comments and status checks

---

## 🚀 Next Steps

1. **Week 1:** Set up locally, test with sample repo
2. **Week 2:** Add annotations to your actual codebase
3. **Week 3:** Deploy to staging environment
4. **Week 4:** Enable GitHub Actions, monitor results
5. **Week 5:** Tune thresholds based on real data
6. **Week 6:** Roll out to production

---

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Review GitHub Actions logs
3. Test locally first before debugging CI/CD
4. Verify all annotations are correct

**Remember:** This is a learning tool that gets better with real data. Start conservative (high thresholds) and tune based on actual results!

Good luck! 🎉
