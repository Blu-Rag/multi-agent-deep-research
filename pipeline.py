from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.multi_agent_deep_research.pipeline import run_research_pipeline


def main() -> None:
    topic = input("\nEnter the research topic: ").strip()
    if not topic:
        print("No topic provided. Exiting.")
        return
    run_research_pipeline(topic)


if __name__ == "__main__":
    main()
