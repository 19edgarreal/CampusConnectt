# CampusConnect

## Project Overview

CampusConnect is a web application designed to help college students stay connected with campus life. The application provides information about campus events, external events, and weather data in one place.

The goal of this project is to make it easier for students to find useful campus information and stay updated on activities happening around their university.

## Features

- **Campus Events:** Displays events collected from the American International College events calendar.
- **External Events:** Includes events collected through web scraping.
- **Weather Information:** Retrieves weather information using the Open-Meteo API.
- **Database Integration:** Uses SQLite to store events and API information.
- **Event Search and Filters:** Allows users to search events and filter between internal and external events.
- **Docker Support:** Includes a Dockerfile to build and run the application in a container.
- **Automated Testing:** Uses pytest to test application routes.
- **Continuous Integration:** Uses GitHub Actions to automatically run tests when code is pushed.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- BeautifulSoup
- Requests
- Open-Meteo API
- Docker
- pytest
- GitHub Actions

## Project Structure

```text
CampusConnectt/
│
├── db/
│   ├── schema.sql
│   ├── seed_data.py
│   └── campusconnect.db
│
├── routes/
│   ├── auth_routes.py
│   ├── api_routes.py
│   └── event_routes.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── events.html
│   └── api.html
│
├── utils/
│   ├── api.py
│   └── event_scraper.py
│
├── tests/
│   └── test_app.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── Dockerfile
├── requirements.txt
├── .dockerignore
└── README.md
```

## Installation

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/19edgarreal/CampusConnectt.git
```

### 2. Open the Project Folder

```bash
cd CampusConnectt
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Database

If the database needs to be created, run the SQL schema and seed script:

```bash
sqlite3 db/campusconnect.db < db/schema.sql
python db/seed_data.py
```

### 5. Run the Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## Application Routes

| Route | Description |
|---|---|
| `/` | Main application homepage |
| `/login` | Login page |
| `/events` | Campus and external events |
| `/api` | Weather and API information |

## Running with Docker

The project includes a Dockerfile for containerization.

### Build the Docker Image

```bash
docker build -t campusconnect .
```

### Run the Container

```bash
docker run -p 5000:5000 campusconnect
```

Open the application at:

http://localhost:5000

## Automated Testing

The project uses pytest to test the main application routes.

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the tests:

```bash
python -m pytest -v
```

The automated tests cover the homepage, login page, events page, and API page.

## Continuous Integration

GitHub Actions is configured to automatically execute the automated tests when changes are pushed to supported branches or when pull requests are created.

The workflow file is located at:

`.github/workflows/ci.yml`

This helps identify problems and verify that the application continues working after code changes.

## Database

CampusConnect uses SQLite to store application information.

The database includes information related to:

- Users
- Internal campus events
- External events
- API data

## Weather API

The application integrates the Open-Meteo API to retrieve weather information.

The weather integration uses the location of American International College in Springfield, Massachusetts.

Website: https://open-meteo.com/

## Web Scraping

BeautifulSoup and Requests are used to collect event information from external web pages.

The collected information is processed and stored in the SQLite database.

## Version Control

Git and GitHub are used to manage the development process.

The repository includes feature branches and descriptive commit messages to document project updates and improvements.

Repository:

https://github.com/19edgarreal/CampusConnectt

## Conclusion

CampusConnect combines campus event information, external event data, and weather information into one application.

Throughout development, I worked with Flask, Python, SQLite, web scraping, APIs, Docker, automated testing, GitHub, and continuous integration.

This project helped me improve my programming, debugging, project management, and software development skills.