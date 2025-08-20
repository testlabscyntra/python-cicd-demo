# Python CI/CD Demo Application - Development Branch

## 🚀 Development Environment

This is the **development branch** where all new features and changes are developed.

### Quick Start

1. **Clone and setup:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/python-cicd-demo.git
   cd python-cicd-demo
   git checkout dev
   ```

2. **Create virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    pip install -r requirements-dev.txt
    ```


4. **Set up environment:**
    ```bash
    cp .env.example .env

    # Edit .env with your settings
    ```

5. **Run the application:**
    ```bash
    python -m src.app
    ```


6. **Test the application:**
    ```bash
    curl http://localhost:5000/
    ```


### Development Features

✅ Debug mode enabled
✅ Detailed logging
✅ Hot reload
✅ Development database
✅ Enhanced error messages

### API Endpoints

GET / - Home (shows dev branch info)
GET /health - Health check
GET /version - Version info

### Testing
    ```bash
    # Run tests
    python -m pytest

    # Run with coverage
    python -m pytest --cov=src
    ```

### Branch Purpose
This branch is used for:

🔧 New feature development
🐛 Bug fixes
🧪 Experimental changes
📝 Documentation updates

**Note:** Code from this branch will be automatically merged to stage via Azure DevOps pipeline when ServiceNow change requests are approved.
