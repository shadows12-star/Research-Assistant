from agents import build_reader_agent, build_search_agent, writer_chain,critic_chain


def run_research_pipeline(topic)->dict:
    state={

    }
    #search agent working
    search_agent = build_search_agent()
    search_result = search_agent.invoke(

        {
            "messages": [

                ("user", f"Search for information on the topic: {topic}"),
            ]
        }
    )
    state["search_result"] = search_result["messages"][-1].content
    #reader agent working
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke(
        {
            "messages": [
                ("user", f"Based on the search results anout {topic},"
                 f"scrape the most relevant url  from the following URLs:\n{state['search_result'][:800]}"),

            ]
        }
    )
    state["scraped_content"] = reader_result["messages"][-1].content
    #writer chain working
    research_combined=(

        f"Search Results:\n{state['search_result']}\n\nScraped Content:\n{state['scraped_content']}"

    )
    state["report"] = writer_chain.invoke(
        {
            "topic": topic,
            "research": research_combined
        }
    )
    #critic report
    state["critic_report"] = critic_chain.invoke(
        {
            "report": state["report"]
        }
    )
    
    return state
if __name__ == "__main__":
    topic = "The impact of artificial intelligence on the job market"
    research_results = run_research_pipeline(topic)
    print(research_results["report"])
    print(research_results["critic_report"])