import pandas as pd
import os

# 1. Set the folder path correctly
folder_path = r"C:\Users\deepa\Desktop\UADAI"
os.chdir(folder_path)

def smart_merge(keyword, output_name):
    # This looks for any file that HAS the keyword in its name
    all_files = [f for f in os.listdir() if keyword.lower() in f.lower() and f.endswith(('.xlsx', '.xls', '.csv'))]
    
    if not all_files:
        print(f"⚠️ No files found for keyword: {keyword}")
        return None
    
    print(f"✅ Found {len(all_files)} files for {keyword}: {all_files}")
    
    df_list = []
    for f in all_files:
        # Check if it's CSV or Excel
        if f.endswith('.csv'):
            df_list.append(pd.read_csv(f))
        else:
            df_list.append(pd.read_excel(f))
            
    combined_df = pd.concat(df_list, ignore_index=True)
    combined_df.to_csv(f"{output_name}.csv", index=False)
    print(f"🚀 Success! Created {output_name}.csv with {len(combined_df)} rows.\n")
    return combined_df

# RUN THE PROCESS
# Use simple keywords that are definitely in your filenames
master_enrol = smart_merge("enrol", "master_enrolment")
master_demo = smart_merge("demographic", "master_demographic")
master_bio = smart_merge("biometric", "master_biometric")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the master file
df = pd.read_csv('master_demographic.csv')

# 1. Clean column names (removes any accidental spaces)
df.columns = df.columns.str.strip()

# 2. Group by State and sum the updates
# Note: Replace 'Total_Updates' with the actual column name in your CSV (e.g., 'Count')
state_data = df.groupby('State').size().sort_values(ascending=False).head(10)

# 3. Plot the data
plt.figure(figsize=(12, 6))
sns.barplot(x=state_data.values, y=state_data.index, palette='viridis')
plt.title('Top 10 States by Demographic Update Activity (2025-26)')
plt.xlabel('Number of Updates')
plt.ylabel('State')
plt.tight_layout()
plt.savefig('top_states_activity.png') # This saves the image for your PDF report
plt.show()

# STATE-WISE ACTIVITY HEATMAP

# 1. Group by State and Activity Type (assuming 'Activity_Type' is the column for different activities)
state_activity = df.groupby(['State', 'Activity_Type']).size().reset_index(name='Counts')

# 2. Pivot the data for heatmap: States as index, Activities as columns
heatmap_data = state_activity.pivot_table(index='State', columns='Activity_Type', values='Counts', fill_value=0)

# 3. Plot the heatmap
plt.figure(figsize=(14, 8))
sns.heatmap(heatmap_data, cmap='YlGnBu', annot=True, fmt='g')
plt.title('State-wise Activity Heatmap (2025-26)')
plt.xlabel('Activity Type')
plt.ylabel('State')
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig('state_activity_heatmap.png') # Save the heatmap image
plt.show()

# Check column names for all three files

# Load the master files
master_biometric = pd.read_csv('master_biometric.csv')
master_enrolment = pd.read_csv('master_enrolment.csv')
master_demographic = pd.read_csv('master_demographic.csv')

# Print column names
print('Master Biometric Columns:', master_biometric.columns.tolist())
print('Master Enrolment Columns:', master_enrolment.columns.tolist())
print('Master Demographic Columns:', master_demographic.columns.tolist())

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load your newly created master file
# Start with Demographic as it has the most data (6.2 million rows)
df = pd.read_csv('master_demographic.csv')

# 2. CLEAN COLUMN NAMES (Crucial Step)
# This converts all names to lowercase and removes accidental spaces
df.columns = df.columns.str.strip().str.lower()

# Print columns so you can see the correct names in your terminal
print("✅ Corrected Column Names are:", df.columns.tolist())

# 3. Handle the 'State' Column
# My search shows it might be 'state', 'state_name', or 'st_name'
# We will look for anything containing 'stat'
state_col = [col for col in df.columns if 'stat' in col]

if state_col:
    col_to_use = state_col[0]
    print(f"📊 Using column: '{col_to_use}' for State analysis")
    
    # Group and take Top 10
    state_counts = df[col_to_use].value_counts().head(10)

    # 4. Plot the results
    plt.figure(figsize=(12, 7))
    sns.barplot(x=state_counts.values, y=state_counts.index, hue=state_counts.index, palette='magma', legend=False)
    plt.title('Top 10 States by Demographic Update Activity (2025-26)', fontsize=15)
    plt.xlabel('Number of Updates', fontsize=12)
    plt.ylabel('State', fontsize=12)
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    
    # Save for your report
    plt.savefig('demographic_state_trend.png', dpi=300)
    print("🚀 Success! 'demographic_state_trend.png' saved.")
    plt.show()
else:
    print("❌ Error: Could not find a column related to 'State'. Please check the printed list above.")