import os
import json
import base64
from pathlib import Path
from openai import OpenAI

client = OpenAI()

ATTR_PROMPT = """Extract pet attributes from this image. Return JSON only:
{"species": str, "coat_colors": str, "eye_color": str, "markings": str or null}"""

def extract_attributes(image_path: str) -> dict:
    b64 = base64.b64encode(Path(image_path).read_bytes()).decode()
    
    resp = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": ATTR_PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
            ]
        }],
        max_tokens=150
    )
    
    text = resp.choices[0].message.content.strip()
    try:
        return json.loads(text)
    except:
        import re
        m = re.search(r'\{.*\}', text, re.DOTALL)
        return json.loads(m.group()) if m else {}
