# API Automation Pytest Project

This project contains automated API tests for CRM Push Notifications, Text Push Notifications, and Inbox Notifications using pytest.

## Features

- Modular payload generation for different notification types
- Pytest fixtures for authentication and user data
- Jenkins CI/CD pipeline
- Support for selective test runs using markers

## Prerequisites

- Python 3.8+
- pip
- Virtual environment (recommended)

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd API_automation_pytest
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file with the required environment variables.
   - You can use the provided `config.env` as a starting point:
     ```bash
     cp config.env .env
     ```
   - **Important:** Do not commit `.env` or any credentials to version control.

## Running Tests

Run all tests:
```bash
pytest
```

Run tests for a specific marker:
```bash
pytest -m sanity_pn_notification_with_cta
```

Available markers:
- `sanity_pn_notification_with_cta`: Push Notifications with CTA
- `sanity_pn_text_notification`: Text Push Notifications
- `sanity_inbox_notification`: Inbox Notifications

Run a specific marker using an environment variable (useful for CI):
```bash
export PYTEST_MARK=sanity_pn_text_notification
pytest -m "$PYTEST_MARK"
```

Generate HTML report:
```bash
pytest --html=report.html
```

Generate Allure report:
```bash
pytest --alluredir=Reports/allure-results
allure generate Reports/allure-results --clean -o Reports/allure-report
allure open Reports/allure-report  # To view the report
```

## Project Structure

```
API_automation_pytest/
├── Apibase_*.py              # Base classes for payload generation
├── conftest.py               # Pytest fixtures and configuration
├── pytest.ini                # Pytest configuration
├── requirements.txt          # Python dependencies
├── config.env                # Example environment variables (do not commit secrets)
├── Jenkinsfile               # Jenkins pipeline
├── testcases/                # Test files
│   ├── test_CRM_PN.py
│   ├── test_CRM_PN_Text.py
│   └── test_CRM_inbox.py
└── Utilities/                # Helper utilities
    ├── utils.py
    └── readproperties.py
```

## Jenkins Setup

1. Add this repository to Jenkins as a Pipeline or Multibranch Pipeline.
2. Set the pipeline to use the `Jenkinsfile` from the repository root.
3. Configure the following Jenkins credentials (usernamePassword type):
   - `api-username`: Your API username
   - `api-password`: Your API password  
   - `phone-number`: Your phone number (string credential)

These will be automatically injected as environment variables in the pipeline.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `pytest`
5. Submit a pull request

## Security Note

Never commit credentials to the repository. Use environment variables or Jenkins credentials for sensitive data.