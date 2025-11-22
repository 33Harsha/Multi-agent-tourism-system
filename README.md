# Multi-Agent Tourism AI System

This project is a sophisticated multi-agent tourism system designed to provide real-time weather information and suggest tourist attractions for any given location. It leverages a parent AI agent to orchestrate child agents (tools), ensuring a seamless and intelligent user experience.

## Overview

The core of the system is a conversational AI built with Streamlit that allows users to ask for travel-related information in natural language. The AI is designed to be robust, handling complex queries and gracefully managing errors, such as requests for non-existent locations.

## Key Features

- **Conversational Interface**: A user-friendly chat interface powered by Streamlit.
- **Intelligent Agent System**: Utilizes the LangChain framework with Google's Gemini Pro model to understand and process user queries.
- **Weather Information**: A dedicated `Weather_Agent` tool fetches current temperature and precipitation probability from the Open-Meteo API.
- **Tourist Attractions**: A `Places_Agent` tool suggests up to 5 popular tourist spots (museums, attractions, etc.) using the Overpass API.
- **Advanced Location Validation**: Implements a multi-stage validation process using the Nominatim API and `thefuzz` library to ensure high accuracy and reject non-existent or ambiguous locations.
- **Robust Error Handling**: Provides clear and user-friendly responses for invalid locations or network errors.
- **Efficient Performance**: Caches the AI agent to prevent re-initialization on every request, avoiding API rate limit issues and improving responsiveness.

## How It Works

The application follows a multi-agent architecture orchestrated by a parent agent:

1.  **User Input**: The user enters a query in the Streamlit chat interface (e.g., "What's the weather like in Paris?").
2.  **Parent Agent**: The main agent, powered by LangChain and Gemini Pro, receives the query. Its primary role is to understand the user's intent and extract the key information, such as the location name.
3.  **Tool Selection**: Based on the query, the parent agent decides which tool (or child agent) to use:
    *   `Weather_Agent`: For queries related to weather.
    *   `Places_Agent`: For queries about tourist attractions.
    *   Both: For combined queries.
4.  **Data Fetching**: The selected tools call external APIs to get the required information.
    *   **Geocoding**: The `get_coordinates` function first converts the location name into geographic coordinates using the Nominatim API. This step includes a strict validation check to confirm the location's existence.
    *   **Weather/Places**: The coordinates are then used to fetch data from the Open-Meteo (weather) or Overpass (places) APIs.
5.  **Response Generation**: The parent agent combines the information from the tools into a single, coherent, and user-friendly response.

## APIs & Libraries Used

-   **Frameworks**: Streamlit, LangChain
-   **AI Model**: Google Gemini Pro
-   **APIs**:
    -   [Open-Meteo](https://open-meteo.com/): For weather data.
    -   [Overpass API](https://overpass-api.de/): For OpenStreetMap data (tourist places).
    -   [Nominatim API](https://nominatim.openstreetmap.org/): For geocoding.
-   **Key Libraries**: `requests`, `python-dotenv`, `thefuzz`.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-link>
    cd Inkle_Assignment_Project
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  
    
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file:**
    Create a file named `.env` in the root directory and add your Google API key:
    ```
    GOOGLE_API_KEY="YOUR_API_KEY_HERE"
    ```

## Usage

Run the Streamlit application from the root directory:

```bash
streamlit run app.py
```

Open your browser and navigate to the local URL provided (usually `http://localhost:8501`). You can now start chatting with the Tourism AI Agent.

    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** in the root directory and add your OpenAI API key:

    ```
    OPENAI_API_KEY="your-openai-api-key"
    ```

## Usage

To run the Streamlit application, use the following command:

```bash
streamlit run app.py
```

## Technologies Used

- **Python**
- **Streamlit** for the user interface
- **LangChain** for the agentic framework
- **OpenAI API** for the language model
- **Open-Meteo API** for weather data
- **Nominatim API** for geocoding
- **Overpass API** for tourist attractions