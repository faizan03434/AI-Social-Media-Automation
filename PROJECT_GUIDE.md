# 📘 AI Social Media Automation — Complete Project Guide
> Yeh file poore project ki explanation hai. Agar kuch samajh na aaye toh yahan se dekho.

---

## 🗂️ Project Structure (Folder ka Maqsad)

```
AI Automation/
│
├── app.py                  ← Main file — yahan se program start hota hai
├── config.py               ← Saari settings aur API keys ek jagah
├── .env                    ← Secret keys (API keys) — kabhi GitHub par mat daalo
├── requirements.txt        ← Saari libraries ki list — pip install se install hoti hain
│
├── prompts/                ← OpenAI ko diye jane wale prompts
│   ├── caption_prompt.py   ← GPT ke liye caption/hashtag prompt
│   └── image_prompt.py     ← DALL-E ke liye image prompt
│
├── ai/                     ← OpenAI se baat karne wala code
│   ├── text_generator.py   ← GPT-4o se caption aur hashtags generate karta hai
│   └── image_generator.py  ← DALL-E 3 se image generate aur save karta hai
│
├── social/                 ← Social media APIs
│   ├── facebook.py         ← Facebook Graph API integration
│   └── linkedin.py         ← LinkedIn UGC Post API integration
│
├── utils/                  ← Helper / utility functions
│   ├── logger.py           ← Colored console logging + file logging
│   └── file_helper.py      ← Output ko JSON file mein save karta hai
│
├── images/                 ← DALL-E ki generated images yahan save hoti hain
├── logs/                   ← Har din ki log file (e.g. 2025-06-01.log)
└── output/                 ← Har post ka JSON record (caption, results, etc.)
```

---

## 📦 Libraries — Har Library Ka Kaam

### 1. `openai` — OpenAI se Baat Karna
```
pip install openai
```
- **Kya karta hai:** GPT-4o se text aur DALL-E 3 se image generate karne ke liye official Python SDK hai.
- **Kahan use hota hai:** `ai/text_generator.py` aur `ai/image_generator.py`
- **Key classes:**
  - `openai.OpenAI(api_key=...)` — client banao
  - `client.chat.completions.create(...)` — GPT se text lo
  - `client.images.generate(...)` — DALL-E se image lo

---

### 2. `python-dotenv` — .env File Padhna
```
pip install python-dotenv
```
- **Kya karta hai:** `.env` file mein likhi keys ko Python environment variables mein load karta hai.
- **Kahan use hota hai:** `config.py`
- **Key function:** `load_dotenv()` — yeh ek line sab kuch karta hai

---

### 3. `requests` — Internet par HTTP Requests
```
pip install requests
```
- **Kya karta hai:** Facebook/LinkedIn APIs ko HTTP POST/GET requests bhejta hai. DALL-E ki generated image URL se image download bhi karta hai.
- **Kahan use hota hai:** `social/facebook.py`, `social/linkedin.py`, `ai/image_generator.py`
- **Key functions:**
  - `requests.post(url, data=..., files=...)` — data bhejo
  - `requests.get(url)` — data lo (image download)
  - `response.json()` — response ko dictionary mein convert karo
  - `response.status_code` — 200 matlab success, 400+ matlab error

---

### 4. `pillow` — Image Processing
```
pip install pillow
```
- **Kya karta hai:** Images ko open, resize, convert karne ki library hai.
- **Future use:** Agar brand watermark, resize ya format convert karna ho toh use hogi.
- **Import karna:** `from PIL import Image`

---

### 5. `schedule` — Automatic Scheduling
```
pip install schedule
```
- **Kya karta hai:** Python mein cron-job jaisi scheduling. Har roz ek specific time par automatically post kar sakte ho.
- **Future use:** Content calendar feature mein use hoga.
- **Example:**
  ```python
  import schedule, time
  schedule.every().day.at("09:00").do(run)
  while True:
      schedule.run_pending()
      time.sleep(60)
  ```

---

### 6. `colorama` — Colored Terminal Output
```
pip install colorama
```
- **Kya karta hai:** Windows terminal mein colored text print karne deta hai (Green = success, Red = error, etc.)
- **Kahan use hota hai:** `app.py`, `utils/logger.py`
- **Key items:**
  - `Fore.GREEN`, `Fore.RED`, `Fore.CYAN`, `Fore.YELLOW` — text ka color
  - `Style.RESET_ALL` — color reset karo

---

### Built-in Libraries (Install nahi karni, Python mein already hain)

| Library    | Kaam                                          |
|------------|-----------------------------------------------|
| `os`       | Files/folders ke paths handle karna           |
| `json`     | JSON data parse aur create karna              |
| `logging`  | Professional log messages console/file mein   |
| `datetime` | Current date aur time lena                    |
| `uuid`     | Random unique IDs generate karna (filenames)  |

---

## 🔑 APIs — Kahan Se Milegi Aur Kaise Lagaogi

### 1. OpenAI API Key
- **URL:** https://platform.openai.com/api-keys
- **Steps:**
  1. openai.com par account banao
  2. API Keys section mein jao
  3. "Create new secret key" click karo
  4. `.env` file mein `OPENAI_API_KEY=sk-...` paste karo
- **Note:** Free trial mein limited credits milte hain. GPT-4o aur DALL-E-3 paid hain.

---

### 2. Facebook Page Access Token
- **URL:** https://developers.facebook.com
- **Steps:**
  1. developers.facebook.com par app banao (Facebook Login + Pages API add karo)
  2. Graph API Explorer mein jao
  3. Page ki permissions lo: `pages_manage_posts`, `pages_read_engagement`
  4. "Generate Access Token" karo — yeh Page Access Token hoga
  5. `.env` mein `FACEBOOK_ACCESS_TOKEN=` aur `FACEBOOK_PAGE_ID=` daalo
- **Page ID kahan milega:** Facebook page settings → About section mein neeche

---

### 3. LinkedIn API
- **URL:** https://www.linkedin.com/developers
- **Steps:**
  1. LinkedIn Developer portal par app banao
  2. Products mein "Share on LinkedIn" aur "Marketing Developer Platform" request karo
  3. OAuth 2.0 se access token lo (scopes: `w_member_social`, `r_organization_social`)
  4. Organization ID aapki company page ka ID hai (URL mein hota hai)
  5. `.env` mein `LINKEDIN_ACCESS_TOKEN=` aur `LINKEDIN_ORGANIZATION_ID=` daalo
- **Note:** LinkedIn API approval mein 1-2 din lag sakte hain.

---

## ⚙️ Setup Kaise Karo — Step by Step

```bash
# Step 1: Workspace mein jao
cd "c:\AI Automation"

# Step 2: Virtual environment banao (recommended)
python -m venv venv
venv\Scripts\activate

# Step 3: Libraries install karo
pip install -r requirements.txt

# Step 4: .env file mein apni API keys daalo
# (notepad .env se open karo aur values fill karo)

# Step 5: Program chalao
python app.py
```

---

## 🔄 Program Ka Flow (Step by Step)

```
app.py start hota hai
    ↓
User se topic, image choice, platform poocha jata hai
    ↓
ai/text_generator.py → OpenAI GPT-4o ko prompt bheji jati hai
    ↓
Caption + Hashtags return hote hain (JSON format mein)
    ↓
(Agar Yes) ai/image_generator.py → DALL-E 3 se image generate hoti hai
    ↓
Image download hokar images/ folder mein save hoti hai
    ↓
social/facebook.py aur/ya social/linkedin.py ko call kiya jata hai
    ↓
Facebook/LinkedIn Graph API par post publish hoti hai
    ↓
utils/file_helper.py → output/ mein JSON file save hoti hai
utils/logger.py → logs/ mein log entry save hoti hai
    ↓
Terminal par Summary print hoti hai ✅
```

---

## ❓ Common Errors Aur Solutions

| Error | Matlab | Solution |
|-------|--------|----------|
| `AuthenticationError` | OpenAI API key galat hai | `.env` mein sahi key daalo |
| `OAuthException` | Facebook token expire ya galat | Naya access token generate karo |
| `401 Unauthorized` | LinkedIn token issue | LinkedIn OAuth se naya token lo |
| `ModuleNotFoundError` | Library install nahi | `pip install -r requirements.txt` chalao |
| `JSONDecodeError` | GPT ne JSON nahi diya | Temperature kam karo ya prompt update karo |

---

## 🚀 Future Features (Aage Kya Add Kar Sakte Ho)

1. **GUI** — Tkinter ya PyQt se desktop app
2. **Scheduler** — `schedule` library se auto-posting
3. **Content Calendar** — CSV/Excel se bulk posts
4. **Multi-language** — Urdu, Hindi captions bhi generate karo
5. **Database** — SQLite ya PostgreSQL mein post history
6. **Analytics Dashboard** — Post performance track karo
7. **Approval Workflow** — Post publish se pehle approve karo

---

*Guide written for: AI Social Media Automation Project*  
*Python 3.12+ | OpenAI API | Facebook Graph API | LinkedIn API*
