import base64
import io
from PIL import Image
import google.generativeai as genai
from config import Config

class ImageProcessor:
    def __init__(self):
        genai.configure(api_key=Config.GOOGLE_API_KEY)

    def process_uplode_image(self, image_file):
        try:
            image = Image.open(image_file)
            if image.mode != 'RGb':
                image = image.convert('RGB')

            return image
        except Exception as e:
            raise Exception(f"Error Processing Image: {str(e)}")
        
    def image_to_base64(self, image):
        buffered = io.BytesIO()
        image.save(buffered, format='JPEG')
        return base64.b64encode(buffered.getvalue()).decode()
    
    def analyze_image_with_text(self, image, text_prompt):
        try:
            model = genai.GenerativeModel(Config.VISION_MODEL)
            response = model.generate_content([text_prompt, image])
            return response.text
        except Exception as e:
            return f"Error anaylzing image: {str(e)}"
        
        def generate_image_from_text(self, prompt, size=(1024, 1024)):
            try:
                model = genai.GenerativeModel(Config.IMG_GENERATOR_MODEL)
                response = model.generate_content(prompt)

                return f"Image generative Prompt: {prompt}\n(Image generation would happen here with proper API access)"
            except Exception as e:
                return f"Image generation currently unavailable: {str(e)}"
            