import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")
print(df.head())

print(df.info())

print(df.describe())
print(df.isnull().sum())
df_clean = df.dropna()

print("Original rows:", len(df))
print("Rows after cleaning:", len(df_clean))

# Save cleaned dataset
df_clean.to_csv("titanic_cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")


print("\nTitanic Dataset Analysis")
print("------------------------")
print("1. Survival Count (Bar Chart)")
print("2. Passenger Class Distribution (Pie Chart)")
print("3. Age Distribution (Histogram)")

choice = int(input("\nEnter graph number (1-3): "))

if choice == 1:
    survival_counts = df["Survived"].value_counts()

    survival_counts.plot(kind="bar")

    plt.title("Survival Count")
    plt.xlabel("Survival Status")
    plt.ylabel("Number of Passengers")
    plt.xticks([0, 1], ["Did Not Survive", "Survived"])

    plt.tight_layout()
    plt.savefig("survival_count.png")
    plt.show()

elif choice == 2:
    class_counts = df["Pclass"].value_counts()

    class_counts.plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Passenger Class Distribution")
    plt.ylabel("")

    plt.tight_layout()
    plt.savefig("passenger_class_distribution.png")
    plt.show()

elif choice == 3:
    df["Age"].dropna().plot(
        kind="hist",
        bins=20
    )

    plt.title("Age Distribution of Passengers")
    plt.xlabel("Age")
    plt.ylabel("Number of Passengers")

    plt.tight_layout()
    plt.savefig("age_distribution.png")
    plt.show()

else:
    print("Invalid choice. Please enter 1, 2, or 3.")