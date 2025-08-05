import streamlit as st
import openai
import os
from dotenv import load_dotenv
import pyperclip
import re
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import spacy
import yake
from rake_nltk import Rake
import nltk
from nltk.corpus import stopwords
import json

# Load environment variables
load_dotenv()

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# Initialize spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    st.error("spaCy model not found. Please run: python -m spacy download en_core_web_sm")
    st.stop()

class YouTubeTitleTagGenerator:
    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.setup_models()
    
    def setup_models(self):
        """Initialize NLP models for title generation and tag extraction"""
        try:
            # Initialize T5 model for title generation
            self.tokenizer = AutoTokenizer.from_pretrained("t5-base")
            self.model = AutoModelForSeq2SeqLM.from_pretrained("t5-base")
            
            # Initialize YAKE keyword extractor
            self.yake_extractor = yake.KeywordExtractor(
                lan="en", 
                n=1, 
                dedupLim=0.9, 
                top=20
            )
            
            # Initialize RAKE keyword extractor
            self.rake = Rake()
            
        except Exception as e:
            st.warning(f"Some models failed to load: {e}")
    
    def validate_input(self, text):
        """Validate input text"""
        if len(text.strip()) < 10:
            return False, "Input must be at least 10 characters long."
        if len(text) > 500:
            return False, "Input must be less than 500 characters."
        return True, "Input is valid."
    
    def generate_titles_with_openai(self, content, tone="engaging", num_titles=3):
        """Generate YouTube titles using OpenAI GPT-4"""
        if not self.openai_api_key:
            return ["OpenAI API key not configured. Please set OPENAI_API_KEY environment variable."]
        
        try:
            client = openai.OpenAI(api_key=self.openai_api_key)
            
            tone_prompts = {
                "engaging": "Create engaging, click-worthy YouTube titles",
                "clickbait": "Create clickbait-style YouTube titles that grab attention",
                "educational": "Create educational, informative YouTube titles",
                "professional": "Create professional, business-focused YouTube titles",
                "casual": "Create casual, friendly YouTube titles"
            }
            
            prompt = f"""
            Based on this content: "{content[:200]}..."
            
            Generate {num_titles} {tone_prompts.get(tone, 'engaging')} YouTube video titles.
            
            Requirements:
            - Each title should be 50-60 characters max
            - Make them SEO-friendly and engaging
            - Include relevant keywords
            - Use power words and emotional triggers
            
            Return only the titles, one per line, without numbering.
            """
            
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.8
            )
            
            titles = [title.strip() for title in response.choices[0].message.content.split('\n') if title.strip()]
            return titles[:num_titles]
            
        except Exception as e:
            return [f"Error generating titles: {str(e)}"]
    
    def generate_titles_with_t5(self, content, num_titles=3):
        """Generate YouTube titles using T5 model"""
        try:
            # Prepare input for T5
            input_text = f"generate youtube title: {content[:200]}"
            inputs = self.tokenizer.encode(input_text, return_tensors="pt", max_length=512, truncation=True)
            
            titles = []
            for _ in range(num_titles):
                outputs = self.model.generate(
                    inputs, 
                    max_length=60, 
                    num_beams=4, 
                    temperature=0.8,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )
                title = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
                titles.append(title.strip())
            
            return titles
            
        except Exception as e:
            return [f"Error generating titles with T5: {str(e)}"]
    
    def extract_tags_with_yake(self, text, max_chars=500):
        """Extract tags using YAKE algorithm"""
        try:
            keywords = self.yake_extractor.extract_keywords(text)
            tags = []
            char_count = 0
            
            for keyword, score in keywords:
                # Clean and format keyword
                clean_keyword = re.sub(r'[^\w\s]', '', keyword.lower()).strip()
                if len(clean_keyword) > 2 and char_count + len(clean_keyword) + 1 <= max_chars:
                    tags.append(clean_keyword)
                    char_count += len(clean_keyword) + 1  # +1 for comma
            
            return tags[:20]  # Limit to 20 tags
            
        except Exception as e:
            return [f"Error extracting tags with YAKE: {str(e)}"]
    
    def extract_tags_with_rake(self, text, max_chars=500):
        """Extract tags using RAKE algorithm"""
        try:
            self.rake.extract_keywords_from_text(text)
            keywords = self.rake.get_ranked_phrases()
            
            tags = []
            char_count = 0
            
            for keyword in keywords:
                clean_keyword = re.sub(r'[^\w\s]', '', keyword.lower()).strip()
                if len(clean_keyword) > 2 and char_count + len(clean_keyword) + 1 <= max_chars:
                    tags.append(clean_keyword)
                    char_count += len(clean_keyword) + 1
            
            return tags[:20]
            
        except Exception as e:
            return [f"Error extracting tags with RAKE: {str(e)}"]
    
    def extract_tags_with_spacy(self, text, max_chars=500):
        """Extract tags using spaCy NER and noun chunks"""
        try:
            doc = nlp(text)
            tags = []
            char_count = 0
            
            # Extract named entities
            for ent in doc.ents:
                if ent.label_ in ['PERSON', 'ORG', 'GPE', 'PRODUCT', 'EVENT']:
                    clean_tag = re.sub(r'[^\w\s]', '', ent.text.lower()).strip()
                    if len(clean_tag) > 2 and char_count + len(clean_tag) + 1 <= max_chars:
                        tags.append(clean_tag)
                        char_count += len(clean_tag) + 1
            
            # Extract noun chunks
            for chunk in doc.noun_chunks:
                clean_tag = re.sub(r'[^\w\s]', '', chunk.text.lower()).strip()
                if len(clean_tag) > 2 and char_count + len(clean_tag) + 1 <= max_chars:
                    if clean_tag not in tags:
                        tags.append(clean_tag)
                        char_count += len(clean_tag) + 1
            
            return tags[:20]
            
        except Exception as e:
            return [f"Error extracting tags with spaCy: {str(e)}"]
    
    def generate_hashtags(self, content, max_hashtags=10):
        """Generate hashtags based on content"""
        try:
            # Extract keywords and convert to hashtags
            doc = nlp(content)
            hashtags = []
            
            # Get noun chunks and named entities
            keywords = []
            for chunk in doc.noun_chunks:
                keywords.append(chunk.text.lower())
            for ent in doc.ents:
                keywords.append(ent.text.lower())
            
            # Convert to hashtags
            for keyword in keywords[:max_hashtags]:
                clean_hashtag = re.sub(r'[^\w]', '', keyword)
                if len(clean_hashtag) > 2:
                    hashtags.append(f"#{clean_hashtag}")
            
            return hashtags
            
        except Exception as e:
            return [f"Error generating hashtags: {str(e)}"]
    
    def copy_to_clipboard(self, text):
        """Copy text to clipboard"""
        try:
            pyperclip.copy(text)
            return True
        except Exception as e:
            st.error(f"Failed to copy to clipboard: {e}")
            return False

def main():
    st.set_page_config(
        page_title="YouTube Title & Tag Generator",
        page_icon="🎥",
        layout="wide"
    )
    
    st.title("🎥 YouTube Title & Tag Generator")
    st.markdown("Generate engaging YouTube titles and SEO-friendly tags using AI")
    
    # Initialize the generator
    generator = YouTubeTitleTagGenerator()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Title generation options
        st.subheader("Title Generation")
        title_model = st.selectbox(
            "Title Generation Model",
            ["OpenAI GPT-4", "T5 Transformer"],
            help="Choose the AI model for generating titles"
        )
        
        title_tone = st.selectbox(
            "Title Tone",
            ["engaging", "clickbait", "educational", "professional", "casual"],
            help="Choose the tone/style for generated titles"
        )
        
        num_titles = st.slider("Number of Titles", 1, 5, 3)
        
        # Tag extraction options
        st.subheader("Tag Extraction")
        tag_method = st.selectbox(
            "Tag Extraction Method",
            ["YAKE", "RAKE", "spaCy", "Combined"],
            help="Choose the algorithm for extracting tags"
        )
        
        max_tag_chars = st.slider("Max Tag Characters", 200, 500, 500)
        
        # Hashtag generation
        st.subheader("Hashtags")
        generate_hashtags = st.checkbox("Generate Hashtags", value=True)
        max_hashtags = st.slider("Max Hashtags", 5, 20, 10)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📝 Input Content")
        
        # Input method selection
        input_method = st.radio(
            "Input Method",
            ["Text Input", "File Upload"],
            horizontal=True
        )
        
        content = ""
        
        if input_method == "Text Input":
            content = st.text_area(
                "Enter your YouTube video description, transcript, or keywords:",
                height=200,
                placeholder="Paste your content here... (minimum 10 characters)"
            )
        else:
            uploaded_file = st.file_uploader(
                "Upload a text file",
                type=['txt', 'md'],
                help="Upload a text file containing your content"
            )
            if uploaded_file is not None:
                content = uploaded_file.getvalue().decode("utf-8")
        
        # Validate input
        if content:
            is_valid, message = generator.validate_input(content)
            if not is_valid:
                st.error(message)
                return
            else:
                st.success(message)
        
        # Generate button
        if st.button("🚀 Generate Titles & Tags", type="primary"):
            if not content:
                st.error("Please enter some content first!")
                return
            
            with st.spinner("Generating titles and tags..."):
                # Generate titles
                if title_model == "OpenAI GPT-4":
                    titles = generator.generate_titles_with_openai(content, title_tone, num_titles)
                else:
                    titles = generator.generate_titles_with_t5(content, num_titles)
                
                # Extract tags
                if tag_method == "YAKE":
                    tags = generator.extract_tags_with_yake(content, max_tag_chars)
                elif tag_method == "RAKE":
                    tags = generator.extract_tags_with_rake(content, max_tag_chars)
                elif tag_method == "spaCy":
                    tags = generator.extract_tags_with_spacy(content, max_tag_chars)
                else:  # Combined
                    yake_tags = generator.extract_tags_with_yake(content, max_tag_chars)
                    rake_tags = generator.extract_tags_with_rake(content, max_tag_chars)
                    spacy_tags = generator.extract_tags_with_spacy(content, max_tag_chars)
                    tags = list(set(yake_tags + rake_tags + spacy_tags))[:20]
                
                # Generate hashtags
                hashtags = []
                if generate_hashtags:
                    hashtags = generator.generate_hashtags(content, max_hashtags)
                
                # Display results
                st.header("📊 Results")
                
                # Titles section
                st.subheader("🎯 Generated Titles")
                for i, title in enumerate(titles, 1):
                    col1, col2 = st.columns([4, 1])
                    with col1:
                        st.text_area(f"Title {i}", title, height=50, key=f"title_{i}")
                    with col2:
                        if st.button("📋 Copy", key=f"copy_title_{i}"):
                            if generator.copy_to_clipboard(title):
                                st.success("Copied!")
                
                # Tags section
                st.subheader("🏷️ Extracted Tags")
                tags_text = ", ".join(tags)
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.text_area("Tags", tags_text, height=100, key="tags")
                with col2:
                    if st.button("📋 Copy Tags"):
                        if generator.copy_to_clipboard(tags_text):
                            st.success("Copied!")
                
                # Character count for tags
                tag_char_count = len(tags_text)
                st.info(f"Tag character count: {tag_char_count}/{max_tag_chars}")
                
                # Hashtags section
                if hashtags:
                    st.subheader("📱 Generated Hashtags")
                    hashtags_text = " ".join(hashtags)
                    col1, col2 = st.columns([4, 1])
                    with col1:
                        st.text_area("Hashtags", hashtags_text, height=100, key="hashtags")
                    with col2:
                        if st.button("📋 Copy Hashtags"):
                            if generator.copy_to_clipboard(hashtags_text):
                                st.success("Copied!")
    
    with col2:
        st.header("📈 Statistics")
        
        if content:
            # Content statistics
            word_count = len(content.split())
            char_count = len(content)
            
            st.metric("Words", word_count)
            st.metric("Characters", char_count)
            
            # Show top keywords
            if content:
                doc = nlp(content)
                keywords = [token.text for token in doc if token.pos_ in ['NOUN', 'PROPN'] and not token.is_stop]
                keyword_freq = {}
                for keyword in keywords:
                    keyword_freq[keyword.lower()] = keyword_freq.get(keyword.lower(), 0) + 1
                
                top_keywords = sorted(keyword_freq.items(), key=lambda x: x[1], reverse=True)[:10]
                
                st.subheader("🔑 Top Keywords")
                for keyword, freq in top_keywords:
                    st.text(f"{keyword}: {freq}")
        
        # Instructions
        st.header("📖 Instructions")
        st.markdown("""
        1. **Enter Content**: Paste your YouTube video description, transcript, or keywords
        2. **Configure Settings**: Choose your preferred models and tone in the sidebar
        3. **Generate**: Click the generate button to create titles and tags
        4. **Copy Results**: Use the copy buttons to copy titles and tags to clipboard
        
        **Tips for Better Results**:
        - Include relevant keywords in your input
        - Use descriptive content (100+ characters recommended)
        - Try different tones for variety
        """)

if __name__ == "__main__":
    main() 