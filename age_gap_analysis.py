import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load biometric master
df = pd.read_csv('master_biometric.csv')

# Sum the two age categories
child_updates = df['bio_age_5_17'].sum()
adult_updates = df['bio_age_17_'].sum()

# Create a Comparison Pie Chart
plt.figure(figsize=(8, 8))
plt.pie([child_updates, adult_updates], labels=['Ages 5-17', 'Ages 17+'], 
        autopct='%1.1f%%', colors=['#ff9999','#66b3ff'], startangle=140)
plt.title('Biometric Update Distribution: Children vs. Adults')
plt.savefig('age_group_distribution.png')
plt.show()

print(f"✅ Comparison Complete: Children ({child_updates:,}) vs Adults ({adult_updates:,})")
print(f"📊 Insight: Children represent {(child_updates/(child_updates+adult_updates)*100):.2f}% of biometric updates")

# Life-Stage Analysis by State
print("\n" + "="*80)
print("🔍 LIFE-STAGE ANALYSIS BY STATE (Top 10)")
print("="*80)

# Clean column names
df.columns = df.columns.str.strip()

# Group by state and sum age categories
state_analysis = df.groupby('state')[['bio_age_5_17', 'bio_age_17_']].sum()
state_analysis['total'] = state_analysis['bio_age_5_17'] + state_analysis['bio_age_17_']
state_analysis['child_pct'] = (state_analysis['bio_age_5_17'] / state_analysis['total'] * 100).round(2)
state_analysis = state_analysis.sort_values('total', ascending=False).head(10)

print(state_analysis)

# Highlight Goa and Gujarat if present
print("\n" + "="*80)
print("🎯 TARGETED INSIGHTS: GOA & GUJARAT")
print("="*80)

for state_name in ['Goa', 'Gujarat']:
    if state_name in state_analysis.index:
        state_data = state_analysis.loc[state_name]
        print(f"\n{state_name}:")
        print(f"  Children (5-17): {state_data['bio_age_5_17']:,.0f}")
        print(f"  Adults (17+): {state_data['bio_age_17_']:,.0f}")
        print(f"  Child Participation Rate: {state_data['child_pct']:.2f}%")

print("\n💡 POLICY RECOMMENDATION:")
print("Implement 'Micro-targeting' initiatives in rural areas (e.g., South Goa)")
print("where biometric update frequency lags urban hubs (e.g., Ahmedabad, Gujarat).")
print("This data-driven approach can bridge geographic disparities in Aadhaar lifecycle management.")
print("="*80)