# Streamlit Deployment Guide

## Overview
This guide helps you deploy the AI IDS Project on Streamlit Cloud.

## Prerequisites
- GitHub account
- Streamlit account (free at https://streamlit.io)
- Git installed locally

## Step 1: Prepare Your Repository

### Option A: Local Testing (Before Deployment)
```bash
# Install dependencies
pip install -r requirements_streamlit.txt

# Run Streamlit app locally
streamlit run streamlit_app.py
```

The app will be available at `http://localhost:8501`

### Option B: Deploy to Streamlit Cloud

## Step 2: Create Streamlit Cloud Account
1. Go to https://streamlit.io/cloud
2. Click "Sign up" and authenticate with GitHub
3. Authorize Streamlit to access your GitHub repositories

## Step 3: Deploy the App
1. Click "New app" on your Streamlit Cloud dashboard
2. Select:
   - Repository: `prachicoder123/AI_IDS_Project`
   - Branch: `main`
   - Main file path: `streamlit_app.py`
3. Click "Deploy"

## Step 4: Configuration (Optional)

### Create `.streamlit/config.toml` for custom settings:
```toml
[theme]
primaryColor = "#FF6B6B"
backgroundColor = "#F0F2F6"
secondaryBackgroundColor = "#E0E5F0"
textColor = "#262730"
font = "sans serif"

[client]
showErrorDetails = true
toolbarMode = "viewer"
```

## Step 5: Environment Variables (If Needed)
In your Streamlit Cloud dashboard:
1. Go to App settings → Secrets
2. Add any required API keys or environment variables

Example `secrets.toml`:
```toml
DATABASE_URL = "your_database_url"
API_KEY = "your_api_key"
```

## Features Implemented

### Dashboard Tab
- Real-time network metrics
- AI traffic predictions
- Protocol distribution visualization
- Live statistics

### Alerts Tab
- Detected attacks/anomalies
- Severity indicators
- Detailed attack information
- Timeline view

### Statistics Tab
- Network overview
- Traffic analysis
- Historical data
- Performance metrics

## Important Notes

⚠️ **Scapy Limitations:**
- Packet sniffing requires network access
- May not work properly on Streamlit Cloud due to system limitations
- Consider implementing alternative data sources (CSV files, APIs)

## Troubleshooting

### Issue: App crashes on Streamlit Cloud
**Solution:** 
- Remove packet sniffing calls or mock the data
- Use sample datasets instead of live capture

### Issue: Dependencies not found
**Solution:**
- Ensure all packages are in `requirements_streamlit.txt`
- Push changes and redeploy

### Issue: App running slow
**Solution:**
- Cache expensive computations with `@st.cache_data`
- Reduce polling frequency

## Useful Streamlit Documentation
- https://docs.streamlit.io/
- https://docs.streamlit.io/deploy/streamlit-cloud
- https://docs.streamlit.io/library/api-reference

## Next Steps
1. Test the app locally
2. Commit changes to GitHub
3. Deploy on Streamlit Cloud
4. Monitor performance and adjust as needed
