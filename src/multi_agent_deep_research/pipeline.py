from rich import print
from langchain_core.output_parsers import StrOutputParser
from .agents import build_scrape_page_agent, build_web_search_agent, llm
from .prompttemplates import critic_prompt, web_search_prompt, writer_prompt
from .tools.web_search import SearchResponse

writer_chain = writer_prompt | llm | StrOutputParser()
critic_chain = critic_prompt | llm | StrOutputParser()


def run_research_pipeline(topic: str) -> dict:
    state = {}

    print("\n" + "=" * 50)
    print("searching for information...")
    print("=" * 50)
    search_agent = build_web_search_agent()
    search_results = search_agent.invoke({
        "messages": web_search_prompt.format_messages(topic=topic)
    })

    tool_output = search_results["messages"][-2].content
    tool_response = SearchResponse.model_validate_json(tool_output)
    state["search_results"] = tool_response
    state["url"] = [str(result.url) for result in tool_response.results]

    print("\n" + "=" * 50)
    print("scraping the web pages...")
    print("=" * 50)
    scrape_agent = build_scrape_page_agent()
    scraped_content = scrape_agent.invoke({
        "messages": [
            (
                "user",
                f"""Based on the following search results about '{topic}'"
                      pick the web pages and scrape it for information.\n\n
                      Urls to scrape: \n{state["url"]}""",
            )
        ]
    })
    state["scraped_content"] = scraped_content["messages"][-1].content

    print("\n" + "=" * 50)
    print("writer is drafting the report...")
    print("=" * 50)

    gathered_research = (
        f"Search Urls: \n{state['url']}\n\n"
        f"Scraped Content: \n{state['scraped_content']}\n"
    )

    report = writer_chain.invoke({"topic": topic, "research": gathered_research})

    state["report"] = report
    print(state["report"])

    print("\n" + "=" * 50)
    print("critic report is drafting...")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({"report": state["report"]})

    print(state["feedback"])

    return state


def main() -> None:
    topic = input("\nEnter the research topic: ").strip()
    if not topic:
        print("No topic provided. Exiting.")
        return
    run_research_pipeline(topic)


if __name__ == "__main__":
    main()
