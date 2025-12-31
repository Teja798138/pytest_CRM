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

4. Set environment variables for credentials:
   ```bash
   export API_USERNAME="your_username"
   export API_PASSWORD="your_password"
   export PHONE_NUMBER="your_phone_number"
   ```

   Or create a `.env` file (not committed to git):
   ```
   API_USERNAME=your_username
   API_PASSWORD=your_password
   PHONE_NUMBER=your_phone_number
   ```

## Running Tests

Run all tests:
```bash
pytest
```

Run specific marker:
```bash
pytest -m sanity_pn_notification
```

Available markers:
- `sanity_pn_notification`: Push Notifications with CTA
- `sanity_pn_text_notification`: Text Push Notifications
- `sanity_inbox_notification`: Inbox Notifications

Generate HTML report:
```bash
pytest --html=report.html
```

## Project Structure

```
API_automation_pytest/
├── Apibase_*.py              # Base classes for payload generation
├── conftest.py               # Pytest fixtures and configuration
├── pytest.ini                # Pytest configuration
├── requirements.txt          # Python dependencies
├── config.json               # API configuration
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

## License

[Add your license here, e.g., MIT]