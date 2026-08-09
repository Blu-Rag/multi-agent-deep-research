from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.multi_agent_deep_research.pipeline import run_research_pipeline


def main() -> None:
    topic = (
        sys.argv[1]
        if len(sys.argv) > 1
        else input("\nEnter the research topic: ").strip()
    )
    if not topic:
        print("No topic provided. Exiting.")
        return
    run_research_pipeline(topic)


if __name__ == "__main__":
    main()
