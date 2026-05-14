# 🌿 Plant Disease Detection - Web Application

A simple, interactive web app that uses a trained CNN model to detect plant diseases from leaf images.

---

## **What Does This App Do?**

Upload a photo of a plant leaf, and the AI will:
- 🔍 Identify what disease it has (or if it's healthy)
- 📊 Show confidence percentage
- 🎨 Display severity level (Mild/Moderate/Serious)
- 📝 Provide treatment tips and information

---

## **Project Structure**

```
web_app/
├── app.py                 # Flask server (runs the website)
├── requirements.txt       # Python packages to install
├── utils/
│   ├── model_utils.py     # AI model & disease database
│   └── __init__.py
├── model/
│   └── README.txt         # Where to place model files (optional)
├── templates/
│   └── index.html         # Website interface (what you see)
└── static/
    ├── css/
    │   └── style.css      # Website styling
    └── js/
        └── main.js        # Upload & prediction logic
```

---

## **Quick Start (4 Steps)**

### **Step 1: Install Python Packages**

Open PowerShell in the `web_app` folder and run:

```powershell
pip install -r requirements.txt
```

**What this does:** Downloads Flask, PyTorch, Pillow, and other tools needed to run the app.

**Time needed:** 2-5 minutes (first time only)

---

### **Step 2: Start the Server**

In the same PowerShell window, run:

```powershell
python app.py
```

**You should see:**
```
 * Serving Flask app 'app'
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit.
```

**What this means:** The server is ready! ✅

---

### **Step 3: Open the Website**

Open your web browser and go to:

```
http://localhost:5000
```

**You should see:** A green website with an upload area

---

### **Step 4: Upload a Leaf Image**

- **Click** on the upload area or **drag & drop** an image
- Pick a photo of a plant leaf (in JPEG, PNG, WebP, or BMP format)
- Click the **"🔍 Analyze"** button
- Wait for the result!

---

## **Understanding the Results**

After analysis, you'll see:

| Item | What It Means |
|------|---------------|
| **Disease Name** | What the AI detected (e.g., "Tomato Early Blight") |
| **Confidence %** | How sure the AI is (higher is better) |
| **Severity ⚡** | How serious: Green=Mild, Orange=Moderate, Red=Serious, Gray=Healthy |
| **Description** 📝 | Information & treatment tips for that disease |

---

## **Two Modes of Operation**

### **🟡 Demo Mode** (Model files NOT found)
- Shows a yellow banner at the top
- Gives random placeholder predictions
- **Still fully functional** — test the website without real predictions
- **Best for:** Testing the interface

### **🟢 Real Mode** (Model files found)
- No yellow banner
- Accurate disease detection
- **Best for:** Actually detecting plant diseases

---

## **How to Enable Real Mode (Optional)**

The app automatically looks for model files in these locations:

1. **Option 1:** `web_app/model/` folder
2. **Option 2:** `web_app/` folder  
3. **Option 3:** Project root folder (usually where files already are)

**You need these two files:**
- `best_model.pth` (trained model weights)
- `class_names.json` (list of disease names)

If they're already in the project root, **the app will auto-detect them** — no copying needed!

To verify, restart the server:
```powershell
python app.py
```

If it says `Model loaded - 38 classes on cpu`, then it's working! ✅

If it still says `WARNING: model not found`, the files aren't in any search location yet.

---

## **What Diseases Can It Detect?**

The model recognizes **38 plant diseases** across these plants:

🍎 Apple | 🍅 Tomato | 🥔 Potato | 🍇 Grape | 🌽 Corn | 🍊 Orange | 🍑 Peach | 🌶️ Pepper | 🍒 Cherry

Each disease includes:
- Professional name (e.g., "Early Blight")
- Clear description
- Severity rating
- Treatment recommendations

---

## **Troubleshooting**

| Problem | Solution |
|---------|----------|
| **"Connection refused" when opening localhost:5000** | Server not running. Check if `python app.py` is still showing in PowerShell. If not, run it again. |
| **Server crashes with an error** | Try re-installing packages: `pip install -r requirements.txt` |
| **Upload button doesn't work** | Try a different browser (Chrome, Firefox, Edge) or refresh the page |
| **Very slow on first prediction** | Normal! The model takes time to load on first use. Predictions after that are much faster. |
| **Yellow demo mode banner won't go away** | Model files (best_model.pth, class_names.json) not found. See "Enable Real Mode" section above. |

---

## **File Requirements**

**Minimum (Demo Mode):**
- Python 3.8+
- Flask, PyTorch, Pillow packages

**For Real Predictions:**
- Same as above, PLUS
- `best_model.pth` (stored in project root or `web_app/model/`)
- `class_names.json` (stored in project root or `web_app/model/`)

---

## **Important Notes**

✅ The app works in **demo mode** even without model files (shows random predictions)

✅ The model is **pre-trained** and ready to use (no training needed)

✅ Works **offline** once dependencies are installed

✅ Safe to use on **any leaf image** (JPEG, PNG, WebP, BMP)

✅ File size limit: **16 MB** (plenty for photos)

---

## **How to Stop the Server**

In PowerShell, press:

```
CTRL + C
```

You'll see: `Keyboard interrupt. Shutting down.`

---

## **Need Help?**

- Check the troubleshooting table above
- Make sure PowerShell is in the `web_app` folder (path shows `web_app>`)
- Verify Python is installed: `python --version`
- Check internet during first `pip install` (downloads packages)

---

Have fun detecting plant diseases! 🌱
