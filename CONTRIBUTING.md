# Contributing to AI Portfolio Risk Analysis System

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow

## Getting Started

### 1. Fork the Repository
Click the "Fork" button on the GitHub repository to create your own copy.

### 2. Clone Your Fork
```bash
git clone https://github.com/yourusername/AI_Portfolio_Risk_Analysis_System.git
cd AI_Portfolio_Risk_Analysis_System
```

### 3. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
```

Use descriptive names:
- `feature/add-caching` for new features
- `fix/bug-description` for bug fixes
- `docs/improve-readme` for documentation

### 4. Set Up Development Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Making Changes

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add comments for complex logic
- Keep functions focused and modular

### Testing
- Test your changes locally with `streamlit run app.py`
- Ensure no errors appear in the console
- Test edge cases (invalid inputs, empty data, etc.)

### Commit Messages
Write clear, descriptive commit messages:
```
git commit -m "Add feature: implement X"
git commit -m "Fix: resolve issue with Y"
git commit -m "Docs: update README with installation steps"
```

## Submitting Changes

### 1. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

### 2. Create a Pull Request
- Go to the original repository
- Click "New Pull Request"
- Select your branch and provide a description
- Include:
  - What changes you made
  - Why you made them
  - Any related issues

### 3. Wait for Review
Maintainers will review your PR and may request changes.

## Types of Contributions

### Bug Reports
- Describe the issue clearly
- Include steps to reproduce
- Specify your Python version and OS
- Attach error messages/logs

### Feature Requests
- Explain the feature and its benefits
- Provide use cases
- Suggest implementation if possible

### Documentation
- Fix typos
- Clarify confusing sections
- Add examples
- Improve code comments

### Code Improvements
- Refactor for clarity or performance
- Add error handling
- Optimize algorithms
- Add validation

## Development Tips

### Useful Commands
```bash
# Run the app
streamlit run app.py

# Check Python version
python --version

# List installed packages
pip list

# Update dependencies
pip install -U -r requirements.txt
```

### Common Issues
- **Module not found**: Ensure virtual environment is activated and dependencies are installed
- **Port 8501 already in use**: Streamlit app may be already running on that port
- **Data download errors**: Check your internet connection and yfinance API availability

## Questions?

Feel free to:
- Open an issue for questions
- Check existing issues for similar topics
- Reach out to maintainers

---

**Thank you for contributing! 🎉**
