import os
import subprocess

# Step 1: Run the main data analysis + graph generation script
print("📊 Running Instagram Data Analysis...")
analysis_code = "python tcs_instagram_analysis_updated.py"
subprocess.run(analysis_code, shell=True)

# Step 2: Run the auto graph insertion into PowerPoint
print("🖼 Inserting Graphs into PowerPoint...")
insert_code = "python insert_graphs_auto.py"
subprocess.run(insert_code, shell=True)

# Step 3: Rename the final presentation (for clarity)
try:
    os.rename("TCS_Instagram_Analysis_with_graphs.pptx", "TCS_Instagram_Analysis_Final.pptx")
    print("\n✅ All Done! Final Presentation saved as:")
    print("➡ TCS_Instagram_Analysis_Final.pptx")
except FileNotFoundError:
    print("\n⚠ Couldn't find the final PPTX file. Check script outputs.")