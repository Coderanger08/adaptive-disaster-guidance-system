# Adaptive Disaster Guidance System

## Project Overview

This project develops an **Adaptive Disaster Guidance System** designed to provide real-time, context-aware guidance during natural disasters. The core innovation is the "Safest Route" feature, which dynamically integrates heterogeneous data sources—including real-time unstructured official reports, crowdsourced information, and static seismic vulnerability maps—to offer evacuation routes that prioritize safety over mere speed. The system also identifies and displays the nearest unaffected critical facilities like hospitals and fire stations.

## Key Features

1.  **Disaster Detection:** Monitors official alerts for "big disasters" (e.g., high-magnitude earthquakes, tsunamis) in specific regions (currently Japan).
2.  **User Location & Nearest Shelters:** Upon disaster detection, the system activates, simulates acquiring user location, and identifies the three nearest designated evacuation shelters.
3.  **Intelligent Data Integration:** Leverages a multi-layered data strategy:
    *   **Official Unstructured Reports:** Processes these for critical, broad-scale disaster information.
    *   **Crowdsourced Unstructured Data:** Mines social media-like reports for hyper-local, immediate hazard details (e.g., road blockages, structural damage, localized flooding).
    *   **Static Seismic Vulnerability Maps:** Incorporates pre-existing risk data for foundational safety assessment.
4.  **"Safest Route" Calculation (Conceptual):** Demonstrates how a dynamic pathfinding algorithm (like A* search) would integrate real-time hazard data and static vulnerability scores to calculate a route that minimizes exposure to danger.
5.  **Unaffected Critical Facilities:** Identifies and displays the nearest hospitals and fire stations that are not impacted by detected high-severity hazards.
6.  **Interactive Map Visualization:** Generates an interactive HTML map (`safest_route_map.html`) displaying:
    *   User's simulated location.
    *   Nearest shelters.
    *   A placeholder for the safest route.
    *   Visualizations of crowdsourced hazards (colored by severity).
    *   Visualizations of seismic vulnerability zones.
    *   Markers for unaffected hospitals and fire stations.

## AI & Algorithmic Aspects

### Data Mining & AI

The system utilizes **simulated AI/Natural Language Processing (NLP) techniques** to perform data mining on unstructured text. The `_simulate_llm_severity_detection` function in `backend/crowdsourced_info.py` acts as our AI component. It employs **enhanced rule-based and pattern-matching logic** to extract specific hazard types (e.g., "structural_damage", "road_closure", "tsunami_flooding", "power_outage", "gas_leak", "landslide", "debris_on_road", "bridge_damage") and assign nuanced severity levels ("low", "medium", "high", "critical") from raw text reports. This demonstrates how unstructured, qualitative data is transformed into structured, actionable intelligence.

### Algorithms Used (Implemented)

1.  **Rule-Based Text Classification / Information Extraction:** (`backend/crowdsourced_info.py`) Processes unstructured reports to identify hazard types and severities.
2.  **Haversine Distance Formula:** (`backend/main_app.py`) Calculates accurate geodesic distances between geographical points for nearest facility identification.
3.  **Sorting Algorithm (Timsort):** (`backend/main_app.py`) Efficiently orders facilities by distance.
4.  **Geospatial Filtering and Rule-Based Disaster Detection:** (`backend/real_time_disaster_info.py`) Filters alerts by location and applies rules to detect significant disaster events.
5.  **Proximity Check for Hazards:** (`backend/main_app.py`) The `is_near_high_severity_hazard` function uses Haversine distance to determine if facilities are close to high-severity hazards.

### New Possible Algorithms (Conceptual)

For a full-scale implementation, the core "Safest Route" would rely on advanced pathfinding:

*   **Dynamic A* Search Algorithm:** An extension of Dijkstra's, adapted to incorporate dynamically changing edge weights based on real-time hazards (from processed unstructured data) and static penalties from seismic vulnerability maps.
*   **Dynamic Graph Re-weighting:** Algorithms to efficiently update graph edge weights in real-time and re-compute optimal paths as new hazard information becomes available.

## Data Sources

*   **Official Alerts:** GDACS (Global Disaster Alert and Coordination System) API (real-time data, `mock_gdacs_alerts_for_testing.csv` for demo).
*   **Crowdsourced Reports:** Simulated social media posts (`mock_crowdsourced_reports.csv`) representing unstructured textual information.
*   **Seismic Vulnerability Map:** Mock geospatial data (`mock_seismic_vulnerability_map.csv`) indicating regional susceptibility to seismic activity.
*   **Facilities Data:** Mock data for shelters, hospitals, and fire stations in Tokyo (`mock_facilities.csv`).

## Project Structure

```
Kulkarni project/
├── backend/
│   ├── crowdsourced_info.py           # Generates and processes mock crowdsourced data with AI/data mining logic
│   ├── main_app.py                    # Core application logic: user location, find shelters/facilities, safest route (conceptual), map visualization
│   ├── mock_facility_generator.py     # Generates mock data for shelters, hospitals, fire stations
│   ├── real_time_disaster_info.py     # Monitors GDACS (mock/real) and triggers main_app.py
│   ├── seismic_info.py                # Generates mock seismic vulnerability map
│   ├── mock_crowdsourced_reports.csv  # Raw mock crowdsourced reports
│   ├── processed_crowdsourced_hazards.csv # Processed structured hazards from crowdsourced reports (AI output)
│   ├── mock_facilities.csv            # Mock data for shelters, hospitals, fire stations
│   ├── mock_gdacs_alerts_for_testing.csv # Mock GDACS alerts for testing
│   ├── mock_official_alerts.csv       # Simple mock official alerts (legacy)
│   ├── mock_seismic_vulnerability_map.csv # Mock seismic vulnerability data
│   └── safest_route_map.html          # Generated interactive map visualization
├── .env                               # (User-created) For Google Maps API Key (if used for real data)
└── requirements.txt                   # Project dependencies
```

## Setup and Run

### 1. Prerequisites

*   Python 3.8+
*   `pip` package manager

### 2. Install Dependencies

Navigate to the project root directory in your terminal and run:

```bash
pip install -r requirements.txt
```

### 3. Generate Mock Data

Run the following scripts to generate all necessary mock data CSVs:

```bash
python backend/crowdsourced_info.py
python backend/mock_facility_generator.py
python backend/seismic_info.py
```

These scripts will create the `.csv` files in the `backend/` directory.

### 4. Run the System

Start the main disaster monitoring system from the project root directory:

```bash
python backend/real_time_disaster_info.py
```

This script runs in a loop. Upon detecting a "big disaster" (using mock GDACS data for the demo), it will trigger `main_app.py`. `main_app.py` will then:

*   Simulate getting your location (hardcoded to Tokyo for this demo).
*   Identify nearest shelters.
*   Identify nearest unaffected hospitals and fire stations.
*   Print a conceptual "safest route" calculation.
*   Generate an interactive map: `backend/safest_route_map.html`.

### 5. View the Map

Open `backend/safest_route_map.html` in your web browser to visualize the results.

## Future Enhancements

*   Full implementation of the Dynamic A* search algorithm for the "Safest Route."
*   Integration with real-time official unstructured data sources beyond GDACS.
*   Deployment of a dedicated web interface for user interaction and map display.
*   Advanced AI/ML models for more sophisticated NLP on unstructured data (e.g., Named Entity Recognition, sentiment analysis).
*   Real-time user location acquisition (e.g., browser geolocation API).
