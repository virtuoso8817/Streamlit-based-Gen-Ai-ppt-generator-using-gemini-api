# 🎯 AI PowerPoint Generator

An intelligent PowerPoint presentation generator powered by Google Gemini AI and Streamlit.

## 🌟 Features

- 🤖 **AI-Powered Content**: Uses Google Gemini AI to generate presentation content
- 🖼️ **Automatic Images**: Integrates relevant images from Pexels API
- 📊 **Professional Templates**: Creates well-structured PowerPoint slides
- 🌐 **Web Interface**: Beautiful Streamlit frontend for easy use
- 💾 **Direct Download**: Generate and download presentations instantly
- 🎨 **Customizable**: Adjust number of slides, topics, and styling

## 🚀 Quick Start

### 1. Clone or Download
```bash
git clone https://github.com/virtuoso8817/Streamlit-based-Gen-Ai-ppt-generator-using-gemini-api.git
cd Streamlit-based-Gen-Ai-ppt-generator-using-gemini-api
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Get API Key
- Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
- Create a free API key
- Copy the key for use in the application

### 4. Run the Application

#### Option A: Web Interface (Recommended)
```bash
streamlit run app.py
```
Then open your browser to `http://localhost:8501`

#### Option B: Command Line
```bash
python main.py
```

## 🎮 How to Use

### Web Interface
1. **Enter API Key**: Paste your Gemini API key in the sidebar
2. **Choose Topic**: Enter your presentation topic
3. **Configure Settings**: Set number of slides and options
4. **Generate**: Click "Generate Presentation"
5. **Download**: Download your PowerPoint file

### Command Line
1. Edit `main.py` and replace the API key
2. Modify the topic and settings in the `main()` function
3. Run `python main.py`

## 📁 Project Structure

```
AGENTICPPT/
├── app.py              # Streamlit web interface
├── main.py             # Core PowerPoint generator
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── presentations/     # Generated files (auto-created)
```

## 🛠️ Configuration

### Presentation Settings
- **Topic**: Any subject you want to present about
- **Slides**: 3-15 slides (6-8 recommended)
- **Images**: Toggle automatic image inclusion
- **Debug Mode**: Enable detailed logging

### API Requirements
- **Gemini API**: For content generation
- **Pexels API**: Built-in key for images (optional)

## 🎨 Customization

### Slide Types
- **Title Slide**: Introduction with topic and subtitle
- **Content Slides**: Text-based information slides
- **Image Slides**: Visual slides with relevant images
- **Conclusion**: Summary and key takeaways

### Layout Options
The generator automatically chooses appropriate layouts based on content type.

## 🔧 Troubleshooting

### Common Issues

**"API Key Error"**
- Verify your Gemini API key is correct
- Check if the key has proper permissions
- Try regenerating the key

**"No Content Generated"**
- Make the topic more specific
- Check your internet connection
- Try a different topic

**"Images Not Loading"**
- This is optional - presentations will still generate
- Check internet connectivity
- Images are fetched from Pexels API

**"Slow Generation"**
- First-time use may be slower
- Complex topics take more time
- Consider reducing number of slides

## 📊 Example Topics

### Good Topics
- "Digital Marketing Strategies for Small Businesses"
- "Introduction to Machine Learning"
- "Sustainable Energy Solutions"
- "Indian Cultural Heritage"
- "Modern Web Development Frameworks"

### Avoid
- Very broad topics ("Everything about science")
- Single words ("Business")
- Personal information
- Controversial subjects

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests!

## 📄 License

This project is open source. Feel free to use and modify as needed.

## 👨‍💻 Creator

**Om Aditya**
- Built with ❤️ using Python, Streamlit, and Google Gemini AI

## 🔗 Links

- [Google AI Studio](https://makersuite.google.com/app/apikey) - Get your API key
- [Streamlit Documentation](https://docs.streamlit.io/) - Learn about Streamlit
- [Python-PPTX Documentation](https://python-pptx.readthedocs.io/) - PowerPoint library docs

---

*Made with ❤️ by Om Aditya | Powered by Google Gemini AI & Streamlit*
