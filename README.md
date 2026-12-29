# Zoom Ops Copilot 🤖

**An AI-powered assistant for Zoom administrators, built with Python, OpenAI, Zoom APIs and Streamlit.**

Zoom Ops Copilot helps administrators retrieve and understand Zoom account information through natural-language questions instead of manually navigating the Zoom Admin Portal or running scripts.

## 🚀 Key Features

### User Administration
- Retrieve licensed and basic user counts.
- Review user license utilization.
- Calculate available user licenses.
- Search individual user profiles.
- Check user account status and license type.

### Zoom Rooms Administration
- Retrieve total Zoom Rooms inventory.
- View room status summaries.
- Identify available, offline and in-meeting rooms.
- Review Zoom Room license utilization.
- Analyze room inventory by type.
- Search rooms by full or partial room name.

### AI-Powered Interface
- Natural-language interaction using OpenAI.
- Python function calling to execute Zoom administration tools.
- Streamlit-based web interface.
- Password-protected application access.

## 🏗️ Architecture

```text
User
  |
  v
Streamlit Web Interface
  |
  v
OpenAI Responses API
  |
  v
Python Tool Orchestration
  |
  +---- User Administration Tools
  |
  +---- Zoom Rooms Tools
  |
  v
Zoom REST APIs
  |
  v
Live Zoom Account Data
```

## 🛠️ Technology Stack

- Python
- OpenAI API
- Zoom REST APIs
- Server-to-Server OAuth
- Streamlit
- Requests
- Python-dotenv

## 📁 Project Structure

```text
zoom-ops-copilot/
│
├── ai/
│   └── orchestrator.py
│
├── tools/
│   ├── user_tools.py
│   └── room_tools.py
│
├── zoom/
│   ├── oauth.py
│   └── zoom_api.py
│
├── web_app.py
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/gawankarsanket/zoom-ops-copilot.git
cd zoom-ops-copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and provide your own credentials.

Required configuration includes:

- `OPENAI_API_KEY`
- `OPENAI_MODEL`
- `ZOOM_ACCOUNT_ID`
- `ZOOM_CLIENT_ID`
- `ZOOM_CLIENT_SECRET`
- `TOTAL_USER_LICENSES`
- `TOTAL_ZOOM_ROOM_LICENSES`
- `ZOOM_ROOM_DOMAIN_1`
- `ZOOM_ROOM_DOMAIN_2`
- `COPILOT_PASSWORD`

Never commit your actual `.env` file or share API credentials.

### 5. Configure Zoom API access

Create and activate a Zoom Server-to-Server OAuth application with the required administrative scopes for the API operations you intend to use.

Configure its account ID, client ID and client secret in `.env`.

### 6. Run the application

```bash
streamlit run web_app.py
```

Open the local URL displayed by Streamlit in your browser.

## 💬 Example Questions

- How many licensed Zoom users do we have?
- How many user licenses are available?
- How many Zoom Rooms are offline?
- Give me a complete Zoom Rooms status summary.
- How many Zoom Room licenses are available?
- Check the Zoom profile of a specific user.
- Search for a Zoom Room by name.

## 🔐 Security Considerations

- Credentials are loaded through environment variables.
- `.env` and virtual environment folders are excluded from Git.
- The web interface uses shared-password authentication.
- Zoom API access depends on the permissions granted to the OAuth application.
- Use appropriate access restrictions when deploying against a production Zoom account.

## 🗺️ Roadmap

- Additional Zoom administration tools.
- Expanded reporting and inventory capabilities.
- Workflow automation integrations.
- More advanced AI-assisted administrative operations.
- Cloud deployment and improved access management.

## ⚠️ Disclaimer

This project is an independent administration utility and is not an official Zoom product.

Users must configure their own OpenAI API access and Zoom Server-to-Server OAuth application.

## 👨‍💻 Author

**Sanket Gawankar**

Unified Communications | Python | AI & Automation

[GitHub](https://github.com/gawankarsanket)
