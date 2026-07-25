import pandas as pd

df = pd.read_csv(r"D:\Customer_Shopping_Behavior\Raw_Data.csv")
# print(df.head())
# print(df.info())
# print(df.describe())
# print(df.columns)
print(df.isnull().sum())
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
# print("====================AFTER FILLING====================")
print(df.isnull().sum())
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")
# print(df.columns)
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
print(df.columns)
# labels = ['Young Adult', 'Adult','Middle Aged','Senior Citizen']
# df['age_group'] = pd.qcut(df['age'], q=4, labels = labels)
# print(df.head(10))

df['age_group'] = df['age'].apply(
  lambda x : 'Young adult' if x <= 25 
  else ('Adult' if x <= 45 
  else ('Middle Adult' if x <= 60 else 'Senior Citizens'))
)
print(df.head(10))

# bins = [0, 25, 50, 75, 100]
# labels = ['Young Adult', 'Adult', 'Middle Adult', 'Senior Citizen']
# df['age_group'] = pd.cut(df['age'], bins = bins, labels = labels)
# print(df.head(10))

frequency_mapping = {
  'Fortnightly' : 14,
  'Weekly' : 7,
  'Monthly' : 30,
  'Quarterly' : 90,
  'Bi-Weekly' : 14,
  'Annually' : 365,
  'Every 3 Months' : 90
} 

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
print(df[['purchase_frequency_days', 'frequency_of_purchases']].head(10))

print(df[['discount_applied', 'promo_code_used']].head(10))

print((df['discount_applied'] == df['promo_code_used']).all())
df = df.drop('promo_code_used', axis = 1)
print(df.columns)

from sqlalchemy import create_engine
import urllib.parse

# 1. Password ko string (' ') mein rakho aur encode karo
raw_password = 'Jaishreeram@12'
password = urllib.parse.quote_plus(raw_password)

# 2. Connection string banao
db_url = f'postgresql://postgres:{password}@localhost:5432/Customer_Shopping_Behavior'

# 3. Engine banao aur SQL mein data bhejo
engine = create_engine(db_url)
df.to_sql('customer_shopping_data', engine, if_exists='replace', index=False)

print("Data successfully exported to PostgreSQL")
