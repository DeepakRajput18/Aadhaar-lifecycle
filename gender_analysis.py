import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Biometric Master (the most critical for security/accuracy)
df = pd.read_csv('master_biometric.csv')
df.columns = df.columns.str.strip().str.lower()

# Find the gender column
gender_col = [c for c in df.columns if 'gen' in c]

if gender_col:
    col = gender_col[0]
    print(f"📊 Analyzing Gender via column: {col}")
    
    # Create the chart
    plt.figure(figsize=(8, 6))
    gender_counts = df[col].value_counts()
    sns.barplot(x=gender_counts.index, y=gender_counts.values, hue=gender_counts.index, palette='coolwarm', legend=False)
    plt.title('Gender Distribution in Biometric Updates')
    plt.ylabel('Count (in Millions)')
    plt.savefig('gender_gap_biometric.png')
    plt.show()
else:
    print("❌ No gender column found. Skip to next step.")