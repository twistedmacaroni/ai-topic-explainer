# AI Topic Explainer

A command-line tool that generates slide-based explanations for any topic using the Gemini API. Built as a prototype for an AI tutoring system aimed at K-12 students.

## What it does

- Takes any topic as input (e.g. "photosynthesis", "World War 2")
- Generates a 5-slide explanation pitched at a school student
- Lets you ask follow-up doubts after the explanation, answered in context

## Demo
```
AI Topic Explainer
==================
What do you want to learn about? photosynthesis

Generating slides...

---------------------------------------------
Slide 1: What is Photosynthesis?
Photosynthesis is how plants make their own food...
```

## Setup

1. Clone the repo
2. Install dependencies
```
   pip install -r requirements.txt
```
3. Create a `.env` file in the project folder
```
   GEMINI_API_KEY=your_key_here
```
4. Run
```
   python main.py
```

Get a free Gemini API key at [aistudio.google.com](https://aistudio.google.com)

## Tech

- Python
- [Google Gemini API](https://ai.google.dev)
- python-dotenv
