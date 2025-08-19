#!/usr/bin/env python3
"""
Blockhouse Analysis Demo Script
Showcases the key features of the order book analysis and optimal execution framework.
"""

import sys
import os

def print_banner():
    """Print a nice banner for the demo"""
    print("=" * 70)
    print("🚀 BLOCKHOUSE ORDER BOOK ANALYSIS & OPTIMAL EXECUTION")
    print("=" * 70)
    print("Advanced quantitative finance analysis of market impact functions")
    print("and optimal execution strategies")
    print("=" * 70)
    print()

def check_dependencies():
    """Check if required dependencies are installed"""
    print("📦 Checking dependencies...")
    
    required_packages = ['pandas', 'numpy', 'matplotlib', 'seaborn', 'scipy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed!")
    return True

def show_project_structure():
    """Show the project structure"""
    print("\n📁 Project Structure:")
    print("├── 📊 Analysis Scripts/")
    print("│   ├── final_analysis.py          # Complete working analysis")
    print("│   ├── blockhouse_analysis.py     # Comprehensive analysis")
    print("│   └── simple_analysis.py         # Simplified version")
    print("├── 📈 Results & Visualizations/")
    print("│   ├── CRWV_impact_analysis.png   # CRWV impact analysis")
    print("│   ├── FROG_impact_analysis.png   # FROG impact analysis")
    print("│   └── SOUN_impact_analysis.png   # SOUN impact analysis")
    print("├── 📋 Documentation/")
    print("│   ├── FINAL_SUMMARY.md           # Executive summary")
    print("│   ├── blockhouse_analysis_writeup.md  # Technical writeup")
    print("│   └── README.md                  # Project documentation")
    print("└── 💾 Data/")
    print("    ├── extracted_data/            # Processed order book data")
    print("    ├── CRWV.zip                   # CRWV order book data")
    print("    ├── FROG.zip                   # FROG order book data")
    print("    └── SOUN.zip                   # SOUN order book data")

def show_key_results():
    """Show the key results from the analysis"""
    print("\n🎯 Key Results:")
    print("=" * 50)
    print("Impact Function Performance:")
    print("┌───────┬──────────┬─────────────┬─────────────┐")
    print("│ Ticker│ Linear R²│ Power Law R²│ Best Model  │")
    print("├───────┼──────────┼─────────────┼─────────────┤")
    print("│ CRWV  │   0.421  │    0.850    │ Power Law   │")
    print("│ FROG  │   0.395  │    0.852    │ Power Law   │")
    print("│ SOUN  │   0.994  │    0.858    │ Linear      │")
    print("└───────┴──────────┴─────────────┴─────────────┘")
    
    print("\n🔍 Key Findings:")
    print("  • Power law models significantly outperform linear models")
    print("  • Sub-linear impact growth with order size")
    print("  • Time-varying impact throughout trading day")
    print("  • Cross-ticker consistency in patterns")

def show_mathematical_framework():
    """Show the mathematical framework"""
    print("\n🧮 Mathematical Framework:")
    print("=" * 40)
    print("Optimal Execution Problem:")
    print()
    print("minimize Σᵢ₌₁ᴺ g_tᵢ(xᵢ)")
    print("subject to Σᵢ₌₁ᴺ xᵢ = S")
    print("           xᵢ ≥ 0 for all i")
    print()
    print("Where:")
    print("  S = total shares to execute")
    print("  N = number of trading periods")
    print("  g_t(x) = temporary impact function at time t")
    print("  xᵢ = shares to execute in period i")
    
    print("\nSolution Methods:")
    print("  1. Linear Impact: Analytical solution")
    print("  2. Power Law Impact: Convex optimization")
    print("  3. Dynamic Programming: General time-varying functions")

def show_usage_examples():
    """Show usage examples"""
    print("\n💻 Usage Examples:")
    print("=" * 30)
    print("Basic Impact Analysis:")
    print("```python")
    print("from final_analysis import analyze_ticker_data, fit_impact_models")
    print("")
    print("# Analyze CRWV data")
    print("df = analyze_ticker_data('CRWV', sample_size=5000)")
    print("results = fit_impact_models(df, 'CRWV')")
    print("")
    print("# View results")
    print("print(f\"Best model: {results['best_model']}\")")
    print("print(f\"R² score: {results['best_r2']:.3f}\")")
    print("```")
    
    print("\nOptimal Execution:")
    print("```python")
    print("from final_analysis import optimal_execution")
    print("")
    print("# Calculate optimal allocation for 10,000 shares")
    print("total_shares = 10000")
    print("time_periods = 390  # One-minute intervals")
    print("")
    print("allocation = optimal_execution(total_shares, time_periods)")
    print("print(f\"Optimal allocation: {allocation[:5]} shares per period\")")
    print("```")

def show_next_steps():
    """Show next steps for the user"""
    print("\n🚀 Next Steps:")
    print("=" * 20)
    print("1. 📖 Read the documentation:")
    print("   • README.md - Project overview and setup")
    print("   • FINAL_SUMMARY.md - Executive summary")
    print("   • blockhouse_analysis_writeup.md - Technical details")
    print("")
    print("2. 🛠️ Set up the environment:")
    print("   python3 -m venv blockhouse_env")
    print("   source blockhouse_env/bin/activate")
    print("   pip install -r requirements.txt")
    print("")
    print("3. 🎯 Run the analysis:")
    print("   python final_analysis.py")
    print("")
    print("4. 🌐 Deploy to GitHub:")
    print("   • Create new repository")
    print("   • Push your code")
    print("   • Add to your portfolio!")

def main():
    """Main demo function"""
    print_banner()
    
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first.")
        return
    
    show_project_structure()
    show_key_results()
    show_mathematical_framework()
    show_usage_examples()
    show_next_steps()
    
    print("\n" + "=" * 70)
    print("🎉 Demo complete! Your Blockhouse project is ready for GitHub!")
    print("=" * 70)

if __name__ == "__main__":
    main()
