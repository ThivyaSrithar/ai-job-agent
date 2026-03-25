# ============================================================
# --- YOUR DETAILS ---
# ============================================================

GROQ_API_KEY   = "YOUR_GROQ_API_KEY"
GMAIL_ADDRESS  = "your_email@gmail.com"
GMAIL_APP_PASS = "your_gmail_app_password"


KEYWORDS = ["engineer", "petroleum", "drilling", "reservoir", "geology", "geologist", "field engineer", "oil", "gas"]
MIN_SCORE = 50

MY_PROFILE = """
- Fresh graduate in petroleum engineering
- Interested in drilling, reservoir, or field engineer roles
- Based in Malaysia, open to relocation within Malaysia
- Looking for junior or graduate engineer positions in oil and gas
"""

# ============================================================
# --- DO NOT EDIT BELOW THIS LINE ---
# ============================================================

import requests, json, smtplib, time, re
from bs4 import BeautifulSoup
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from urllib.parse import quote
from groq import Groq

client = Groq(api_key=GROQ_API_KEY)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

# --- SOURCE 1: JobStreet ---
def fetch_jobstreet():
    jobs = []
    search_terms = ["petroleum engineer malaysia", "drilling engineer malaysia", "reservoir engineer malaysia", "field engineer oil gas malaysia", "junior geologist malaysia"]
    for term in search_terms:
        try:
            url = f"https://www.jobstreet.com.my/en/job-search/find-jobs.php?q={quote(term)}&l=Malaysia"
            resp = requests.get(url, headers=HEADERS, timeout=15)
            soup = BeautifulSoup(resp.text, "html.parser")
            cards = soup.find_all("article")
            print(f"  JobStreet '{term}': {len(cards)} listings")
            for card in cards[:10]:
                title_el   = card.find("a", {"data-automation": "jobTitle"}) or card.find("h3")
                company_el = card.find("a", {"data-automation": "jobCompany"})
                desc_el    = card.find("span", {"data-automation": "jobDescription"}) or card.find("p")
                link_el    = card.find("a", href=True)
                if title_el:
                    link = link_el["href"] if link_el else ""
                    if link and not link.startswith("http"):
                        link = "https://www.jobstreet.com.my" + link
                    jobs.append({
                        "title":       title_el.get_text(strip=True),
                        "company":     company_el.get_text(strip=True) if company_el else "Unknown",
                        "location":    "Malaysia",
                        "description": desc_el.get_text(strip=True) if desc_el else term,
                        "link":        link,
                        "source":      "JobStreet"
                    })
            time.sleep(2)
        except Exception as e:
            print(f"  JobStreet error: {e}")
    print(f"  JobStreet total: {len(jobs)} jobs")
    return jobs

# --- SOURCE 2: Indeed Malaysia ---
def fetch_indeed():
    jobs = []
    search_terms = ["petroleum engineer", "drilling engineer", "reservoir engineer", "field engineer", "geologist"]
    for term in search_terms:
        try:
            url = f"https://malaysia.indeed.com/jobs?q={quote(term)}&l=Malaysia&sort=date&fromage=7"
            resp = requests.get(url, headers=HEADERS, timeout=15)
            soup = BeautifulSoup(resp.text, "html.parser")
            cards = soup.find_all("div", {"class": lambda c: c and "job_seen_beacon" in str(c)})
            if not cards:
                cards = soup.find_all("a", {"class": lambda c: c and "tapItem" in str(c)})
            print(f"  Indeed '{term}': {len(cards)} listings")
            for card in cards[:10]:
                title_el   = card.find("span", {"title": True}) or card.find("h2")
                company_el = card.find("span", {"class": lambda c: c and "companyName" in str(c)})
                location_el = card.find("div", {"class": lambda c: c and "companyLocation" in str(c)})
                link_el    = card.find("a", href=True)
                if title_el:
                    raw_link = link_el["href"] if link_el else ""
                    if raw_link and not raw_link.startswith("http"):
                        raw_link = "https://malaysia.indeed.com" + raw_link
                    jobs.append({
                        "title":       title_el.get_text(strip=True),
                        "company":     company_el.get_text(strip=True) if company_el else "Unknown",
                        "location":    location_el.get_text(strip=True) if location_el else "Malaysia",
                        "description": term,
                        "link":        raw_link,
                        "source":      "Indeed"
                    })
            time.sleep(2)
        except Exception as e:
            print(f"  Indeed error: {e}")
    print(f"  Indeed total: {len(jobs)} jobs")
    return jobs

# --- SOURCE 3: LinkedIn (public, no login) ---
def fetch_linkedin():
    jobs = []
    search_terms = ["petroleum+engineer", "drilling+engineer", "reservoir+engineer", "field+engineer+oil+gas", "junior+geologist"]
    for term in search_terms:
        try:
            url = f"https://www.linkedin.com/jobs/search/?keywords={term}&location=Malaysia&f_TPR=r604800&position=1&pageNum=0"
            resp = requests.get(url, headers=HEADERS, timeout=15)
            soup = BeautifulSoup(resp.text, "html.parser")
            cards = soup.find_all("div", {"class": lambda c: c and "base-card" in str(c)})
            print(f"  LinkedIn '{term}': {len(cards)} listings")
            for card in cards[:10]:
                title_el   = card.find("h3", {"class": lambda c: c and "base-search-card__title" in str(c)})
                company_el = card.find("h4", {"class": lambda c: c and "base-search-card__subtitle" in str(c)})
                location_el = card.find("span", {"class": lambda c: c and "job-search-card__location" in str(c)})
                link_el    = card.find("a", {"class": lambda c: c and "base-card__full-link" in str(c)})
                if title_el:
                    jobs.append({
                        "title":       title_el.get_text(strip=True),
                        "company":     company_el.get_text(strip=True) if company_el else "Unknown",
                        "location":    location_el.get_text(strip=True) if location_el else "Malaysia",
                        "description": term.replace("+", " "),
                        "link":        link_el["href"] if link_el else "",
                        "source":      "LinkedIn"
                    })
            time.sleep(3)
        except Exception as e:
            print(f"  LinkedIn error: {e}")
    print(f"  LinkedIn total: {len(jobs)} jobs")
    return jobs

# --- SOURCE 4: Google Jobs (via SerpAPI free tier) ---
def fetch_google_jobs():
    jobs = []
    search_terms = ["petroleum engineer Malaysia", "drilling engineer Malaysia", "oil gas engineer Malaysia"]
    for term in search_terms:
        try:
            url = f"https://serpapi.com/search.json?engine=google_jobs&q={quote(term)}&hl=en&gl=my&api_key=YOUR_API_KEY"          
            resp = requests.get(url, timeout=15)
            data = resp.json()
            listings = data.get("jobs_results", [])
            print(f"  Google Jobs '{term}': {len(listings)} listings")
            for job in listings[:10]:
                jobs.append({
                    "title":       job.get("title", ""),
                    "company":     job.get("company_name", ""),
                    "location":    job.get("location", "Malaysia"),
                    "description": job.get("description", "")[:2000],
                    "link":        job.get("share_link", job.get("related_links", [{}])[0].get("link", "")),
                    "source":      "Google Jobs"
                })
            time.sleep(1)
        except Exception as e:
            print(f"  Google Jobs error: {e}")
    print(f"  Google Jobs total: {len(jobs)} jobs")
    return jobs

# --- SOURCE 5: Jobicy (remote engineering roles) ---
def fetch_jobicy():
    jobs = []
    try:
        url = "https://jobicy.com/api/v2/remote-jobs?count=50&industry=engineering"
        r = requests.get(url, timeout=15)
        data = r.json()
        for job in data.get("jobs", []):
            jobs.append({
                "title":       job.get("jobTitle", ""),
                "company":     job.get("companyName", ""),
                "location":    job.get("jobGeo", "Remote"),
                "description": job.get("jobDescription", "")[:2000],
                "link":        job.get("url", ""),
                "source":      "Jobicy"
            })
        print(f"  Jobicy: {len(jobs)} jobs found")
    except Exception as e:
        print(f"  Jobicy error: {e}")
    return jobs

# --- AI FUNCTIONS ---
def is_relevant(job):
    text = (job["title"] + " " + job["description"]).lower()
    return any(kw.lower() in text for kw in KEYWORDS)

def score_job(job):
    try:
        prompt = f"""Score this job 0-100 for how well it matches this candidate.

CANDIDATE:
{MY_PROFILE}

JOB: {job['title']} at {job['company']}
LOCATION: {job['location']}
DESCRIPTION: {job['description'][:1200]}

Return JSON only: {{"score": 75, "reason": "one short sentence"}}"""

        r = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(r.choices[0].message.content)
    except Exception as e:
        print(f"  Score error: {e}")
        return {"score": 0, "reason": "Could not score"}

def make_cover_letter(job):
    try:
        r = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": f"""Write a short professional cover letter (3 paragraphs, natural tone).

CANDIDATE: {MY_PROFILE}
JOB: {job['title']} at {job['company']}
DESCRIPTION: {job['description'][:1200]}"""}]
        )
        return r.choices[0].message.content
    except:
        return "Could not generate."

def make_resume_bullets(job):
    try:
        r = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": f"""Write 4 resume bullet points tailored for this job. Keep truthful.

CANDIDATE: {MY_PROFILE}
JOB: {job['title']} at {job['company']}
DESCRIPTION: {job['description'][:1200]}"""}]
        )
        return r.choices[0].message.content
    except:
        return "Could not generate."

# --- EMAIL ---
def send_email(matches):
    today = datetime.now().strftime("%d %b %Y")
    if not matches:
        body = f"<h2>No strong matches today ({today})</h2><p>Try lowering MIN_SCORE or broadening your keywords.</p>"
    else:
        body = f"<h2>Your job matches — {today}</h2><p><b>{len(matches)}</b> jobs matched your profile today.</p>"
        for i, job in enumerate(matches, 1):
            source_colors = {"JobStreet": "#0066cc", "Indeed": "#003a9b", "LinkedIn": "#0077b5", "Google Jobs": "#ea4335", "Jobicy": "#6b46c1"}
            color = source_colors.get(job.get("source", ""), "#333")
            body += f"""
            <hr>
            <h3>#{i} — {job['title']} at {job['company']}</h3>
            <p>
              <b>Score:</b> {job.get('score','?')}/100 &nbsp;|&nbsp;
              <b>Location:</b> {job.get('location','')} &nbsp;|&nbsp;
              <span style="color:{color};font-weight:bold">{job.get('source','')}</span>
            </p>
            <p><b>Why it matched:</b> {job.get('reason','')}</p>
            <p><a href="{job['link']}">View job →</a></p>
            <h4>Cover letter:</h4>
            <pre style="white-space:pre-wrap;font-family:Arial;font-size:13px;background:#f9f9f9;padding:12px;border-radius:6px">{job.get('cover_letter','')}</pre>
            <h4>Resume bullets:</h4>
            <pre style="white-space:pre-wrap;font-family:Arial;font-size:13px;background:#f9f9f9;padding:12px;border-radius:6px">{job.get('resume_bullets','')}</pre>
            """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Job Agent: {len(matches)} matches — {today}"
    msg["From"]    = GMAIL_ADDRESS
    msg["To"]      = GMAIL_ADDRESS
    msg.attach(MIMEText(body, "html"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(GMAIL_ADDRESS, GMAIL_APP_PASS)
            server.send_message(msg)
        print("Email sent to your inbox!")
    except Exception as e:
        print(f"Email error: {e}")

# --- MAIN ---
print("Job Agent starting...\n")

all_jobs = []

print("Fetching from JobStreet...")
all_jobs += fetch_jobstreet()

print("\nFetching from Indeed...")
all_jobs += fetch_indeed()

print("\nFetching from LinkedIn...")
all_jobs += fetch_linkedin()

print("\nFetching from Google Jobs...")
all_jobs += fetch_google_jobs()

print("\nFetching from Jobicy...")
all_jobs += fetch_jobicy()

seen, unique_jobs = set(), []
for j in all_jobs:
    if j["link"] and j["link"] not in seen:
        seen.add(j["link"])
        unique_jobs.append(j)

print(f"\nTotal unique jobs collected: {len(unique_jobs)}")
print(f"Filtering by keywords...")
relevant = [j for j in unique_jobs if is_relevant(j)]
print(f"{len(relevant)} relevant jobs after filtering.")

print("\nScoring with AI...")
matches = []
for job in relevant:
    result = score_job(job)
    job.update(result)
    if job.get("score", 0) >= MIN_SCORE:
        matches.append(job)
        print(f"  [{job['source']}] {job['score']}/100: {job['title']} at {job['company']}")
    time.sleep(0.3)

matches.sort(key=lambda x: x.get("score", 0), reverse=True)
print(f"\n{len(matches)} matches above score {MIN_SCORE}.")

print("Writing cover letters and resume bullets...")
for job in matches[:5]:
    job["cover_letter"]  = make_cover_letter(job)
    job["resume_bullets"] = make_resume_bullets(job)

send_email(matches)
print("\nAll done!")