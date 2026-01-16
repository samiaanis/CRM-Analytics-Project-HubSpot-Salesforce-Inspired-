#!/usr/bin/env python
# coding: utf-8

# # Data Loading

# In[1]:


import pandas as pd


# In[2]:


import os

os.chdir(r"C:\Users\LENOVO\Desktop\da\workshop\CRM_Analytics_Project")



# In[3]:


xls = pd.ExcelFile('CRM_Analytics_Project_Datasets.xlsx')

xls.sheet_names


# In[4]:


contacts = pd.read_excel('CRM_Analytics_Project_Datasets.xlsx',
    sheet_name="contacts")
deals = pd.read_excel("CRM_Analytics_Project_Datasets.xlsx", sheet_name="deals")
activities = pd.read_excel("CRM_Analytics_Project_Datasets.xlsx", sheet_name="activities")


# # Data Inspection

# In[5]:


contacts.head()



# In[6]:


deals.head()


# In[7]:


activities.head()


# In[8]:


contacts.info()



# In[57]:


deals.info()


# In[58]:


activities.info()


# In[59]:


print("contacts:",contacts.columns)
print("deals:",deals.columns)
print("activities:",activities.columns)


# In[60]:


print("contacts:",contacts.shape)
print("deals:",deals.shape)
print("activities:",activities.shape)


# In[61]:


contacts.isnull().sum()


# In[62]:


deals.isnull().sum()


# In[63]:


activities.isnull().sum()


# In[64]:


contacts.duplicated().sum()


# In[65]:


deals.duplicated().sum()


# In[66]:


activities.duplicated().sum()


# # Data Integration (Merging)

# In[67]:


crm = pd.merge(contacts, deals, on="contact_id", how="left")



# In[68]:


crm.shape


# In[69]:


crm.head()


# In[70]:


crm = pd.merge(crm, activities, on="contact_id", how="left")


# In[71]:


crm.shape


# In[72]:


crm.head()


# In[73]:


crm = crm.rename(columns={
    "created_date_x": "contact_created_date",
    "created_date_y": "deal_created_date",
    "sales_rep_x": "deal_owner",
    "sales_rep_y": "activity_owner"
})


# # Feature Engineering (Computed Columns)

# In[74]:


# calculating Lead Response Time (hours)


# In[75]:


crm["lead_response_time_hours"] = ((
    crm["response_time"] - crm["contact_time"]
).dt.total_seconds() / 3600).round(2)


# In[76]:


crm["lead_response_time_hours"].head()


# In[77]:


# calculating Deal Conversion Rate per Sales Rep


# In[78]:


crm["is_won"] = crm["deal_stage"] == "Closed Won"


# In[79]:


crm[["deal_stage", "is_won"]].sample(5)


# In[80]:


conversion_rate = (
    crm.groupby("deal_owner")["is_won"]
    .mean()
    .round(2)
    .reset_index()
)


# In[81]:


conversion_rate.rename(
    columns={"is_won": "deal_conversion_rate"},
    inplace=True
)


# In[82]:


# calculating Customer Lifetime Value (CLV)


# In[83]:


clv = (
    crm.groupby("contact_id")["deal_amount"]
    .sum()
    .reset_index()
)



# In[84]:


clv.rename(columns={"deal_amount": "CLV"}, inplace=True)


# In[85]:


clv.head()


# In[86]:


crm = pd.merge(crm, clv, on="contact_id", how="left")


# In[87]:


crm.columns


# # Database Integration

# In[88]:


import os
os.chdir(r"C:\Users\LENOVO\Desktop\da\workshop\CRM_Analytics_project")



# In[89]:


os.getcwd()


# In[46]:


from dotenv import load_dotenv
import os

load_dotenv()



# In[48]:


from sqlalchemy import create_engine

username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT", "3306")
db = os.getenv("DB_NAME")


engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}:{port}/{db}"
)

contacts.to_sql("contacts", engine, if_exists="replace", index=False)
deals.to_sql("deals", engine, if_exists="replace", index=False)
activities.to_sql("activities", engine, if_exists="replace", index=False)
crm.to_sql("crm", engine, if_exists="replace", index=False)

pd.read_sql("SELECT * FROM crm LIMIT 5;", con=engine)


# In[ ]:





# In[ ]:





# In[ ]:




