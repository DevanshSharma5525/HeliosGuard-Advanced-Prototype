# 🛰️ HeliosGuard - Advanced Space Weather Prototype

![HeliosGuard Demo](URL_TO_YOUR_GIF_HERE)  **HeliosGuard** is a high-fidelity prototype of an AI-powered dashboard designed to translate raw space weather data into clear, actionable mission impact scores.

---
## ✨ Key Features

- **Live Data Integration:** The dashboard is connected to a **live data feed from NOAA's DSCOVR satellite**, providing real-time solar wind metrics.
- **Reactive AI Simulation:** The system status and **Mission Impact Score (MIS)** dynamically change based on the live data, simulating an intelligent response.
- **Engaging Demo Mode:** A special mode that triggers a rapid, predictable cycle of alerts, ensuring an engaging experience for demonstrations.
- **Interactive "What-If" Analysis:** A simulation panel that allows users to enter custom mission names and adjust spacecraft shielding to see tailored risk assessments instantly.
- **Live Event Log:** A running log that tracks all system status changes, providing a clear history of events.
- **Historical Analysis:** A separate view to analyze data from a significant past solar event.

---
## 🛠️ How to Run This Prototype

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/HeliosGuard-Advanced-Prototype.git](https://github.com/YOUR_USERNAME/HeliosGuard-Advanced-Prototype.git)
    cd HeliosGuard-Advanced-Prototype
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows, use `.\venv\Scripts\activate`
    ```
3.  **Install the dependencies:**
    ```bash
    pip3 install -r requirements.txt
    ```
4.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```

---
## ⚙️ Technology Stack
- **Framework:** Streamlit
- **Data & Backend:** Python, Pandas, NumPy, Requests
- **Charting:** Plotly