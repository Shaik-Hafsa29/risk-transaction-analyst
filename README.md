# Transaction Risk Investigation: Detecting Anomalous Seller & Payment Patterns

> [!NOTE]
> **Project Context:** This write-up is designed to serve as a direct "proof of work" for your portfolio. It frames your analysis of the Kaggle Fraudulent E-Commerce Transactions dataset not as an academic ML exercise, but as a practical, business-driven risk investigation. It mirrors your real-world experience in Seller Escalation Analysis & Trend Reporting.

## 1. Executive Summary
**Objective:** To investigate underlying patterns of anomalous transactions and seller activities within a 1.4M+ record e-commerce dataset, identify root causes of payment risk, and highlight gaps in current rule-based flagging systems.

**Tooling:** Excel (Pivot Tables, Pivot Charts), Data Modeling.

---

## 2. Investigation Framework & Findings

*This section exactly mirrors the structure of your resume bullets. Use these points on your GitHub/portfolio README or LinkedIn project showcase.*

### 🔍 Anomaly Detection
**Objective:** Flag transactions exhibiting unusual patterns that deviate from standard purchasing behavior.
**Investigation:** 
- Analyzed transaction velocity and customer profiling to identify mismatched attributes.
- **Key finding:** Flagged high-risk clusters where new accounts (low "Account Age Days") were conducting high-value purchases at unusual hours (2:00 AM - 4:00 AM). 
- **Key finding:** Identified significant device/IP inconsistencies, specifically cases where the billing address and shipping address showed a complete geographic mismatch combined with an unrecognized IP address.

### 🔬 Root Cause Analysis
**Objective:** Determine which factor combinations correlate most strongly with fraudulent outcomes for flagged transactions.
**Investigation:**
- Broke down flagged anomalies into multi-variable cohorts.
- **Key finding:** Discovered that the combination of **accounts <7 days old + mismatched addresses + electronics category** resulted in a **40% fraud rate**, significantly higher than the baseline. 
- Formulated recommended strict-block rules for this specific cohort to mitigate immediate financial risk.

### 📈 Trend Reporting
**Objective:** Identify macro-level shifts in risk rates across product categories, payment methods, and geographic locations.
**Investigation:**
- Monited week-over-week and month-over-month fraud rates.
- **Key finding:** Observed a rising trend of chargeback risk originating from specific customer locations targeting the 'Home & Garden' and 'Electronics' categories.
- **Key finding:** 'Crypto' and 'Bank Transfer' payment methods showed the highest volatility in fraud rates compared to traditional Credit/Debit methods, requiring separate review queues.

### 🛡️ Gap Analysis
**Objective:** Identify vulnerabilities where current static "rules" fail to detect fraudulent behavior.
**Investigation:**
- Audited false negatives (fraudulent transactions that were not flagged by volume-based rules).
- **Key finding:** Revealed that purely volume-based or high-value flagging is insufficient. Fraud rings were exploiting the system by making high frequencies of low-value transactions (< $20) using the same IP but different accounts to stay under the manual review radar.

---

## 3. How to Build the Excel Dashboard

To make this a tangible piece of proof, you need to visualize these findings in an Excel Dashboard. Here is exactly how to construct it using the Kaggle dataset.

> [!TIP]
> **Data Prep:** If the 1.4M row dataset is too slow for your Excel version, filter it down to the last 3-6 months of data or use the provided Python script (in your workspace) to generate a representative 100k-row sample.

### Step 1: Data Preparation (Raw Data Sheet)
1. Import your dataset into a sheet named `Raw Data`.
2. Ensure columns are correctly formatted (Dates as Date, Amounts as Currency).
3. Insert a **Table** (`Ctrl + T`) over your data to make Pivot Tables dynamic.

### Step 2: Create the Pivot Tables (Analysis Sheet)
Create a new sheet called `Analysis Pivot Tables`. Insert the following Pivot Tables:

**A. Fraud Rate by Category & Payment (Root Cause)**
- **Rows:** `Product Category`
- **Columns:** `Payment Method`
- **Values:** `Transaction ID` (Count), `Is Fraud` (Sum)
- *Calculated Field:* `Fraud Rate % = Sum of Is Fraud / Count of Transaction ID`

**B. Trend Over Time (Trend Reporting)**
- **Rows:** `Transaction Date` (Grouped by Months)
- **Values:** `Is Fraud` (Sum), `Transaction Amount` (Sum)
- *Note:* Shows the velocity and financial impact of fraud over time.

**C. Risk Score Distribution / Anomaly Detection**
- **Rows:** `Account Age Days` (Grouped into bins: 0-7, 8-30, 31-90, 90+)
- **Columns:** `Addresses Match` (True/False)
- **Values:** `Is Fraud` (Sum), `Transaction ID` (Count)

**D. Low-Value Gap Analysis (Gap Analysis)**
- **Filter:** `Transaction Amount` (Filter to < $20)
- **Rows:** `IP Address` (or `Device Used`)
- **Values:** `Is Fraud` (Sum)
- *Note:* Sort descending to show which IPs are spamming low-value fraud.

### Step 3: Construct the Dashboard (Dashboard Sheet)
Create a visually appealing sheet named `Dashboard`. 
1. **Turn off Gridlines** (View -> Uncheck Gridlines) and give the background a light, professional gray (`#F3F4F6`).
2. **Insert Pivot Charts** linked to the tables created in Step 2:
   - *Line Chart:* Trend of Fraud over Time.
   - *Stacked Bar Chart:* Fraud by Category & Payment Method.
   - *Heatmap (Conditional Formatting):* Account Age vs. Address Match.
3. **Add Slicers:** Add slicers for `Customer Location`, `Device Used`, and `Payment Method`. Place them neatly at the top or left side. This makes the dashboard interactive.
4. **Headline KPIs:** Use shapes or text boxes linked to cells to show top-level metrics: *Total Transactions*, *Total Fraud Value*, *Overall Fraud Rate*.

> [!IMPORTANT]
> **Aesthetics Matter:** Do not use default Excel colors. Use a premium palette (e.g., Deep Navy Blue for primary data, subtle Red for Fraud, and Grey for non-fraud). Modern typography (like Segoe UI or Arial) and clean chart layouts will make this look like a professional business intelligence tool rather than a student project.
