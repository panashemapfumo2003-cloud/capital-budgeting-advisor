# Capital Budgeting AI Advisor

A Streamlit web application for evaluating investment projects using financial analysis methods:
- **Payback Period**: Time to recover initial investment
- **Net Present Value (NPV)**: Present value of all cash flows
- **Internal Rate of Return (IRR)**: Discount rate where NPV = 0

## Features

✅ Individual method analysis (Payback, NPV, IRR)  
✅ Compare all three methods side-by-side  
✅ AI chatbot for investment guidance Q&A  
✅ Accept/Reject decision recommendations  
✅ Interactive web interface with Streamlit  

## Deployment to Streamlit Cloud via GitHub

### Step 1: Initialize Git and Push to GitHub

```bash
# Navigate to your project folder
cd "Capital budgeting advisor ai agent"

# Initialize git repo
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Capital Budgeting AI Agent"

# Add remote (replace YOUR_USERNAME and YOUR_REPO with your GitHub details)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"New app"**
3. Select:
   - **Repository:** `YOUR_USERNAME/YOUR_REPO`
   - **Branch:** `main`
   - **Main file path:** `streamlit_app.py`
4. Click **Deploy**

Streamlit will automatically install dependencies from `requirements.txt` and launch your app.

### Step 3: Share Your App

Once deployed, Streamlit provides a public URL like:
```
https://your-app-name.streamlit.app
```

## Local Testing

Before pushing to GitHub, test locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the Streamlit app
streamlit run streamlit_app.py
```

The app will open at `http://localhost:8501`

## Project Structure

```
Capital budgeting advisor ai agent/
├── agent.py                    # Core financial calculation functions
├── streamlit_app.py            # Streamlit web UI
├── requirements.txt            # Python dependencies
├── .streamlit/config.toml      # Streamlit configuration
└── README.md                   # This file
```

## Usage

1. **Payback Period Tab**: Enter investment, cash flows, and cutoff years
2. **NPV Tab**: Enter investment, discount rate, and cash flows
3. **IRR Tab**: Enter investment, required rate, and cash flows
4. **Compare Methods Tab**: Run all three simultaneously
5. **Chatbot Tab**: Ask investment questions for guidance

## Technologies

- **Python 3.9+**
- **Streamlit** – Web framework
- **NumPy** – Numerical computation (optional)

## Author

Created with ❤️ for smart investment decisions

## License

MIT License
