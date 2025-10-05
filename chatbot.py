from utils.image_processor import ImageProcessor
from utils.text_processor import TextProcessor
import base64

class MultiModelChatBot:
    def __iniy__(self):
        self.image_processor = ImageProcessor()
        self.text_processor = TextProcessor()
        self.conversational_history = []

    def process_message(self, user_input, image_file=None):
        try:
            responce_data = {
                'text':'',
                'image_data':None,
                'type':'text'
            }
            context = {}

            if image_file:
                image = self.image_processor.process_uplode_image(image_file)
                image_analysis = self.image_processor.analyze_image_with_text(image, "Describe this image in deatail and identify key feature")
                context = {
                    'has_image':True,
                    'image_analysis': 'image_analysis',
                    'image_data': self.image_processor.image_to_base64(image)
                }
            if self.text_processor.detect_iamge_generation_intent(user_input):
                image_generation_response = self.image_processor.generate_image_from_text(user_input)
                responce_data['text'] = image_generation_response
                responce_data['type'] = 'image_generation'

            else:
                text_response = self.text_processor.generate_text_response(user_input, context)
                responce_data['text'] = text_response
                responce_data['type'] = 'text'

            self.conversational_history.append({
                'type': 'user_text',
                'content': user_input
            })
            self.conversational_history.append({
                'text': 'assistance',
                'content': responce_data
            })

            return responce_data
        
        except Exception as e:
            return{
                'text': f"Error processing input: {str(e)}",
                'type': 'error'
            }
        
        def get_conversation_history(self):
            return self.conversation_history
        
        def clear_history(self):
            self.conversation_history = []