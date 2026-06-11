# News2Cartoon AI

News2Cartoon AI is an end-to-end AI pipeline that automatically transforms news content into editorial-style satirical cartoons using NLP, Large Language Models, and AI image generation.

## 🚀 Features

* News transcription from video URLs
* Transcript cleaning and summarization
* Event extraction and analysis
* AI-generated satirical cartoon prompts
* Automated editorial cartoon generation
* Fully automated processing pipeline

##  Workflow

```text
News URL
   ↓
Transcription
   ↓
Summarization
   ↓
Event Extraction
   ↓
Satirical Prompt Generation
   ↓
Cartoon Image Generation
```

##  Tech Stack

* Python
* Google Gemini API
* Hugging Face Models
* yt-dlp
* Pillow
* Requests
* python-dotenv

## 📂 Project Structure

```text
backend/
├── transcript.py
├── summarizer.py
├── event_extractor.py
├── satire_generator.py
├── cartoon_generator.py
└── run_pipeline.py
```

## ⚙️ Installation

```bash
git clone https://github.com/YOUR_USERNAME/News2Cartoon-AI.git

cd News2Cartoon-AI

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

##  Run

```bash
python backend/run_pipeline.py
```

##  Future Improvements

* Web Interface
* Multi-language Support
* Real-time News Monitoring
* Multiple Cartoon Variations
* Cloud Deployment


Building AI-powered solutions for automated visual storytelling.
