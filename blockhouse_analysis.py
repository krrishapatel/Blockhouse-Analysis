#!/usr/bin/env python3
"""
Blockhouse Work Trial Task - Order Book Analysis and Temporary Impact Modeling

This script analyzes order book data for CRWV, FROG, and SOUN tickers to:
1. Model the temporary impact function g_t(x)
2. Formulate mathematical framework for optimal execution strategy
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.optimize import minimize
import warnings
warnings.filterwarnings('ignore')

# Set style for better plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class OrderBookAnalyzer:
    def __init__(self, data_dir="extracted_data"):
        self.data_dir = data_dir
        self.tickers = ['CRWV', 'FROG', 'SOUN']
        self.data = {}
        
    def load_data(self, ticker, sample_size=10000):
        """Load and sample data for a given ticker"""
        import glob
        import os
        
        files = glob.glob(f"{self.data_dir}/{ticker}/*.csv")
        if not files:
            print(f"No data files found for {ticker}")
            return None
            
        # Load first file as sample
        df = pd.read_csv(files[0])
        
        # Sample data to make analysis manageable
        if len(df) > sample_size:
            df = df.sample(n=sample_size, random_state=42)
            
        return df
    
    def calculate_mid_price(self, row):
        """Calculate mid price from best bid and ask"""
        bid_px_00 = row['bid_px_00']
        ask_px_00 = row['ask_px_00']
        
        if pd.isna(bid_px_00) or pd.isna(ask_px_00):
            return np.nan
            
        return (bid_px_00 + ask_px_00) / 2
    
    def calculate_spread(self, row):
        """Calculate bid-ask spread"""
        bid_px_00 = row['bid_px_00']
        ask_px_00 = row['ask_px_00']
        
        if pd.isna(bid_px_00) or pd.isna(ask_px_00):
            return np.nan
            
        return ask_px_00 - bid_px_00
    
    def simulate_market_impact(self, row, order_size, side='buy'):
        """
        Simulate market impact for a given order size
        Returns the average execution price and slippage
        """
        if side == 'buy':
            # Buy side - walk up the ask ladder
            prices = []
            sizes = []
            
            for i in range(10):  # Check up to 10 levels
                ask_px = row[f'ask_px_{i:02d}']
                ask_sz = row[f'ask_sz_{i:02d}']
                
                if pd.notna(ask_px) and ask_sz > 0:
                    prices.append(ask_px)
                    sizes.append(ask_sz)
            
            if not prices:
                return np.nan, np.nan
                
            # Calculate weighted average price
            remaining_size = order_size
            total_cost = 0
            executed_size = 0
            
            for price, size in zip(prices, sizes):
                if remaining_size <= 0:
                    break
                    
                executed = min(remaining_size, size)
                total_cost += executed * price
                executed_size += executed
                remaining_size -= executed
            
            if executed_size == 0:
                return np.nan, np.nan
                
            avg_price = total_cost / executed_size
            mid_price = self.calculate_mid_price(row)
            slippage = avg_price - mid_price if pd.notna(mid_price) else np.nan
            
            return avg_price, slippage
            
        else:
            # Sell side - walk down the bid ladder
            prices = []
            sizes = []
            
            for i in range(10):  # Check up to 10 levels
                bid_px = row[f'bid_px_{i:02d}']
                bid_sz = row[f'bid_sz_{i:02d}']
                
                if pd.notna(bid_px) and bid_sz > 0:
                    prices.append(bid_px)
                    sizes.append(bid_sz)
            
            if not prices:
                return np.nan, np.nan
                
            # Calculate weighted average price
            remaining_size = order_size
            total_cost = 0
            executed_size = 0
            
            for price, size in zip(prices, sizes):
                if remaining_size <= 0:
                    break
                    
                executed = min(remaining_size, size)
                total_cost += executed * price
                executed_size += executed
                remaining_size -= executed
            
            if executed_size == 0:
                return np.nan, np.nan
                
            avg_price = total_cost / executed_size
            mid_price = self.calculate_mid_price(row)
            slippage = mid_price - avg_price if pd.notna(mid_price) else np.nan
            
            return avg_price, slippage
    
    def fit_impact_models(self, ticker):
        """Fit different models for temporary impact function g_t(x)"""
        df = self.load_data(ticker)
        if df is None:
            return None
            
        print(f"Analyzing {ticker} with {len(df)} data points")
        
        # Calculate mid prices and spreads
        df['mid_price'] = df.apply(self.calculate_mid_price, axis=1)
        df['spread'] = df.apply(self.calculate_spread, axis=1)
        
        # Remove rows with invalid data
        df = df.dropna(subset=['mid_price', 'spread'])
        
        # Test different order sizes
        order_sizes = [100, 500, 1000, 2000, 5000, 10000]
        results = []
        
        for size in order_sizes:
            avg_slippages = []
            
            for _, row in df.iterrows():
                _, slippage = self.simulate_market_impact(row, size, 'buy')
                if pd.notna(slippage):
                    avg_slippages.append(slippage)
            
            if avg_slippages:
                mean_slippage = np.mean(avg_slippages)
                results.append({
                    'order_size': size,
                    'mean_slippage': mean_slippage,
                    'std_slippage': np.std(avg_slippages)
                })
        
        results_df = pd.DataFrame(results)
        
        # Fit different models
        models = {}
        
        # Linear model: g(x) = βx
        if len(results_df) > 1:
            slope, intercept, r_value, p_value, std_err = stats.linregress(
                results_df['order_size'], results_df['mean_slippage']
            )
            models['linear'] = {
                'beta': slope,
                'r_squared': r_value**2,
                'p_value': p_value
            }
        
        # Power law model: g(x) = αx^γ
        if len(results_df) > 1:
            log_x = np.log(results_df['order_size'])
            log_y = np.log(results_df['mean_slippage'])
            
            slope, intercept, r_value, p_value, std_err = stats.linregress(log_x, log_y)
            models['power_law'] = {
                'alpha': np.exp(intercept),
                'gamma': slope,
                'r_squared': r_value**2,
                'p_value': p_value
            }
        
        # Square root model: g(x) = κ√x
        if len(results_df) > 1:
            sqrt_x = np.sqrt(results_df['order_size'])
            
            slope, intercept, r_value, p_value, std_err = stats.linregress(
                sqrt_x, results_df['mean_slippage']
            )
            models['sqrt'] = {
                'kappa': slope,
                'r_squared': r_value**2,
                'p_value': p_value
            }
        
        return results_df, models
    
    def plot_impact_analysis(self, ticker, results_df, models):
        """Plot the impact analysis results"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle(f'Temporary Impact Analysis for {ticker}', fontsize=16)
        
        # Plot 1: Raw data
        axes[0, 0].scatter(results_df['order_size'], results_df['mean_slippage'], 
                          alpha=0.7, s=100)
        axes[0, 0].set_xlabel('Order Size')
        axes[0, 0].set_ylabel('Mean Slippage ($)')
        axes[0, 0].set_title('Raw Impact Data')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Plot 2: Linear fit
        if 'linear' in models:
            x_range = np.linspace(results_df['order_size'].min(), 
                                results_df['order_size'].max(), 100)
            y_linear = models['linear']['beta'] * x_range
            axes[0, 1].plot(x_range, y_linear, 'r-', label=f'Linear: β={models["linear"]["beta"]:.6f}')
            axes[0, 1].scatter(results_df['order_size'], results_df['mean_slippage'], 
                              alpha=0.7, s=100)
            axes[0, 1].set_xlabel('Order Size')
            axes[0, 1].set_ylabel('Mean Slippage ($)')
            axes[0, 1].set_title(f'Linear Model (R²={models["linear"]["r_squared"]:.3f})')
            axes[0, 1].legend()
            axes[0, 1].grid(True, alpha=0.3)
        
        # Plot 3: Power law fit
        if 'power_law' in models:
            x_range = np.linspace(results_df['order_size'].min(), 
                                results_df['order_size'].max(), 100)
            y_power = models['power_law']['alpha'] * (x_range ** models['power_law']['gamma'])
            axes[1, 0].plot(x_range, y_power, 'g-', 
                           label=f'Power: α={models["power_law"]["alpha"]:.6f}, γ={models["power_law"]["gamma"]:.3f}')
            axes[1, 0].scatter(results_df['order_size'], results_df['mean_slippage'], 
                              alpha=0.7, s=100)
            axes[1, 0].set_xlabel('Order Size')
            axes[1, 0].set_ylabel('Mean Slippage ($)')
            axes[1, 0].set_title(f'Power Law Model (R²={models["power_law"]["r_squared"]:.3f})')
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
        
        # Plot 4: Square root fit
        if 'sqrt' in models:
            x_range = np.linspace(results_df['order_size'].min(), 
                                results_df['order_size'].max(), 100)
            y_sqrt = models['sqrt']['kappa'] * np.sqrt(x_range)
            axes[1, 1].plot(x_range, y_sqrt, 'b-', 
                           label=f'Sqrt: κ={models["sqrt"]["kappa"]:.6f}')
            axes[1, 1].scatter(results_df['order_size'], results_df['mean_slippage'], 
                              alpha=0.7, s=100)
            axes[1, 1].set_xlabel('Order Size')
            axes[1, 1].set_ylabel('Mean Slippage ($)')
            axes[1, 1].set_title(f'Square Root Model (R²={models["sqrt"]["r_squared"]:.3f})')
            axes[1, 1].legend()
            axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{ticker}_impact_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def optimal_execution_framework(self, S, N=390, ticker='CRWV'):
        """
        Mathematical framework for optimal execution
        Minimize total temporary impact subject to sum(x_i) = S
        """
        print(f"\nOptimal Execution Framework for {ticker}")
        print(f"Total shares to execute: S = {S}")
        print(f"Number of periods: N = {N}")
        
        # Load data and fit impact model
        results_df, models = self.fit_impact_models(ticker)
        if results_df is None:
            return None
        
        # Use the best fitting model
        best_model = max(models.items(), key=lambda x: x[1]['r_squared'])
        print(f"Best fitting model: {best_model[0]} (R² = {best_model[1]['r_squared']:.3f})")
        
        # Mathematical formulation
        print("\nMathematical Formulation:")
        print("Objective: Minimize Σᵢ g_t(xᵢ)")
        print("Subject to: Σᵢ xᵢ = S")
        print("           xᵢ ≥ 0 for all i")
        
        if best_model[0] == 'linear':
            beta = best_model[1]['beta']
            print(f"Linear model: g_t(x) = {beta:.6f} * x")
            print("Optimal solution: xᵢ = S/N (uniform allocation)")
            
        elif best_model[0] == 'power_law':
            alpha = best_model[1]['alpha']
            gamma = best_model[1]['gamma']
            print(f"Power law model: g_t(x) = {alpha:.6f} * x^{gamma:.3f}")
            
        elif best_model[0] == 'sqrt':
            kappa = best_model[1]['kappa']
            print(f"Square root model: g_t(x) = {kappa:.6f} * √x")
        
        # Simple optimization example
        print("\nOptimization Example:")
        print("For uniform allocation: xᵢ = S/N")
        uniform_allocation = S / N
        print(f"Each period allocation: {uniform_allocation:.2f} shares")
        
        if best_model[0] == 'linear':
            total_impact = N * best_model[1]['beta'] * uniform_allocation
            print(f"Total impact: {total_impact:.4f}")
        
        return best_model

def main():
    """Main analysis function"""
    analyzer = OrderBookAnalyzer()
    
    print("=== Blockhouse Work Trial Task Analysis ===\n")
    
    # Analyze each ticker
    all_results = {}
    
    for ticker in analyzer.tickers:
        print(f"\n{'='*50}")
        print(f"Analyzing {ticker}")
        print(f"{'='*50}")
        
        try:
            results_df, models = analyzer.fit_impact_models(ticker)
            if results_df is not None:
                analyzer.plot_impact_analysis(ticker, results_df, models)
                all_results[ticker] = {'results': results_df, 'models': models}
                
                # Print model comparison
                print(f"\nModel Comparison for {ticker}:")
                for model_name, model_params in models.items():
                    print(f"  {model_name}: R² = {model_params['r_squared']:.3f}")
                
        except Exception as e:
            print(f"Error analyzing {ticker}: {e}")
    
    # Optimal execution framework
    print(f"\n{'='*50}")
    print("OPTIMAL EXECUTION FRAMEWORK")
    print(f"{'='*50}")
    
    # Example with S = 10000 shares
    S = 10000
    for ticker in analyzer.tickers:
        if ticker in all_results:
            analyzer.optimal_execution_framework(S, N=390, ticker=ticker)

if __name__ == "__main__":
    main() 