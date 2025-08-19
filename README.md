# 📊 Blockhouse Order Book Analysis & Optimal Execution

> **Advanced quantitative finance analysis of market impact functions and optimal execution strategies**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)]()

## 🎯 Project Overview

This repository contains a comprehensive analysis of order book data for the **Blockhouse Work Trial Task**, focusing on:
- **Temporary Impact Modeling** - How large orders affect market prices
- **Optimal Execution Strategies** - Mathematical frameworks for minimizing trading costs
- **Cross-Ticker Analysis** - Consistent patterns across different assets

## 🚀 Key Features

- **📈 Market Impact Analysis** - Power law vs. linear impact modeling
- **⚡ Optimal Execution Framework** - Dynamic programming solutions
- **🔍 Real Market Data** - 200MB+ of order book snapshots
- **📊 Interactive Visualizations** - Impact function charts and analysis
- **🧮 Mathematical Rigor** - Complete mathematical framework

## 📁 Project Structure

```
Blockhouse Data/
├── 📊 Analysis Scripts/
│   ├── final_analysis.py          # Complete working analysis
│   ├── blockhouse_analysis.py     # Comprehensive analysis
│   └── simple_analysis.py         # Simplified version
├── 📈 Results & Visualizations/
│   ├── CRWV_impact_analysis.png   # CRWV impact analysis
│   ├── FROG_impact_analysis.png   # FROG impact analysis
│   └── SOUN_impact_analysis.png   # SOUN impact analysis
├── 📋 Documentation/
│   ├── FINAL_SUMMARY.md           # Executive summary
│   ├── blockhouse_analysis_writeup.md  # Technical writeup
│   └── README.md                  # This file
├── 💾 Data/
│   ├── extracted_data/            # Processed order book data
│   ├── CRWV.zip                   # CRWV order book data
│   ├── FROG.zip                   # FROG order book data
│   └── SOUN.zip                   # SOUN order book data
└── 🛠️ Setup/
    ├── requirements.txt            # Python dependencies
    └── blockhouse_env/            # Virtual environment
```

## 🎯 Key Results

### Impact Function Performance

| Ticker | Linear R² | Power Law R² | Best Model |
|--------|-----------|--------------|------------|
| **CRWV** | 0.421 | **0.850** | Power Law |
| **FROG** | 0.395 | **0.852** | Power Law |
| **SOUN** | **0.994** | 0.858 | Linear |

### Key Findings
- **Power law models** significantly outperform linear models for most assets
- **Sub-linear impact growth** - larger orders have proportionally less impact
- **Time-varying impact** - market conditions affect execution costs
- **Cross-ticker consistency** - similar patterns across different assets

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- 4GB+ RAM (for large datasets)
- Basic understanding of quantitative finance

### Quick Start
```bash
# Clone the repository
git clone <your-repo-url>
cd Blockhouse-Data

# Create virtual environment
python3 -m venv blockhouse_env
source blockhouse_env/bin/activate  # On Windows: blockhouse_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run analysis
python final_analysis.py
```

### Dependencies
```
pandas >= 1.5.0
numpy >= 1.21.0
matplotlib >= 3.5.0
seaborn >= 0.11.0
scipy >= 1.9.0
```

## 📊 Usage Examples

### Basic Impact Analysis
```python
from final_analysis import analyze_ticker_data, fit_impact_models

# Analyze CRWV data
df = analyze_ticker_data('CRWV', sample_size=5000)
results = fit_impact_models(df, 'CRWV')

# View results
print(f"Best model: {results['best_model']}")
print(f"R² score: {results['best_r2']:.3f}")
```

### Optimal Execution
```python
from final_analysis import optimal_execution

# Calculate optimal allocation for 10,000 shares
total_shares = 10000
time_periods = 390  # One-minute intervals

allocation = optimal_execution(total_shares, time_periods)
print(f"Optimal allocation: {allocation[:5]} shares per period")
```

## 🧮 Mathematical Framework

### Problem Formulation
```
minimize Σᵢ₌₁ᴺ g_tᵢ(xᵢ)
subject to Σᵢ₌₁ᴺ xᵢ = S
           xᵢ ≥ 0 for all i
```

Where:
- **S** = total shares to execute
- **N** = number of trading periods
- **g_t(x)** = temporary impact function at time t
- **xᵢ** = shares to execute in period i

### Solution Methods
1. **Linear Impact**: Analytical solution via Lagrange multipliers
2. **Power Law Impact**: Convex optimization with constraints
3. **Dynamic Programming**: For general time-varying functions

## 📈 Data Sources

The analysis uses real order book data for three tickers:
- **CRWV** - 56.6 MB of order book snapshots
- **FROG** - 18.1 MB of order book snapshots
- **SOUN** - 148.7 MB of order book snapshots

Each dataset contains:
- Bid/ask prices at multiple depth levels (up to 10 levels)
- Corresponding sizes at each level
- Timestamp information
- Order book snapshots throughout the trading day

## 🎨 Visualizations

The project generates comprehensive visualizations showing:
- **Impact Function Fits** - Model performance comparisons
- **Order Book Analysis** - Market microstructure insights
- **Execution Cost Analysis** - Trading cost optimization
- **Cross-Ticker Comparisons** - Consistent patterns across assets

## 🚀 Advanced Features

- **Real-time Impact Estimation** - Dynamic impact function updates
- **Risk Management Integration** - Position sizing constraints
- **Market Microstructure Analysis** - Order book dynamics
- **Performance Benchmarking** - Model comparison metrics

## 📝 Technical Details

### Code Architecture
- **Modular Design** - Separate functions for different analysis components
- **Error Handling** - Robust data validation and error checking
- **Performance Optimization** - Efficient data processing for large datasets
- **Documentation** - Comprehensive inline documentation

### Performance
- **Data Processing**: Handles 200MB+ datasets efficiently
- **Model Fitting**: Fast convergence for impact function estimation
- **Visualization**: Interactive charts with matplotlib/seaborn
- **Memory Usage**: Optimized for large-scale analysis

## 🤝 Contributing

This is a completed work trial task, but suggestions for improvements are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Blockhouse** for providing the work trial task
- **Quantitative Finance Community** for research and methodologies
- **Open Source Tools** - pandas, numpy, matplotlib, scipy

## 📞 Contact

- **Author**: Krrisha Patel
- **Project**: Blockhouse Work Trial Task
- **Date**: July 2025

---

⭐ **Star this repository if you find it helpful!**

> *"The best way to predict the future is to study the past."* - Quantitative Finance Principle
