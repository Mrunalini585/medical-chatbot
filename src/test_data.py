import pandas as pd

# Load datasets
train_df = pd.read_csv('data/Training.csv')
test_df = pd.read_csv('data/Testing.csv')

# Drop the phantom unnamed column if it exists
train_df = train_df.loc[:, ~train_df.columns.str.contains('^Unnamed')]

# Basic checks
print("Training shape:", train_df.shape)
print("Testing shape:", test_df.shape)

print("\nAny missing values?")
print(train_df.isnull().sum().sum())