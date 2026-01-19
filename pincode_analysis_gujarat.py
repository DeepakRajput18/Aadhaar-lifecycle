import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load biometric master
df = pd.read_csv('master_biometric.csv')
df.columns = df.columns.str.strip().str.lower()

# Filter for Gujarat
gujarat_df = df[df['state'].str.strip().str.lower() == 'gujarat'].copy()

print("="*80)
print("📍 PINCODE-LEVEL ANALYSIS: GUJARAT")
print("="*80)

if len(gujarat_df) > 0:
    # Group by pincode and sum biometric updates
    pincode_data = gujarat_df.groupby('pincode')[['bio_age_5_17', 'bio_age_17_']].sum()
    pincode_data['total'] = pincode_data['bio_age_5_17'] + pincode_data['bio_age_17_']
    pincode_data = pincode_data.sort_values('total', ascending=False).head(15)
    
    print(f"\n✅ Found {len(pincode_data)} top pincodes in Gujarat")
    print("\nTop 15 Pincodes by Biometric Update Volume:")
    print("-" * 80)
    
    for idx, (pincode, row) in enumerate(pincode_data.iterrows(), 1):
        child_pct = (row['bio_age_5_17'] / row['total'] * 100) if row['total'] > 0 else 0
        print(f"{idx:2d}. Pincode {pincode:>6} | Total: {row['total']:>9,.0f} | Children: {row['bio_age_5_17']:>9,.0f} ({child_pct:>5.1f}%)")
    
    # Create visualization
    plt.figure(figsize=(14, 8))
    
    # Plot stacked bar chart
    x = range(len(pincode_data))
    plt.bar(x, pincode_data['bio_age_5_17'], label='Children (5-17)', color='#ff9999')
    plt.bar(x, pincode_data['bio_age_17_'], bottom=pincode_data['bio_age_5_17'], 
            label='Adults (17+)', color='#66b3ff')
    
    plt.xlabel('Pincode', fontsize=12, fontweight='bold')
    plt.ylabel('Number of Biometric Updates', fontsize=12, fontweight='bold')
    plt.title('Pincode-Level Biometric Update Distribution in Gujarat (Top 15)', 
              fontsize=14, fontweight='bold')
    plt.xticks(x, pincode_data.index, rotation=45, ha='right')
    plt.legend(fontsize=10)
    plt.tight_layout()
    plt.grid(axis='y', alpha=0.3)
    
    plt.savefig('pincode_analysis_gujarat.png', dpi=300, bbox_inches='tight')
    print("\n" + "="*80)
    print("✅ Chart saved as: pincode_analysis_gujarat.png")
    print("="*80)
    plt.show()
    
    # Micro-targeting insight
    print("\n💡 MICRO-TARGETING INSIGHT:")
    print("-" * 80)
    top_pincode = pincode_data.index[0]
    bottom_pincode = pincode_data.index[-1]
    top_volume = pincode_data.iloc[0]['total']
    bottom_volume = pincode_data.iloc[-1]['total']
    
    print(f"\n🏙️ HIGH-PERFORMING (Urban Hub): Pincode {top_pincode}")
    print(f"   Total Updates: {top_volume:,.0f}")
    print(f"   → Model for resource allocation and scaling")
    
    print(f"\n🌾 OPPORTUNITY ZONE (Potential Rural Gap): Pincode {bottom_pincode}")
    print(f"   Total Updates: {bottom_volume:,.0f}")
    print(f"   → Candidate for mobile update vans and awareness camps")
    
    print("\n📊 DISPARITY RATIO: {:.1f}x".format(top_volume / bottom_volume if bottom_volume > 0 else 0))
    print("="*80)
    
else:
    print("❌ No Gujarat data found in master_biometric.csv")