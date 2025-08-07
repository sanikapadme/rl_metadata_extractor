from PIL import Image
import requests
import io
from transformers import BlipProcessor, BlipForConditionalGeneration
from transformers import pipeline
import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Hugging Face pipelines
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
sentiment_pipeline = pipeline("sentiment-analysis")

# Predefined tag categories
LABELS = [
    "AI", "Python", "Beginner Guide", "Tutorial", "Art",
    "Interview", "Video", "Blog", "Positive", "Negative", "Neutral"
]

# Load BLIP image captioning model
image_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
image_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")


def extract_metadata(text_or_path, format="text"):
    text = None  # Declare text upfront

    if format == "image":
        try:
            if text_or_path.startswith("http"):
                headers = {
                    "User-Agent": "Mozilla/5.0 (compatible; RLMetadataBot/1.0)"
                }
                response = requests.get(text_or_path, headers=headers)
                response.raise_for_status()
                raw_image = Image.open(io.BytesIO(response.content)).convert("RGB")
            else:
                raw_image = Image.open(text_or_path).convert("RGB")

            # Generate caption using BLIP
            inputs = image_processor(raw_image, return_tensors="pt")
            out = image_model.generate(**inputs)
            caption = image_processor.decode(out[0], skip_special_tokens=True)
            text = caption

        except Exception as e:
            return {"error": f"Metadata extraction failed: {str(e)}"}

    else:
        text = text_or_path

    if not text:
        return {"error": "Metadata extraction failed: No text to analyze."}

    # NLP + tagging
    doc = nlp(text)
    word_count = len(text.split())
    length = "short" if word_count < 100 else "medium" if word_count < 300 else "long"
    language = "English"
    entities = [ent.text for ent in doc.ents]

    tag_result = classifier(text, LABELS, multi_label=True)
    tags = tag_result["labels"][:3]
    confidence_scores = dict(zip(tag_result["labels"], tag_result["scores"]))
    sentiment_result = sentiment_pipeline(text)[0]
    sentiment = sentiment_result["label"]

    return {
        "tags": tags,
        "confidence": confidence_scores,
        "sentiment": sentiment,
        "length": length,
        "language": language,
        "entities": entities,
        "format": format,
        "generated_text": text if format == "image" else None
    }


if __name__ == "__main__":
    sample = "Learn Python and AI with this simple tutorial."
    result = extract_metadata(sample)
    print(result)
