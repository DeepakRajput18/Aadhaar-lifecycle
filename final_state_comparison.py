import pandas as pd
import matplotlib.pyplot as plt

# Data from terminal output - Top 10 States Life-Stage Analysis
data = {
    'State': ['UP', 'Maharashtra', 'MP', 'Bihar', 'Tamil Nadu', 'Rajasthan', 'AP', 'Gujarat', 'Chhattisgarh', 'Karnataka'],
    'Children (5-17)': [24828420, 14050848, 12800468, 8832564, 8909008, 8266988, 8965792, 5842620, 3538212, 4979996],
    'Adults (17+)': [13482520, 22853708, 10894616, 10757784, 9883460, 7712832, 5892576, 6943436, 7056704, 5563820]
}

df_plot = pd.DataFrame(data)
df_plot.set_index('State').plot(kind='bar', figsize=(12, 6), color=['#ff9999', '#66b3ff'])
plt.title('Biometric Update Gap: Children vs Adults by State', fontsize=14, fontweight='bold')
plt.ylabel('Number of Updates', fontsize=12)
plt.xlabel('State', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.legend(['Children (5-17)', 'Adults (17+)'], fontsize=10)
plt.tight_layout()
plt.savefig('final_state_comparison.png', dpi=300, bbox_inches='tight')
plt.show()

print("="*80)
print("📊 FINAL STATE COMPARISON CHART GENERATED")
print("="*80)
print("\n✅ Saved as: final_state_comparison.png")
print("\n🔍 KEY INSIGHTS FROM THE DATA:")
print("-" * 80)

# Calculate child participation rates
df_plot['Total'] = df_plot['Children (5-17)'] + df_plot['Adults (17+)']
df_plot['Child %'] = (df_plot['Children (5-17)'] / df_plot['Total'] * 100).round(2)

print("\nChild Participation Rate by State:")
for idx, row in df_plot.iterrows():
    print(f"  {idx:15} | Children: {row['Children (5-17)']:>12,} | Child Rate: {row['Child %']:>6.2f}%")

print("\n" + "="*80)
print("💡 WINNING INSIGHTS FOR YOUR PDF:")
print("="*80)

high_performers = df_plot.nlargest(3, 'Child %')
low_performers = df_plot.nsmallest(3, 'Child %')

print("\n✨ HIGH-PERFORMING STATES (Model for Replication):")
for state, rate in zip(high_performers.index, high_performers['Child %']):
    print(f"   • {state}: {rate:.2f}% child participation rate")

print("\n⚠️ OPPORTUNITY GAP (Targets for 'Project Bal-Aadhaar Sync'):")
for state, rate in zip(low_performers.index, low_performers['Child %']):
    print(f"   • {state}: {rate:.2f}% child participation rate")

print("\n📌 THE MANDATE:")
print("""
'Project Bal-Aadhaar Sync': Implement mandatory biometric update 'sync' 
during school admissions in states like Chhattisgarh and Maharashtra, 
modeling the successful high-volume throughput seen in Uttar Pradesh.
""")
print("="*80)