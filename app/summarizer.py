
def summarize_content(text):
    words = text.split()
    return " ".join(words[:60]) + "..." if len(words) > 60 else text
