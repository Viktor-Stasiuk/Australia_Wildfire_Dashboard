# Australia Wildfire Dashboard

An interactive environmental analytics web application built with **Python**, **Pandas**, **Plotly Express**, and **Dash** to explore historical wildfire patterns across Australia's seven regions using satellite-derived fire observations. Users can interactively filter by **Australian Region** and **Year** to inspect seasonal fire severity and vegetation fire activity side-by-side in real time.

## Project Overview

Wildfires in Australia exhibit strong seasonal, regional, and ecological dynamics influenced by climate variability, vegetation types, and multi-year weather cycles. This project provides an interactive visual analytics interface designed to make historical satellite fire observations accessible for exploratory analysis and comparative inspection.

Rather than relying on static charts alone, the application enables users to slice historical records dynamically by **Region** and **Year**, supporting side-by-side comparison of seasonal fire severity and vegetation-specific fire activity.

## Key Features

- **Real-Time Interactive Filtering:** Dynamically filter satellite fire records by **Australian Region** and **Year** with instant chart updates through Dash callbacks.
- **Side-by-Side Comparative Views:** Inspect **seasonal fire severity** alongside **vegetation fire activity** simultaneously to connect temporal fire peaks with affected land/vegetation categories.
- **Regional Coverage Across Australia:** Explore historical fire behavior across Australia's seven regions to compare localized patterns and year-over-year shifts.
- **Interactive Visualizations:** Built with **Plotly Express** to provide hover details, zooming, panning, and clear visual comparisons.

## Analytical Focus Areas

- **Seasonal Fire Severity:** Track how fire severity fluctuates across months and seasons within a selected year and region, highlighting peak fire-weather windows.
- **Vegetation Fire Activity:** Compare fire activity across vegetation categories to identify which ecosystems experience heightened fire occurrence or intensity.
- **Spatiotemporal Comparison:** Contrast different regions in the same year—or track a single region across multiple years—to spot anomalies, recovery phases, and recurring trends.

## Tech Stack & Tools

- **Python** — Core programming language for data processing and web application logic.
- **Pandas** — Data loading, filtering, grouping, and aggregation of tabular fire datasets.
- **Plotly Express** — Rapid creation of interactive charts and comparative visualizations.
- **Dash** — Web application framework for layout components, interactive controls, and reactive callbacks.

## Repository Structure

```text
Australia_Wildfire_Dashboard/
├── app.py              # Main Dash application, layout, and callback logic
├── data/               # Satellite-derived wildfire dataset(s)
├── assets/             # Optional custom CSS / static assets for Dash
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

*(Adjust file and folder names above to match your exact repository layout.)*

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/Viktor-Stasiuk/Australia_Wildfire_Dashboard.git
cd Australia_Wildfire_Dashboard
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```

Once the local server starts, open the displayed local URL (typically `http://127.0.0.1:8050/`) in your web browser.

## Author

**Viktor Stasiuk** — Data Analytics & Visualization | Calgary, AB, Canada
