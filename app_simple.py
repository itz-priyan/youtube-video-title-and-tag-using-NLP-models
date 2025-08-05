import streamlit as st
import openai
import os
from dotenv import load_dotenv
import pyperclip
import re
import json
import random

# Load environment variables
load_dotenv()

class SimpleYouTubeTitleTagGenerator:
    def __init__(self):
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.setup_templates()
    
    def setup_templates(self):
        """Setup templates for title generation and tag extraction"""
        self.title_templates = {
            "engaging": [
                "How to {topic} - Complete Guide",
                "{topic} Tutorial: Step-by-Step Guide",
                "Master {topic} in 10 Minutes",
                "The Ultimate {topic} Guide",
                "{topic} Tips and Tricks You Need to Know"
            ],
            "clickbait": [
                "You Won't Believe This {topic} Trick!",
                "The {topic} Secret Nobody Tells You",
                "This {topic} Method Will Change Everything",
                "Stop Doing {topic} Wrong - Try This Instead",
                "The {topic} Hack That Actually Works"
            ],
            "educational": [
                "Understanding {topic}: A Complete Overview",
                "{topic} Explained: Everything You Need to Know",
                "Learn {topic}: From Basics to Advanced",
                "The Science Behind {topic}",
                "{topic} Fundamentals: A Deep Dive"
            ],
            "professional": [
                "{topic}: Professional Best Practices",
                "Advanced {topic} Techniques for Professionals",
                "{topic} Implementation Guide",
                "Enterprise {topic} Solutions",
                "{topic}: Industry Standards and Methods"
            ],
            "casual": [
                "Let's Talk About {topic}",
                "My Experience with {topic}",
                "Quick {topic} Tips for Beginners",
                "What I Learned About {topic}",
                "Fun Facts About {topic}"
            ]
        }
        
        self.power_words = [
            "amazing", "incredible", "ultimate", "complete", "essential", 
            "powerful", "effective", "proven", "expert", "master",
            "revolutionary", "breakthrough", "game-changing", "mind-blowing",
            "simple", "easy", "quick", "fast", "instant", "immediate"
        ]
    
    def validate_input(self, text):
        """Validate input text"""
        if len(text.strip()) < 10:
            return False, "Input must be at least 10 characters long."
        if len(text) > 500:
            return False, "Input must be less than 500 characters."
        return True, "Input is valid."
    
    def extract_keywords_simple(self, text):
        """Extract keywords using simple text analysis"""
        # Convert to lowercase and remove punctuation
        text = re.sub(r'[^\w\s]', '', text.lower())
        
        # Split into words
        words = text.split()
        
        # Remove common stop words
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those',
            'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her',
            'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their'
        }
        
        # Filter out stop words and short words
        keywords = [word for word in words if word not in stop_words and len(word) > 2]
        
        # Count frequency
        keyword_freq = {}
        for keyword in keywords:
            keyword_freq[keyword] = keyword_freq.get(keyword, 0) + 1
        
        # Return top keywords
        sorted_keywords = sorted(keyword_freq.items(), key=lambda x: x[1], reverse=True)
        return [keyword for keyword, freq in sorted_keywords[:15]]
    
    def generate_titles_with_openai(self, content, tone="engaging", num_titles=3):
        """Generate YouTube titles using OpenAI GPT-4"""
        if not self.openai_api_key:
            return self.generate_titles_simple(content, tone, num_titles)
        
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
            return self.generate_titles_simple(content, tone, num_titles)
    
    def generate_titles_simple(self, content, tone="engaging", num_titles=3):
        """Generate titles using template-based approach"""
        keywords = self.extract_keywords_simple(content)
        if not keywords:
            return ["YouTube Title Generator - Create Amazing Titles"]
        
        # Get main topic (most frequent keyword)
        main_topic = keywords[0]
        
        # Get templates for the selected tone
        templates = self.title_templates.get(tone, self.title_templates["engaging"])
        
        titles = []
        for i in range(num_titles):
            if i < len(templates):
                title = templates[i].format(topic=main_topic.title())
            else:
                # Create variations
                power_word = random.choice(self.power_words)
                title = f"{power_word.title()} {main_topic.title()} Guide"
            
            titles.append(title)
        
        return titles[:num_titles]
    
    def extract_tags_simple(self, text, max_chars=500):
        """Extract tags using simple keyword extraction"""
        keywords = self.extract_keywords_simple(text)
        
        tags = []
        char_count = 0
        
        for keyword in keywords:
            if char_count + len(keyword) + 1 <= max_chars:
                tags.append(keyword)
                char_count += len(keyword) + 1  # +1 for comma
        
        return tags[:20]  # Limit to 20 tags
    
    def generate_hashtags_simple(self, content, max_hashtags=10):
        """Generate hashtags based on content"""
        keywords = self.extract_keywords_simple(content)
        
        hashtags = []
        for keyword in keywords[:max_hashtags]:
            clean_hashtag = re.sub(r'[^\w]', '', keyword)
            if len(clean_hashtag) > 2:
                hashtags.append(f"#{clean_hashtag}")
        
        return hashtags
    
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
    generator = SimpleYouTubeTitleTagGenerator()
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Title generation options
        st.subheader("Title Generation")
        title_model = st.selectbox(
            "Title Generation Model",
            ["OpenAI GPT-4", "Simple Template"],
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
                    titles = generator.generate_titles_simple(content, title_tone, num_titles)
                
                # Extract tags
                tags = generator.extract_tags_simple(content, max_tag_chars)
                
                # Generate hashtags
                hashtags = []
                if generate_hashtags:
                    hashtags = generator.generate_hashtags_simple(content, max_hashtags)
                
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
                keywords = generator.extract_keywords_simple(content)
                keyword_freq = {}
                for keyword in keywords:
                    keyword_freq[keyword] = keyword_freq.get(keyword, 0) + 1
                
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