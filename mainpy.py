#------------------------------------------
# SaaS BI Project - James Kim 5/7/26
# Dataset: https://www.kaggle.com/datasets/rivalytics/saas-subscription-and-churn-analytics-dataset?resource=download
# Stack: Python (pandas), SQL (PostgreSQL), Tableau
#--------------------------------------------


import pandas as pd
from sqlalchemy import create_engine


accounts = pd.read_csv("ravenstack_accounts.csv")
churn = pd.read_csv("ravenstack_churn_events.csv")
feature_usage = pd.read_csv("ravenstack_feature_usage.csv")
subscriptions = pd.read_csv("ravenstack_subscriptions.csv")
support = pd.read_csv("ravenstack_support_tickets.csv")

for name, df in zip(["accounts", "churn", "feature_usage", "subscriptions", "support"],
                    [accounts, churn, feature_usage, subscriptions, support]):
    print(f"{name}: {len(df)} rows")
    

#----------------------------------------------
# Pre-cleaning data check

# print("\n ACCOUNTS INFO")
# print(accounts.info())

# print("\n ACCOUNTS PREVIEW")
# print(accounts.head(10))

# print("\n CHURN PREVIEW")
# print(churn.head(10))

# print("\n FEATURE USAGE PREVIEW")
# print(feature_usage.head(10))
 
# print("\n SUBSCRIPTIONS PREVIEW")
# print(subscriptions.head(10))
 
# print("\n SUPPORT PREVIEW")
# print(support.head(10))
#----------------------------------------------

# convert csv dates - pd.to_datetime 
# errors='coerce' - return null instead of crashing 

accounts['signup_date'] = pd.to_datetime(accounts['signup_date'], errors='coerce')
churn['churn_date'] = pd.to_datetime(churn['churn_date'], errors='coerce')
feature_usage['usage_date'] = pd.to_datetime(feature_usage['usage_date'], errors='coerce')
subscriptions['start_date'] = pd.to_datetime(subscriptions['start_date'], errors='coerce')
subscriptions['end_date'] = pd.to_datetime(subscriptions['end_date'], errors='coerce')
support['submitted_at'] = pd.to_datetime(support['submitted_at'], errors='coerce')
support['closed_at'] = pd.to_datetime(support['closed_at'], errors='coerce')

print("Done converting dates.") # confirm that this block ran without crash


# check data for nulls
print("\n Null Account Count")
print(accounts.isnull().sum())

print("\n Null Churn Count")
print(churn.isnull().sum())

print("\n Null Feature Count")
print(feature_usage.isnull().sum())

print("\n Null Subscriptions Count")
print(subscriptions.isnull().sum())

print("\n Null Support Count")
print(support.isnull().sum())







