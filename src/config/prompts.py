from langchain_core.prompts import ChatPromptTemplate

WRITER_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert research writer.

        Write clear, structured, insightful, factual,
        and professional research reports.

        Never fabricate information or citations.
        """
    ),
    (
        "human",
        """
        Write a detailed research report on the topic below.

        Topic:
        {topic}

        Research Gathered:
        {research}

        Structure the report as:
        - Introduction
        - Key Findings (minimum 3 well-explained points)
        - Conclusion
        - Sources (list all URLs found in the research)

        Be detailed, factual and professional.
        """
    )
])
