# Resume Keyword Extractor

A web app to extract and highlight key skills from resumes and compare them to job descriptions for a fit score.

## Features

- Upload resumes and job descriptions (PDF/TXT)
- Extract relevant skills using NLP
- Calculate a fit score between resume and job description
- Highlight matching skills

## Installation

1. Create a virtual environment (recommended):

   ```bash
   uv venv .venv
   .venv\Scripts\activate  # On Windows
   ```

2. Install dependencies:

   ```bash
   uv pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

## Usage

Run the Streamlit app:

```bash
streamlit run src/app.py
```

Then open your browser to [http://localhost:8501](http://localhost:8501)

## Troubleshooting & Tips

- If you see global packages in your requirements.txt, delete your `.venv` and recreate it:
  ```bash
  rm -rf .venv
  python -m venv .venv
  .venv\Scripts\activate
  pip install -r requirements.txt
  ```
- Make sure to activate your virtual environment before installing packages or running the app.
- If you get a SpaCy model error, run:
  ```bash
  python -m spacy download en_core_web_sm
  ```
- For best results, use clean, text-based resumes and job descriptions.
- Uploaded files are saved in the `uploads/` directory for record-keeping.

## Project Structure

```text
resume-keyword-extractor/
├── README.md
├── requirements.txt
└── src/
    ├── app.py
    ├── extractor.py
    ├── data/
    │   └── skills_dictionary.json
    ├── models/
    │   ├── keyword_model.py
    │   └── __init__.py
    └── utils/
        ├── file_handler.py
        ├── text_processor.py
        └── __init__.py
```

## How it works

- The app uses SpaCy to process text and extract skills from resumes and job descriptions.
- It compares the extracted skills and calculates a fit score (percentage of job skills found in the resume).
- Advanced extraction methods are available in `models/keyword_model.py` for future improvements.

## License

MIT
