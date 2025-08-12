import json
import os
import requests
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import google.generativeai as genai
import traceback

class PPTGenerator:
    def __init__(self, api_key=None):
        self.api_key = api_key
        if not self.api_key:
            raise ValueError("API key is required")

        try:
            # Configure the API with your key
            genai.configure(api_key=self.api_key)
            
            # Use the most reliable model
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            print("✅ Gemini API configured successfully")
            
            # Test the connection with a simple prompt
            print("🔍 Testing API connection...")
            test_response = self.model.generate_content("Say hello")
            print(f"✅ API test successful: {test_response.text[:50]}...")
            
        except Exception as e:
            print(f"❌ Failed to initialize Gemini API: {str(e)}")
            print(f"Full error: {traceback.format_exc()}")
            raise

        self.presentation = Presentation()

    def generate_content_outline(self, topic, num_slides=5):
        """Generate content outline using Gemini with detailed debugging"""
        
        # Simplified prompt that's more likely to work
        prompt = f"""Create a presentation outline for "{topic}" with {num_slides} slides.

Return ONLY a JSON array like this example:
[
  {{"title": "Introduction to {topic}", "content": "Overview and key points", "slide_type": "title"}},
  {{"title": "Main Point 1", "content": "First important concept", "slide_type": "content"}},
  {{"title": "Main Point 2", "content": "Second important concept", "slide_type": "content"}},
  {{"title": "Visual Example", "content": "Supporting example", "slide_type": "image"}},
  {{"title": "Conclusion", "content": "Summary and takeaways", "slide_type": "conclusion"}}
]

Make it exactly {num_slides} slides. Return only the JSON array, nothing else."""
        
        print(f"🤖 Generating outline for: {topic}")
        print(f"📝 Prompt length: {len(prompt)} characters")
        
        try:
            # Try with basic generation first
            print("🔄 Sending request to Gemini...")
            response = self.model.generate_content(prompt)
            
            print(f"✅ Got response from API")
            print(f"📊 Response type: {type(response)}")
            
            if not response or not response.text:
                print("❌ Empty response from API")
                return None
            
            content = response.text.strip()
            print(f"📝 Raw response length: {len(content)} characters")
            print(f"📄 First 200 chars: {content[:200]}...")
            print(f"📄 Last 200 chars: ...{content[-200:]}")
            
            # Clean the response more aggressively
            original_content = content
            
            # Remove markdown code blocks
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
                print("🧹 Removed ```json blocks")
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
                print("🧹 Removed ``` blocks")
            
            # Remove any text before the first [
            if '[' in content:
                content = content[content.find('['):]
                print("🧹 Trimmed to start with [")
            
            # Remove any text after the last ]
            if ']' in content:
                content = content[:content.rfind(']') + 1]
                print("🧹 Trimmed to end with ]")
            
            print(f"🧹 Cleaned content: {content[:100]}...{content[-100:]}")
            
            # Validate JSON structure
            if not content.startswith('[') or not content.endswith(']'):
                print(f"❌ Not a valid JSON array format")
                print(f"Starts with: '{content[:10]}'")
                print(f"Ends with: '{content[-10:]}'")
                
                # Try to fix common issues
                if not content.startswith('['):
                    content = '[' + content
                if not content.endswith(']'):
                    content = content + ']'
                print(f"🔧 Attempted fix: {content[:50]}...{content[-50:]}")

            try:
                outline = json.loads(content)
                print(f"✅ Successfully parsed JSON with {len(outline)} slides")
                
                # Validate the structure
                for i, slide in enumerate(outline):
                    if not isinstance(slide, dict):
                        print(f"❌ Slide {i} is not a dictionary: {slide}")
                        return None
                    
                    required_fields = ['title', 'content', 'slide_type']
                    for field in required_fields:
                        if field not in slide:
                            print(f"❌ Slide {i} missing field: {field}")
                            return None
                
                print("✅ All slides have required fields")
                return outline
                
            except json.JSONDecodeError as e:
                print(f"❌ JSON parsing error: {e}")
                print(f"Error at position: {e.pos if hasattr(e, 'pos') else 'unknown'}")
                print(f"Problematic content around error:")
                
                # Show content around the error
                if hasattr(e, 'pos') and e.pos:
                    start = max(0, e.pos - 50)
                    end = min(len(content), e.pos + 50)
                    print(f"'{content[start:end]}'")
                
                # Try to create a fallback outline
                print("🔧 Attempting to create fallback outline...")
                return self.create_fallback_outline(topic, num_slides)

        except Exception as e:
            print(f"❌ Error in generate_content_outline: {e}")
            print(f"Error type: {type(e).__name__}")
            print(f"Full traceback:\n{traceback.format_exc()}")
            
            # Check for common API errors
            error_str = str(e).lower()
            if "api key" in error_str:
                print("💡 This looks like an API key issue")
            elif "quota" in error_str or "limit" in error_str:
                print("💡 This looks like a quota/rate limit issue")
            elif "permission" in error_str:
                print("💡 This looks like a permissions issue")
            elif "network" in error_str or "connection" in error_str:
                print("💡 This looks like a network connectivity issue")
            
            return None

    def create_fallback_outline(self, topic, num_slides):
        """Create a basic fallback outline if API fails"""
        print("🔧 Creating fallback outline...")
        
        fallback = [
            {"title": f"Introduction to {topic}", "content": f"Overview of {topic} and its importance", "slide_type": "title"},
        ]
        
        # Add content slides
        for i in range(2, num_slides):
            fallback.append({
                "title": f"Key Point {i-1}",
                "content": f"Important aspect of {topic} - point {i-1}",
                "slide_type": "image" if i == num_slides//2 else "content"
            })
        
        # Add conclusion
        if num_slides > 1:
            fallback.append({
                "title": "Conclusion",
                "content": f"Summary of key points about {topic}",
                "slide_type": "conclusion"
            })
        
        return fallback[:num_slides]

    def test_api_simple(self):
        """Test the API with very simple requests"""
        try:
            print("🧪 Testing with simple prompt...")
            response = self.model.generate_content("What is AI?")
            print(f"✅ Simple test successful: {response.text[:100]}...")
            return True
        except Exception as e:
            print(f"❌ Simple test failed: {e}")
            return False

    def generate_image_description(self, slide_content):
        """Generate image description for slide content"""
        prompt = f"Describe an image for: {slide_content[:100]}. Maximum 5 words."

        try:
            response = self.model.generate_content(prompt)
            content = response.text.strip()
            return content if content else "professional presentation"
        except Exception as e:
            print(f"❌ Error generating image description: {e}")
            return "professional presentation"

    def download_image(self, query, save_path="temp_image.jpg"):
        """Download image from Pexels API"""
        try:
            url = "https://api.pexels.com/v1/search"
            headers = {
                "Authorization": "vJ0GLSmXQBLXmmIAdlURSvXhjKS0nGsGfaidiBWRZeK2XMGa8p6olrv1"
            }

            params = {
                "query": query,
                "per_page": 1,
                "orientation": "landscape"
            }

            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()

            if not data.get('photos'):
                return None

            image_url = data['photos'][0]['src']['original']
            image_response = requests.get(image_url)
            image_response.raise_for_status()

            with open(save_path, 'wb') as f:
                f.write(image_response.content)

            return save_path

        except Exception as e:
            print(f"❌ Error downloading image: {e}")
            return None

    def create_title_slide(self, title, subtitle=""):
        """Create title slide"""
        slide_layout = self.presentation.slide_layouts[0]
        slide = self.presentation.slides.add_slide(slide_layout)
        
        title_shape = slide.shapes.title
        title_shape.text = title
        title_shape.text_frame.paragraphs[0].font.size = Pt(44)
        title_shape.text_frame.paragraphs[0].font.bold = True

        if subtitle:
            subtitle_shape = slide.placeholders[1]
            subtitle_shape.text = subtitle
            subtitle_shape.text_frame.paragraphs[0].font.size = Pt(24)

    def create_content_slide(self, title, content, include_image=False):
        """Create content slide"""
        slide_layout = self.presentation.slide_layouts[1]
        slide = self.presentation.slides.add_slide(slide_layout)

        title_shape = slide.shapes.title
        title_shape.text = title

        content_shape = slide.placeholders[1]
        content_shape.text = content

        if include_image:
            try:
                image_desc = self.generate_image_description(content)
                image_path = self.download_image(image_desc)
                if image_path and os.path.exists(image_path):
                    slide.shapes.add_picture(image_path, Inches(7), Inches(3), height=Inches(3))
                    os.remove(image_path)
            except Exception as e:
                print(f"❌ Error adding image: {e}")

        return slide

    def create_image_slide(self, title, image_query):
        """Create image slide"""
        slide_layout = self.presentation.slide_layouts[6]  # Blank layout
        slide = self.presentation.slides.add_slide(slide_layout)

        title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(1))
        title_frame = title_box.text_frame
        title_frame.text = title

        try:
            image_path = self.download_image(image_query)
            if image_path and os.path.exists(image_path):
                slide.shapes.add_picture(image_path, Inches(2), Inches(2), width=Inches(6))
                os.remove(image_path)
        except Exception as e:
            print(f"❌ Error adding image: {e}")

        return slide

    def generate_presentation(self, topic, num_slides=5, output_file="presentation.pptx"):
        """Generate complete presentation with debugging"""
        print(f"🎯 Starting presentation generation")
        print(f"📋 Topic: {topic}")
        print(f"📊 Slides: {num_slides}")
        
        # Test API first
        if not self.test_api_simple():
            print("❌ API test failed, cannot continue")
            return None
        
        content_outline = self.generate_content_outline(topic, num_slides)

        if content_outline is None:
            print("❌ Failed to generate content outline - trying one more time...")
            # Try once more with a simpler prompt
            try:
                simple_response = self.model.generate_content(f"Create 3 slide titles about {topic}")
                print(f"Simple response: {simple_response.text}")
            except Exception as e:
                print(f"Even simple prompt failed: {e}")
            return None

        print(f"✅ Got outline with {len(content_outline)} slides")
        
        for i, slide_data in enumerate(content_outline):
            title = slide_data.get("title", f"Slide {i+1}")
            content = slide_data.get("content", "")
            slide_type = slide_data.get("slide_type", "content")

            print(f"📄 Creating slide {i+1}: {title}")

            try:
                if i == 0 or slide_type == "title":
                    self.create_title_slide(title, "Created by Om Aditya")
                elif slide_type == "image":
                    img_query = self.generate_image_description(content)
                    self.create_image_slide(title, img_query)
                else:
                    include_image = (i % 3 == 0)
                    self.create_content_slide(title, content, include_image)

            except Exception as e:
                print(f"❌ Error creating slide {i+1}: {e}")
                continue

        try:
            self.presentation.save(output_file)
            print(f"✅ Presentation saved to {output_file}")
            return output_file
        except Exception as e:
            print(f"❌ Error saving presentation: {e}")
            return None

# Usage with detailed debugging
def main():
    print("🚀 Starting PPT Generator with Debug Mode...")
    
    # You need to set your actual API key here
    API_KEY = "AIzaSyCshvoF_8u5pu5u0JfR9SYtb0CohL-PSNY"  # Replace this!
    
    if API_KEY == "YOUR_ACTUAL_API_KEY_HERE":
        print("❌ CRITICAL: You must set your actual Gemini API key!")
        print("📝 Get it from: https://makersuite.google.com/app/apikey")
        print("🔧 Replace 'YOUR_ACTUAL_API_KEY_HERE' with your real key")
        return
    
    try:
        generator = PPTGenerator(api_key=API_KEY)
        
        topic = "Indian Tourism"
        num_slides = 6
        
        output_file = generator.generate_presentation(
            topic=topic, 
            num_slides=num_slides, 
            output_file="Indian_tourism.pptx"
        )
        
        if output_file:
            print(f"🎉 Success! Created: {output_file}")
        else:
            print("❌ Failed to create presentation")
            
    except Exception as e:
        print(f"❌ Critical error: {e}")
        print(f"Full traceback:\n{traceback.format_exc()}")

# Function to create a generator instance (for Streamlit)
def create_generator(api_key):
    """Create a PPTGenerator instance with the given API key"""
    return PPTGenerator(api_key=api_key)

if __name__ == "__main__":
    main()