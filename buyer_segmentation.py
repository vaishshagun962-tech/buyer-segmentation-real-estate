import random
import math
import csv

random.seed(42)

# Create sample buyer data
buyers = []

cities = ["Mumbai", "Pune", "Bengaluru", "Hyderabad", "Delhi NCR"]

for buyer_id in range(1, 101):
    buyers.append({
        "Buyer_ID": buyer_id,
        "Age": random.randint(25, 60),
        "Annual_Income_Lakh": random.randint(6, 50),
        "Budget_Lakh": random.randint(25, 250),
        "Investment_Horizon_Years": random.randint(1, 10),
        "Risk_Appetite": random.randint(1, 5),
        "Down_Payment_Percentage": random.randint(15, 80),
        "Preferred_City": random.choice(cities)
    })

features = [
    "Age",
    "Annual_Income_Lakh",
    "Budget_Lakh",
    "Investment_Horizon_Years",
    "Risk_Appetite",
    "Down_Payment_Percentage"
]

# Normalize values so every feature is treated fairly
means = {}
standard_deviations = {}

for feature in features:
    values = [buyer[feature] for buyer in buyers]
    means[feature] = sum(values) / len(values)

    variance = sum((value - means[feature]) ** 2 for value in values) / len(values)
    standard_deviations[feature] = math.sqrt(variance)

for buyer in buyers:
    buyer["Normalized_Data"] = []
    for feature in features:
        value = (buyer[feature] - means[feature]) / standard_deviations[feature]
        buyer["Normalized_Data"].append(value)

# K-Means clustering algorithm
number_of_clusters = 4
centroids = [buyer["Normalized_Data"][:] for buyer in random.sample(buyers, number_of_clusters)]

for _ in range(30):
    clusters = [[] for _ in range(number_of_clusters)]

    for buyer in buyers:
        distances = []

        for centroid in centroids:
            distance = math.sqrt(
                sum((buyer["Normalized_Data"][i] - centroid[i]) ** 2
                    for i in range(len(features)))
            )
            distances.append(distance)

        buyer["Segment"] = distances.index(min(distances)) + 1
        clusters[buyer["Segment"] - 1].append(buyer)

    new_centroids = []

    for cluster_index, cluster in enumerate(clusters):
        if not cluster:
            new_centroids.append(centroids[cluster_index])
            continue

        centroid = []
        for feature_index in range(len(features)):
            average = sum(
                buyer["Normalized_Data"][feature_index]
                for buyer in cluster
            ) / len(cluster)
            centroid.append(average)

        new_centroids.append(centroid)

    centroids = new_centroids

# Create profiles and recommendations for each segment
strategies = {}

for segment in range(1, number_of_clusters + 1):
    segment_buyers = [buyer for buyer in buyers if buyer["Segment"] == segment]

    average_budget = sum(buyer["Budget_Lakh"] for buyer in segment_buyers) / len(segment_buyers)
    average_risk = sum(buyer["Risk_Appetite"] for buyer in segment_buyers) / len(segment_buyers)
    average_horizon = sum(
        buyer["Investment_Horizon_Years"] for buyer in segment_buyers
    ) / len(segment_buyers)

    if average_budget >= 170:
        profile = "Premium Property Buyer"
        strategy = "Recommend luxury apartments and prime-location properties."
    elif average_risk >= 3.5 and average_horizon >= 5:
        profile = "Growth-Focused Investor"
        strategy = "Recommend emerging locations with high future appreciation."
    elif average_horizon <= 4.5:
        profile = "Rental Income Investor"
        strategy = "Recommend rental-ready units near offices, colleges, and metro stations."
    else:
        profile = "Residential End User"
        strategy = "Recommend family homes near schools, hospitals, and transport."

    strategies[segment] = {
        "profile": profile,
        "strategy": strategy
    }

    for buyer in segment_buyers:
        buyer["Investment_Profile"] = profile
        buyer["Recommendation"] = strategy

# Display results
print("\n===== BUYER SEGMENTATION AND INVESTMENT PROFILING =====\n")

for segment in range(1, number_of_clusters + 1):
    segment_buyers = [buyer for buyer in buyers if buyer["Segment"] == segment]

    average_budget = sum(buyer["Budget_Lakh"] for buyer in segment_buyers) / len(segment_buyers)

    print(f"Segment {segment}: {strategies[segment]['profile']}")
    print(f"Total Buyers: {len(segment_buyers)}")
    print(f"Average Budget: ₹{average_budget:.2f} Lakh")
    print(f"Strategy: {strategies[segment]['strategy']}\n")

# Save results in a CSV file
columns = [
    "Buyer_ID", "Age", "Annual_Income_Lakh", "Budget_Lakh",
    "Investment_Horizon_Years", "Risk_Appetite",
    "Down_Payment_Percentage", "Preferred_City",
    "Segment", "Investment_Profile", "Recommendation"
]

with open("buyer_segmentation_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()

    for buyer in buyers:
        writer.writerow({column: buyer[column] for column in columns})

print("Results saved in buyer_segmentation_results.csv")
import matplotlib.pyplot as plt

segment_numbers = [1, 2, 3, 4]
buyer_counts = []

for segment in segment_numbers:
    count = len([buyer for buyer in buyers if buyer["Segment"] == segment])
    buyer_counts.append(count)

plt.figure(figsize=(8, 5))
plt.bar(segment_numbers, buyer_counts, color=["#3498db", "#2ecc71", "#f39c12", "#e74c3c"])

plt.title("Number of Buyers in Each Market Segment")
plt.xlabel("Buyer Segment")
plt.ylabel("Number of Buyers")
plt.xticks(segment_numbers)

for index, count in enumerate(buyer_counts):
    plt.text(index + 1, count + 0.5, str(count), ha="center")

plt.savefig("buyer_segment_chart.png")
print("Chart saved in buyer_segment_chart.png")
import matplotlib.pyplot as plt

segment_numbers = [1, 2, 3, 4]
buyer_counts = []

for segment in segment_numbers:
    count = len([buyer for buyer in buyers if buyer["Segment"] == segment])
    buyer_counts.append(count)

plt.bar(segment_numbers, buyer_counts)
plt.title("Number of Buyers in Each Market Segment")
plt.xlabel("Buyer Segment")
plt.ylabel("Number of Buyers")
plt.savefig("buyer_segment_chart.png")

print("Chart saved in buyer_segment_chart.png")