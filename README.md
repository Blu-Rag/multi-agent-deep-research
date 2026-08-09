# Multi-Agent Deep Research

This project uses a simple research workflow to draft a report from a user-provided topic. It searches the web, scrapes useful pages, and generates a report with critique feedback.

## Project Structure

- [pipeline.py](pipeline.py) – Main entry point for the research workflow
- [scripts/run_pipeline.py](scripts/run_pipeline.py) – CLI wrapper for running the pipeline
- [src/multi_agent_deep_research](src/multi_agent_deep_research) – Package-based implementation
- [examples](examples) – Sample inputs
- [tests](tests) – Basic test scaffolding

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local environment file:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Usage

Run the pipeline:

```bash
python pipeline.py
```

Or use the CLI wrapper:

```bash
python scripts/run_pipeline.py "Artificial intelligence in healthcare"
```

You will be prompted for a topic if you do not provide one.

## Notes

- The workflow is console-based.
- Report quality depends on the quality of the search results and the model output.
- If a page cannot be scraped, the pipeline continues with the remaining results.

## Troubleshooting

- Make sure your API keys are present in the environment file.
- Check your internet connection if scraping fails.
- If you want to change the model provider, update the initialization in [src/multi_agent_deep_research/agents.py](src/multi_agent_deep_research/agents.py).
