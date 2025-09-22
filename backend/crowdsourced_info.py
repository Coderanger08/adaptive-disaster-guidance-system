
import pandas as pd
import os
import random
from datetime import datetime, timedelta

JAPAN_BOUNDING_BOX = {
    "min_lat": 30.0,
    "max_lat": 46.0,
    "min_lon": 129.0,
    "max_lon": 146.0
}

def _simulate_llm_severity_detection(message):
    """Simulates LLM detection of hazard type and severity from a message.
    This function now uses more granular keyword and pattern matching to simulate
    data mining techniques for extracting richer insights from unstructured text.
    """
    message_lower = message.lower()
    severity = "low"
    hazard_type = "general_hazard"

    # Enhanced Earthquake-related keyword and pattern matching
    if "earthquake" in message_lower or "shaking" in message_lower or "tremor" in message_lower or "aftershock" in message_lower:
        hazard_type = "earthquake_impact"
        if "strong" in message_lower or "violent" in message_lower or "huge jolt" in message_lower or "major" in message_lower:
            severity = "high"
        elif "felt" in message_lower or "minor" in message_lower or "small" in message_lower:
            severity = "medium"

        if "cracks" in message_lower or "collapsed" in message_lower or "structural damage" in message_lower or "building swaying violently" in message_lower:
            hazard_type = "structural_damage"
            severity = "critical"
        elif "power" in message_lower and ("outage" in message_lower or "flickered" in message_lower or "off" in message_lower):
            hazard_type = "power_outage"
            severity = "medium"
        elif "gas leak" in message_lower or "smell of gas" in message_lower:
            hazard_type = "gas_leak"
            severity = "critical"
        elif "landslide" in message_lower or "mudslide" in message_lower:
            hazard_type = "landslide"
            severity = "high"
        elif "road" in message_lower and ("cracks" in message_lower or "unsafe" in message_lower or "damaged" in message_lower):
            hazard_type = "road_damage"
            severity = "high"

    # Enhanced Tsunami-related keyword and pattern matching
    if "tsunami" in message_lower or "water rising" in message_lower or "flood" in message_lower or "evacuate" in message_lower or "coast" in message_lower or "ocean receded" in message_lower or "surge" in message_lower:
        hazard_type = "tsunami_flooding"
        if "rapidly" in message_lower or "high" in message_lower or "submerged" in message_lower or "danger" in message_lower or "terrifying" in message_lower or "meters wave" in message_lower:
            severity = "critical"
        elif "rising" in message_lower or "advisory" in message_lower or "moderate" in message_lower:
            severity = "high"

        if "road" in message_lower and ("blocked" in message_lower or "impassable" in message_lower or "flooded" in message_lower):
            hazard_type = "road_closure"
            severity = "high"
        elif "debris" in message_lower or "washed ashore" in message_lower:
            hazard_type = "debris_on_road"
            severity = "medium"
        elif "bridge" in message_lower and "unstable" in message_lower or "damaged" in message_lower:
            hazard_type = "bridge_damage"
            severity = "critical"

    # General road blockage/damage (can be from either event type or independent)
    if "road blocked" in message_lower or "route blocked" in message_lower or "impassable" in message_lower or "debris" in message_lower:
        if hazard_type == "general_hazard": # Only set if no specific hazard yet
            hazard_type = "road_closure"
        if severity == "low" or severity == "medium": # Elevate severity if it's low
            severity = "high"

    if "fire" in message_lower or "blaze" in message_lower or "burning" in message_lower:
        if hazard_type == "general_hazard" or hazard_type == "earthquake_impact" or hazard_type == "tsunami_flooding":
            hazard_type = "fire"
            severity = "critical"

    return {"hazard_type": hazard_type, "severity": severity}

def generate_mock_crowdsourced_reports(num_entries=30):
    """Generates mock crowdsourced social media reports for Japan."""
    mock_reports = []
    start_time = datetime.now() - timedelta(days=1)

    earthquake_messages = [
        "Strong shaking felt in Tokyo! People are panicking. #earthquake #Tokyo",
        "Minor earthquake just now. Everything seems okay in Shibuya. #Japan",
        "Heard a loud rumble and felt shaking for a few seconds. Power flickered. #earthquakeJapan",
        "Cracks appearing in the road near my house after the quake. Avoid this area! #damage #Tokyo",
        "Buildings swaying violently. Hope everyone is safe. #JapanQuake",
        "Just felt a prolonged tremor. No visible damage yet. #earthquake",
        "Glass shattered in my office. Emergency services are being called. #TokyoCrisis",
        "Experiencing aftershocks. Staying calm and following safety protocols. #safetyfirst",
        "Many people evacuating coastal areas after the earthquake warning. #evacuation #tsunamiwarning",
        "Our neighborhood is without power after the strong quake. Roads might be unsafe.",
        "Felt a huge jolt, thought my building was going to collapse. #bigearthquake",
        "Small quake, didn't even spill my coffee. Life goes on! #Japan",
        "Is anyone else feeling these continuous tremors? So unsettling. #earthquake",
        "My house is fine, but I hear sirens in the distance. Pray for Tokyo.",
        "Local news reporting structural damage in older buildings post-quake.",
    ]

    tsunami_messages = [
        "Water rising quickly near the coast in Sendai! Get to higher ground! #tsunami #Sendai",
        "Tsunami advisory issued for coastal areas. Evacuate immediately! #Japan",
        "Seeing debris being washed ashore. Stay away from the beaches. #tsunamialert",
        "People rushing inland from the waterfront. It looks serious. #coastaldanger",
        "Heard the tsunami sirens. Heading to the designated shelter now. #safety",
        "Flooding in low-lying areas already. Cars submerged. #disaster",
        "The ocean receded strangely, now starting to surge back. This is terrifying. #tsunami",
        "News reporting a 3-meter tsunami wave expected in minutes. Seek high ground!",
        "Bridge looks unstable due to the water force. Avoid crossing! #damagedbridge",
        "Our evacuation route is partially flooded. Looking for alternatives. #routeblocked",
        "Family is safe, but the village is getting covered by water. #tsunamiflooding",
        "Just heard the all-clear for the tsunami advisory. Returning home cautiously.",
        "Still on high alert. The coast guard is warning people to stay away from the shore.",
        "Never seen the water so agitated. This feels different. #tsunami",
        "Roads near the port are impassable due to water and debris. #roadclosure",
    ]

    all_messages = earthquake_messages + tsunami_messages

    # Specific hazards around Ikebukuro-Rikkyo University area (approx. 35.72-35.73 Lat, 139.70-139.71 Lon)
    ikebukuro_rikkyo_hazards = [
        {"message": "Road completely blocked near Ikebukuro station east exit due to debris. Avoid the area! #roadblock #Ikebukuro", "latitude": 35.7290, "longitude": 139.7120, "source": "social_media"},
        {"message": "Small fire reported in a building near Rikkyo University main gate. Emergency services on site. #fire #RikkyoUniversity", "latitude": 35.7320, "longitude": 139.7050, "source": "social_media"},
        {"message": "Partial road damage on Meiji-dori near Ikebukuro. Drive with caution. #roaddamage", "latitude": 35.7280, "longitude": 139.7090, "source": "social_media"},
        {"message": "Reports of a gas leak incident near the intersection of Rikkyo-dori and Junisho-dori. High severity, evacuate nearby buildings. #gasleak #Toshima", "latitude": 35.7315, "longitude": 139.7030, "source": "official_report"},
        {"message": "Debris scattered across the sidewalk along Rikkyo-dori. Impassable for pedestrians. #debris #Rikkyo", "latitude": 35.7305, "longitude": 139.7045, "source": "social_media"},
        {"message": "Power lines down near Ikebukuro West Exit Park. Area is cordoned off. #poweroutage", "latitude": 35.7298, "longitude": 139.7085, "source": "social_media"},
        {"message": "Official alert: Bridge instability detected on a pedestrian overpass near Ikebukuro Station. Avoid all overpasses in the area. #bridge_damage #official", "latitude": 35.7295, "longitude": 139.7100, "source": "official_report"},
    ]

    official_messages = [
        "OFFICIAL REPORT: Widespread power outages reported across Toshima Ward following seismic activity. Assess local conditions carefully.",
        "OFFICIAL ALERT: Multiple reports of structural damage in older residential areas of Tokyo. Stay indoors if possible.",
        "OFFICIAL BULLETIN: Tsunami advisory remains in effect for coastal regions. Follow evacuation orders.",
        "OFFICIAL REPORT: Emergency services are responding to a major fire in an industrial area of Tokyo. Avoid the vicinity.",
        "OFFICIAL WARNING: Landslide risk elevated in mountainous areas due to recent rainfall and seismic tremors. Evacuate immediately if in affected zones."
    ]

    for i in range(num_entries):
        # Choose between general Japan-wide messages or specific Ikebukuro-Rikkyo hazards
        if i < len(ikebukuro_rikkyo_hazards): # Prioritize specific hazards first
            report_data = ikebukuro_rikkyo_hazards[i]
            message = report_data["message"]
            lat = report_data["latitude"]
            lon = report_data["longitude"]
            source = report_data["source"]
        else:
            if random.random() < 0.2: # 20% chance for an official message for other reports
                message = random.choice(official_messages)
                source = "official_report"
            else:
                message = random.choice(all_messages)
                source = "social_media"
            # Random location within Japan bounding box
            lat = round(random.uniform(JAPAN_BOUNDING_BOX["min_lat"], JAPAN_BOUNDING_BOX["max_lat"]), 4)
            lon = round(random.uniform(JAPAN_BOUNDING_BOX["min_lon"], JAPAN_BOUNDING_BOX["max_lon"]), 4)
        
        report_time = start_time + timedelta(minutes=random.randint(0, 1440))

        report = {
            "timestamp": report_time.isoformat(),
            "user_id": f"user_{random.randint(1000, 9999)}",
            "message": message,
            "latitude": lat,
            "longitude": lon,
            "source": source, # Added source field
        }
        mock_reports.append(report)

    return mock_reports

def process_crowdsourced_reports_data(mock_reports):
    """Processes raw mock crowdsourced reports to extract structured hazard data."""
    processed_hazards = []
    for report in mock_reports:
        llm_output = _simulate_llm_severity_detection(report["message"])
        hazard = {
            "timestamp": report["timestamp"],
            "hazard_type": llm_output["hazard_type"],
            "severity": llm_output["severity"],
            "latitude": report["latitude"],
            "longitude": report["longitude"],
            "source_message": report["message"],
            "source": report["source"], # New source field
        }
        processed_hazards.append(hazard)
    return processed_hazards

def main():
    # Generate raw mock crowdsourced reports
    raw_reports = generate_mock_crowdsourced_reports(30)
    raw_csv_path = os.path.join(os.path.dirname(__file__), "mock_crowdsourced_reports.csv")
    pd.DataFrame(raw_reports).to_csv(raw_csv_path, index=False)
    print(f"Generated raw mock crowdsourced reports to: {raw_csv_path}")

    # Process these reports
    processed_hazards = process_crowdsourced_reports_data(raw_reports)
    processed_csv_path = os.path.join(os.path.dirname(__file__), "processed_crowdsourced_hazards.csv")
    pd.DataFrame(processed_hazards).to_csv(processed_csv_path, index=False)
    print(f"Generated processed crowdsourced hazards to: {processed_csv_path}")

if __name__ == "__main__":
    main()
