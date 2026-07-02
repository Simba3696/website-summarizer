# Website Summarizer

A small Gradio app that fetches the contents of a website and asks an LLM to produce a short, friendly summary.

## What it does

- Accepts a website URL.
- Downloads the page with `requests` and parses the HTML with BeautifulSoup.
- Removes common navigation and layout elements.
- Sends the cleaned page text to an OpenAI-compatible model endpoint for summarization.

## Files

- `app.py` starts the Gradio interface.
- `scraper.py` fetches and cleans website contents.
- `summarizer.py` calls the chat model and formats the response.

## Setup

Install dependencies from the repository root:

```bash
pip install -r requirements.txt
```

Set the environment variables used by the summarizer:

- `GROQ_API_KEY`
- `GROQ_API_BASE_URL`

## Run

From the repository root:

```bash
python website_summarizer/app.py
```

Then open the local Gradio URL shown in the terminal.

## Notes

- If a URL is entered without `http://` or `https://`, the app automatically adds `https://`.
- The summarizer expects an OpenAI-compatible chat API endpoint.