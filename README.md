# Zootopia with API

A Python command-line application that fetches live animal data from the [API Ninjas Animals API](https://api-ninjas.com) and generates a clean, styled HTML webpage (`animals.html`) displaying the results.

## Features

- **Live API Integration:** Fetches real-time animal details (name, diet, location, and type) via `data_fetcher.py`.
- **Interactive Search:** Prompts the user to search for any animal by name.
- **Friendly Error Handling:** Displays a clear message on the generated webpage when an animal is not found in the API database.
- **Modular Architecture:** Separates data retrieval (`data_fetcher.py`) from HTML generation (`animals_web_generator.py`).

## Project Structure

```text
Zootopia-with-API/
├── animals_template.html     # HTML & CSS layout template
├── animals_web_generator.py  # Main script that builds animals.html
├── data_fetcher.py           # Module that communicates with the Animals API
├── requirements.txt          # Python package dependencies
├── .gitignore                # Excludes .env, .venv, and local IDE files
└── README.md                 # Project documentation
```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/rekazayzon/Zootopia-with-API.git
   cd Zootopia-with-API
   ```

2. **Create and activate a virtual environment (optional, recommended):**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key:**
   - Sign up for a free API key at [API Ninjas](https://api-ninjas.com).
   - Create a `.env` file in the root directory of the project and add your key:
     ```env
     API_KEY=your_api_key_here
     ```

## Usage

Run the website generator script and enter an animal name when prompted:

```bash
python animals_web_generator.py
```

Example:
```text
Enter a name of an animal: Fox
Website was successfully generated to the file animals.html.
```

Open `animals.html` in your web browser to view the generated animal cards.
