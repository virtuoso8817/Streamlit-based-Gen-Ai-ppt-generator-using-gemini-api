import streamlit as st
import os
import tempfile
from main import PPTGenerator
import traceback

# Page configuration
st.set_page_config(
    page_title="AI PowerPoint Generator",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton > button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 0.5rem 1rem;
        font-size: 1.1rem;
        font-weight: bold;
    }
    .stButton > button:hover {
        background-color: #0d5aa7;
    }
    .success-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🎯 AI PowerPoint Generator</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # API Key input
        api_key = st.text_input(
            "🔑 Gemini API Key",
            type="password",
            help="Enter your Google Gemini API key. Get it from: https://makersuite.google.com/app/apikey",
            placeholder="AIzaSy..."
        )
        
        st.markdown("---")
        
        # Presentation settings
        st.header("📊 Presentation Settings")
        
        topic = st.text_input(
            "📝 Presentation Topic",
            placeholder="e.g., Indian Tourism, AI in Healthcare, etc.",
            help="Enter the main topic for your presentation"
        )
        
        num_slides = st.slider(
            "📄 Number of Slides",
            min_value=3,
            max_value=15,
            value=6,
            help="Choose how many slides you want in your presentation"
        )
        
        output_filename = st.text_input(
            "💾 Output Filename",
            value="presentation.pptx",
            help="Name for your PowerPoint file (must end with .pptx)"
        )
        
        # Ensure filename ends with .pptx
        if not output_filename.endswith('.pptx'):
            output_filename += '.pptx'
        
        st.markdown("---")
        
        # Advanced options
        with st.expander("🔧 Advanced Options"):
            include_images = st.checkbox("🖼️ Include Images", value=True, help="Add relevant images to slides")
            debug_mode = st.checkbox("🐛 Debug Mode", value=False, help="Show detailed logs during generation")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🚀 Generate Your Presentation")
        
        # Validation
        if not api_key:
            st.markdown('<div class="error-box">⚠️ Please enter your Gemini API key in the sidebar to continue.</div>', unsafe_allow_html=True)
            st.info("📝 Get your free API key from: https://makersuite.google.com/app/apikey")
            return
        
        if not topic:
            st.markdown('<div class="info-box">💡 Please enter a presentation topic in the sidebar to get started.</div>', unsafe_allow_html=True)
            return
        
        # Preview section
        st.subheader("📋 Presentation Preview")
        st.write(f"**Topic:** {topic}")
        st.write(f"**Number of Slides:** {num_slides}")
        st.write(f"**Include Images:** {'Yes' if include_images else 'No'}")
        st.write(f"**Output File:** {output_filename}")
        
        # Generate button
        if st.button("🎯 Generate Presentation", key="generate_btn"):
            generate_presentation(api_key, topic, num_slides, output_filename, include_images, debug_mode)
    
    with col2:
        st.header("ℹ️ Information")
        
        st.markdown("""
        ### How it works:
        
        1. **🔑 API Setup**: Enter your Gemini API key
        2. **📝 Topic**: Specify your presentation topic
        3. **⚙️ Configure**: Set number of slides and options
        4. **🎯 Generate**: Click to create your presentation
        5. **💾 Download**: Get your PowerPoint file
        
        ### Features:
        - 🤖 AI-generated content using Google Gemini
        - 🖼️ Automatic image integration from Pexels
        - 📊 Professional slide layouts
        - 🎨 Customizable presentation structure
        - 💾 Direct PowerPoint file download
        
        ### Tips:
        - Be specific with your topic for better results
        - 6-8 slides work well for most presentations
        - Images enhance visual appeal
        """)

def generate_presentation(api_key, topic, num_slides, output_filename, include_images, debug_mode):
    """Generate the PowerPoint presentation"""
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        status_text.text("🔧 Initializing AI generator...")
        progress_bar.progress(10)
        
        # Initialize generator
        generator = PPTGenerator(api_key=api_key)
        
        status_text.text("🤖 Generating content outline...")
        progress_bar.progress(30)
        
        # Generate presentation
        output_file = generator.generate_presentation(
            topic=topic,
            num_slides=num_slides,
            output_file=output_filename
        )
        
        progress_bar.progress(100)
        
        if output_file and os.path.exists(output_file):
            status_text.text("✅ Presentation generated successfully!")
            
            # Success message
            st.markdown('<div class="success-box">🎉 Your presentation has been generated successfully!</div>', unsafe_allow_html=True)
            
            # File download
            with open(output_file, "rb") as file:
                st.download_button(
                    label="📥 Download PowerPoint",
                    data=file.read(),
                    file_name=output_filename,
                    mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                    key="download_btn"
                )
            
            # File info
            file_size = os.path.getsize(output_file) / 1024  # KB
            st.info(f"📊 File size: {file_size:.1f} KB | 📄 Slides: {num_slides}")
            
            # Clean up
            try:
                os.remove(output_file)
            except:
                pass
                
        else:
            status_text.text("❌ Failed to generate presentation")
            st.markdown('<div class="error-box">❌ Failed to generate presentation. Please check your API key and try again.</div>', unsafe_allow_html=True)
            
    except Exception as e:
        status_text.text("❌ Error occurred")
        st.markdown(f'<div class="error-box">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        
        if debug_mode:
            st.error("Debug Information:")
            st.code(traceback.format_exc())

# Additional pages in sidebar
def show_about():
    st.header("ℹ️ About")
    st.markdown("""
    ### AI PowerPoint Generator
    
    This application uses Google's Gemini AI to automatically generate professional PowerPoint presentations on any topic.
    
    **Creator:** Om Aditya
    
    **Technologies Used:**
    - 🤖 Google Gemini AI for content generation
    - 🐍 Python with python-pptx for PowerPoint creation
    - 🖼️ Pexels API for image integration
    - 🌟 Streamlit for the web interface
    
    **Version:** 1.0.0
    """)

def show_help():
    st.header("❓ Help & FAQ")
    
    with st.expander("🔑 How do I get a Gemini API key?"):
        st.markdown("""
        1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
        2. Sign in with your Google account
        3. Click "Create API Key"
        4. Copy the generated key
        5. Paste it in the sidebar of this app
        """)
    
    with st.expander("📊 What makes a good presentation topic?"):
        st.markdown("""
        - Be specific: "AI in Healthcare" vs "AI"
        - Include context: "Digital Marketing for Small Businesses"
        - Avoid too broad topics: "Everything about Science"
        - Consider your audience level
        """)
    
    with st.expander("🖼️ How are images selected?"):
        st.markdown("""
        - AI analyzes your slide content
        - Generates relevant search queries
        - Fetches professional images from Pexels
        - Automatically resizes and positions them
        """)
    
    with st.expander("⚡ Troubleshooting"):
        st.markdown("""
        **Common Issues:**
        - Invalid API Key: Check if your Gemini API key is correct
        - No content generated: Try a more specific topic
        - Slow generation: This is normal for first-time use
        - Images not loading: Check your internet connection
        """)

# Navigation
page = st.sidebar.selectbox("📱 Navigation", ["🏠 Generator", "ℹ️ About", "❓ Help"])

if page == "🏠 Generator":
    main()
elif page == "ℹ️ About":
    show_about()
elif page == "❓ Help":
    show_help()

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 1rem;'>
        Made with ❤️ by Om Aditya | Powered by Google Gemini AI & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
