# Environment Variables Setup

## Overview
This project uses environment variables to securely store API keys and sensitive configuration.

## Setup Instructions

### 1. Create your .env file
Copy the example file:
```bash
cp .env.example .env
```

### 2. Add Your API Key
Edit the `.env` file and add your Anthropic API key:
```
API_KEY=sk-ant-api03-your-actual-key-here
```

### 3. How It Works
The `backend.py` file uses `python-dotenv` to load environment variables:

```python
import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
client = Anthropic(api_key=os.getenv('API_KEY'))
```

## Security Best Practices

### ✅ DO:
- Keep your `.env` file private and never commit it to git
- Use `.env.example` as a template (without real keys)
- Add `.env` to your `.gitignore` file
- Use different API keys for development and production

### ❌ DON'T:
- Never hardcode API keys in your source code
- Never commit `.env` files to version control
- Never share your API keys publicly
- Never use production keys in development

## Getting an Anthropic API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in to your account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key and add it to your `.env` file

## Troubleshooting

### "API key not found" error
- Make sure `.env` file exists in the project root
- Check that the variable name matches: `API_KEY`
- Verify the key starts with `sk-ant-`
- Ensure no extra spaces around the `=` sign

### ".env file not loading"
- Make sure `python-dotenv` is installed: `pip install python-dotenv`
- Check that `load_dotenv()` is called before using `os.getenv()`
- Verify the `.env` file is in the same directory as `backend.py` or in the project root

## Environment Variables Reference

| Variable | Description | Required | Example |
|----------|-------------|----------|---------|
| `API_KEY` | Anthropic Claude API key | Yes | `sk-ant-api03-...` |

## Additional Resources

- [python-dotenv documentation](https://pypi.org/project/python-dotenv/)
- [Anthropic API documentation](https://docs.anthropic.com/)
- [Environment variables best practices](https://12factor.net/config)
