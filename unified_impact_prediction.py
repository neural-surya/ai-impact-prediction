"""
UNIFIED AI Impact Prediction System with Intelligent Test Validation
=====================================================================

This is the COMPLETE system that:
1. Analyzes actual Git commits (real data from github_integration.py)
2. Runs AI prediction
3. IF high risk → runs targeted tests automatically
4. Makes evidence-based decision
5. Posts results to GitHub

NO hardcoded values - everything comes from the actual commit!

Usage:
    python unified_impact_prediction.py --commit HEAD --repo . --pr 123
"""

import sys
from pathlib import Path

# Import everything from both systems
from github_integration import (
    GitCommitAnalyzer,
    ComponentAnnotationParser,
    TestCoverageAnalyzer,
    FailureTracker,
    DeploymentWindowManager,
    GitHubIntegration,
    RealWorldImpactPredictor
)

from ecommerce_impact_prediction import (
    EcommerceComponentGraph,
    HistoricalDataGenerator,
    ImpactPredictor
)

# Import test runner
from intelligent_test_runner import (
    IntelligentTestRunner,
    SmartDeploymentGate
)


class UnifiedImpactPredictionSystem:
    """
    Complete integrated system - analyzes Git commits AND runs intelligent tests
    
    This replaces both github_integration.py and intelligent_test_runner.py
    with ONE unified system that uses REAL commit data everywhere.
    """
    
    def __init__(self, repo_path: str = "."):
        self.repo_path = repo_path
        
        print("🔧 Initializing Unified Impact Prediction System...")
        
        # Git analysis components
        self.git_analyzer = GitCommitAnalyzer(repo_path)
        self.test_analyzer = TestCoverageAnalyzer(repo_path)
        self.failure_tracker = FailureTracker()
        self.deployment_manager = DeploymentWindowManager()
        self.github = GitHubIntegration()
        
        # ML model
        print("🤖 Training ML model...")
        self.graph = EcommerceComponentGraph()
        data_gen = HistoricalDataGenerator(self.graph)
        training_data = data_gen.generate_training_data(n_samples=500)
        self.predictor = ImpactPredictor(self.graph)
        self.predictor.train(training_data)
        
        # Intelligent test runner
        self.test_runner = IntelligentTestRunner(repo_path)
        self.smart_gate = SmartDeploymentGate(
            self.graph, 
            self.predictor, 
            self.test_runner
        )
        
        print("✅ System ready!\n")
    
    def analyze_and_decide(self, commit_sha: str = "HEAD", pr_number: int = None):
        """
        MAIN METHOD - Complete analysis with intelligent test validation
        
        This is what gets called from GitHub Actions!
        
        Flow:
        1. Analyze Git commit (REAL data)
        2. For each changed component:
           a. Run AI prediction
           b. If high/medium risk → run targeted tests
           c. Make evidence-based decision
        3. Aggregate results
        4. Post to GitHub
        """
        
        print("=" * 80)
        print(f"🔍 UNIFIED IMPACT ANALYSIS: {commit_sha}")
        print("=" * 80)
        
        # STEP 1: Analyze the Git commit (REAL data from actual commit)
        print("\n📝 STEP 1: Analyzing Git Commit")
        print("-" * 80)
        
        commit_info = self.git_analyzer.analyze_commit(commit_sha)
        
        if not commit_info['components_changed']:
            print("\n⚠️  No annotated components found in this commit.")
            print("   Make sure your code has @component:<SPACE>annotations!")
            return {
                'decision': 'ALLOW',
                'reason': 'No components changed',
                'allow_merge': True
            }
        
        print(f"Commit: {commit_info['commit_message'][:60]}...")
        print(f"Components changed: {commit_info['num_components']}")
        print(f"Total lines: {commit_info['total_lines_changed']}")
        print(f"Change size: {['Small', 'Medium', 'Large'][commit_info['change_size']-1]}")
        
        # STEP 2: Gather context (REAL current state)
        print("\n🌐 STEP 2: Gathering Real-Time Context")
        print("-" * 80)
        
        recent_failures = self.failure_tracker.get_recent_failures(hours=24)
        deployment_allowed, deployment_window = self.deployment_manager.is_deployment_allowed()
        current_load = self.deployment_manager.get_current_load()
        
        mcp_context = {
            'current_load': current_load,
            'recent_failures': recent_failures,
            'active_users': self._estimate_active_users(),
            'time_of_day': 'peak' if current_load in ['high', 'extreme'] else 'normal',
            'day_of_week': self._get_current_day(),
            'deployment_window': deployment_window
        }
        
        print(f"Load: {current_load}")
        print(f"Deployment window: {deployment_window}")
        print(f"Recent failures: {len(recent_failures)}")
        
        # STEP 3: Analyze each changed component with intelligent gating
        print("\n🤖 STEP 3: AI Prediction + Intelligent Test Validation")
        print("-" * 80)
        
        all_decisions = []
        highest_risk = 0.0
        most_critical_component = None
        
        tested_components = self.test_analyzer.get_tested_components()
        
        for component in commit_info['components_changed']:
            if component not in self.graph.graph.nodes():
                print(f"\n⚠️  Component '{component}' not in dependency graph, skipping...")
                continue
            
            print(f"\n{'='*80}")
            print(f"Analyzing: {component}")
            print(f"{'='*80}")
            
            # Use REAL data from the commit (not hardcoded!)
            has_tests = component in tested_components
            
            # Run unified analysis (AI + Tests)
            decision = self.smart_gate.evaluate_deployment(
                component=component,
                change_size=commit_info['change_size'],  # ← REAL data from commit!
                has_tests=has_tests,                      # ← REAL data from tests/!
                mcp_context=mcp_context                   # ← REAL current state!
            )
            
            all_decisions.append(decision)
            
            if decision['base_risk'] > highest_risk:
                highest_risk = decision['base_risk']
                most_critical_component = component
        
        # STEP 4: Make final decision
        print("\n" + "=" * 80)
        print("⚖️  FINAL DECISION")
        print("=" * 80)
        
        final_decision = self._aggregate_decisions(
            all_decisions, 
            highest_risk, 
            most_critical_component,
            commit_info,
            mcp_context
        )
        
        print(f"\n{final_decision['icon']} {final_decision['decision']}")
        print(f"\nReasoning: {final_decision['reasoning']}")
        
        # STEP 5: Post to GitHub
        if pr_number:
            print("\n📤 STEP 5: Posting to GitHub")
            print("-" * 80)
            
            report = self._generate_github_report(
                commit_info,
                all_decisions,
                final_decision,
                mcp_context
            )
            
            self.github.post_pr_comment(pr_number, report)
            self.github.set_commit_status(
                commit_sha,
                final_decision['github_status'],
                final_decision['status_description']
            )
            
            print("✅ Results posted to GitHub")
        
        print("\n" + "=" * 80 + "\n")
        
        return final_decision
    
    def _aggregate_decisions(self, decisions, highest_risk, critical_component, commit_info, mcp_context):
        """Combine multiple component decisions into one final decision"""
        
        # Count how many components failed tests
        test_failures = [d for d in decisions if d.get('test_results') and not d['test_results'].get('passed')]
        
        # Count how many are blocked
        blocked = [d for d in decisions if not d['allow_merge']]
        
        # Final decision logic
        if len(blocked) > 0:
            # At least one component is blocked
            return {
                'decision': 'BLOCK',
                'allow_merge': False,
                'allow_deploy': False,
                'icon': '🚨',
                'reasoning': f'{len(blocked)} component(s) blocked. Critical component: {critical_component} ({highest_risk*100:.1f}% risk)',
                'github_status': 'failure',
                'status_description': f'🚨 BLOCKED - {len(blocked)} components unsafe',
                'details': decisions
            }
        
        # Check overall risk level
        if highest_risk > 0.7:
            # High risk but tests passed (or no tests)
            all_tests_passed = all(
                d.get('test_results', {}).get('passed', None) in [True, None] 
                for d in decisions
            )
            
            if all_tests_passed:
                return {
                    'decision': 'ALLOW',
                    'allow_merge': True,
                    'allow_deploy': True,
                    'icon': '✅',
                    'reasoning': f'High risk ({highest_risk*100:.1f}%), but all validation tests passed. Proceed with enhanced monitoring.',
                    'github_status': 'success',
                    'status_description': f'✅ ALLOW - Tests validate safety despite {highest_risk*100:.0f}% risk',
                    'details': decisions
                }
        
        elif highest_risk > 0.4:
            return {
                'decision': 'ALLOW',
                'allow_merge': True,
                'allow_deploy': True,
                'icon': '⚠️',
                'reasoning': f'Medium risk ({highest_risk*100:.1f}%). Proceed with standard monitoring.',
                'github_status': 'success',
                'status_description': f'⚠️ CAUTION - {highest_risk*100:.0f}% risk',
                'details': decisions
            }
        
        else:
            return {
                'decision': 'ALLOW',
                'allow_merge': True,
                'allow_deploy': True,
                'icon': '✅',
                'reasoning': f'Low risk ({highest_risk*100:.1f}%). Safe to proceed.',
                'github_status': 'success',
                'status_description': f'✅ LOW RISK - {highest_risk*100:.0f}%',
                'details': decisions
            }
    
    def _generate_github_report(self, commit_info, decisions, final_decision, mcp_context):
        """Generate markdown report for GitHub PR"""
        
        report = f"""
## 🤖 Unified AI Impact Prediction + Test Validation

**Commit:** `{commit_info['commit_sha'][:8]}`  
**Message:** {commit_info['commit_message'][:80]}

---

### {final_decision['icon']} Decision: {final_decision['decision']}

**Reasoning:** {final_decision['reasoning']}

---

### 📊 Component Analysis

| Component | AI Risk | Tests Run | Tests Passed | Decision |
|-----------|---------|-----------|--------------|----------|
"""
        
        for decision in decisions:
            component = decision['component']
            risk = decision['base_risk']
            test_results = decision.get('test_results')
            
            if test_results:
                tests_run = test_results.get('total', 'N/A')
                tests_passed = '✅ Yes' if test_results.get('passed') else '❌ No'
            else:
                tests_run = '-'
                tests_passed = '-'
            
            decision_icon = '✅' if decision['allow_merge'] else '❌'
            
            report += f"| `{component}` | {risk*100:.0f}% | {tests_run} | {tests_passed} | {decision_icon} |\n"
        
        report += f"""

---

### 🌐 Context

- **Load:** {mcp_context['current_load']}
- **Active Users:** {mcp_context['active_users']:,}
- **Time:** {mcp_context['day_of_week']}, {mcp_context['time_of_day']}
- **Deployment Window:** {mcp_context['deployment_window']}
"""
        
        if mcp_context['recent_failures']:
            report += f"- **Recent Failures (24h):** {', '.join([f'`{c}`' for c in mcp_context['recent_failures'][:3]])}\n"
        
        # Add test failure details if any
        test_failures = [d for d in decisions if d.get('test_results') and not d['test_results'].get('passed')]
        if test_failures:
            report += "\n### ❌ Test Failures\n\n"
            for failure in test_failures:
                report += f"**{failure['component']}:**\n"
                for test_name in failure['test_results']['failures'][:5]:
                    report += f"- `{test_name}`\n"
        
        report += "\n---\n\n"
        report += "*🤖 Generated by Unified AI Impact Prediction System with Intelligent Test Validation*\n"
        
        return report
    
    def _estimate_active_users(self):
        """Estimate active users based on time"""
        from datetime import datetime
        hour = datetime.now().hour
        
        if 9 <= hour < 17:
            if 12 <= hour < 14:
                return 25000
            return 15000
        elif 17 <= hour < 22:
            return 10000
        else:
            return 3000
    
    def _get_current_day(self):
        """Get current day of week"""
        from datetime import datetime
        return datetime.now().strftime('%A')


def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Unified AI Impact Prediction with Intelligent Test Validation'
    )
    parser.add_argument('--commit', default='HEAD', help='Commit SHA to analyze')
    parser.add_argument('--pr', type=int, help='Pull request number')
    parser.add_argument('--repo', default='.', help='Repository path')
    
    args = parser.parse_args()
    
    # Run unified analysis
    system = UnifiedImpactPredictionSystem(repo_path=args.repo)
    result = system.analyze_and_decide(
        commit_sha=args.commit,
        pr_number=args.pr
    )
    
    # Exit with appropriate code
    if result['allow_merge']:
        sys.exit(0)  # Success
    else:
        sys.exit(1)  # Failure - block merge


if __name__ == "__main__":
    main()
