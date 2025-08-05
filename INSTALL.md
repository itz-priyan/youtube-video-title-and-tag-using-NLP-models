# 🚀 Quick Installation Guide

## Windows Users

### Option 1: Automated Setup (Recommended)
1. Open Command Prompt in the project folder
2. Run: `python setup.py`
3. Edit `.env` file and add your OpenAI API key
4. Run: `streamlit run app.py`

### Option 2: Manual Setup
1. Install Python 3.8+ from https://python.org
2. Open Command Prompt in the project folder
3. Run: `pip install -r requirements.txt`
4. Run: `python -m spacy download en_core_web_sm`
5. Copy `env_example.txt` to `.env` and add your OpenAI API key
6. Run: `streamlit run app.py`

### Option 3: One-Click Run
- Double-click `run.bat` (after completing setup)

## Mac/Linux Users

### Option 1: Automated Setup
```bash
python3 setup.py
```

### Option 2: Manual Setup
```bash
pip3 install -r requirements.txt
python3 -m spacy download en_core_web_sm
cp env_example.txt .env
# Edit .env file and add your OpenAI API key
streamlit run app.py
```

## Test Your Installation

Run the test suite to verify everything works:
```bash
python test_app.py
```

## Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new API key
4. Add it to your `.env` file:
```
OPENAI_API_KEY=your_actual_api_key_here
```

## First Run

1. Start the app: `streamlit run app.py`
2. Open your browser to http://localhost:8501
3. Paste some content and click "Generate Titles & Tags"
4. Copy the results to use in YouTube!

## Need Help?

- Check the full README.md for detailed instructions
- Run `python test_app.py` to diagnose issues
- Ensure all dependencies are installed correctly

---

**Happy YouTube content creation! 🎥✨** 