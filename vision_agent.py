import os
import base64
from dotenv import load_dotenv
from openai import OpenAI

# 1. SETUP
load_dotenv()
client = OpenAI()

if not os.getenv("OPENAI_API_KEY"):
    print("Error: API Key missing.")
    exit()

# 2. IMAGE PROCESSING (The Technical Part)
# APIs cannot "see" files. We must convert the image into a text string (Base64).
def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

image_path = "product.jpg"

try:
    base64_image = encode_image(image_path)
except FileNotFoundError:
    print(f"Error: Could not find {image_path}. Please add an image to the folder.")
    exit()

# 3. THE PROMPT (Multi-Modal)
print("Analyzing image and generating marketing assets...")

response = client.chat.completions.create(
    model="gpt-4o", # GPT-4o is the best model for Vision
    messages=[
        {
            "role": "system",
            "content": """
            You are a Senior Social Media Manager for a high-end lifestyle brand.
            Your tone is energetic, professional, and persuasive.
            
            TASK:
            Look at the provided product image and generate the following JSON structure:
            1. "instagram_caption": A catchy caption with emojis.
            2. "linkedin_post": A professional post focusing on business value.
            3. "seo_keywords": A list of 5 high-traffic keywords for this item.
            4. "visual_analysis": Describe the lighting and composition of the photo.
            """
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Here is our new product launch. Create the assets."},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}"
                    },
                },
            ],
        }
    ],
    max_tokens=500,
)

# 4. OUTPUT
print("\n--- MARKETING AGENT OUTPUT ---")
print(response.choices[0].message.content)