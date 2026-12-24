from src.agents.agents import build_reader_agent,build_search_agent,writer_chain,critic_chain


def run_research_pipeline(topic: str) -> dict:
    state = {
        "topic": topic
    }
    # STEP 1: Search Agent
    print("\n" + "=" * 50)
    print("STEP 1 - SEARCH AGENT")
    print("=" * 50)
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })
    state["search_results"] = search_result["messages"][-1].content

    print("\nSearch Results:")
    print(state["search_results"])

    # STEP 2 - Reader Agent
    print("\n" + "=" * 50)
    print("STEP 2 - READER AGENT")
    print("=" * 50)
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"""
                Based on the following search results about '{topic}',
                identify the most relevant URLs and scrape them
                for deeper research content.

                Search Results:
                {state['search_results']}
                """
            )
        ]
    })
    state["scraped_content"] = reader_result["messages"][-1].content
    print("\nScraped Content:\n", state["scraped_content"])


    # STEP 3 - Writer Chain
    print("\n" + "=" * 50)
    print("STEP 3 - WRITER CHAIN")
    print("=" * 50)
    # Combine search results and scraped content
    research_combined = (
        f"SEARCH RESULTS:\n"
        f"{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n"
        f"{state['scraped_content']}"
    )
    # Generate research report
    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })
    print("\nFinal Report:\n", state["report"])


    # STEP 4 - Critic Chain
    print("\n" + "=" * 50)
    print("STEP 4 - CRITIC CHAIN")
    print("=" * 50)
    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })
    print("\nCritic Report:\n", state["feedback"])
    # Return complete pipeline state
    return state


