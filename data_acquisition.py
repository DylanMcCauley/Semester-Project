
import requests
import json
import os

# Create the required directories
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# BLS API URL
url = "https://api.bls.gov/publicAPI/v1/timeseries/data/"

# Request headers
headers = {"Content-type": "application/json"}

# BLS series IDs
series_ids = [
    "CES0000000001",  # Total Nonfarm Employment
    "LNS14000000",    # Unemployment Rate
    "CUSR0000SA0"     # Consumer Price Index
]

# Date ranges
date_ranges = [
    (2000, 2009),
    (2010, 2019),
    (2020, 2025)
]

# Request data for each date range
for start, end in date_ranges:

    data = json.dumps({
        "seriesid": series_ids,
        "startyear": str(start),
        "endyear": str(end)
    })

    response = requests.post(
        url,
        data=data,
        headers=headers,
        timeout=60
    )

    response.raise_for_status()

    json_data = json.loads(response.text)

    if json_data["status"] == "REQUEST_SUCCEEDED":

        filename = f"data/raw/bls_{start}_{end}.json"

        with open(filename, "wb") as file:
            file.write(response.content)

        print(f"Data successfully saved to {filename}")

        for series in json_data["Results"]["series"]:
            print(series["seriesID"], len(series["data"]))

        print(json_data.get("message", []))

    else:
        print("Error:", json_data["message"])

# BLS series IDs and dataset names
series_names = {
    "CES0000000001": "Total Nonfarm Employment",
    "LNS14000000": "Unemployment Rate",
    "CUSR0000SA0": "Consumer Price Index"
}

series_ids = list(series_names.keys())

# Save dataset names as metadata
with open("data/raw/series_names.json", "w") as file:
    json.dump(series_names, file, indent=4)

print(
    series["seriesID"],
    series_names[series["seriesID"]],
    len(series["data"])
)