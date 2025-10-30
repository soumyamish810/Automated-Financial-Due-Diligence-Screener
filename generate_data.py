import pandas as pd
import numpy as np

# --- Define Generation Parameters and Benchmarks ---
# --- *** THE ONLY CHANGE REQUIRED IS HERE *** ---
NUM_ROWS = 500 
# --------------------------------------------------
CURRENT_RATIO_BENCHMARK = 1.5
D_E_RATIO_BENCHMARK = 1.0

print(f"Starting Automated Due Diligence Data Generation for {NUM_ROWS} clients...")

# --- 1. Generate Base Data (Current Assets & Liabilities) ---
current_assets = np.random.randint(50000, 5000000, size=NUM_ROWS)

# Introduce random chance for low liquidity (CR < 1.5)
low_cr_indices = np.random.choice(NUM_ROWS, size=int(NUM_ROWS * 0.2), replace=False)
current_liabilities = current_assets / np.random.uniform(1.2, 3.5, size=NUM_ROWS) 
current_liabilities[low_cr_indices] = current_assets[low_cr_indices] / np.random.uniform(0.5, 1.4, size=len(low_cr_indices))
current_liabilities = np.round(current_liabilities)


# --- 2. Generate Base Data (Debt & Equity) ---
total_equity = np.random.randint(100000, 10000000, size=NUM_ROWS)

# Introduce random chance for high leverage (D/E > 1.0)
high_de_indices = np.random.choice(NUM_ROWS, size=int(NUM_ROWS * 0.2), replace=False)
total_debt = total_equity * np.random.uniform(0.3, 0.9, size=NUM_ROWS)
total_debt[high_de_indices] = total_equity[high_de_indices] * np.random.uniform(1.5, 4.0, size=len(high_de_indices))
total_debt = np.round(total_debt)


# --- 3. Assemble DataFrame ---
df = pd.DataFrame({
    'Client_ID': np.arange(1001, 1001 + NUM_ROWS),
    'Current_Assets': current_assets,
    'Current_Liabilities': current_liabilities,
    'Total_Debt': total_debt,
    'Total_Equity': total_equity
})

# --- 4. Automated Financial Ratio Calculation and Risk Flagging ---

# Current Ratio Calculation
df['Current_Ratio'] = df['Current_Assets'] / df['Current_Liabilities']
df['CR_Risk'] = np.where(df['Current_Ratio'] < CURRENT_RATIO_BENCHMARK, 
                        'Fail: Low Liquidity (CR < 1.5)', 
                        'Pass')

# Debt-to-Equity Ratio Calculation
epsilon = 1e-6 # To prevent division by zero
df['Total_Equity'] = df['Total_Equity'].replace(0, epsilon)
df['D_E_Ratio'] = df['Total_Debt'] / df['Total_Equity']
df['DE_Risk'] = np.where(df['D_E_Ratio'] > D_E_RATIO_BENCHMARK, 
                        'Fail: High Leverage (D/E > 1.0)', 
                        'Pass')

# Final Consolidated Risk Status: High Risk if ANY check failed
df['Final_Risk_Status'] = np.where(
    (df['CR_Risk'] != 'Pass') | (df['DE_Risk'] != 'Pass'),
    'High Risk - Review Required',
    'Low Risk - Automated Pass'
)

# --- 5. Export to Excel ---
OUTPUT_FILE_NAME = 'ClientData_500_Rows.xlsx'
report_cols = ['Client_ID', 'Current_Assets', 'Current_Liabilities', 'Current_Ratio', 
               'Total_Debt', 'Total_Equity', 'D_E_Ratio', 'Final_Risk_Status']

df[report_cols].to_excel(OUTPUT_FILE_NAME, index=False)

# --- Final Console Output ---
print(f"\n✅ Automated Due Diligence Process Complete.")
print(f"Report successfully saved as: {OUTPUT_FILE_NAME}")
print(f"Total High Risk Clients flagged: {df['Final_Risk_Status'].str.contains('High Risk').sum()} out of {NUM_ROWS}")

print("\n--- Sample of the Final Output (5 random rows) ---")
print(df[['Client_ID', 'Current_Ratio', 'D_E_Ratio', 'Final_Risk_Status']].sample(5))