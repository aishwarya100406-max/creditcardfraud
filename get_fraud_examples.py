import pandas as pd
import json

# Load the dataset
df = pd.read_csv('data/creditcard.csv')

# Get fraud examples
fraud_transactions = df[df['Class'] == 1].head(5)
normal_transactions = df[df['Class'] == 0].head(5)

print("="*60)
print("FRAUDULENT TRANSACTION EXAMPLES")
print("="*60)
print("\nThese are REAL fraud cases from the dataset:\n")

for idx, row in fraud_transactions.iterrows():
    transaction = row.drop('Class').to_dict()
    print(f"\nFraud Example {idx + 1}:")
    print(f"Amount: ${transaction['Amount']:.2f}")
    print(f"Time: {transaction['Time']:.0f} seconds")
    print("\nJSON to test in API:")
    print(json.dumps(transaction, indent=2))
    print("-" * 60)

print("\n" + "="*60)
print("NORMAL TRANSACTION EXAMPLES")
print("="*60)
print("\nThese are legitimate transactions:\n")

for idx, row in normal_transactions.iterrows():
    transaction = row.drop('Class').to_dict()
    print(f"\nNormal Example {idx + 1}:")
    print(f"Amount: ${transaction['Amount']:.2f}")
    print(f"Time: {transaction['Time']:.0f} seconds")
    print("-" * 60)

# Statistics
print("\n" + "="*60)
print("FRAUD PATTERNS IN DATASET")
print("="*60)
print(f"\nTotal transactions: {len(df):,}")
print(f"Fraudulent: {len(df[df['Class']==1]):,} ({len(df[df['Class']==1])/len(df)*100:.2f}%)")
print(f"Normal: {len(df[df['Class']==0]):,} ({len(df[df['Class']==0])/len(df)*100:.2f}%)")

print("\nFraud Amount Statistics:")
print(f"Average fraud amount: ${df[df['Class']==1]['Amount'].mean():.2f}")
print(f"Median fraud amount: ${df[df['Class']==1]['Amount'].median():.2f}")
print(f"Max fraud amount: ${df[df['Class']==1]['Amount'].max():.2f}")

print("\nNormal Amount Statistics:")
print(f"Average normal amount: ${df[df['Class']==0]['Amount'].mean():.2f}")
print(f"Median normal amount: ${df[df['Class']==0]['Amount'].median():.2f}")

# Save a fraud example to file for easy testing
fraud_example = fraud_transactions.iloc[0].drop('Class').to_dict()
with open('fraud_example.json', 'w') as f:
    json.dump(fraud_example, f, indent=2)

print("\n✓ Saved fraud_example.json for testing")
