"""Configuration Settings"""
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Settings:
    def __init__(self, vision_api, text_api, api_key, vision_model, text_model):
        self.vision_api_base = vision_api
        self.text_api_base = text_api
        self.api_key = api_key
        self.vision_model = vision_model
        self.text_model = text_model
        self.kr1_target = 2.0  # seconds
        self.kr2_target = 3    # skills
        self.ocr_dpi = 200
        self.temperature = 0.1
        self.timeout = 300
        self.max_context_length = 6000
