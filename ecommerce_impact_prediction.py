"""
E-Commerce Checkout Flow: Modular Checks with AI Impact Prediction
===================================================================

This demonstrates:
1. Component dependency mapping
2. Historical failure data generation
3. ML-based cascade failure prediction
4. MCP context injection for real-time risk assessment
5. Actionable recommendations

Author: Testing & AI Bootcamp
"""

import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set random seed for reproducibility
np.random.seed(42)


class EcommerceComponentGraph:
    """Manages the dependency graph of e-commerce components"""
    
    def __init__(self):
        self.graph = nx.DiGraph()
        self.component_metadata = {}
        self._build_graph()
    
    def _build_graph(self):
        """Build the complete e-commerce checkout flow dependency graph"""
        
        # Define all components with metadata
        components = {
            "HomePage_UI": {"type": "UI", "criticality": "low"},
            "SearchButton_UI": {"type": "UI", "criticality": "medium"},
            "SearchAPI": {"type": "API", "criticality": "high"},
            "ProductList_UI": {"type": "UI", "criticality": "medium"},
            "FilterPanel_UI": {"type": "UI", "criticality": "low"},
            "ProductCard_UI": {"type": "UI", "criticality": "medium"},
            "AddToCartButton_UI": {"type": "UI", "criticality": "high"},
            "CartAPI": {"type": "API", "criticality": "critical"},
            "CartCount_UI": {"type": "UI", "criticality": "medium"},
            "CartPage_UI": {"type": "UI", "criticality": "high"},
            "QuantitySelector_UI": {"type": "UI", "criticality": "medium"},
            "RemoveItemButton_UI": {"type": "UI", "criticality": "medium"},
            "CheckoutButton_UI": {"type": "UI", "criticality": "critical"},
            "CheckoutAPI": {"type": "API", "criticality": "critical"},
            "ShippingForm_UI": {"type": "UI", "criticality": "high"},
            "PaymentForm_UI": {"type": "UI", "criticality": "critical"},
            "PaymentAPI": {"type": "API", "criticality": "critical"},
            "OrderConfirmation_UI": {"type": "UI", "criticality": "high"},
            "EmailNotificationAPI": {"type": "API", "criticality": "medium"},
            "InventoryAPI": {"type": "API", "criticality": "high"},
        }
        
        # Add nodes with attributes
        for component, metadata in components.items():
            self.graph.add_node(component, **metadata)
            self.component_metadata[component] = metadata
        
        # Define dependencies (directed edges)
        dependencies = [
            # Search flow
            ("HomePage_UI", "SearchButton_UI"),
            ("SearchButton_UI", "SearchAPI"),
            ("SearchAPI", "ProductList_UI"),
            ("ProductList_UI", "FilterPanel_UI"),
            ("ProductList_UI", "ProductCard_UI"),
            
            # Add to cart flow
            ("ProductCard_UI", "AddToCartButton_UI"),
            ("AddToCartButton_UI", "CartAPI"),
            ("CartAPI", "InventoryAPI"),
            ("CartAPI", "CartCount_UI"),
            ("CartAPI", "CartPage_UI"),
            
            # Cart management
            ("CartPage_UI", "QuantitySelector_UI"),
            ("CartPage_UI", "RemoveItemButton_UI"),
            ("QuantitySelector_UI", "CartAPI"),
            ("RemoveItemButton_UI", "CartAPI"),
            
            # Checkout flow
            ("CartPage_UI", "CheckoutButton_UI"),
            ("CheckoutButton_UI", "CheckoutAPI"),
            ("CheckoutAPI", "ShippingForm_UI"),
            ("CheckoutAPI", "PaymentForm_UI"),
            ("PaymentForm_UI", "PaymentAPI"),
            ("PaymentAPI", "OrderConfirmation_UI"),
            ("PaymentAPI", "EmailNotificationAPI"),
            ("PaymentAPI", "InventoryAPI"),
        ]
        
        self.graph.add_edges_from(dependencies)
    
    def visualize(self, highlight_component=None, save_path=None):
        """Visualize the dependency graph"""
        plt.figure(figsize=(16, 12))
        
        # Use hierarchical layout
        pos = nx.spring_layout(self.graph, k=2, iterations=50, seed=42)
        
        # Color nodes by type
        color_map = {
            "UI": "#87CEEB",      # Sky blue
            "API": "#FF6B6B",     # Coral red
        }
        
        node_colors = [color_map[self.component_metadata[node]["type"]] 
                      for node in self.graph.nodes()]
        
        # Highlight specific component if requested
        if highlight_component and highlight_component in self.graph.nodes():
            node_colors = [
                "#FFD700" if node == highlight_component else color
                for node, color in zip(self.graph.nodes(), node_colors)
            ]
            
            # Highlight downstream dependencies
            downstream = nx.descendants(self.graph, highlight_component)
            node_colors = [
                "#FFA500" if node in downstream and node != highlight_component else color
                for node, color in zip(self.graph.nodes(), node_colors)
            ]
        
        # Draw the graph
        nx.draw(self.graph, pos, 
                node_color=node_colors,
                node_size=2500,
                font_size=7,
                font_weight='bold',
                arrows=True,
                arrowsize=15,
                edge_color='gray',
                alpha=0.9,
                with_labels=True,
                arrowstyle='->',
                connectionstyle='arc3,rad=0.1')
        
        plt.title("E-Commerce Checkout Flow - Component Dependencies", 
                 fontsize=16, fontweight='bold', pad=20)
        
        # Add legend
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='#87CEEB', label='UI Component'),
            Patch(facecolor='#FF6B6B', label='API Component')
        ]
        if highlight_component:
            legend_elements.extend([
                Patch(facecolor='#FFD700', label='Changed Component'),
                Patch(facecolor='#FFA500', label='Affected Components')
            ])
        plt.legend(handles=legend_elements, loc='upper left', fontsize=10)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Graph saved to {save_path}")
        
        plt.show()
    
    def get_downstream_components(self, component):
        """Get all components that depend on the given component"""
        if component not in self.graph:
            return []
        return list(nx.descendants(self.graph, component))
    
    def get_upstream_components(self, component):
        """Get all components that the given component depends on"""
        if component not in self.graph:
            return []
        return list(nx.ancestors(self.graph, component))
    
    def get_component_info(self, component):
        """Get detailed information about a component"""
        if component not in self.graph:
            return None
        
        return {
            "name": component,
            "metadata": self.component_metadata[component],
            "downstream_count": len(self.get_downstream_components(component)),
            "upstream_count": len(self.get_upstream_components(component)),
            "downstream": self.get_downstream_components(component),
            "upstream": self.get_upstream_components(component)
        }


class HistoricalDataGenerator:
    """Generate realistic historical change impact data"""
    
    def __init__(self, graph):
        self.graph = graph
        self.components = list(graph.graph.nodes())
        self.component_to_id = {comp: idx for idx, comp in enumerate(self.components)}
    
    def generate_training_data(self, n_samples=500):
        """Generate synthetic historical data of component changes and their impacts"""
        
        data = []
        
        for _ in range(n_samples):
            # Randomly select a component that was changed
            component = np.random.choice(self.components)
            component_id = self.component_to_id[component]
            
            # Get component properties
            metadata = self.graph.component_metadata[component]
            comp_type = 1 if metadata["type"] == "API" else 0
            
            criticality_map = {"low": 1, "medium": 2, "high": 3, "critical": 4}
            criticality = criticality_map[metadata["criticality"]]
            
            # Get dependencies
            downstream = self.graph.get_downstream_components(component)
            num_dependencies = len(downstream)
            
            # Contextual factors
            peak_hour = np.random.choice([0, 1], p=[0.6, 0.4])  # 40% during peak
            weekend = np.random.choice([0, 1], p=[0.7, 0.3])    # 30% on weekend
            
            # Change characteristics
            change_size = np.random.choice([1, 2, 3], p=[0.5, 0.3, 0.2])  # 1=small, 2=medium, 3=large
            has_tests = np.random.choice([0, 1], p=[0.3, 0.7])  # 70% have tests
            
            # Calculate cascade failure probability based on rules
            base_prob = 0.1
            
            # API changes are riskier
            if comp_type == 1:
                base_prob += 0.3
            
            # More dependencies = more risk
            base_prob += (num_dependencies * 0.05)
            
            # Critical components are riskier
            base_prob += (criticality * 0.1)
            
            # Peak hours increase risk
            if peak_hour == 1:
                base_prob += 0.2
            
            # Larger changes are riskier
            base_prob += (change_size * 0.1)
            
            # Having tests reduces risk
            if has_tests == 1:
                base_prob -= 0.15
            
            # Cap probability
            base_prob = max(0, min(1, base_prob))
            
            # Generate actual failure based on probability
            cascade_failure = 1 if np.random.random() < base_prob else 0
            
            data.append({
                'component_id': component_id,
                'component_name': component,
                'component_type': comp_type,
                'criticality': criticality,
                'num_dependencies': num_dependencies,
                'peak_hour': peak_hour,
                'weekend': weekend,
                'change_size': change_size,
                'has_tests': has_tests,
                'cascade_failure': cascade_failure
            })
        
        return pd.DataFrame(data)


class ImpactPredictor:
    """ML-based impact prediction with MCP context integration"""
    
    def __init__(self, graph):
        self.graph = graph
        self.model = None
        self.feature_columns = [
            'component_type', 'criticality', 'num_dependencies',
            'peak_hour', 'weekend', 'change_size', 'has_tests'
        ]
    
    def train(self, training_data):
        """Train the impact prediction model"""
        
        X = training_data[self.feature_columns]
        y = training_data['cascade_failure']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train Random Forest (better than single decision tree)
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            min_samples_split=10,
            random_state=42,
            class_weight='balanced'
        )
        
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        
        print("=" * 70)
        print("MODEL TRAINING RESULTS")
        print("=" * 70)
        print(f"\nTraining samples: {len(X_train)}")
        print(f"Test samples: {len(X_test)}")
        print(f"\nAccuracy: {self.model.score(X_test, y_test):.2%}")
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred, 
                                   target_names=['No Cascade', 'Cascade Failure']))
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': self.feature_columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print("\nFeature Importance:")
        for _, row in feature_importance.iterrows():
            print(f"  {row['feature']:20s}: {row['importance']:.3f}")
        
        # Confusion matrix visualization
        plt.figure(figsize=(8, 6))
        cm = confusion_matrix(y_test, y_pred)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                   xticklabels=['No Cascade', 'Cascade'],
                   yticklabels=['No Cascade', 'Cascade'])
        plt.title('Confusion Matrix - Impact Prediction Model', fontsize=14, fontweight='bold')
        plt.ylabel('Actual', fontsize=12)
        plt.xlabel('Predicted', fontsize=12)
        plt.tight_layout()
        plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("\n" + "=" * 70)
    
    def predict_impact(self, component, change_size=2, has_tests=True, 
                      mcp_context=None, verbose=True):
        """
        Predict the impact of changing a component
        
        Args:
            component: Name of component being changed
            change_size: 1=small, 2=medium, 3=large
            has_tests: Whether tests exist for this change
            mcp_context: Real-time context (load, failures, etc.)
            verbose: Print detailed output
        """
        
        if component not in self.graph.graph.nodes():
            print(f"❌ Component '{component}' not found in graph!")
            return None
        
        # Get component info
        comp_info = self.graph.get_component_info(component)
        metadata = comp_info['metadata']
        
        # Prepare features
        comp_type = 1 if metadata['type'] == 'API' else 0
        criticality_map = {"low": 1, "medium": 2, "high": 3, "critical": 4}
        criticality = criticality_map[metadata['criticality']]
        num_dependencies = comp_info['downstream_count']
        
        # Default context
        peak_hour = 0
        weekend = 0
        
        # Override with MCP context if provided
        if mcp_context:
            peak_hour = 1 if mcp_context.get('time_of_day') == 'peak' else 0
            weekend = 1 if mcp_context.get('day_of_week') in ['Saturday', 'Sunday'] else 0
        
        # Create prediction input
        X_pred = pd.DataFrame({
            'component_type': [comp_type],
            'criticality': [criticality],
            'num_dependencies': [num_dependencies],
            'peak_hour': [peak_hour],
            'weekend': [weekend],
            'change_size': [change_size],
            'has_tests': [1 if has_tests else 0]
        })
        
        # Base ML prediction
        base_prob = self.model.predict_proba(X_pred)[0][1]
        
        # Apply MCP context adjustments
        risk_multiplier = 1.0
        context_notes = []
        
        if mcp_context:
            # High load increases risk
            if mcp_context.get('current_load') == 'high':
                risk_multiplier *= 1.3
                context_notes.append("⚠️  System under HIGH LOAD (+30% risk)")
            elif mcp_context.get('current_load') == 'extreme':
                risk_multiplier *= 1.6
                context_notes.append("🔴 System under EXTREME LOAD (+60% risk)")
            
            # Recent failures in this component
            if component in mcp_context.get('recent_failures', []):
                risk_multiplier *= 1.8
                context_notes.append(f"🔴 '{component}' has RECENT FAILURES (+80% risk)")
            
            # Recent failures in downstream components
            downstream = comp_info['downstream']
            affected_with_history = [d for d in downstream 
                                    if d in mcp_context.get('recent_failures', [])]
            if affected_with_history:
                risk_multiplier *= 1.4
                context_notes.append(
                    f"⚠️  Downstream components with recent failures: "
                    f"{', '.join(affected_with_history[:3])} (+40% risk)"
                )
            
            # Deployment window restrictions
            if mcp_context.get('deployment_window') == 'restricted':
                context_notes.append("⏰ Deployment window: RESTRICTED (off-peak required)")
            
            # Active user count
            active_users = mcp_context.get('active_users', 0)
            if active_users > 10000:
                risk_multiplier *= 1.2
                context_notes.append(f"👥 High traffic: {active_users:,} active users (+20% risk)")
        
        # Calculate final adjusted risk
        adjusted_risk = min(base_prob * risk_multiplier, 1.0)
        
        # Print analysis if verbose
        if verbose:
            print("\n" + "=" * 70)
            print(f"🔍 IMPACT ANALYSIS: '{component}'")
            print("=" * 70)
            
            print(f"\n📋 COMPONENT DETAILS:")
            print(f"   Type: {metadata['type']}")
            print(f"   Criticality: {metadata['criticality']}")
            print(f"   Downstream dependencies: {num_dependencies}")
            if num_dependencies > 0:
                print(f"   Affected components: {', '.join(downstream[:5])}")
                if num_dependencies > 5:
                    print(f"                        ... and {num_dependencies - 5} more")
            
            print(f"\n🔧 CHANGE DETAILS:")
            change_size_labels = {1: "Small", 2: "Medium", 3: "Large"}
            print(f"   Change size: {change_size_labels[change_size]}")
            print(f"   Tests exist: {'Yes' if has_tests else 'No'}")
            
            if mcp_context:
                print(f"\n🌐 REAL-TIME CONTEXT:")
                for note in context_notes:
                    print(f"   {note}")
            
            print(f"\n📊 RISK ASSESSMENT:")
            print(f"   Base ML prediction: {base_prob*100:.1f}%")
            print(f"   Context multiplier: {risk_multiplier:.2f}x")
            print(f"   Final adjusted risk: {adjusted_risk*100:.1f}%")
            
            # Risk visualization
            risk_bar = "█" * int(adjusted_risk * 20)
            risk_empty = "░" * (20 - int(adjusted_risk * 20))
            print(f"   Risk level: [{risk_bar}{risk_empty}]")
            
            # Recommendation
            print(f"\n💡 RECOMMENDATION:")
            if adjusted_risk > 0.7:
                print(f"   🚨 HIGH RISK - BLOCK DEPLOYMENT")
                print(f"   Actions:")
                print(f"   • Delay until off-peak hours")
                print(f"   • Run complete E2E test suite")
                print(f"   • Prepare immediate rollback plan")
                print(f"   • Have senior engineer on standby")
                if mcp_context and mcp_context.get('deployment_window') == 'restricted':
                    print(f"   • Schedule for next available deployment window")
            elif adjusted_risk > 0.4:
                print(f"   ⚠️  MEDIUM RISK - PROCEED WITH CAUTION")
                print(f"   Actions:")
                print(f"   • Run targeted regression tests: {', '.join(downstream[:3])}...")
                print(f"   • Monitor closely for 30 minutes post-deploy")
                if affected_with_history:
                    print(f"   • Extra monitoring: {', '.join(affected_with_history[:2])}...")
                print(f"   • Have rollback plan ready")
            else:
                print(f"   ✅ LOW RISK - SAFE TO PROCEED")
                print(f"   Actions:")
                print(f"   • Standard deployment process")
                print(f"   • Run smoke tests post-deploy")
                print(f"   • Standard monitoring")
            
            print("\n" + "=" * 70 + "\n")
        
        return {
            'component': component,
            'base_risk': base_prob,
            'adjusted_risk': adjusted_risk,
            'risk_multiplier': risk_multiplier,
            'affected_components': comp_info['downstream'],
            'recommendation': 'BLOCK' if adjusted_risk > 0.7 else 'CAUTION' if adjusted_risk > 0.4 else 'PROCEED'
        }


def demo_scenario_1_low_risk():
    """Demo: Low-risk change during normal hours"""
    
    print("\n" + "🎯" * 35)
    print("SCENARIO 1: Low-Risk Change - UI Component During Normal Hours")
    print("🎯" * 35)
    
    graph = EcommerceComponentGraph()
    
    # Visualize with highlight
    graph.visualize(highlight_component="FilterPanel_UI", 
                   save_path="scenario1_graph.png")
    
    # Generate and train model
    data_gen = HistoricalDataGenerator(graph)
    training_data = data_gen.generate_training_data(n_samples=500)
    
    predictor = ImpactPredictor(graph)
    predictor.train(training_data)
    
    # MCP Context: Normal conditions
    mcp_context = {
        "current_load": "normal",
        "recent_failures": [],
        "active_users": 3000,
        "time_of_day": "normal",
        "day_of_week": "Tuesday",
        "deployment_window": "open"
    }
    
    # Predict impact
    result = predictor.predict_impact(
        component="FilterPanel_UI",
        change_size=1,  # Small change
        has_tests=True,
        mcp_context=mcp_context
    )


def demo_scenario_2_medium_risk():
    """Demo: Medium-risk change to Cart API"""
    
    print("\n" + "🎯" * 35)
    print("SCENARIO 2: Medium-Risk Change - CartAPI During Peak Hours")
    print("🎯" * 35)
    
    graph = EcommerceComponentGraph()
    
    # Visualize with highlight
    graph.visualize(highlight_component="CartAPI", 
                   save_path="scenario2_graph.png")
    
    # Generate and train model
    data_gen = HistoricalDataGenerator(graph)
    training_data = data_gen.generate_training_data(n_samples=500)
    
    predictor = ImpactPredictor(graph)
    predictor.train(training_data)
    
    # MCP Context: Peak hours, high load
    mcp_context = {
        "current_load": "high",
        "recent_failures": [],
        "active_users": 12000,
        "time_of_day": "peak",
        "day_of_week": "Friday",
        "deployment_window": "restricted"
    }
    
    # Predict impact
    result = predictor.predict_impact(
        component="CartAPI",
        change_size=2,  # Medium change
        has_tests=True,
        mcp_context=mcp_context
    )


def demo_scenario_3_high_risk():
    """Demo: High-risk change to Payment API with recent failures"""
    
    print("\n" + "🎯" * 35)
    print("SCENARIO 3: High-Risk Change - PaymentAPI with Recent Failures")
    print("🎯" * 35)
    
    graph = EcommerceComponentGraph()
    
    # Visualize with highlight
    graph.visualize(highlight_component="PaymentAPI", 
                   save_path="scenario3_graph.png")
    
    # Generate and train model
    data_gen = HistoricalDataGenerator(graph)
    training_data = data_gen.generate_training_data(n_samples=500)
    
    predictor = ImpactPredictor(graph)
    predictor.train(training_data)
    
    # MCP Context: Extreme conditions
    mcp_context = {
        "current_load": "extreme",
        "recent_failures": ["PaymentAPI", "OrderConfirmation_UI", "EmailNotificationAPI"],
        "active_users": 25000,
        "time_of_day": "peak",
        "day_of_week": "Friday",
        "deployment_window": "restricted"
    }
    
    # Predict impact
    result = predictor.predict_impact(
        component="PaymentAPI",
        change_size=3,  # Large change
        has_tests=False,  # No tests!
        mcp_context=mcp_context
    )


def demo_comparison_scenarios():
    """Compare multiple scenarios side by side"""
    
    print("\n" + "🎯" * 35)
    print("COMPARISON: Same Component, Different Contexts")
    print("🎯" * 35)
    
    graph = EcommerceComponentGraph()
    data_gen = HistoricalDataGenerator(graph)
    training_data = data_gen.generate_training_data(n_samples=500)
    
    predictor = ImpactPredictor(graph)
    predictor.train(training_data)
    
    component = "CheckoutAPI"
    
    scenarios = [
        {
            "name": "Best Case: Off-Peak, No Load",
            "context": {
                "current_load": "normal",
                "recent_failures": [],
                "active_users": 2000,
                "time_of_day": "normal",
                "day_of_week": "Tuesday",
                "deployment_window": "open"
            },
            "change_size": 1,
            "has_tests": True
        },
        {
            "name": "Typical Case: Normal Hours",
            "context": {
                "current_load": "normal",
                "recent_failures": [],
                "active_users": 8000,
                "time_of_day": "normal",
                "day_of_week": "Wednesday",
                "deployment_window": "open"
            },
            "change_size": 2,
            "has_tests": True
        },
        {
            "name": "Worst Case: Black Friday Peak",
            "context": {
                "current_load": "extreme",
                "recent_failures": ["PaymentAPI", "InventoryAPI"],
                "active_users": 50000,
                "time_of_day": "peak",
                "day_of_week": "Friday",
                "deployment_window": "restricted"
            },
            "change_size": 3,
            "has_tests": False
        }
    ]
    
    results = []
    for scenario in scenarios:
        print(f"\n{'='*70}")
        print(f"📋 {scenario['name']}")
        print(f"{'='*70}")
        
        result = predictor.predict_impact(
            component=component,
            change_size=scenario['change_size'],
            has_tests=scenario['has_tests'],
            mcp_context=scenario['context'],
            verbose=True
        )
        results.append(result)
    
    # Summary comparison
    print("\n" + "=" * 70)
    print("📊 RISK COMPARISON SUMMARY")
    print("=" * 70)
    print(f"\n{'Scenario':<35} {'Risk':<12} {'Recommendation':<12}")
    print("-" * 70)
    for scenario, result in zip(scenarios, results):
        risk_pct = f"{result['adjusted_risk']*100:.1f}%"
        print(f"{scenario['name']:<35} {risk_pct:<12} {result['recommendation']:<12}")
    
    # Visualization of risk comparison
    plt.figure(figsize=(12, 6))
    scenario_names = [s['name'] for s in scenarios]
    base_risks = [r['base_risk'] * 100 for r in results]
    adjusted_risks = [r['adjusted_risk'] * 100 for r in results]
    
    x = np.arange(len(scenario_names))
    width = 0.35
    
    plt.bar(x - width/2, base_risks, width, label='Base ML Risk', color='#87CEEB')
    plt.bar(x + width/2, adjusted_risks, width, label='Context-Adjusted Risk', color='#FF6B6B')
    
    plt.xlabel('Scenario', fontsize=12, fontweight='bold')
    plt.ylabel('Risk Probability (%)', fontsize=12, fontweight='bold')
    plt.title(f'Impact Risk Comparison - {component}', fontsize=14, fontweight='bold')
    plt.xticks(x, scenario_names, rotation=15, ha='right')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('risk_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()


def main():
    """Run all demonstration scenarios"""
    
    print("\n" + "🚀" * 35)
    print("E-COMMERCE IMPACT PREDICTION DEMONSTRATION")
    print("Modular Checks with AI & MCP Context Integration")
    print("🚀" * 35)
    
    # Run all scenarios
    demo_scenario_1_low_risk()
    demo_scenario_2_medium_risk()
    demo_scenario_3_high_risk()
    demo_comparison_scenarios()
    
    print("\n" + "✅" * 35)
    print("DEMONSTRATION COMPLETE!")
    print("✅" * 35)
    print("\nGenerated files:")
    print("  • confusion_matrix.png - Model performance visualization")
    print("  • scenario1_graph.png - Low-risk scenario dependency graph")
    print("  • scenario2_graph.png - Medium-risk scenario dependency graph")
    print("  • scenario3_graph.png - High-risk scenario dependency graph")
    print("  • risk_comparison.png - Risk comparison across scenarios")
    print("\n")


if __name__ == "__main__":
    main()
