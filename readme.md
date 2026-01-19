🇮🇳 Aadhaar Lifecycle Framework: Unlocking Societal Trends

Event: UIDAI Hackathon 2026git init

Status: Final Submission

📌 Project Overview
This project presents a data-driven framework for managing the Aadhaar lifecycle by analyzing 14,816,511 anonymized transactions. By processing 279 million biometric data points, we identified a critical 31.4% participation gap in child biometric updates between leading states (Uttar Pradesh at 64.81%) and lagging states (Chhattisgarh at 33.40%).

Our solution, "Project Bal-Aadhaar Sync," proposes a proactive, school-integrated update system to bridge these regional disparities.

🛠️ Technical Rigor
Data Scale: Engineered a pipeline to standardize and merge 12 fragmented Excel/CSV datasets into unified Master files.

Automation: Developed a "Universal Analysis" script to resolve structural inconsistencies and naming errors (e.g., KeyError: 'State') across multi-sheet inputs.

Stack: Python 3.13, Pandas, Seaborn, Matplotlib.

📊 Key Discoveries
The Childhood Gap: Found that while minors (5–17) represent 49.06% of total updates, participation is highly dependent on regional infrastructure.

Regional Benchmarks: Identified Andhra Pradesh (60.34%) and Uttar Pradesh (64.81%) as national gold standards for lifecycle engagement.

Micro-Targeting: Analyzed pincode-level data to contrast high-performing urban hubs like Ahmedabad with rural districts in South Goa.

💡 Proposed Solution: Project Bal-Aadhaar Sync
Integration: Mandatory biometric checkpoints during school admissions.

Targeting: Priority deployment of mobile update vans in states with child participation rates below 40% (e.g., Maharashtra and Chhattisgarh).

Innovation: Automated SMS triggers based on demographic age-milestones (5 and 15 years).

📂 Repository Structure
file.py: Initial data merging and master file creation.

analysis.py: State-wise activity heatmap generation.

age_gap_analysis.py: Biometric participation split (Children vs. Adults).

final_state_comparison.py: Visualization of the regional participation gap.

master_biometric.csv_states.png: National activity heatmap visual.

final_state_comparison.png: The centerpiece "Child vs. Adult" gap chart.

📜 How to Run
Ensure Python 3.13 is installed.

Place all 12 raw UIDAI datasets in the root folder.

Run python file.py to generate Master files.

Run python final_state_comparison.py to generate core insights.