"""
Enhanced GitHub Integration with Intelligent Test Execution
============================================================

Key Enhancement: When AI predicts high risk, automatically run targeted tests
for all affected downstream components. Only block if tests actually fail.

Philosophy: "Trust, but verify"
- AI predicts potential danger
- Tests prove actual safety
- Block only when both AI + tests agree it's unsafe
"""

import subprocess
import json
from typing import Dict, List, Set
from pathlib import Path


class IntelligentTestRunner:
    """
    Runs targeted tests based on component dependencies
    
    Strategy:
    1. AI predicts high risk → identify affected components
    2. Find all tests that cover those components
    3. Run only those tests (faster than full suite)
    4. If tests pass → change is safe despite high risk prediction
    5. If tests fail → block deployment, show what broke
    """
    
    def __init__(self, repo_path: str = "."):
        self.repo_path = repo_path
        self.test_dir = Path(repo_path) / "tests"
    
    def find_tests_for_components(self, components: List[str]) -> Dict[str, List[str]]:
        """
        Find which test files cover the given components
        
        Returns: {component: [test_file1, test_file2, ...]}
        """
        from github_integration import ComponentAnnotationParser
        
        component_to_tests = {comp: [] for comp in components}
        
        if not self.test_dir.exists():
            return component_to_tests
        
        # Scan all test files
        for test_file in self.test_dir.rglob("test_*.py"):
            tested_components = ComponentAnnotationParser.extract_tested_components_from_file(
                str(test_file)
            )
            
            # Map back to our components
            for component in components:
                if component in tested_components:
                    component_to_tests[component].append(str(test_file))
        
        return component_to_tests
    
    def run_targeted_tests(self, test_files: List[str]) -> Dict:
        """
        Run specific test files using pytest
        
        Returns:
        {
            'passed': bool,
            'total': int,
            'failed': int,
            'failures': [list of failed test names],
            'output': str
        }
        """
        
        if not test_files:
            return {
                'passed': True,
                'total': 0,
                'failed': 0,
                'failures': [],
                'output': 'No tests found for affected components',
                'warning': 'No test coverage - consider adding tests'
            }
        
        # Run pytest on specific files
        cmd = [
            'python', '-m', 'pytest',
            *test_files,
            '--tb=short',  # Short traceback
            '--verbose',
            '--json-report',  # Generate JSON report
            '--json-report-file=test_results.json'
        ]
        
        print(f"\n🧪 Running {len(test_files)} test files...")
        for tf in test_files:
            print(f"   • {Path(tf).name}")
        
        try:
            result = subprocess.run(
                cmd,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )
            
            # Parse JSON report
            report_path = Path(self.repo_path) / 'test_results.json'
            if report_path.exists():
                with open(report_path) as f:
                    report = json.load(f)
                
                return {
                    'passed': result.returncode == 0,
                    'total': report['summary']['total'],
                    'failed': report['summary'].get('failed', 0),
                    'failures': [
                        test['nodeid'] 
                        for test in report.get('tests', []) 
                        if test['outcome'] == 'failed'
                    ],
                    'output': result.stdout,
                    'duration': report['summary'].get('duration', 0)
                }
            else:
                # Fallback to parsing stdout
                return {
                    'passed': result.returncode == 0,
                    'total': 'unknown',
                    'failed': 0 if result.returncode == 0 else 'unknown',
                    'failures': [],
                    'output': result.stdout
                }
                
        except subprocess.TimeoutExpired:
            return {
                'passed': False,
                'total': 'unknown',
                'failed': 'timeout',
                'failures': ['Tests timed out after 5 minutes'],
                'output': 'Test execution timed out'
            }
        except Exception as e:
            return {
                'passed': False,
                'total': 'unknown',
                'failed': 'error',
                'failures': [str(e)],
                'output': f'Error running tests: {e}'
            }


class SmartDeploymentGate:
    """
    Intelligent deployment gating with test validation
    
    Decision Matrix:
    
    | AI Risk | Tests Run | Tests Pass | Decision |
    |---------|-----------|------------|----------|
    | Low     | N/A       | N/A        | ✅ ALLOW |
    | Medium  | Yes       | Yes        | ✅ ALLOW |
    | Medium  | Yes       | No         | ❌ BLOCK |
    | Medium  | No        | N/A        | ⚠️  ALLOW with warning |
    | High    | Yes       | Yes        | ✅ ALLOW (tests prove safety!) |
    | High    | Yes       | No         | ❌ BLOCK |
    | High    | No        | N/A        | ❌ BLOCK (too risky without tests) |
    """
    
    def __init__(self, graph, predictor, test_runner):
        self.graph = graph
        self.predictor = predictor
        self.test_runner = test_runner
    
    def evaluate_deployment(
        self, 
        component: str, 
        change_size: int, 
        has_tests: bool, 
        mcp_context: Dict
    ) -> Dict:
        """
        Main decision logic: Should we allow this deployment?
        
        Returns:
        {
            'allow_merge': bool,
            'allow_deploy': bool,
            'risk_level': 'low'|'medium'|'high',
            'base_risk': float,
            'test_results': dict,
            'decision': 'ALLOW'|'BLOCK'|'ALLOW_WITH_WARNING',
            'reasoning': str,
            'required_actions': [list]
        }
        """
        
        # Step 1: Get AI risk prediction
        print("\n" + "=" * 80)
        print("🤖 STEP 1: AI RISK PREDICTION")
        print("=" * 80)
        
        prediction = self.predictor.predict_impact(
            component=component,
            change_size=change_size,
            has_tests=has_tests,
            mcp_context=mcp_context,
            verbose=True
        )
        
        base_risk = prediction['adjusted_risk']
        affected_components = prediction['affected_components']
        
        # Categorize risk
        if base_risk < 0.4:
            risk_level = 'low'
        elif base_risk < 0.7:
            risk_level = 'medium'
        else:
            risk_level = 'high'
        
        # Step 2: For medium/high risk, run targeted tests
        test_results = None
        
        if risk_level in ['medium', 'high']:
            print("\n" + "=" * 80)
            print("🧪 STEP 2: INTELLIGENT TEST EXECUTION")
            print("=" * 80)
            
            print(f"\n⚠️  {risk_level.upper()} RISK detected ({base_risk*100:.1f}%)")
            print(f"   Affected components: {len(affected_components)}")
            
            # Get all affected components (including the changed one)
            all_affected = [component] + affected_components
            
            print(f"\n🔍 Finding tests for {len(all_affected)} components:")
            for comp in all_affected[:5]:
                print(f"   • {comp}")
            if len(all_affected) > 5:
                print(f"   • ... and {len(all_affected) - 5} more")
            
            # Find relevant tests
            component_to_tests = self.test_runner.find_tests_for_components(all_affected)
            
            # Collect unique test files
            unique_tests = set()
            for tests in component_to_tests.values():
                unique_tests.update(tests)
            
            print(f"\n📋 Found {len(unique_tests)} test files to run")
            
            if unique_tests:
                # Run the tests!
                test_results = self.test_runner.run_targeted_tests(list(unique_tests))
                
                print(f"\n📊 Test Results:")
                print(f"   Total: {test_results['total']}")
                print(f"   Failed: {test_results['failed']}")
                print(f"   Duration: {test_results.get('duration', 'N/A')}s")
                
                if test_results['passed']:
                    print(f"   ✅ ALL TESTS PASSED!")
                else:
                    print(f"   ❌ TESTS FAILED:")
                    for failure in test_results['failures'][:5]:
                        print(f"      • {failure}")
            else:
                print(f"   ⚠️  No tests found for affected components!")
                test_results = {
                    'passed': None,
                    'total': 0,
                    'warning': 'No test coverage for affected components'
                }
        
        # Step 3: Make the decision
        print("\n" + "=" * 80)
        print("⚖️  STEP 3: DEPLOYMENT DECISION")
        print("=" * 80)
        
        decision = self._make_decision(risk_level, test_results, base_risk, has_tests)
        
        # Print decision
        print(f"\n{decision['icon']} DECISION: {decision['decision']}")
        print(f"\n📝 Reasoning:")
        print(f"   {decision['reasoning']}")
        
        if decision['required_actions']:
            print(f"\n✅ Required Actions:")
            for action in decision['required_actions']:
                print(f"   • {action}")
        
        print("\n" + "=" * 80 + "\n")
        
        return {
            'allow_merge': decision['allow_merge'],
            'allow_deploy': decision['allow_deploy'],
            'risk_level': risk_level,
            'base_risk': base_risk,
            'test_results': test_results,
            'decision': decision['decision'],
            'reasoning': decision['reasoning'],
            'required_actions': decision['required_actions'],
            'github_status': decision['github_status'],
            'affected_components': affected_components
        }
    
    def _make_decision(self, risk_level: str, test_results: Dict, base_risk: float, has_tests: bool) -> Dict:
        """Apply decision matrix"""
        
        # LOW RISK - Always allow
        if risk_level == 'low':
            return {
                'decision': 'ALLOW',
                'allow_merge': True,
                'allow_deploy': True,
                'icon': '✅',
                'reasoning': f'Low risk ({base_risk*100:.1f}%). Safe to proceed with standard deployment.',
                'required_actions': ['Run smoke tests post-deploy', 'Standard monitoring'],
                'github_status': 'success'
            }
        
        # MEDIUM RISK
        if risk_level == 'medium':
            if test_results is None:
                # No tests run (shouldn't happen, but handle it)
                return {
                    'decision': 'ALLOW_WITH_WARNING',
                    'allow_merge': True,
                    'allow_deploy': True,
                    'icon': '⚠️',
                    'reasoning': f'Medium risk ({base_risk*100:.1f}%), no tests executed. Proceed with caution.',
                    'required_actions': [
                        'Run manual validation',
                        'Monitor closely for 30 minutes',
                        'Have rollback plan ready'
                    ],
                    'github_status': 'success'
                }
            
            if test_results['passed']:
                return {
                    'decision': 'ALLOW',
                    'allow_merge': True,
                    'allow_deploy': True,
                    'icon': '✅',
                    'reasoning': f'Medium risk ({base_risk*100:.1f}%), but all {test_results["total"]} targeted tests passed. Change proven safe.',
                    'required_actions': [
                        'Monitor affected components post-deploy',
                        'Run additional smoke tests'
                    ],
                    'github_status': 'success'
                }
            else:
                return {
                    'decision': 'BLOCK',
                    'allow_merge': False,
                    'allow_deploy': False,
                    'icon': '❌',
                    'reasoning': f'Medium risk ({base_risk*100:.1f}%) AND {test_results["failed"]} tests failed. Unsafe to proceed.',
                    'required_actions': [
                        f'Fix failing tests: {", ".join(test_results["failures"][:3])}',
                        'Re-run validation',
                        'Consider reducing change scope'
                    ],
                    'github_status': 'failure'
                }
        
        # HIGH RISK
        if risk_level == 'high':
            if test_results is None or test_results.get('total', 0) == 0:
                # High risk, no tests - BLOCK
                return {
                    'decision': 'BLOCK',
                    'allow_merge': False,
                    'allow_deploy': False,
                    'icon': '🚨',
                    'reasoning': f'High risk ({base_risk*100:.1f}%) with no test coverage for affected components. Too dangerous to proceed.',
                    'required_actions': [
                        'Add tests for affected components',
                        'Delay until off-peak hours',
                        'Get senior engineer approval',
                        'Prepare comprehensive rollback plan'
                    ],
                    'github_status': 'failure'
                }
            
            if test_results['passed']:
                # HIGH RISK BUT TESTS PASS - This is your brilliant insight!
                return {
                    'decision': 'ALLOW',
                    'allow_merge': True,
                    'allow_deploy': True,
                    'icon': '✅',
                    'reasoning': f'High risk ({base_risk*100:.1f}%), but all {test_results["total"]} downstream tests passed! Tests prove the change is safe despite AI prediction.',
                    'required_actions': [
                        'Deploy during off-peak hours as precaution',
                        'Enhanced monitoring for 1 hour post-deploy',
                        'Keep rollback plan ready',
                        'Notify on-call engineer'
                    ],
                    'github_status': 'success'
                }
            else:
                # High risk AND tests fail - DEFINITELY BLOCK
                return {
                    'decision': 'BLOCK',
                    'allow_merge': False,
                    'allow_deploy': False,
                    'icon': '🚨',
                    'reasoning': f'High risk ({base_risk*100:.1f}%) AND {test_results["failed"]} critical tests failed. Deployment would cause cascade failure.',
                    'required_actions': [
                        f'CRITICAL: Fix failing tests: {", ".join(test_results["failures"][:3])}',
                        'Run full regression suite',
                        'Consider breaking change into smaller pieces',
                        'Require senior engineer review'
                    ],
                    'github_status': 'failure'
                }


def demo_intelligent_gating():
    """
    Demonstrate the intelligent test execution system
    """
    
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║          🧠 INTELLIGENT DEPLOYMENT GATING WITH TEST VALIDATION          ║
║                                                                          ║
║  Philosophy: "Don't just predict risk - PROVE safety with tests"        ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
""")
    
    from ecommerce_impact_prediction import (
        EcommerceComponentGraph,
        HistoricalDataGenerator,
        ImpactPredictor
    )
    
    # Initialize components
    print("🔧 Initializing system...")
    graph = EcommerceComponentGraph()
    data_gen = HistoricalDataGenerator(graph)
    training_data = data_gen.generate_training_data(n_samples=500)
    predictor = ImpactPredictor(graph)
    predictor.train(training_data)
    
    test_runner = IntelligentTestRunner("sample-ecommerce-repo")
    gate = SmartDeploymentGate(graph, predictor, test_runner)
    
    # Scenario: High risk change to CartAPI
    print("\n" + "🎯" * 40)
    print("SCENARIO: Updating CartAPI During Peak Hours")
    print("🎯" * 40)
    
    mcp_context = {
        'current_load': 'high',
        'recent_failures': [],
        'active_users': 15000,
        'time_of_day': 'peak',
        'day_of_week': 'Friday',
        'deployment_window': 'restricted'
    }
    
    result = gate.evaluate_deployment(
        component="CartAPI",
        change_size=2,
        has_tests=True,
        mcp_context=mcp_context
    )
    
    # Generate GitHub-style report
    print("\n" + "=" * 80)
    print("📋 GITHUB PR COMMENT")
    print("=" * 80)
    
    report = f"""
## 🤖 Intelligent Impact Prediction Report

### {result['icon']} Decision: {result['decision']}

**AI Risk Prediction:** {result['base_risk']*100:.1f}% ({result['risk_level'].upper()})

### 📊 Analysis

**Risk Assessment:**
- Component: CartAPI
- Affected downstream: {len(result['affected_components'])} components
- Context: {mcp_context['time_of_day']} hours, {mcp_context['current_load']} load

"""
    
    if result['test_results']:
        report += f"""
**Test Validation:**
- Tests run: {result['test_results']['total']}
- Result: {'✅ ALL PASSED' if result['test_results']['passed'] else '❌ FAILED'}
"""
        if not result['test_results']['passed'] and result['test_results'].get('failures'):
            report += f"- Failed tests:\n"
            for failure in result['test_results']['failures'][:5]:
                report += f"  - `{failure}`\n"
    
    report += f"""
### 💡 Reasoning

{result['reasoning']}

### ✅ Required Actions

"""
    for action in result['required_actions']:
        report += f"- {action}\n"
    
    report += f"""
---

**Status:** {result['github_status']}
**Merge allowed:** {'Yes ✅' if result['allow_merge'] else 'No ❌'}
**Deploy allowed:** {'Yes ✅' if result['allow_deploy'] else 'No ❌'}
"""
    
    print(report)
    
    return result


if __name__ == "__main__":
    demo_intelligent_gating()
