
import pandas as pd
import os
import random

JAPAN_BOUNDING_BOX = {
    "min_lat": 30.0,
    "max_lat": 46.0,
    "min_lon": 129.0,
    "max_lon": 146.0
}

def generate_mock_seismic_vulnerability_map(num_entries=50):
    """Generates a mock seismic vulnerability map for regions in Japan."""
    vulnerability_data = []
    for i in range(num_entries):
        # Random location within Japan bounding box
        lat = round(random.uniform(JAPAN_BOUNDING_BOX["min_lat"], JAPAN_BOUNDING_BOX["max_lat"]), 4)
        lon = round(random.uniform(JAPAN_BOUNDING_BOX["min_lon"], JAPAN_BOUNDING_BOX["max_lon"]), 4)
        
        # Simulate vulnerability score (e.g., 1-10, 10 being most vulnerable)
        vulnerability_score = random.randint(1, 10)
        
        vulnerability_data.append({
            "region_id": f"region_{i+1}",
            "latitude": lat,
            "longitude": lon,
            "vulnerability_score": vulnerability_score,
            "description": f"Area with seismic vulnerability score {vulnerability_score}"
        })
    return vulnerability_data

def main():
    # Generate mock seismic vulnerability data
    seismic_data = generate_mock_seismic_vulnerability_map(50)
    csv_path = os.path.join(os.path.dirname(__file__), "mock_seismic_vulnerability_map.csv")
    pd.DataFrame(seismic_data).to_csv(csv_path, index=False)
    print(f"Generated mock seismic vulnerability map to: {csv_path}")

if __name__ == "__main__":
    main()
