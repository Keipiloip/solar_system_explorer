# Solar System Explorer

A web application built with Flask that displays information about the planets in our solar system using API data. You can also view the current position of the International Space Station (ISS), including its altitude, speed and which country it is currently above.

## Features

- Displays information about planets in our solar system.
- Retrieves planetary data from an external API.
- Individual pages for each planet.
- Interactive navigation using buttons, a navigation bar and mouse scrolling.
- Displays the current position of the International Space Station.
- Shows the ISS altitude, speed and the country it is currently above.

## Screenshots

### Homepage
![Homepage](static/images/Homepage.png)

### Planet page
![Planet page](static/images/Planetpage.png)

### ISS tracker
![ISS tracker](static/images/ISS%20Tracker.png)

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- External APIs

## Installation

1. Clone the repository:

   `git clone https://github.com/Keipiloip/solar_system_explorer.git`

2. Open the project folder in VS Code.

3. Open a terminal in the project folder (the folder containing `app.py`).

4. Install the required dependencies:

   `python -m pip install -r requirements.txt`

5. Create a `.env` file and add your API key (see Environment Variables).

6. Start the application:

   `python app.py`

## Environment Variables

The application uses an API key from [Le Systeme Solaire](https://api.le-systeme-solaire.net/en/generatekey.html) to retrieve planetary information.

To use the application, you need to:

1. Generate your own API key using the link above.
2. Create a `.env` file in the root directory.
3. Add your API key using the following format:

```env
SOLAR_SYSTEM_API_KEY=your_api_key
```

Replace `your_api_key` with your actual API key.

## Project Structure

```text
Solar-System-Explorer/
│
├── README.md
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── planet.html
│
└── static/
    ├── js/
    │   ├── carousel.js
    │   └── iss.js
    │
    ├── images/
    │   └── [planet images]
    │
    └── css/
        ├── planet.css
        └── style.css
```
