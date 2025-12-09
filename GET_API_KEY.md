# How to Get a New Google Gemini API Key

## Step-by-Step Guide

### Step 1: Go to Google AI Studio
1. Open your web browser
2. Visit: **https://aistudio.google.com/**
3. Sign in with your Google account

### Step 2: Create a New API Key
1. Click on **"Get API Key"** button (usually in the top right)
2. If prompted, select or create a Google Cloud Project
   - You can use the default project or create a new one
   - Creating a new project is free
3. Click **"Create API Key"**
4. Select **"Create API key in new project"** or choose an existing project
5. Copy the generated API key (it starts with `AIza...`)

### Step 3: Update Your Config File
1. Open `config.py` in your project
2. Replace the old API key with your new one:
   ```python
   GOOGLE_API_KEY = "YOUR_NEW_API_KEY_HERE"
   ```
3. Save the file

### Step 4: Restart the App
- The app will automatically use the new API key when restarted

## Important Notes

⚠️ **Free Tier Limits:**
- 20 requests per day per API key
- 15 requests per minute (RPM)
- 1,000 requests per day (for some models)

💡 **Tips:**
- Each API key has its own quota
- You can create multiple API keys if needed
- Quota resets daily (usually at midnight PST)
- Keep your API key secure - don't share it publicly

## Troubleshooting

**If you get "API key not valid":**
- Make sure you copied the entire key (it's long, ~39 characters)
- Check for extra spaces before/after the key
- Make sure the key is in quotes: `"AIza..."`
- Restart the app after updating the key

**If you still get quota errors:**
- The new key might also have hit its limit
- Wait a few minutes and try again
- Or create another API key

## Need More Help?

- Google AI Studio: https://aistudio.google.com/
- API Documentation: https://ai.google.dev/gemini-api/docs
- Rate Limits Info: https://ai.google.dev/gemini-api/docs/rate-limits

