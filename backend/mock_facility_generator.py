
import pandas as pd
import os

def generate_mock_facilities_csv():
    # Mock data for shelters in Tokyo
    mock_shelters = [
        {"name": "Tokyo Dome Shelter 1", "latitude": 35.7058, "longitude": 139.7523, "type": "shelter"},
        {"name": "Shinjuku Gyoen Shelter", "latitude": 35.6852, "longitude": 139.7118, "type": "shelter"},
        {"name": "Ueno Park Shelter", "latitude": 35.7144, "longitude": 139.7741, "type": "shelter"},
        {"name": "Imperial Palace East Garden Shelter", "latitude": 35.6888, "longitude": 139.7570, "type": "shelter"},
        {"name": "Roppongi Hills Shelter", "latitude": 35.6601, "longitude": 139.7291, "type": "shelter"},
        {"name": "Tokyo Station Area Shelter", "latitude": 35.6812, "longitude": 139.7671, "type": "shelter"},
        {"name": "Shibuya Crossing Shelter", "latitude": 35.6591, "longitude": 139.7004, "type": "shelter"},
        {"name": "Sumida Park Shelter", "latitude": 35.7107, "longitude": 139.8037, "type": "shelter"},
        {"name": "Yoyogi Park Shelter", "latitude": 35.6710, "longitude": 139.6953, "type": "shelter"},
        {"name": "Akihabara Shelter", "latitude": 35.7009, "longitude": 139.7744, "type": "shelter"},
        # Realistic mock data for shelters in Toshima City
        {"name": "Somei Cemetery & Komagome Shelter", "latitude": 35.7360, "longitude": 139.7550, "type": "shelter"},
        {"name": "Zoshigaya Cemetery Shelter", "latitude": 35.7100, "longitude": 139.7190, "type": "shelter"},
        {"name": "Toshima Kuritsu Sogo Taiikujo Shelter", "latitude": 35.7230, "longitude": 139.7290, "type": "shelter"},
        {"name": "Gakushuin University Shelter", "latitude": 35.7100, "longitude": 139.7080, "type": "shelter"},
        {"name": "Rikkyo University Shelter", "latitude": 35.7290, "longitude": 139.7040, "type": "shelter"},
    ]

    # Mock data for hospitals in Tokyo
    mock_hospitals = [
        {"name": "Tokyo General Hospital", "latitude": 35.6790, "longitude": 139.7090, "type": "hospital"},
        {"name": "Shinjuku Medical Center", "latitude": 35.6940, "longitude": 139.6970, "type": "hospital"},
        {"name": "Ueno Emergency Hospital", "latitude": 35.7170, "longitude": 139.7780, "type": "hospital"},
        {"name": "Roppongi Clinic", "latitude": 35.6640, "longitude": 139.7340, "type": "hospital"},
    ]

    # Mock data for fire stations in Tokyo
    mock_fire_stations = [
        {"name": "Tokyo Central Fire Station", "latitude": 35.6820, "longitude": 139.7520, "type": "fire_station"},
        {"name": "Shibuya Fire Department", "latitude": 35.6610, "longitude": 139.6990, "type": "fire_station"},
        {"name": "Ueno Fire Station", "latitude": 35.7130, "longitude": 139.7750, "type": "fire_station"},
    ]

    all_facilities = mock_shelters + mock_hospitals + mock_fire_stations

    df = pd.DataFrame(all_facilities)
    csv_path = os.path.join(os.path.dirname(__file__), "mock_facilities.csv")
    df.to_csv(csv_path, index=False)
    print(f"Mock facilities CSV generated at: {csv_path}")

if __name__ == "__main__":
    generate_mock_facilities_csv()
