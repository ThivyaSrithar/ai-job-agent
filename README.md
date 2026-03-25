# ai-job-agent
This script wakes up every day, searches job boards for you, scores each job against your profile using AI, writes you a tailored cover letter, and sends everything to your inbox. You just decide which ones to apply to. Sources searched: JobStreet · LinkedIn · Indeed · Google Jobs · Jobicy


🚀 Setup Guide (Step by Step)
Step 1 — Install Python
Go to python.org/downloads
Click the big yellow Download button
Open the installer
⚠️ IMPORTANT: Before clicking anything, tick the box that says "Add Python to PATH" at the bottom
Click Install Now

To check it worked, open Command Prompt (press Windows + R, type cmd, press Enter) and type:
python --version
You should see something like Python 3.13.0

Step 2 — Install VS Code
Go to code.visualstudio.com
Download and install it (click Next → Next → Install, defaults are fine)


Step 3 — Get Your Free Groq API Key

Go to console.groq.com and sign up (free)
Click API Keys in the left sidebar
Click Create API Key, name it anything, click Create
Copy the key (starts with gsk_...) — save it in Notepad
⚠️ You only see this key ONCE, so don't close the window before copying it


Step 4 — Set Up Gmail to Send Emails
Go to myaccount.google.com → Security
Make sure 2-Step Verification is turned ON
Search for "App passwords" in the search bar
Type any name (e.g. job agent) and click Create
Google gives you a 16-character password — copy it and save it in Notepad


Step 5 — Get Your SerpAPI Key (for Google Jobs)
Go to serpapi.com and sign up (free, 100 searches/month)
Your API key is shown on the dashboard — copy and save it


Step 6 — Set Up the Project
Create a folder on your Desktop called Job Agent
Open VS Code → File → Open Folder → select your Job Agent folder
Click Terminal → New Terminal in VS Code

Run this command:
pip install requests groq python-docx beautifulsoup4

Create a new file in VS Code called agent.py
Paste the full script from agentgithub.py in this repo into that file


Step 7 — Fill In Your Details
At the top of agent.py, fill in your information:
pythonGROQ_API_KEY   = "your_groq_key_here"
GMAIL_ADDRESS  = "yourname@gmail.com"
GMAIL_APP_PASS = "your_16_char_app_password"

KEYWORDS = ["petroleum engineer", "drilling engineer", "reservoir engineer"]
MIN_SCORE = 50

MY_PROFILE = """
- Your degree and field
- Your skills and experience
- What kind of roles you are looking for
- Your location and preferences
"""
Also find the Google Jobs URL in the script and add your SerpAPI key:
pythonurl = f"https://serpapi.com/search.json?engine=google_jobs&q={quote(term)}&hl=en&gl=my&api_key=YOUR_SERPAPI_KEY_HERE"

Step 8 — Run It
Save the file (Ctrl + S), then in the terminal type:
python agent.py
You should see it finding and scoring jobs, then an email will arrive in your inbox!
