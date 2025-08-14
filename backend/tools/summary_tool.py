import os
import json

def get_summary_by_title(title: str) -> str:
    try:
        # Construim calea absolută către fișierul book_summaries.json
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, "..", "data", "book_summaries.json")

        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if title in data and "full" in data[title]:
            return data[title]["full"]
        else:
            return f"Nu există un rezumat detaliat pentru titlul: {title}"

    except Exception as e:
        return f"Eroare la citirea rezumatului: {str(e)}"
