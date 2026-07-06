import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_synthetic_data(num_records=50000):
    print(f"Generating {num_records} synthetic e-commerce transactions...")
    np.random.seed(42)
    random.seed(42)
    
    # Basic attributes
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Toys', 'Health & Beauty']
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Bank Transfer', 'Crypto']
    devices = ['Mobile', 'Desktop', 'Tablet']
    locations = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Miami', 'Seattle', 'International']
    
    # Generate dates over the last year
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    data = []
    for i in range(num_records):
        txn_date = start_date + timedelta(seconds=random.randint(0, int((end_date - start_date).total_seconds())))
        amount = round(random.uniform(5.0, 1500.0), 2)
        category = random.choice(categories)
        payment = random.choice(payment_methods)
        age = random.randint(18, 75)
        location = random.choice(locations)
        device = random.choice(devices)
        
        # Account Age
        account_age_days = random.randint(0, 1800)
        
        # Shipping and Billing Match
        addresses_match = random.choices([True, False], weights=[0.85, 0.15])[0]
        
        # IP consistency (simplification: true/false if IP matches expected region)
        ip_consistent = random.choices([True, False], weights=[0.9, 0.1])[0]
        
        # Determine Fraud based on specific patterns (Root causes & Anomalies)
        is_fraud = False
        fraud_prob = 0.01 # Base fraud rate 1%
        
        # Pattern 1 (Root Cause): Accounts <7 days old + Mismatched addresses + Electronics
        if account_age_days < 7 and not addresses_match and category == 'Electronics':
            fraud_prob = 0.40 # 40% fraud rate as specified
            
        # Pattern 2 (Anomaly): Odd hours (2AM - 4AM) + High Value + New Account
        if 2 <= txn_date.hour <= 4 and amount > 500 and account_age_days < 30:
            fraud_prob = 0.35
            
        # Pattern 3 (Gap Analysis): Low value but highly suspicious (testing threshold rules)
        if amount < 20 and not ip_consistent and not addresses_match:
            fraud_prob = 0.25
            
        if random.random() < fraud_prob:
            is_fraud = True
            
        data.append({
            'Transaction_ID': f"TXN_{100000 + i}",
            'Transaction_Date': txn_date,
            'Transaction_Hour': txn_date.hour,
            'Amount_USD': amount,
            'Product_Category': category,
            'Payment_Method': payment,
            'Customer_Age': age,
            'Customer_Location': location,
            'Device_Used': device,
            'Account_Age_Days': account_age_days,
            'Addresses_Match': addresses_match,
            'IP_Consistent': ip_consistent,
            'Is_Fraud': int(is_fraud)
        })
        
    df = pd.DataFrame(data)
    
    # Feature Engineering for Dashboard
    df['Month_Year'] = df['Transaction_Date'].dt.to_period('M').astype(str)
    df['Risk_Flag_NewAccount_AddressMismatch'] = ((df['Account_Age_Days'] < 7) & (~df['Addresses_Match'])).astype(int)
    
    return df

def create_excel_dashboard(df, output_path='Ecommerce_Risk_Investigation_Data.xlsx'):
    print(f"Saving data to {output_path}...")
    
    # Create a Pandas Excel writer using XlsxWriter as the engine.
    with pd.ExcelWriter(output_path, engine='xlsxwriter') as writer:
        # Sheet 1: Raw Data
        df.to_excel(writer, sheet_name='Raw_Data', index=False)
        
        # Sheet 2: Fraud Rate by Category & Payment (Root Cause)
        root_cause = df.groupby(['Product_Category', 'Payment_Method']).agg(
            Total_Transactions=('Transaction_ID', 'count'),
            Fraudulent_Transactions=('Is_Fraud', 'sum')
        ).reset_index()
        root_cause['Fraud_Rate_%'] = (root_cause['Fraudulent_Transactions'] / root_cause['Total_Transactions'] * 100).round(2)
        root_cause.to_excel(writer, sheet_name='Root_Cause_Analysis', index=False)
        
        # Sheet 3: Trend Over Time
        trends = df.groupby('Month_Year').agg(
            Total_Volume=('Transaction_ID', 'count'),
            Fraud_Count=('Is_Fraud', 'sum'),
            Total_Fraud_Value=('Amount_USD', lambda x: x[df.loc[x.index, 'Is_Fraud'] == 1].sum())
        ).reset_index()
        trends['Fraud_Rate_%'] = (trends['Fraud_Count'] / trends['Total_Volume'] * 100).round(2)
        trends.to_excel(writer, sheet_name='Trend_Reporting', index=False)
        
        # Sheet 4: Anomaly Detection (Odd Hours & High Value)
        anomaly = df.groupby('Transaction_Hour').agg(
            Total_Txns=('Transaction_ID', 'count'),
            Fraud_Txns=('Is_Fraud', 'sum'),
            Avg_Txn_Value=('Amount_USD', 'mean')
        ).reset_index()
        anomaly['Fraud_Rate_%'] = (anomaly['Fraud_Txns'] / anomaly['Total_Txns'] * 100).round(2)
        anomaly.to_excel(writer, sheet_name='Anomaly_Detection', index=False)
        
        # Sheet 5: Gap Analysis (Low Value Fraud)
        gap = df[df['Amount_USD'] < 20].groupby(['Addresses_Match', 'IP_Consistent']).agg(
            Low_Value_Txns=('Transaction_ID', 'count'),
            Fraud_Txns=('Is_Fraud', 'sum')
        ).reset_index()
        gap['Fraud_Rate_%'] = (gap['Fraud_Txns'] / gap['Low_Value_Txns'] * 100).round(2)
        gap.to_excel(writer, sheet_name='Gap_Analysis', index=False)
        
        workbook = writer.book
        
        # Add basic formatting
        format_pct = workbook.add_format({'num_format': '0.00%'})
        format_currency = workbook.add_format({'num_format': '$#,##0.00'})
        
        print("Excel file generated successfully! You can now build pivot charts on these sheets.")

if __name__ == "__main__":
    df = generate_synthetic_data(100000)
    create_excel_dashboard(df)
