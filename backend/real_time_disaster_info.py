from gdacs.api import GDACSAPIReader
import json
import time
import os
import csv
import random

# Import the main support system function
from main_app import run_support_system # New import

# --- Mock Data Structures (moved from data_simulator.py) ---
MOCK_OFFICIAL_ALERTS = [
    {"id": "o001", "area": {"latitude_min": 34.04, "latitude_max": 34.05, "longitude_min": -118.26, "longitude_max": -118.24}, "type": "Road Closure", "details": "Official closure of 1st St between Main and Broadway."},
    {"id": "o002", "area": {"latitude_min": 35.65, "latitude_max": 35.75, "longitude_min": 139.60, "longitude_max": 139.80}, "type": "Evacuation Order", "details": "Mandatory evacuation for Tokyo Bay area due to severe weather. Possible coastal flooding."},
    {"id": "o003", "area": {"latitude_min": 34.00, "latitude_max": 34.10, "longitude_min": -118.30, "longitude_max": -118.10}, "type": "Tsunami Warning", "details": "Tsunami warning issued for coastal areas. Seek higher ground immediately."},
]

# Approximate bounding box for Japan (latitude, longitude)
JAPAN_BOUNDING_BOX = {
    "latitude_min": 20.0,
    "latitude_max": 46.0,
    "longitude_min": 122.0,
    "longitude_max": 146.0
}

# --- Generate 50 Mock GDACS Alerts for Testing (moved from data_simulator.py concept) ---
MOCK_GDACS_ALERTS_FOR_TESTING = []
gdacs_mock_id_counter = 1000000
event_types = ["EQ", "TC", "FL", "VO", "WF", "DR"] # Earthquake, Tropical Cyclone, Flood, Volcano, Wild Fire, Drought
alert_levels = ["Green", "Orange", "Red"]
# No need for random countries, as all will be Japan now.

for _ in range(50):
    event_type = random.choice(event_types)
    alert_level = random.choice(alert_levels)
    
    # Generate coordinates always within Japan
    lat = random.uniform(JAPAN_BOUNDING_BOX["latitude_min"], JAPAN_BOUNDING_BOX["latitude_max"])
    lon = random.uniform(JAPAN_BOUNDING_BOX["longitude_min"], JAPAN_BOUNDING_BOX["longitude_max"])
    country = "Japan" # Explicitly set country to Japan
    
    description_templates = {
        "EQ": ["Magnitude X.X Earthquake detected near Y.", "Strong earthquake in Z region.", "Minor tremor reported near A city."],
        "TC": ["Typhoon B approaching Okinawa.", "Tropical Storm C moving towards Kyushu.", "Heavy rains expected due to D in Honshu."],
        "FL": ["River E overflowing near Tokyo.", "Flash flood warning for F Prefecture.", "Heavy flooding in G coastal areas."],
        "VO": ["Volcanic activity at Mt. Fuji.", "Ashfall advisory for H Island.", "Eruption at Mt. I."],
        "WF": ["Forest fire spreading near J national park.", "Wildfire near K city under control."],
        "DR": ["Severe drought continues in L region.", "Water restrictions implemented in M City."]
    }
    description = random.choice(description_templates[event_type]) \
                  .replace("X.X", f"{random.uniform(3.0, 8.0):.1f}") \
                  .replace("Y", random.choice(["Sendai", "Kyoto", "Fukuoka"])) \
                  .replace("Z", random.choice(["Tohoku", "Kanto", "Kansai"])) \
                  .replace("A", random.choice(["Sapporo", "Nagoya", "Hiroshima"])) \
                  .replace("B", random.choice(["Hagibis", "Jelawat", "Lan"])) \
                  .replace("C", random.choice(["Kilo", "Lionrock", "Dolphin"])) \
                  .replace("D", random.choice(["Chaba", "Malakas", "Ampil"])) \
                  .replace("E", random.choice(["Shinano", "Tone", "Ishikari"])) \
                  .replace("F", random.choice(["Chiba", "Shizuoka", "Hyogo"])) \
                  .replace("G", random.choice(["Ibaraki", "Aichi", "Okinawa"])) \
                  .replace("H", random.choice(["Izu", "Sado", "Tsushima"])) \
                  .replace("I", random.choice(["Sakurajima", "Asama", "Ontake"])) \
                  .replace("J", random.choice(["Fuji-Hakone-Izu", "Nikko", "Yoshino-Kumano"])) \
                  .replace("K", random.choice(["Nara", "Kanazawa", "Okayama"])) \
                  .replace("L", random.choice(["Setouchi", "Kanto Plain"])) \
                  .replace("M", random.choice(["Osaka", "Yokohama", "Kobe"]))
    
    MOCK_GDACS_ALERTS_FOR_TESTING.append({
        "id": gdacs_mock_id_counter,
        "name": f"{event_type} event {gdacs_mock_id_counter}",
        "eventtype": event_type,
        "alertlevel": alert_level,
        "country": country,
        "latitude": lat,
        "longitude": lon,
        "description": description,
        "htmldescription": f"HTML description for {description}",
        "severitydata": {"severity": random.uniform(0.0, 10.0), "severitytext": f"Simulated severity for {event_type}", "severityunit": "M" if event_type == 'EQ' else "km/h"} # Add severity data for EQ checks
    })
    gdacs_mock_id_counter += 1

def save_alerts_to_csv(alerts, filename, fieldnames):
    """Helper to save a list of dictionaries to a CSV file."""
    # If the file exists, remove it first to ensure it's overwritten with new data
    if os.path.exists(filename):
        os.remove(filename)
        print(f"Removed existing {filename} to regenerate.")
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        # Handle dictionaries within dictionaries for CSV writing (e.g., 'area', 'severitydata')
        rows_to_write = []
        for alert in alerts:
            row = {}
            for field in fieldnames:
                if field in alert:
                    if isinstance(alert[field], dict):
                        row[field] = json.dumps(alert[field]) # Convert dicts to JSON string
                    else:
                        row[field] = alert[field]
                else:
                    row[field] = ""
            rows_to_write.append(row)
        writer.writerows(rows_to_write)
    print(f"Created {filename}")

def get_mock_official_alerts_from_csv(filepath='backend/mock_official_alerts.csv'):
    """Reads mock official alerts from a CSV file."""
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            alerts = []
            for row in reader:
                # Convert 'area' string back to dict
                if 'area' in row and isinstance(row['area'], str):
                    try:
                        row['area'] = json.loads(row['area'].replace("'", "\"")) # Basic conversion for simplicity
                    except json.JSONDecodeError:
                        pass # Handle error if not valid JSON
                alerts.append(row)
            return alerts
    print(f"Warning: {filepath} not found. Using in-memory mock data (MOCK_OFFICIAL_ALERTS). We should run this script to generate it.")
    return MOCK_OFFICIAL_ALERTS


def get_mock_gdacs_alerts_from_csv(filepath='backend/mock_gdacs_alerts_for_testing.csv'):
    """
    Reads mock GDACS alerts from a CSV file.
    If file not found, it generates the in-memory MOCK_GDACS_ALERTS_FOR_TESTING data
    (which is always Japan-centric now) and returns it.
    """
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            alerts = []
            for row in reader:
                # Convert numeric strings back to numbers
                for key in ['id', 'latitude', 'longitude']:
                    if key in row and row[key]:
                        try:
                            row[key] = float(row[key]) # Use float for lat/lon
                            if key == 'id': row[key] = int(row[key])
                        except ValueError: # Handle cases where conversion fails
                            pass
                # Convert severitydata string back to dict
                if 'severitydata' in row and isinstance(row['severitydata'], str):
                    try:
                        row['severitydata'] = json.loads(row['severitydata'].replace("'", "\""))
                    except json.JSONDecodeError:
                        pass
                alerts.append(row)
            return alerts
    print(f"Warning: {filepath} not found. Generating in-memory mock data for GDACS (Japan-centric). We should run this script to generate it.")
    return MOCK_GDACS_ALERTS_FOR_TESTING


def is_location_in_japan(lat, lon):
    """Checks if a given latitude and longitude is within Japan's bounding box."""
    return (JAPAN_BOUNDING_BOX["latitude_min"] <= lat <= JAPAN_BOUNDING_BOX["latitude_max"] and
            JAPAN_BOUNDING_BOX["longitude_min"] <= lon <= JAPAN_BOUNDING_BOX["longitude_max"])

def get_real_official_alerts_gdacs(limit=10, event_type=None):
    """
    Fetches latest GDACS events, filters them for Japan, and processes them.
    Returns alerts relevant to Japan.
    """
    client = GDACSAPIReader()
    japan_alerts = []
    
    try:
        events = client.latest_events(limit=limit, event_type=event_type)

        if events and isinstance(events, list):
            for event in events:
                event_lat = event.get('lat')
                event_lon = event.get('lon')

                if (event_lat is None or event_lon is None) and 'geometry' in event and event['geometry'].get('type') == 'Point':
                    coords = event['geometry'].get('coordinates')
                    if coords and len(coords) == 2:
                        event_lon, event_lat = coords 

                if event_lat is not None and event_lon is not None:
                    if is_location_in_japan(event_lat, event_lon):
                        japan_alerts.append({
                            "id": event.get('id'),
                            "name": event.get('name'),
                            "eventtype": event.get('eventtype'),
                            "alertlevel": event.get('alertlevel'),
                            "country": event.get('country'),
                            "latitude": event_lat,
                            "longitude": event_lon,
                            "description": event.get('description'), 
                            "htmldescription": event.get('htmldescription'),
                            "severitydata": event.get('severitydata', {}) 
                        })
                elif event.get('country') == 'Japan' or event.get('iso3') == 'JPN':
                    if not any(a['id'] == event.get('id') for a in japan_alerts):
                        japan_alerts.append({
                            "id": event.get('id'),
                            "name": event.get('name'),
                            "eventtype": event.get('eventtype'),
                            "alertlevel": event.get('alertlevel'),
                            "country": event.get('country'),
                            "latitude": event_lat, 
                            "longitude": event_lon, 
                            "description": event.get('description'),
                            "htmldescription": event.get('htmldescription'),
                            "severitydata": event.get('severitydata', {})
                        })
        else:
            print("GDACS API returned no events or an unexpected format.")
    except Exception as e:
        print(f"Error fetching real GDACS events: {e}")
    
    return japan_alerts

def monitor_gdacs_for_big_disasters(interval_seconds=60, use_mock_data=False):
    """
    Continuously monitors GDACS for big disasters (Tsunami, Earthquake) in Japan.
    If a big disaster is detected, it will simulate triggering the main support system.
    Can use real GDACS data or mock data from CSV.
    """
    print(f"Starting GDACS monitor for big disasters in Japan (checking every {interval_seconds} seconds, using mock_data={use_mock_data})...")
    while True:
        try:
            if use_mock_data:
                all_japan_alerts = get_mock_gdacs_alerts_from_csv()
                print(f"Using mock GDACS data: {len(all_japan_alerts)} alerts loaded.")
            else:
                all_japan_alerts = get_real_official_alerts_gdacs(limit=20) 
                print(f"Using real GDACS data: {len(all_japan_alerts)} alerts found for Japan.")

            big_disasters_in_japan = []
            for alert in all_japan_alerts:
                if alert['eventtype'] == 'EQ':
                    if 'severitydata' in alert and alert['severitydata'].get('severityunit') == 'M' and alert['severitydata'].get('severity', 0) >= 6.0:
                        big_disasters_in_japan.append(alert)
                    elif "tsunami" in alert.get('description', '').lower() or "tsunami" in alert.get('htmldescription', '').lower():
                        big_disasters_in_japan.append(alert)
                elif alert['eventtype'] == 'TC':
                    if "tsunami" in alert.get('description', '').lower() or "tsunami" in alert.get('htmldescription', '').lower():
                        big_disasters_in_japan.append(alert)
                    else: 
                         big_disasters_in_japan.append(alert)

            if big_disasters_in_japan:
                print(f"--- BIG DISASTER DETECTED IN JAPAN! ---")
                for disaster in big_disasters_in_japan:
                    print(f"  Event ID: {disaster['id']}")
                    print(f"  Event Type: {disaster['eventtype']}")
                    print(f"  Event Name: {disaster['name']}")
                    print(f"  Alert Level: {disaster['alertlevel']}")
                    print(f"  Description: {disaster['description']}")
                    print("  *** TRIGGERING MAIN SUPPORT SYSTEM: ALERTING USER & REQUESTING LOCATION ***")
                    # Call the main support system here
                    run_support_system() # Actual call to the main app
                print("---------------------------------------")
            else:
                print(f"No big disasters detected in Japan.")

        except Exception as e:
            print(f"Error in GDACS monitor loop: {e}")
        
        time.sleep(interval_seconds)

if __name__ == "__main__":
    # --- This section is now dedicated to a one-time fetch of real disaster data for Japan ---
    print("--- Fetching latest real GDACS disaster events for Japan... ---")
    
    # Fetch up to 50 latest events to get a good sample
    real_japan_alerts = get_real_official_alerts_gdacs(limit=50)
    
    if real_japan_alerts:
        print(f"Fetched {len(real_japan_alerts)} real disaster alerts for Japan.")
        
        # Define the output CSV file path
        output_csv_path = 'backend/real_time_japan_disasters.csv'
        
        # Define the fieldnames for the CSV
        fieldnames = ["id", "name", "eventtype", "alertlevel", "country", 
                      "latitude", "longitude", "description", "htmldescription", "severitydata"]
        
        # Save the fetched data to the CSV file
        save_alerts_to_csv(real_japan_alerts, output_csv_path, fieldnames)
        
        print(f"\nSuccessfully saved the real-time Japan disaster data to: {output_csv_path}")
    else:
        print("No real-time disaster events found for Japan at this time.")

    # --- The original logic for generating mock data and running the monitor is temporarily disabled. ---
    # --- To run the full system demo again, comment out the section above and uncomment the section below. ---

    # # Ensure mock CSVs are generated if they don't exist
    # if not os.path.exists('backend/mock_official_alerts.csv'):
    #     save_alerts_to_csv(MOCK_OFFICIAL_ALERTS, 'backend/mock_official_alerts.csv', 
    #                        fieldnames=["id", "area", "type", "details"])
    
    # # This will now regenerate the mock_gdacs_alerts_for_testing.csv with Japan-centric data
    # save_alerts_to_csv(MOCK_GDACS_ALERTS_FOR_TESTING, 'backend/mock_gdacs_alerts_for_testing.csv', 
    #                    fieldnames=["id", "name", "eventtype", "alertlevel", "country", 
    #                                "latitude", "longitude", "description", "htmldescription", "severitydata"])

    # # Test fetching events from mock and real GDACS
    # print("--- Testing GDACS Event Fetching (Mock Data) ---")
    # mock_japan_alerts = get_mock_gdacs_alerts_from_csv()
    # print(f"Fetched {len(mock_japan_alerts)} mock GDACS alerts for Japan (from CSV).")
    # for alert in mock_japan_alerts[:2]: # Print first 2 to keep output short
    #     print(f"  - {alert.get('name')} ({alert.get('eventtype')}) - Lat: {alert.get('latitude')}, Lon: {alert.get('longitude')}")
    #     print(f"    Description: {alert.get('description')}")

    # print("\n--- Testing GDACS Event Fetching (Real Data) ---")
    # real_japan_alerts_test = get_real_official_alerts_gdacs(limit=5, event_type='EQ')
    # print(f"Fetched {len(real_japan_alerts_test)} real earthquake alerts for Japan:")
    # for alert in real_japan_alerts_test: # Only iterate if real alerts are found
    #     print(f"  - {alert.get('name')} ({alert.get('eventtype')}) - Lat: {alert.get('latitude')}, Lon: {alert.get('longitude')}")
    #     print(f"    Description: {alert.get('description')}")
    
    # print("\n--- Starting GDACS Monitor (will check every 10 seconds for demo) ---")
    # # For a quicker demo, use mock data:
    # monitor_gdacs_for_big_disasters(interval_seconds=10, use_mock_data=True) 
    # # To use real data, set use_mock_data=False:
    # # monitor_gdacs_for_big_disasters(interval_seconds=300, use_mock_data=False) 
