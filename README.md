# 📚 PDF AI Tutor

A Flask-based web application that leverages Google's Gemini AI to answer questions about PDF documents interactively.

---

## 🎯 Overview

**PDF AI Tutor** allows users to:
- Upload PDF documents
- Ask questions about the content
- Receive AI-powered answers with real-world examples
- Generate summaries, flashcards, and quiz questions

No embeddings or vector databases required—the application sends PDF text directly to the Gemini API for instant, context-aware responses.

---

## 🏗️ Project Structure

```
d:\NEW PROJECT\AI AND NLP
│
├── app.py                              # Main Flask application (route handlers)
├── requirements.txt                    # Python dependencies
├── README.md                           # This file
├── .gitignore                          # Git ignore rules
│
├── templates/
│   └── index.html                      # Web UI (Jinja2 template)
│
├── static/
│   └── style.css                       # Styling (CSS3)
│
├── nlp_engine/                         # NLP/AI modules (modular design)
│   ├── __init__.py
│   ├── answer_generator.py             # Generate answers from PDF context
│   ├── explainer.py                    # Provide real-world examples
│   ├── summarizer.py                   # Summarize PDF content
│   ├── question_generator.py           # Generate quizzes & flashcards
│   ├── advanced_qa.py                  # [Template for advanced QA]
│   ├── chunker.py                      # [Template for text chunking]
│   └── qa_engine.py                    # [Template for QA engine]
│
├── uploads/                            # User-uploaded PDFs (optional)
├── create_test_pdf.py                  # Utility to generate test PDFs
└── test_app.py                         # Application test suite
```

---

## 🔧 Technology Stack

### **Backend**
| Technology | Version | Purpose |
|-----------|---------|---------|
| **Python** | 3.x | Runtime environment |
| **Flask** | 3.x | Web framework (routing, sessions) |
| **PyPDF2** | 4.x | PDF text extraction |
| **google-genai** | 0.x | Google Gemini API client |
| **Jinja2** | 3.x | Template engine (bundled with Flask) |

### **Frontend**
- **HTML5** — Semantic structure
- **CSS3** — Responsive styling
- **JavaScript** — Client-side interactions (vanilla, no framework)

### **AI/LLM**
- **Google Generative AI (Gemini)**
  - Model: `models/gemini-2.5-flash` (fast, cost-effective)
  - Alternative: `models/gemini-2.5-pro` (more powerful)
  - API: REST-based with automatic retries

---

## 📊 Application Flow

### **Architecture Diagram**

```
┌─────────────────────────────────┐
│   User Browser (Frontend)       │
│   - HTML Form                   │
│   - File Upload                 │
│   - Question Input              │
└──────────────┬──────────────────┘
               │
               │ HTTP POST/GET
               ▼
┌─────────────────────────────────┐
│   Flask Application (app.py)    │
│   - Route: @app.route("/")      │
│   - Session Management          │
│   - Request Validation          │
└──────────────┬──────────────────┘
               │
          ┌────┴────┐
          │          │
    ┌─────▼──┐  ┌───▼──────┐
    │PDF     │  │Question  │
    │Upload  │  │Processing│
    └─────┬──┘  └───┬──────┘
          │         │
          └────┬────┘
               │
               ▼
┌─────────────────────────────────┐
│   PDF Processing (PyPDF2)       │
│   - Read PDF content            │
│   - Handle encryption           │
│   - Extract text (all pages)    │
│   - Store in session            │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   NLP Engine Modules            │
│   ├─ answer_generator.py        │
│   ├─ explainer.py               │
│   ├─ summarizer.py              │
│   └─ question_generator.py      │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   Google Gemini API             │
│   - Model: gemini-2.5-flash     │
│   - Input: PDF text + question  │
│   - Output: AI-generated text   │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   Response Processing           │
│   - Parse API response          │
│   - Generate examples           │
│   - Handle errors gracefully    │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   Template Rendering            │
│   - Jinja2 template (index.html)│
│   - Display answer + example    │
│   - Show errors if any          │
└──────────────┬──────────────────┘
               │
               ▼ HTTP Response
┌─────────────────────────────────┐
│   User Browser                  │
│   - Display results             │
│   - Ready for new question      │
└─────────────────────────────────┘
```

---

## 🔄 Request-Response Cycle

### **1️⃣ Page Load (GET /)**
```
User → http://localhost:5000/
       ↓
Flask renders index.html with empty form
       ↓
Browser displays upload interface
```

### **2️⃣ PDF Upload (POST with file)**
```
User selects PDF and clicks submit
       ↓
request.files.get("pdf") receives file stream
       ↓
PyPDF2.PdfReader() reads PDF
       ↓
for page in reader.pages:
    text += page.extract_text()
       ↓
session["pdf_text"] = text
session["pdf_loaded"] = True
       ↓
Redirect/render: "PDF loaded successfully"
```

### **3️⃣ Question Submission (POST with question)**
```
User types question and submits
       ↓
Check: if not session.get("pdf_loaded"):
    return "Please upload PDF first"
       ↓
answer = generate_answer(session["pdf_text"], question)
    ├─ Create prompt with PDF context
    ├─ Call client.models.generate_content()
    └─ Return AI response
       ↓
example = real_world_example(question, answer)
    ├─ Match keywords (encryption, ML, cloud, etc.)
    └─ Return contextual example
       ↓
render_template("index.html", answer=answer, example=example)
       ↓
Display response to user
```

---

## 🔐 Data Flow & Session Management

```
Session Storage (Flask Server Memory)
┌────────────────────────────────────────┐
│ session["pdf_text"]     → Full PDF text│
│ session["pdf_loaded"]   → Boolean flag │
│ session["pdf_filename"] → (optional)   │
└────────────────────────────────────────┘
     ↑
     │ Persists across multiple requests
     │ Same user can ask multiple questions
     │ without re-uploading PDF
     ↓
┌────────────────────────────────────────┐
│ Benefits:                              │
│ ✓ No database overhead                 │
│ ✓ Fast access                          │
│ ✓ Secure (server-side only)            │
│ ✓ Session expires after browser close  │
└────────────────────────────────────────┘
```

---

## ⚙️ Key Features & Design Patterns

### **Session-Based State Management**
- PDF text stored in Flask session (not database)
- Persistent across multiple questions
- Automatic cleanup when user closes browser

### **Separation of Concerns**
```
app.py          → HTTP routing & request handling
nlp_engine/     → AI logic (modular, reusable)
templates/      → Presentation layer
static/         → Client-side assets
```

### **Error Handling**
- Try-except blocks for PDF processing
- Graceful error messages to users
- Exception logging to console

### **API Abstraction**
- NLP modules abstract Gemini API calls
- Easy to swap models or providers
- Consistent interface across modules

---

## 🚀 Installation & Setup

### **Prerequisites**
- Python 3.8+
- pip (Python package manager)
- Google API Key (Gemini API)

### **Step 1: Clone Repository**
```bash
cd d:\NEW PROJECT\AI AND NLP
```

### **Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 3: Set Environment Variables**
```bash
# Set your Gemini API key
set GEMINI_API_KEY=your_api_key_here

# Or use GOOGLE_API_KEY
set GOOGLE_API_KEY=your_api_key_here
```

### **Step 4: Run Flask Application**
```bash
python app.py
```

Application will be available at: **http://127.0.0.1:5000**

---

## 📝 Configuration

### **Flask Config**
```python
app.secret_key = "docu_mentor_secret"  # Change in production!
app.run(debug=True)                    # Enable auto-reload & debugger
```

### **Gemini API Config**
```python
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
model = "models/gemini-2.5-flash"      # Fast & cost-effective
```

---

## 🧪 Testing

### **Create Test PDF**
```bash
python create_test_pdf.py
# Creates: test_document.pdf
```

### **Run Application Tests**
```bash
python test_app.py
```

**Tests included:**
- GET request to homepage (status 200)
- POST request with PDF upload
- Question submission with API response
- Error handling validation

---

## 📦 Dependencies

See `requirements.txt`:
```
flask              # Web framework
PyPDF2             # PDF processing
google-genai       # Gemini API
```

---

## 🎨 Frontend Structure

### **HTML (Jinja2 Template)**
```html
<form method="POST" enctype="multipart/form-data">
    <input type="file" name="pdf">
    <input type="text" name="question">
    <button type="submit">Ask</button>
</form>

{% if answer %}
    <div class="card">{{ answer }}</div>
    <div class="example">{{ example }}</div>
{% endif %}

{% if error %}
    <div class="error">{{ error }}</div>
{% endif %}
```

### **CSS**
- Gradient background (purple theme)
- Responsive design (mobile-friendly)
- Card-based layout
- Color-coded sections (answers, examples, errors)

---

## 🔄 NLP Engine Modules

### **answer_generator.py**
- Generates context-aware answers from PDF
- Uses Gemini API with full PDF text as context
- Includes system prompt for teacher-like behavior

### **explainer.py**
- Provides real-world examples
- Keyword matching on response content
- Examples for: encryption, ML, cloud, databases, APIs, algorithms, authentication, data structures

### **summarizer.py**
- Summarizes PDF content
- Extracts key points
- Fallback simple summary option

### **question_generator.py**
- Generates flashcards
- Creates quiz questions
- Generates discussion prompts

---

## 🐛 Known Issues & Limitations

1. **Session Limitation** — Single browser/device per user
2. **Large PDFs** — May hit API token limits with very large documents
3. **Development Server** — Not for production use
4. **Memory Based** — No persistent storage; data lost on server restart

---

## 🔒 Security Considerations

- ⚠️ **Change secret key** in production: `app.secret_key = os.urandom(24)`
- ⚠️ **Don't commit API keys** — Use environment variables
- ⚠️ **Use production WSGI server** — Gunicorn, Waitress, etc.
- ✅ Server-side session storage (safe from tampering)
- ✅ Exception handling prevents information leakage

---

## 📈 Performance

| Operation | Time | Notes |
|-----------|------|-------|
| PDF Upload & Parse | <1s | Depends on file size |
| API Call (Gemini) | 2-5s | Network dependent |
| Template Render | <100ms | Fast Jinja2 processing |
| **Total Response** | 2-6s | User perceived latency |

---

## 🚀 Future Enhancements

- [ ] Add database for session persistence
- [ ] Support for multiple PDFs
- [ ] Chat history storage
- [ ] Advanced text chunking for large documents
- [ ] Different AI models (Claude, GPT, etc.)
- [ ] PDF highlighting & annotation
- [ ] Export summaries/flashcards to files

---

## 📄 License

MIT License — Feel free to use and modify

---

## 👨‍💻 Author Notes

Built with ❤️ using Flask and Google Gemini AI. This is a demonstration of:
- Modern web framework patterns (Flask MVC)
- API integration (Google Generative AI)
- Session-based state management
- Modular Python architecture

---

## 📞 Support

For issues or questions:
1. Check Flask error messages in terminal
2. Review `ERROR_REPORT.md` for common issues
3. Verify GEMINI_API_KEY is set correctly
4. Ensure all dependencies are installed: `pip install -r requirements.txt`

---

**Last Updated:** December 29, 2025
