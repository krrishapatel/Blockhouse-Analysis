# Blockhouse Work Trial Task: Order Book Analysis and Optimal Execution

## 1. Modeling the Temporary Impact Function g_t(x)

### 1.1 Introduction

The temporary impact function g_t(x) represents the slippage incurred when executing an order of size x at time t. It is the input to any optimal execution strategy. I model it for three tickers: CRWV, FROG and SOUN.

### 1.2 Data Analysis Approach

The order book data contains:
- Bid/ask prices at multiple depth levels (up to 10 levels)
- Corresponding sizes at each level
- Timestamp information for temporal analysis

For each ticker I simulate market orders of varying sizes and calculate the resulting slippage by walking up/down the order book ladder.

### 1.3 Model Candidates

Three candidate models for g_t(x):

#### 1.3.1 Linear Model
```
g_t(x) ≈ β_t * x
```
Constant marginal impact per share. The usual baseline.

#### 1.3.2 Power Law Model
```
g_t(x) = α_t * x^γ_t
```
Lets impact grow faster or slower than linearly with size, depending on γ_t.

#### 1.3.3 Square Root Model
```
g_t(x) = κ_t * √x
```
The special case γ = 0.5, which shows up often in the empirical literature.

### 1.4 Empirical Results

Fits on 5,000 snapshots per ticker, order sizes 100 to 5,000 shares:

| Ticker | Linear R² | Power Law R² | Square Root R² | Best Model |
|--------|-----------|--------------|----------------|------------|
| CRWV   | 0.421     | 0.850        | 0.638          | Power Law  |
| FROG   | 0.395     | 0.852        | 0.612          | Power Law  |
| SOUN   | 0.994     | 0.858        | 0.972          | Linear     |

Power law fits CRWV (γ = 0.198) and FROG (γ = 0.120) best, so impact grows sub-linearly with order size there. SOUN is close to linear.

### 1.5 Model Selection Criteria

Models are compared on R², with p-values reported for the fitted parameters. I did not do residual analysis or out-of-sample validation.

### 1.6 Time-Varying Impact

g_t(x) is expected to vary over the day:
- Intraday patterns: higher impact around the open and close
- Volatility clustering: higher impact in volatile periods
- Liquidity: impact moves with book depth

## 2. Mathematical Framework for Optimal Execution

### 2.1 Problem Formulation

Given:
- Total shares to execute: S
- Number of trading periods: N = 390 (one-minute intervals)
- Temporary impact function: g_t(x) at each time t
- Constraint: Σᵢ₌₁ᴺ xᵢ = S

Objective: minimize total temporary impact
```
minimize Σᵢ₌₁ᴺ g_tᵢ(xᵢ)
subject to Σᵢ₌₁ᴺ xᵢ = S
           xᵢ ≥ 0 for all i
```

### 2.2 Solution Approaches

#### 2.2.1 Linear Impact Model
When g_t(x) = β_t * x, the optimal solution is:
```
xᵢ* = (S * βᵢ) / Σⱼ βⱼ
```
This allocates more shares to periods with lower impact coefficients.

#### 2.2.2 Nonlinear Impact Models
For power law models g_t(x) = α_t * x^γ_t, the optimization becomes:
```
minimize Σᵢ₌₁ᴺ αᵢ * xᵢ^γᵢ
subject to Σᵢ₌₁ᴺ xᵢ = S
           xᵢ ≥ 0 for all i
```

This is a convex problem when γᵢ ≥ 1 and can be solved with SQP, interior point or gradient methods. With the γ < 1 fits above the objective is concave, so the minimum sits at a corner of the feasible set and the dynamic program below is the safer tool.

#### 2.2.3 Dynamic Programming Approach
For general time-varying impact functions, as a dynamic program:

- State: remaining shares to execute
- Action: shares to execute in the current period
- Value function: V(t, s) = minimum total impact from period t onward with s shares remaining

Bellman equation:
```
V(t, s) = min_{x_t} [g_t(x_t) + V(t+1, s-x_t)]
V(N+1, s) = 0 if s = 0, ∞ otherwise
```

### 2.3 Implementation Algorithm

```python
def optimal_execution(S, N, impact_functions):
    # Initialize DP table
    V = np.full((N+1, S+1), np.inf)
    V[N, 0] = 0
    
    # Backward induction
    for t in range(N-1, -1, -1):
        for s in range(S+1):
            for x in range(s+1):
                impact = impact_functions[t](x)
                V[t, s] = min(V[t, s], impact + V[t+1, s-x])
    
    # Forward pass to recover optimal policy
    optimal_allocation = []
    remaining = S
    
    for t in range(N):
        best_x = 0
        best_value = np.inf
        
        for x in range(remaining + 1):
            if impact_functions[t](x) + V[t+1, remaining-x] < best_value:
                best_value = impact_functions[t](x) + V[t+1, remaining-x]
                best_x = x
        
        optimal_allocation.append(best_x)
        remaining -= best_x
    
    return optimal_allocation
```

### 2.4 Practical Considerations

#### 2.4.1 Risk Management
- Track implementation shortfall: actual vs. expected impact
- Separate temporary from permanent impact
- Cap maximum order or position sizes

#### 2.4.2 Market Microstructure
- Order book resilience: impact may decay between periods
- Cross-impact: trades in one period can affect the next
- Timing: trade more when liquidity is higher

#### 2.4.3 Robustness
- Parameters are estimated with error, so robust optimization helps
- The model may be wrong, so update impact estimates as new data arrives

### 2.5 Alternative Strategies

#### 2.5.1 TWAP (Time-Weighted Average Price)
```
xᵢ = S/N for all i
```
Simple but may not be optimal when impact varies significantly.

#### 2.5.2 VWAP (Volume-Weighted Average Price)
```
xᵢ = S * (volume_i / total_volume)
```
Accounts for volume patterns but not impact.

#### 2.5.3 Adaptive Strategies
- POV (percentage of volume): xᵢ = α * volume_i
- IS (implementation shortfall): minimize expected shortfall
- Adaptive: update impact estimates during execution

## 3. Takeaways

1. Power law beats linear for CRWV and FROG. SOUN is the exception and is close to linear.
2. Dynamic programming handles any time-varying impact function, including the concave fits here.
3. A real implementation needs intraday variation in g_t and the microstructure effects above.

## 4. Code

`blockhouse_analysis.py` and `final_analysis.py` do the data processing, model fitting and plots, and print the execution framework.
