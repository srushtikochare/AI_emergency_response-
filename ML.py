import folium
import pandas as pd
import random

def generate_demo_data(city):
    data = {
        "mumbai": [19.0760, 72.8777],
        "delhi": [28.6139, 77.2090],
        "bangalore": [12.9716, 77.5946],
    }
    if city not in data:
        print("❌ City not found! Try mumbai, delhi, or bangalore.")
        return None, None

    base_lat, base_lon = data[city]
    hospitals = []
    for i in range(10):
        hospitals.append({
            "name": f"Hospital_{i+1}",
            "latitude": base_lat + random.uniform(-0.05, 0.05),
            "longitude": base_lon + random.uniform(-0.05, 0.05),
            "response_time": random.randint(2, 10)
        })

    return pd.DataFrame(hospitals), data[city]

def create_map(df, center):
    m = folium.Map(location=center, zoom_start=12)
    for _, row in df.iterrows():
        folium.Marker(
            [row["latitude"], row["longitude"]],
            popup=f"{row['name']} (Response: {row['response_time']} min)",
            icon=folium.Icon(color="blue")
        ).add_to(m)
    return m

def main():
    city = input("Enter city name (e.g., mumbai, delhi, bangalore): ").strip().lower()
    print(f"Generating demo data for {city.title()}...")
    df, center = generate_demo_data(city)
    if df is None:
        return

    m = create_map(df, center)
    m.save("hackathon_map.html")
    print("✅ Map generated successfully: hackathon_map.html")

if __name__ == "__main__":
    main()
