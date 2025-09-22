import math
import random
import os
# import csv # No longer needed, using pandas
# import json # No longer needed, using pandas
import pandas as pd # New import
import folium # New import

# --- Helper functions for CSV management (if needed for shelters or other simple mocks) ---
# def save_to_csv(data, filename, fieldnames):
#     """Saves a list of dictionaries to a CSV file, handling nested dicts."""
#     if os.path.exists(filename):
#         os.remove(filename)
#         print(f"Removed existing {filename} to regenerate.")
    
#     with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
#         writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
#         writer.writeheader()
#         rows_to_write = []
#         for item in data:
#             row = {}
#             for field in fieldnames:
#                 if field in item:
#                     if isinstance(item[field], dict):
#                         row[field] = json.dumps(item[field]) # Convert dicts to JSON string
#                     else:
#                         row[field] = item[field]
#                 else:
#                     row[field] = ""
#             rows_to_write.append(row)
#         writer.writerows(rows_to_write)
#     print(f"Created {filename}")

# def load_from_csv(filename, numeric_keys=None, dict_keys=None):
#     """Loads data from a CSV file, converting numeric and dict strings back."""
#     if not os.path.exists(filename):
#         print(f"Warning: {filename} not found.")
#         return []
    
#     with open(filename, 'r', encoding='utf-8') as csvfile:
#         reader = csv.DictReader(csvfile)
#         data = []
#         for row in reader:
#             for key in numeric_keys or []:
#                 if key in row and row[key]:
#                     try:
#                         row[key] = float(row[key])
#                     except ValueError:
#                         pass
#             for key in dict_keys or []:
#                 if key in row and row[key]:
#                     try:
#                         row[key] = json.loads(row[key])
#                     except json.JSONDecodeError:
#                         pass
#             data.append(row)
#         return data

# --- Main Application Logic ---

# Placeholder for Supabase integration (as discussed, will be for shelters initially)
# from supabase import create_client, Client
# supabase: Client = create_client("YOUR_SUPABASE_URL", "YOUR_SUPABASE_ANON_KEY")

def get_user_location():
    """Simulates getting the user's current latitude and longitude."""
    print("Requesting user location...")
    return {"latitude": 35.7295, "longitude": 139.7101} # Ikebukuro Station, Tokyo

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371 # Radius of Earth in kilometers
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

# Function to check if a point is near a high-severity hazard
def is_near_high_severity_hazard(lat, lon, hazards, radius_km=1.0):
    for hazard in hazards:
        if hazard['severity'] in ["high", "critical"]:
            if haversine_distance(lat, lon, hazard['latitude'], hazard['longitude']) <= radius_km:
                return True
    return False

def find_nearest_shelters(user_lat, user_lon, all_facilities):
    """
    Finds the three nearest shelters to the user's location from all_facilities.
    """
    print(f"Finding nearest shelters to ({user_lat}, {user_lon})...")

    shelters = [f for f in all_facilities if f['type'] == 'shelter']

    for shelter in shelters:
        shelter['distance'] = haversine_distance(user_lat, user_lon, shelter['latitude'], shelter['longitude'])
    
    # Assuming all mock shelters are 'Open' for now
    nearest_shelters = sorted(shelters, key=lambda x: x['distance'])[:3]
    print("Nearest shelters identified:")
    for shelter in nearest_shelters:
        print(f"  - {shelter['name']} (Distance: {shelter['distance']:.2f} km)")
    return nearest_shelters

def find_nearest_unaffected_facilities(user_lat, user_lon, all_facilities, hazards, facility_types, num_results=3):
    """
    Finds the nearest unaffected hospitals or fire stations to the user's location.
    """
    print(f"\nFinding nearest unaffected {', '.join(facility_types)} to ({user_lat}, {user_lon})...")

    relevant_facilities = [f for f in all_facilities if f['type'] in facility_types]

    unaffected_facilities = []
    for facility in relevant_facilities:
        if not is_near_high_severity_hazard(facility['latitude'], facility['longitude'], hazards, radius_km=1.5): # Check for hazards within 1.5km
            facility['distance'] = haversine_distance(user_lat, user_lon, facility['latitude'], facility['longitude'])
            unaffected_facilities.append(facility)
    
    if not unaffected_facilities:
        print(f"No unaffected {', '.join(facility_types)} found nearby.")
        return []

    nearest_unaffected = sorted(unaffected_facilities, key=lambda x: x['distance'])[:num_results]
    print(f"Nearest unaffected {', '.join(facility_types)} identified:")
    for facility in nearest_unaffected:
        print(f"  - {facility['name']} ({facility['type'].replace('_', ' ').title()}) (Distance: {facility['distance']:.2f} km)")
    return nearest_unaffected

def calculate_safest_route(user_lat, user_lon, destination_shelter, hazards, seismic_map):
    """
    Placeholder for calculating the safest route.
    This function would integrate crowdsourced hazards and seismic vulnerability.
    """
    print(f"\nCalculating safest route from ({user_lat}, {user_lon}) to {destination_shelter['name']}...")
    print("  Considering real-time hazards from crowdsourced reports...")
    
    # Example of a mock safest route calculation to avoid a specific hazard between Ikebukuro and Rikkyo
    # Ikebukuro Station: 35.7295, 139.7101
    # Rikkyo University Shelter: 35.7290, 139.7040

    # Let's assume a road blockage/fire hazard around (35.7310, 139.7070) which is on a direct path.
    # We'll create a detour for the safest route.

    # Simplified mock path to avoid a hazard, visually following roads around Ikebukuro-Rikkyo
    safest_path_coordinates_detour = [
        [user_lat, user_lon],                                         # Start at Ikebukuro Station (West Exit area)
        [35.7285, 139.7105], # Slight curve southwest on a main road
        [35.7270, 139.7090], # Continue southwest
        [35.7265, 139.7065], # Turn west onto a smaller street, away from direct path hazards
        [35.7275, 139.7045], # Head north-west, approaching Rikkyo
        [destination_shelter['latitude'], destination_shelter['longitude']] # End at Rikkyo University Shelter
    ]

    safest_path_coordinates_direct = [
        [user_lat, user_lon],
        [destination_shelter['latitude'], destination_shelter['longitude']]
    ]

    # Check if there are any critical or high severity hazards that would necessitate a detour
    # For this demo, we'll assume the mock hazards around Ikebukuro-Rikkyo already necessitate this path.
    critical_hazards_nearby = [h for h in hazards if h['severity'] in ["high", "critical"] and \
                               haversine_distance(user_lat, user_lon, h['latitude'], h['longitude']) < 1.0] # Within 1km of start

    if critical_hazards_nearby:
        print("    Critical hazards detected nearby. Suggesting detour.")
        return safest_path_coordinates_detour
    else:
        print("    No critical hazards directly on path. Proceeding with direct route (conceptual).")
        return safest_path_coordinates_direct

    # For displaying info in console (unchanged logic)
    # The following lines are now redundant as return statements are above
    # for hazard in hazards:
    #     print(f"    - Hazard: {hazard['hazard_type']} (Severity: {hazard['severity']}) at ({hazard['latitude']:.4f}, {hazard['longitude']:.4f})")
    # print("  Considering static seismic vulnerability data...")
    # for seismic_area in seismic_map:
    #     print(f"    - Region: {seismic_area['region_id']} (Vulnerability: {seismic_area['vulnerability_score']}) at ({seismic_area['latitude']:.4f}, {seismic_area['longitude']:.4f})")
    
    # print("  [Safest route calculation logic (A* with dynamic weights) would go here]")
    # print("  Safest route determined (conceptual detour)...")
    # return safest_path_coordinates

def run_support_system():
    """
    This function orchestrates the support system's flow:
    1. Gets user location.
    2. Finds nearest shelters.
    It will eventually be triggered by real_time_disaster_info.py upon disaster detection.
    """
    print("\n--- ACTIVATE ADAPTIVE DISASTER GUIDANCE SYSTEM (Simplified) ---")
    
    user_location = get_user_location()
    user_lat = user_location["latitude"]
    user_lon = user_location["longitude"]

    # Load all facilities (shelters, hospitals, fire stations)
    facilities_csv_path = os.path.join(os.path.dirname(__file__), "mock_facilities.csv")
    if not os.path.exists(facilities_csv_path):
        print(f"Error: Mock facilities CSV not found at {facilities_csv_path}")
        return
    all_facilities_df = pd.read_csv(facilities_csv_path)
    all_facilities = all_facilities_df.to_dict(orient='records')
    print(f"Loaded {len(all_facilities)} facilities (shelters, hospitals, fire stations).")

    nearest_shelters = find_nearest_shelters(user_lat, user_lon, all_facilities)

    if nearest_shelters:
        print(f"Support system ready to provide routes to shelters.")

        # Load crowdsourced hazards
        processed_hazards_path = os.path.join(os.path.dirname(__file__), "processed_crowdsourced_hazards.csv")
        if os.path.exists(processed_hazards_path):
            hazards_df = pd.read_csv(processed_hazards_path)
            hazards = hazards_df.to_dict(orient='records')
            print(f"Loaded {len(hazards)} crowdsourced hazards.")
        else:
            hazards = []
            print(f"Warning: Processed crowdsourced hazards CSV not found at {processed_hazards_path}")

        # Load seismic vulnerability map
        seismic_map_path = os.path.join(os.path.dirname(__file__), "mock_seismic_vulnerability_map.csv")
        if os.path.exists(seismic_map_path):
            seismic_df = pd.read_csv(seismic_map_path)
            seismic_map = seismic_df.to_dict(orient='records')
            print(f"Loaded {len(seismic_map)} seismic vulnerability areas.")
        else:
            seismic_map = []
            print(f"Warning: Mock seismic vulnerability map CSV not found at {seismic_map_path}")

        # For demonstration, calculate safest route to the first nearest shelter
        if nearest_shelters:
            safest_route_path = calculate_safest_route(user_lat, user_lon, nearest_shelters[0], hazards, seismic_map)
            print(f"\nRoute provided: {safest_route_path}")

            # Find and display nearest unaffected hospitals and fire stations
            nearest_unaffected_hospitals = find_nearest_unaffected_facilities(user_lat, user_lon, all_facilities, hazards, ["hospital"], num_results=2)
            nearest_unaffected_fire_stations = find_nearest_unaffected_facilities(user_lat, user_lon, all_facilities, hazards, ["fire_station"], num_results=2)

            # --- Map Visualization using Folium ---
            map_center = [user_lat, user_lon]
            m = folium.Map(location=map_center, zoom_start=15) # Increased zoom for better visibility

            # User's location
            folium.Marker(
                [user_lat, user_lon],
                popup="Your Location (Ikebukuro Station)", # Updated popup
                icon=folium.Icon(color="blue", icon="user") # Changed icon to user
            ).add_to(m)

            # Nearest shelters
            for idx, shelter in enumerate(nearest_shelters):
                folium.Marker(
                    [shelter['latitude'], shelter['longitude']],
                    popup=f"Shelter {idx+1}: {shelter['name']} (Distance: {shelter['distance']:.2f} km)",
                    icon=folium.Icon(color="green", icon="home")
                ).add_to(m)

            # Safest Route (using the path generated by calculate_safest_route)
            if safest_route_path:
                folium.PolyLine(
                    safest_route_path,
                    color="red",
                    weight=5,
                    opacity=0.7,
                    tooltip="Safest Route (Conceptual Detour)"
                ).add_to(m)
            
            # Visualize Crowdsourced Hazards
            for hazard in hazards:
                color = "orange"
                icon = "info-sign"
                if hazard['severity'] == "critical": # New critical severity
                    color = "purple"
                elif hazard['severity'] == "high":
                    color = "darkred"
                elif hazard['severity'] == "medium":
                    color = "red"
                
                # More specific icons for key hazards
                if hazard['hazard_type'] == "fire":
                    icon = "fire"
                    color = "darkred" # Fire should always be dark red
                elif hazard['hazard_type'] == "road_closure" or hazard['hazard_type'] == "road_damage":
                    icon = "ban"
                    color = "black" # Road closure/damage should be black

                folium.Marker(
                    [hazard['latitude'], hazard['longitude']],
                    popup=f"Hazard: {hazard['hazard_type']} (Severity: {hazard['severity']})<br>Source: {hazard['source'].replace('_', ' ').title()}<br>Message: {hazard['source_message'][:50]}...",
                    icon=folium.Icon(color=color, icon=icon, prefix="fa") # Use Font Awesome icons
                ).add_to(m)

            # Visualize Seismic Vulnerability
            for seismic_area in seismic_map:
                color = "lightgray"
                if seismic_area['vulnerability_score'] >= 8: # High vulnerability
                    color = "darkblue"
                elif seismic_area['vulnerability_score'] >= 5: # Medium vulnerability
                    color = "blue"

                folium.Circle(
                    [seismic_area['latitude'], seismic_area['longitude']],
                    radius=200 * seismic_area['vulnerability_score'], # Larger radius for higher vulnerability
                    color=color,
                    fill=True,
                    fill_color=color,
                    fill_opacity=0.3,
                    popup=f"Seismic Vulnerability: {seismic_area['vulnerability_score']}"
                ).add_to(m)

            # Visualize Unaffected Hospitals
            for hospital in nearest_unaffected_hospitals:
                folium.Marker(
                    [hospital['latitude'], hospital['longitude']],
                    popup=f"Unaffected Hospital: {hospital['name']} ({hospital['distance']:.2f} km)",
                    icon=folium.Icon(color="lightred", icon="medkit")
                ).add_to(m)
            
            # Visualize Unaffected Fire Stations
            for fire_station in nearest_unaffected_fire_stations:
                folium.Marker(
                    [fire_station['latitude'], fire_station['longitude']],
                    popup=f"Unaffected Fire Station: {fire_station['name']} ({fire_station['distance']:.2f} km)",
                    icon=folium.Icon(color="orange", icon="fire")
                ).add_to(m)

            map_output_path = os.path.join(os.path.dirname(__file__), "safest_route_map.html")
            m.save(map_output_path)
            print(f"\nInteractive map saved to: {map_output_path}")
            print(f"Open this file in your web browser to visualize shelters, safest route, and unaffected facilities.")

    else:
        print("No open shelters found nearby.")

if __name__ == "__main__":
    # This block is for direct testing of the simplified main app functionality.
    # In a real scenario, run_support_system() would be called by real_time_disaster_info.py.
    run_support_system()
