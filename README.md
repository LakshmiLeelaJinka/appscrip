# Trade Opportunities API

A FastAPI-based service that analyzes market data and provides trade opportunity insights for specific sectors in India using Google Gemini and DuckDuckGo.

## Features

- **Sector Analysis**: Generates detailed markdown reports for any Indian market sector.
- **AI-Powered**: Uses Google Gemini to synthesize information from the latest web search results.
- **Secure**: Implements Guest Authentication (JWT) and Rate Limiting.
- **Modern UI**: Clean, responsive frontend for easy interaction.

## Prerequisites

- Python 3.8+
- Google Gemini API Key

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment Variables**:
    You need to set the `GEMINI_API_KEY` environment variable.
    
    **Windows (PowerShell)**:
    ```powershell
    $env:GEMINI_API_KEY="your_api_key_here"
    ```
    
    **Linux/Mac**:
    ```bash
    export GEMINI_API_KEY="your_api_key_here"
    ```

## Usage

1.  **Run the Server**:
    ```bash
    uvicorn app.main:app --reload
    ```

2.  **Access the Application**:
    Open your browser and navigate to `http://localhost:8000`.

3.  **Analyze a Sector**:
    - Enter a sector name (e.g., "Electric Vehicles").
    - Click "Analyze Market".
    - View and download the generated report.

## API Documentation

Once the server is running, you can access the interactive API docs at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure

```
trade_opportunities_app/
├── app/
│   ├── api/            # API endpoints
│   ├── core/           # Security and config
│   ├── services/       # Business logic (AI & Search)
│   ├── models.py       # Pydantic models
│   └── main.py         # App entry point
├── static/             # Frontend assets
│   ├── index.html
│   ├── style.css
│   └── script.js
└── requirements.txt
```
