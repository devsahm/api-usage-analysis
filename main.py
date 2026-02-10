import pandas as pd
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv("data/api_usage.csv")

# Take a first look at the data
print(df.head())
print(df.shape)
print(df.isna().sum())

# Turn the timestamp into a real date
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date


# Question 1: Which endpoints are used the most?
endpoint_counts = df["endpoint"].value_counts()
print("\nRequests per endpoint")
print(endpoint_counts)

endpoint_counts.sort_values().plot(kind="barh")
plt.title("Requests per endpoint")
plt.xlabel("Number of requests")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/requests_per_endpoint.png")
plt.close()


# Question 2: Which countries send the most requests?
country_counts = df["country"].value_counts().head(10)
print("\nTop 10 countries")
print(country_counts)

country_counts.sort_values().plot(kind="barh")
plt.title("Top 10 countries")
plt.xlabel("Number of requests")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/top_countries.png")
plt.close()


# Question 3: How many requests are there each day?
daily_requests = df.groupby("date").size()
print("\nAverage requests per day:", round(daily_requests.mean()))

daily_requests.plot(figsize=(10, 5))
plt.title("Requests per day")
plt.xlabel("Date")
plt.ylabel("Number of requests")
plt.ylim(bottom=0)
plt.tight_layout()
plt.savefig("output/requests_per_day.png")
plt.close()


# Question 4: Which endpoints are the slowest?
# I use the median because a few very slow requests can pull the mean up
response_times = df.groupby("endpoint")["response_time_ms"].median() / 1000
response_times = response_times.sort_values()
print("\nMedian response time (seconds)")
print(response_times)

response_times.plot(kind="barh")
plt.title("Median response time per endpoint")
plt.xlabel("Seconds")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/response_time.png")
plt.close()


# Question 5: How many requests fail, and why?
success_rate = df["success"].mean() * 100
print("\nSuccess rate:", round(success_rate, 1), "%")

failed = df[df["success"] == False]
error_counts = failed["status_code"].value_counts().sort_index()
print("\nFailed requests by status code")
print(error_counts)

error_counts.plot(kind="bar")
plt.title("Failed requests by status code")
plt.xlabel("Status code")
plt.ylabel("Number of requests")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/errors.png")
plt.close()

print("\nDone! The charts are in the output folder.")
