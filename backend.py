# backend.py
import pandas as pd
import numpy as np
from datetime import datetime
import requests

def get_live_solar_wind_data():
    """Fetches live solar wind data from NOAA's JSON API."""
    try:
        url = "https://services.swpc.noaa.gov/products/solar-wind/plasma-2-hour.json"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        latest_data = data[-1]
        return {
            "speed": f"{float(latest_data[1]):.1f} km/s",
            "density": f"{float(latest_data[2]):.2f} p/cm³"
        }
    except (requests.exceptions.RequestException, IndexError, ValueError):
        return {"speed": "N/A", "density": "N/A"}

# backend.py

def get_smarter_mock_prediction(live_data, demo_mode=False):
    """
    Simulates an AI model.
    If demo_mode is True, it cycles through events.
    Otherwise, it reacts to live data.
    """
    if demo_mode:
        # Fast, predictable cycle for demos based on the current second
        second = datetime.now().second
        if second < 20:
            status, mis_score, summary, color = ("Nominal", 2.3, "Demo Mode: Conditions stable.", "green")
        elif 20 <= second < 40:
            status, mis_score, summary, color = ("Watch", 6.8, "Demo Mode: Simulating elevated energy signatures.", "orange")
        else:
            status, mis_score, summary, color = ("Warning", 9.2, "Demo Mode: Simulating imminent M-class flare!", "red")
    else:
        # Original logic that reacts to live data
        try:
            speed_str = live_data.get("speed", "0 km/s").split(" ")[0]
            speed = float(speed_str)
        except (ValueError, IndexError):
            speed = 0

        if speed > 600:
            status, mis_score, summary, color = ("Warning", 9.2, f"CRITICAL: High solar wind speed ({speed} km/s) detected!", "red")
        elif speed > 450:
            status, mis_score, summary, color = ("Watch", 6.8, f"ALERT: Elevated solar wind speed ({speed} km/s).", "orange")
        else:
            status, mis_score, summary, color = ("Nominal", 2.3, f"Conditions stable. Wind speed: {speed} km/s.", "green")

    flare_prob_base = mis_score / 10.0
    time_steps = pd.to_datetime(np.arange(0, 48*60, 15), unit='m', origin=pd.Timestamp.now())
    noise = np.random.normal(0, 0.05, len(time_steps))
    flare_prob_curve = np.clip(flare_prob_base + np.sin(np.linspace(0, 3 * np.pi, len(time_steps))) * 0.1 + noise, 0, 1)
    forecast_df = pd.DataFrame({'Timestamp': time_steps, 'Probability': flare_prob_curve}).set_index('Timestamp')

    return {"status": status, "mis_score": mis_score, "summary": summary, "color": color, "forecast_df": forecast_df}

# backend.py

def run_mock_simulation(mission_profile, shielding_mm, status):
    """
    Simulates detailed impact results.
    This version includes more professional and detailed recommendations.
    """
    crew_text = "N/A (uncrewed asset)"
    if "crew" in mission_profile.lower() or "artemis" in mission_profile.lower():
        dose_reduction = 0.5 if shielding_mm < 5 else (0.2 if 5 <= shielding_mm < 15 else 0.05)
        base_dose = 0.1 if status == "Nominal" else (1.5 if status == "Watch" else 2.5)
        calculated_dose = base_dose * dose_reduction
        crew_text = f"{calculated_dose:.2f} mSv/day"

    # --- NEW PROFESSIONAL RECOMMENDATION LOGIC ---
    if status == "Warning":
        recommendation = "ALERT: Critical event imminent. All Extra-Vehicular Activity (EVA) is NO-GO. Confirm crew is sheltered and execute safe-mode procedures on sensitive assets."
    elif status == "Watch":
        recommendation = "ADVISORY: Elevated solar activity. Postpone non-critical EVA. Verify telemetry links and monitor for anomalies."
    else: # Nominal
        recommendation = "All systems nominal. Continue mission objectives as planned."
    # --- END OF NEW LOGIC ---

    return {
        "header": f"Impact Assessment for: {mission_profile}",
        "Projected Crew Dose": crew_text,
        "Electronics Risk": "Nominal" if status == "Nominal" else ("Advisory" if status == "Watch" else "Warning"),
        "Recommendation": recommendation
    }