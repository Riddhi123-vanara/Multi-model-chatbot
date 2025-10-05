import google.generativeai as genai
from config import Config

class TextProcessor:
    def __init__(self):
        genai.congigure(api_key=Config.GOOGLE_API_KEY)

    def generate_text_response(self, prompt, context=None):
        try:
            model = genai.GenerativeModel(Config.TEXT_MODEL)
            full_prompt = self._build_prompt(prompt, context)
            response = model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"Error Generating text response: {str(e)}"
        
        def _build_prompt(self, prompt, context):
            if context and context.get('has.image'):
                base_prompt = f"""
                Based on the image analysis and user query , provide a comprehensive reponse. 

                Image Analysis: {context.get('image_analysis', "")}
                 User Query: {prompt}
                Please provide a helpful response taht intergrates bith the visual information and the user's question
                """
                return base_prompt
            else:
                return prompt
            
        def detect_image_generation_intent(self, text):
            image_keyword = ['generate image', 'create picture', 'make an image', 'draw me', 'show me an image of', 'visualize']
            return any(keyword in text.lower() for keyword in image_keywords)