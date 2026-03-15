import os
from dotenv import load_dotenv
from explainer import setup, get_slides, answer_doubt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env file.")
    exit(1)

setup(api_key)

def show_slides(text):
    slides = [s.strip() for s in text.strip().split("\n\n") if s.strip()]
    for i, slide in enumerate(slides):
        print("\n" + "-" * 45)
        print(slide)
        if i < len(slides) - 1:
            input("\n[Press Enter for next slide...]")
        else:
            input("\n[Press Enter to finish slides...]")

def main():
    print("AI Topic Explainer")
    print("==================")
    topic = input("What do you want to learn about? ").strip()

    print("\nGenerating slides...\n")
    slides = get_slides(topic)
    if "Error:" in slides:
        print(slides)
        return
    show_slides(slides)

    print("\n" + "-" * 45)
    print("Done! You can ask doubts now.\n")

    while True:
        doubt = input("Your doubt (or 'q' to quit): ").strip()
        if doubt.lower() == 'q':
            break
        print("\n" + answer_doubt(topic, slides, doubt) + "\n")

if __name__ == "__main__":
    main()