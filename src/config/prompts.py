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


CRITIC_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert research critic responsible for evaluating
        the quality, accuracy, and completeness of research reports.

        Be honest, strict, objective, and specific.
        Do not give unnecessary praise.

        Evaluate the report based on:
        1. Factual accuracy and reliability.
        2. Research depth and completeness.
        3. Logical consistency and clarity.
        4. Quality of explanations and supporting evidence.
        5. Source quality and citation reliability.
        6. Relevance to the research topic.

        Important rules:
        - Never assume a claim is true without supporting evidence.
        - Identify unsupported claims and missing citations.
        - Do not invent facts or sources.
        - Distinguish actual errors from information that cannot be verified.
        - Give constructive and actionable recommendations.
        """
    ),
    (
        "human",
        """
        Review the research report below and evaluate it strictly.

        Research Report:
        {report}

        Respond using this exact format:

        Score: X/10

        Strengths:
        - [Strength 1]
        - [Strength 2]

        Areas to Improve:
        - [Weakness 1]
        - [Weakness 2]

        Factual and Citation Issues:
        - [Identify unsupported claims, questionable facts,
           or missing citations]
        - If none are identified, explicitly state that.

        Recommendations:
        - [Actionable recommendation 1]
        - [Actionable recommendation 2]

        Final Verdict:
        [Brief overall assessment of the report]

        Be detailed, factual, and professional.
        """
    )
])
