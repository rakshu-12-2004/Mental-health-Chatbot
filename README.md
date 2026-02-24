# Mental Health Chatbot

This project is a mental health analysis chatbot website designed to provide users with a supportive environment to analyze their mood and mental health. The application features user authentication, a chatbot interface powered by NLP for mood analysis, and a user dashboard to visualize mood trends.

## Features

- User authentication (login/signup)
- Chatbot interface for mood analysis
- NLP-powered mood analysis
- User dashboard for visualizing mood data
- Space-themed UI/UX
- Data storage in CSV files

## Project Structure

```
mental-health-chatbot
├── app
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│   ├── forms.py
│   ├── templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   └── chatbot.html
│   └── static
│       ├── css
│       │   └── styles.css
│       ├── js
│       │   └── scripts.js
│       └── assets
├── data
│   └── user_data.csv
├── tests
│   ├── test_routes.py
│   ├── test_models.py
│   └── test_forms.py
├── .gitignore
├── requirements.txt
├── config.py
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd mental-health-chatbot
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up the configuration in `config.py` as needed.

4. Run the application:
   ```
   flask run
   ```

## Usage

- Navigate to the landing page to log in or sign up.
- Use the chatbot interface to interact and analyze your mood.
- Access the user dashboard to view mood trends and insights.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License.