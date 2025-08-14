import requests

import os
from pathlib import Path
from openai import OpenAI
import requests

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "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"))

def get_book_cover_path(title: str, style: str = "vibrant illustration") -> str:
    folder = Path("generated_covers")
    folder.mkdir(exist_ok=True)
    filename = f"{title.replace(' ', '_')}_{style.replace(' ', '_')}.png"
    save_path = folder / filename

    if save_path.exists() and save_path.stat().st_size > 1000:
        return str(save_path)

    prompt = f"Book cover for the novel '{title}' in {style} style"
    response = client.images.generate(
        model="dall-e-2",
        prompt=prompt,
        n=1,
        size="512x512"
    )
    image_url = response.data[0].url
    r = requests.get(image_url, stream=True)
    with open(save_path, "wb") as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)
    return str(save_path)
