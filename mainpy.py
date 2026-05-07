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
    

# Pre-cleaning data check

print("\n ACCOUNTS INFO")
print(accounts.info())

print("\n ACCOUNTS PREVIEW")
print(accounts.head(10))

print("\n CHURN PREVIEW")
print(churn.head(10))


print("\n FEATURE USAGE PREVIEW")
print(feature_usage.head(10))
 
print("\n SUBSCRIPTIONS PREVIEW")
print(subscriptions.head(10))
 

print("\n SUPPORT PREVIEW")
print(support.head(10))