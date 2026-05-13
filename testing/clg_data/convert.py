import pandas as pd

# TXT file read with encoding
df = pd.read_csv(
    "students.txt",
    sep="\t",
    encoding="utf-16"
)

# Save CSV
df.to_csv("students.csv", index=False)

print("TXT converted to CSV successfully!")