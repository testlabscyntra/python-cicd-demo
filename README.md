# Python CI/CD Demo Application - Staging Branch

## 🎭 Staging Environment

This is the **staging branch** that contains code ready for testing before production deployment.

### Features

- ✅ Production-like configuration
- ✅ Gunicorn WSGI server
- ✅ Security hardened
- ✅ Performance optimized
- ✅ Comprehensive logging

### Quick Start

```bash
# Clone and setup
git clone https://github.com/YOUR_USERNAME/python-cicd-demo.git
cd python-cicd-demo
git checkout stage

# Install dependencies
pip install -r requirements.txt

# Run with gunicorn
gunicorn --bind 0.0.0.0:5000 src.app:app
```
### API Endpoints

GET / - Home (shows stage branch info)
GET /health - Health check
GET /version - Version info

### Docker Usage
    ```bash
    # Build image
    docker build -t python-cicd-demo:staging .

    # Run container
    docker run -p 5000:5000 python-cicd-demo:staging
    ```
    
### Branch Purpose
This branch is used for:

🧪 User acceptance testing
🔍 Quality assurance
📊 Performance testing
🛡️ Security testing
📋 Release preparation

**Note:** This branch receives automatic merges from dev via Azure DevOps pipeline triggered by ServiceNow change approvals.