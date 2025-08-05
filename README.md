# 🎥 YouTube Title & Tag Generator

A full-stack web application that generates engaging YouTube video titles and SEO-friendly tags using advanced NLP models.

## ✨ Features

### 🎯 Title Generation
- **Multiple AI Models**: OpenAI GPT-4 and T5 Transformer
- **Tone Customization**: Choose from engaging, clickbait, educational, professional, or casual tones
- **SEO-Optimized**: Titles are optimized for YouTube search and engagement
- **Character Limit**: Ensures titles stay within YouTube's recommended length

### 🏷️ Tag Extraction
- **Multiple Algorithms**: YAKE, RAKE, spaCy, and Combined methods
- **Character Limit Control**: Ensures tags stay under 500 characters
- **SEO-Friendly**: Extracts relevant keywords and phrases
- **Comma-Separated**: Ready-to-use format for YouTube

### 📱 Hashtag Generation
- **Automatic Generation**: Creates relevant hashtags from content
- **Customizable Count**: Set maximum number of hashtags
- **Social Media Ready**: Perfect for cross-platform sharing

### 🎨 User Interface
- **Streamlit Web App**: Clean, modern interface
- **Real-time Validation**: Input validation with helpful feedback
- **Copy to Clipboard**: One-click copying of results
- **Statistics Dashboard**: Word count, character count, and keyword analysis
- **File Upload Support**: Upload text files for processing

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **NLP Models**: 
  - OpenAI GPT-4 (for title generation)
  - T5 Transformer (alternative title generation)
  - spaCy (for NER and noun chunk extraction)
  - YAKE (Yet Another Keyword Extractor)
  - RAKE (Rapid Automatic Keyword Extraction)
- **Libraries**: transformers, torch, spacy, yake, rake-nltk, nltk
- **Utilities**: pyperclip, python-dotenv

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download
```bash
# If using git
git clone <repository-url>
cd youtube-title-tag-generator

# Or download and extract the files
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### Step 4: Set Up Environment Variables
1. Copy `env_example.txt` to `.env`
2. Add your OpenAI API key:
```bash
# Windows
copy env_example.txt .env

# Linux/Mac
cp env_example.txt .env
```

3. Edit `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_api_key_here
```

**Get your OpenAI API key from**: https://platform.openai.com/api-keys

## 🎮 Usage

### Starting the Application
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### How to Use

1. **Enter Content**: 
   - Paste your YouTube video description, transcript, or keywords
   - Or upload a text file (.txt or .md)
   - Minimum 10 characters required

2. **Configure Settings** (in sidebar):
   - **Title Generation Model**: Choose between OpenAI GPT-4 or T5 Transformer
   - **Title Tone**: Select from engaging, clickbait, educational, professional, or casual
   - **Number of Titles**: Choose 1-5 titles to generate
   - **Tag Extraction Method**: Select YAKE, RAKE, spaCy, or Combined
   - **Max Tag Characters**: Set limit (200-500 characters)
   - **Hashtag Generation**: Enable/disable and set max count

3. **Generate Results**:
   - Click "🚀 Generate Titles & Tags" button
   - Wait for processing (usually 10-30 seconds)

4. **Copy Results**:
   - Use "📋 Copy" buttons to copy titles, tags, and hashtags to clipboard
   - Results are ready to paste directly into YouTube

### Example Input
```
Learn how to build a machine learning model from scratch using Python. This tutorial covers data preprocessing, model training, and evaluation. Perfect for beginners who want to understand the fundamentals of AI and machine learning algorithms.
```

### Example Output
**Titles:**
- "Build ML Models from Scratch - Complete Python Tutorial"
- "Machine Learning for Beginners: Step-by-Step Guide"
- "Python AI Tutorial: Build Your First ML Model"

**Tags:**
```
machine learning, python tutorial, ai algorithms, data preprocessing, model training, beginners guide, artificial intelligence, ml fundamentals, coding tutorial, deep learning
```

**Hashtags:**
```
#machinelearning #python #ai #tutorial #beginners #coding #datascience
```

## 🔧 Configuration Options

### Title Generation
- **OpenAI GPT-4**: Best quality, requires API key
- **T5 Transformer**: Free, runs locally, good quality
- **Tones**: 
  - Engaging: Balanced, click-worthy
  - Clickbait: Attention-grabbing
  - Educational: Informative, learning-focused
  - Professional: Business-oriented
  - Casual: Friendly, conversational

### Tag Extraction
- **YAKE**: Fast, statistical approach
- **RAKE**: Keyword frequency-based
- **spaCy**: Named entity recognition and noun chunks
- **Combined**: Uses all three methods for comprehensive results

## 📊 Features in Detail

### Input Validation
- Minimum 10 characters required
- Maximum 500 characters for input
- Real-time validation feedback
- File upload support (.txt, .md)

### Statistics Dashboard
- Word count and character count
- Top keywords with frequency
- Tag character count tracking
- Processing time indicators

### Copy to Clipboard
- One-click copying for all results
- Success confirmation messages
- Ready-to-paste format

## 🎯 Best Practices

### For Better Titles
1. **Include Keywords**: Use relevant terms in your input
2. **Be Descriptive**: Provide detailed content (100+ characters)
3. **Try Different Tones**: Experiment with various styles
4. **Use Power Words**: Include emotional triggers and action words

### For Better Tags
1. **Comprehensive Content**: Include main topics and subtopics
2. **Use Combined Method**: Gets the most comprehensive tag set
3. **Check Character Count**: Ensure tags stay under 500 characters
4. **Review Relevance**: Manually review and edit if needed

### For Better Hashtags
1. **Include Main Topics**: Hashtags are based on content keywords
2. **Use for Social Media**: Perfect for Twitter, Instagram, LinkedIn
3. **Keep Relevant**: Focus on your niche and audience

## 🐛 Troubleshooting

### Common Issues

**"spaCy model not found"**
```bash
python -m spacy download en_core_web_sm
```

**"OpenAI API key not configured"**
- Create `.env` file with your API key
- Get API key from: https://platform.openai.com/api-keys

**"Some models failed to load"**
- Check internet connection for model downloads
- Ensure all dependencies are installed: `pip install -r requirements.txt`

**"Failed to copy to clipboard"**
- This is normal on some systems
- Manually copy the text from the text areas

### Performance Tips
- Use T5 model for faster processing (no API calls)
- Use YAKE for faster tag extraction
- Limit input to 200-300 characters for optimal performance

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the error messages in the application
3. Ensure all dependencies are properly installed

---

**Happy YouTube content creation! 🎥✨** 