import os
from dotenv import load_dotenv

load_dotenv()

class Config():
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
    MAX_FILE_SIZE = 16 * 1024 * 1024
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

    TEXT_MODEL = 'models/text-bison-001'
    VISION_MODEL = 'models/gemini-pro-vision'
    IMG_GENERATOR_MODEL = 'models/imagen-001'
    