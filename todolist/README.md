# SmartCampusAI

SmartCampusAI is a production-ready AI-powered web portal for students and faculty. The application provides dynamic user authentication, user-specific setting custom configurations, responsive glassmorphism aesthetic styling, statistics charts, and an OpenAI-compatible campus AI Chat Assistant.

## Key Features

- 🔑 **Complete Authentication**: User Registration, Sign-in validation, session persistence, password visibility toggles, and secure hashing using `bcrypt`.
- 📁 **JSON Database Layer**: Thread-safe operations storing users, preferences, and chats, requiring no heavy SQL database setup.
- 🎨 **Premium UI/UX**: Dynamic Glassmorphism cards, purple gradient elements, hover states, and smooth theme toggle for both Light Mode and Dark Mode.
- 🧠 **Campus AI Assistant**: Persistent conversational context, stream response engines, suggestion templates, and automatic offline demo fallbacks.
- 📊 **Interactive Analytics**: Plotly usage trend charts and active system diagnostic indicators.

---

## Folder Structure

```
SmartCampusAI/
│
├── app.py                  # Main router and configuration entry point
├── requirements.txt        # Package dependencies declarations
├── .env                    # Local environment config variables (ignored in Git)
├── .env.example            # Environment variables template
├── .gitignore              # Files to ignore in Git
├── README.md               # Project documentation
│
├── .streamlit/
│   └── config.toml         # Disables default sidebar layout & applies theme
│
├── assets/
│   ├── logo.png            # Application branding logo (generated icon)
│   ├── background.jpg      # Dashboard background image (generated art)
│   └── styles.css          # Core glassmorphic stylesheets
│
├── database/               # JSON Storage directory
│   ├── users.json          # Credentials and account records
│   ├── settings.json       # User configurations (theme, models, alerts)
│   └── history.json        # Conversational message histories
│
├── components/             # Reusable modular UI components
│   ├── sidebar.py          # Unified sidebar selector
│   ├── navbar.py           # Page headers and statuses
│   ├── cards.py            # Glassmorphic statistic panels
│   └── footer.py           # Page footer copyrights
│
└── utils/                  # Application support modules
    ├── auth.py             # Login, logout, bcrypt verification
    ├── database.py         # Thread-safe load/save queries
    ├── api.py              # OpenAI API streaming client
    ├── session.py          # Standardizes Streamlit states
    └── helpers.py          # Validators and styling injections
```

---

## Installation & Setup

### 1. Prerequisites
Ensure you have **Python 3.11** or higher installed.

### 2. Clone and Navigate
Open your terminal in the project directory:
```bash
cd c:/Users/User/Desktop/todolist
```

### 3. Create Virtual Environment (Recommended)
```bash
python -m venv .venv
# Activate on Windows PowerShell:
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Setup Environment Variables
Copy `.env.example` to create a `.env` file:
```bash
cp .env.example .env
```
Open the `.env` file and input your OpenAI API credentials:
```env
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4o-mini
APP_NAME=SmartCampusAI
```
*Note: If no API key is specified, the application will run in a simulated **Offline Demo Mode** to allow visual inspections of all features.*

---

## Running Locally

To launch the application server locally, run:
```bash
streamlit run app.py
```
This will start the local server and open the browser automatically (typically at [http://localhost:8501](http://localhost:8501)).

---

## Deployment Steps

To deploy SmartCampusAI to **Streamlit Community Cloud**:
1. Push the code repository to GitHub (ensure `.env` is ignored, and `requirements.txt` is present at the root).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
3. Click **New app**, select your repository, branch, and set the entry file to `app.py`.
4. Click **Advanced settings...** and add the environment secrets inside the Secrets block:
   ```toml
   OPENAI_API_KEY = "your_actual_key_here"
   MODEL_NAME = "gpt-4o-mini"
   APP_NAME = "SmartCampusAI"
   ```
5. Click **Deploy!**

---

## Screenshots

*(Screenshots will be uploaded here during staging. The interface renders custom premium glassmorphism layouts with a responsive mobile-friendly sidebar and dashboard).*
