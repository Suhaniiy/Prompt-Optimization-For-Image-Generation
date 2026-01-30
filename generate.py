import base64
from pathlib import Path
from openai import OpenAI

client = OpenAI()

def generate_image(image_path: str, prompt: str, out_path: str, model: str = "gpt-image-1") -> dict:
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(image_path, "rb") as f:
        result = client.images.edit(
            model=model,
            image=[f],
            prompt=prompt,
            size="1024x1024"
        )
    
    img_b64 = result.data[0].b64_json
    Path(out_path).write_bytes(base64.b64decode(img_b64))
    
    return {
        "output_path": out_path,
        "prompt": prompt,
        "prompt_chars": len(prompt),
        "prompt_tokens_est": len(prompt) // 4
    }
