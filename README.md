# 📄 SmartResume — AI Resume Analyzer & Job Matcher

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.41-red)
![HuggingFace](https://img.shields.io/badge/Transformers-all--MiniLM--L6--v2-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

An AI-powered web app that analyzes your resume against a job description, providing a **match percentage** and actionable recommendations to improve your chances. Built using NLP and Sentence Transformers.

Built with ❤️ by [@SyedMinhal570](https://github.com/SyedMinhal570)

## 🎯 Features
- 📤 Upload resume in **PDF** format
- 📝 Paste any job description
- 🧠 Computes semantic similarity using **Sentence Transformers** (all-MiniLM-L6-v2)
- 📊 Displays match percentage with a visual progress bar
- 💡 Provides tailored recommendations to boost your resume
- 🖥️ Clean, interactive **Streamlit** UI

## 🛠️ Tech Stack
| Area               | Technology                        |
|--------------------|-----------------------------------|
| Language           | Python 3.14                       |
| Web Framework      | Streamlit                         |
| PDF Text Extraction| PyPDF2                            |
| NLP Model          | Hugging Face Sentence Transformers|
| Similarity Metric  | Cosine Similarity (PyTorch)       |

## 📁 Project Structure
```
SmartResume/
├── utils/
│   ├── __init__.py
│   ├── text_extractor.py   # PDF text extraction
│   └── matcher.py          # Embedding & similarity
├── app.py                  # Streamlit UI
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/SyedMinhal570/SmartResume.git
cd SmartResume
```

### 2. Create virtual environment & activate
```bash
python -m venv venv
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```
Open http://localhost:8501 and try it yourself!

## 📸 Sample Output
- Upload a resume PDF and paste a job description.
- Click "Analyze Match" to see the match percentage and recommendations.
- *(Add a screenshot/GIF here later!)*

## 🤝 Contributing
Pull requests are welcome.

## 📜 License
This project is licensed under the MIT License.