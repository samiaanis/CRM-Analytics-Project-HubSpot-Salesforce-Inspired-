# CRM Analytics Project
**End-to-End Data Analytics Project (ETL → SQL → Power BI)**

## 📌 Project Overview
The **CRM Analytics Project** is an end-to-end data analytics project that demonstrates the complete analytics lifecycle — from raw CRM data ingestion and cleaning to SQL-based analysis and interactive dashboarding.

The project simulates a real-world Customer Relationship Management (CRM) environment inspired by HubSpot and Salesforce data structures. It focuses on producing accurate, reliable, and decision-ready insights to support sales performance monitoring, lead conversion tracking, and revenue analysis.

---

## 🎯 Project Objectives
- Clean and standardise raw CRM data  
- Resolve data quality issues across contacts, deals, and activities  
- Perform SQL-based analytical queries  
- Analyse lead-to-deal conversion performance  
- Build a professional Power BI dashboard  
- Translate CRM data into actionable sales insights  

---

## 🗂️ Data Overview
Source format: Excel / CSV  
Processed storage: MySQL  


**Key attributes include:**
- Contact and lead identifiers  
- Lead creation dates and sources  
- Deal stages, deal amounts, and closure dates  
- Sales representative information  
- Sales activity timestamps  

Data quality checks were applied to ensure consistency, accuracy, and analytical reliability across merged CRM datasets.

---


## 🔄 Project Workflow

### Phase 1 – Python ETL
Python (Pandas) was used for data extraction, cleaning, feature engineering, and loading.

**Key steps:**

- Extraction:
  
  Loading CRM datasets (contacts, deals, activities) from Excel files.

  <img width="1225" height="301" alt="image" src="https://github.com/user-attachments/assets/ec5f4abb-4da3-44bf-9e5b-e872b5401d64" />

 
- Data Quality Assessment:
  
  Missing values, duplicate records, and data types were systematically explored across all CRM datasets.
  The analysis confirmed that the data was already clean, with no material missing values, no duplicate records, and correctly assigned data types.
  As a result, no corrective data cleaning actions were required prior to downstream analysis.


  <img width="430" height="835" alt="image" src="https://github.com/user-attachments/assets/04957c94-95cf-4883-8dad-556930dcd275" />


  <img width="321" height="538" alt="image" src="https://github.com/user-attachments/assets/ea6549a0-8335-4fff-83b6-87878e2a990c" />


  <img width="245" height="211" alt="image" src="https://github.com/user-attachments/assets/b36ef8c1-507d-4b16-820a-5eedec36eaca" />


- Data Integration & Derivation:  

  Merging CRM datasets into a unified structure  

  <img width="443" height="34" alt="image" src="https://github.com/user-attachments/assets/85f4e18c-8c05-4f53-96e9-6c826507a07c" />


  <img width="487" height="34" alt="image" src="https://github.com/user-attachments/assets/bf7392b1-ad7a-407e-9632-dd48e145e8d7" />


- Deriving metrics such as lead response time and customer-level indicators  

  <img width="401" height="269" alt="image" src="https://github.com/user-attachments/assets/694cd212-74e2-4428-bc5c-099695f3c77b" />


  <img width="444" height="526" alt="image" src="https://github.com/user-attachments/assets/b67bde7a-0933-4be4-9bed-159c1f794bbf" />


  <img width="456" height="422" alt="image" src="https://github.com/user-attachments/assets/82b8e19b-21c2-48b9-a254-42465dbf4f82" />


- Loading:  
  Loading the cleaned CRM tables into MySQL under the crm_analytics schema.

  <img width="716" height="592" alt="image" src="https://github.com/user-attachments/assets/16b03e19-c8d1-4c3f-963e-56dbc49ef7a3" />


---

### Phase 2 – SQL Analysis
SQL queries were executed on the cleaned MySQL database to answer key CRM and sales performance questions.

**Key analyses performed:**

1. Total number of leads generated per month  

   <img width="399" height="181" alt="image" src="https://github.com/user-attachments/assets/d181a511-bcec-46f3-995c-b35d1c1e6a4e" />


2. Conversion rate from Lead → Opportunity → Closed Deal  

   <img width="1054" height="58" alt="image" src="https://github.com/user-attachments/assets/3107856f-12d7-4392-8db6-b8ec89a7688e" />


3. Top-performing sales representatives by closed revenue  

   <img width="343" height="180" alt="image" src="https://github.com/user-attachments/assets/9db463d5-2bb5-4b91-8d98-bd2e42cc92bf" />


4. Average deal size and average deal duration  

   <img width="371" height="69" alt="image" src="https://github.com/user-attachments/assets/cf1d7b4f-d79b-4478-96c8-731e3827b33f" />


All SQL queries were written focusing on clarity, logic, and business relevance.

---


## 📊 Business Insights
- **Lead Generation Trends:** Monthly lead creation trends highlight periods of higher customer acquisition.  
- **Sales Funnel Performance:** Clear visibility into lead-to-opportunity and opportunity-to-deal conversion rates.  
- **Sales Rep Performance:** A small number of sales representatives contribute a disproportionately high share of closed revenue.  
- **Deal Economics:** Average deal size and duration provide insight into sales cycle efficiency.  
- **Revenue Focus:** Closed Won deals drive the majority of realised revenue, reinforcing the importance of deal-stage monitoring.


---


## 🛠️ Tools & Technologies
- **Python (Pandas):** Data cleaning, transformation, and feature engineering  
- **MySQL:** Data storage and analytical querying  
- **SQL:** Business-focused analytical queries  
- **Power BI:** Interactive dashboards and visual reporting  


---


## ✅ Key Outcomes
- End-to-end CRM analytics pipeline implemented  
- Clean, structured SQL analysis aligned with real sales KPIs  
- Interactive dashboard designed for non-technical stakeholders  
- Strong focus on data quality, consistency, and insight generation  


---

## 📌 Conclusion
This project demonstrates practical experience in:

- Building structured ETL pipelines for CRM data  
- Applying SQL to real-world sales and marketing analytics problems  
- Designing professional Power BI dashboards  
- Translating CRM data into meaningful business insights  

The **CRM Analytics Project** reflects an industry-aligned analytics workflow suitable for sales analytics, marketing intelligence, and customer performance reporting environments.
