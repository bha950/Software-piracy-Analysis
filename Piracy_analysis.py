import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Country": [
        "Armenia","Bangladesh","Azerbaijan","Moldova","Zimbabwe",
        "Sri Lanka","Yemen","Libya","Venezuela","Vietnam",
        "China","Indonesia","Russia","India","Brazil",
        "Mexico","Turkey","Poland","Germany","USA"
    ],
    "Piracy Rate (%)": [
        93,92,92,92,91,
        90,89,88,87,85,
        78,75,73,68,65,
        63,60,50,27,20
    ]
}

df = pd.DataFrame(data)

# Sort descending
df = df.sort_values(by="Piracy Rate (%)", ascending=False)

# Plot vertical bar chart
plt.figure(figsize=(12,6))
bars = plt.bar(df["Country"], df["Piracy Rate (%)"])

plt.xlabel("Country")
plt.ylabel("Piracy Rate (%)")
plt.title("Software Piracy Rate by Country (Decreasing Order)")
plt.xticks(rotation=60)

# Add percentage labels
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{int(height)}%",
        ha='center',
        va='bottom'
    )

plt.tight_layout()
plt.show()