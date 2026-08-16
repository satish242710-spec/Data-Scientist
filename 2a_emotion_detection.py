# 2a_emotion_detection.py

# Import Watson NLP libraries
from watson_nlp import EmotionPredictor

def detect_emotion(text):
    """
    Application function for emotion detection using Watson NLP.
    Replace the model loading and prediction code below
    with the exact implementation from your emotion_detection.py file.
    """
    
    # Load your Watson NLP emotion model
    # Example (replace with your actual code):
    # model = EmotionPredictor.load("emotion_model")
    
    # Run prediction
    # result = model.predict(text)
    
    # Return the detected emotion(s)
    # return result

# Example usage
if __name__ == "__main__":
    sample_text = "I am feeling very happy today!"
    output = detect_emotion(sample_text)
    print("Emotion detection result:", output)
