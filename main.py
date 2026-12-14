import os
import gradio as gr

from dotenv import load_dotenv
from google import genai
from ddgs import DDGS


# =====================================
# CONFIGURATION
# =====================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key missing in .env file")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


# =====================================
# AGENT 1: RESEARCH AGENT
# =====================================

def research_agent(topic):

    search_engines = [
        "bing",
        "brave",
        "duckduckgo",
        "startpage",
        "yahoo"
    ]

    research_data = []

    for engine in search_engines:

        try:

            print(f"Searching using {engine}...")

            results = DDGS(timeout=10).text(
                query=topic,
                max_results=6,
                backend=engine
            )

            if results:

                for result in results:

                    research_data.append({
                        "title": result.get("title", ""),
                        "body": result.get("body", ""),
                        "url": result.get("href", "")
                    })

                if research_data:
                    break

        except Exception as e:

            print(f"{engine} search failed: {e}")

            continue

    # Remove duplicate URLs

    unique_results = []
    seen_urls = set()

    for item in research_data:

        url = item["url"]

        if url and url not in seen_urls:

            seen_urls.add(url)
            unique_results.append(item)

    if not unique_results:

        raise Exception(
            "All search engines failed. "
            "Please check your internet connection and try again."
        )

    return unique_results


# =====================================
# AGENT 2: SUMMARIZER AGENT
# =====================================

def summarizer_agent(topic, research_data):

    information = ""

    for item in research_data:

        information += f"""
        Title: {item['title']}

        Information: {item['body']}

        Source: {item['url']}

        -------------------------
        """

    prompt = f"""
    You are an expert AI Research Summarizer.

    Research Topic: {topic}

    Research Information:
    {information}

    Your task is to summarize the research.

    Include:

    1. Overview
    2. Important Findings
    3. Key Concepts
    4. Important Observations

    Instructions:

    - Use simple professional language.
    - Include only information supported by sources.
    - Do not invent facts.
    - Mention limitations if information is insufficient.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# =====================================
# AGENT 3: REPORT GENERATOR
# =====================================

def report_agent(topic, summary, research_data):

    sources = ""

    for item in research_data:

        sources += f"""
        - {item['title']}
        - {item['url']}
        """

    prompt = f"""
    You are a professional Research Report Generator.

    Topic: {topic}

    Research Summary:
    {summary}

    Sources:
    {sources}

    Generate a structured research report.

    Use the following format:

    # Research Report

    ## 1. Introduction

    ## 2. Research Objectives

    ## 3. Research Findings

    ## 4. Analysis and Discussion

    ## 5. Advantages

    ## 6. Challenges

    ## 7. Conclusion

    ## 8. References

    Instructions:

    - Use professional academic language.
    - Organize information clearly.
    - Do not invent references.
    - Do not introduce unsupported statistics.
    - Use the supplied research information.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# =====================================
# MAIN MULTI-AGENT WORKFLOW
# =====================================

def generate_research(topic):

    if not topic.strip():

        return (
            "Please enter a research topic.",
            "",
            ""
        )

    try:

        # AGENT 1

        print("Agent 1: Researching...")

        research_data = research_agent(topic)

        # AGENT 2

        print("Agent 2: Summarizing...")

        summary = summarizer_agent(
            topic,
            research_data
        )

        # AGENT 3

        print("Agent 3: Generating report...")

        report = report_agent(
            topic,
            summary,
            research_data
        )

        # SOURCES

        sources = "\n\n".join(
            [
                f"- [{item['title']}]({item['url']})"
                for item in research_data
            ]
        )

        print("Research completed successfully!")

        return summary, report, sources

    except Exception as e:

        print("Application Error:", str(e))

        return (
            f"Error: {str(e)}",
            "",
            ""
        )


# =====================================
# GRADIO USER INTERFACE
# =====================================

with gr.Blocks(
    theme=gr.themes.Soft(),
    title="AI Research Assistant"
) as demo:

    gr.Markdown(
        """
        # 🔬 AI Research Assistant

        ### Multi-Agent Research System

        Research anything using three intelligent AI agents.

        **Research → Summarize → Generate Report**
        """
    )

    topic_input = gr.Textbox(
        label="Enter Research Topic",
        placeholder="Example: Impact of AI on Education",
        lines=2
    )

    generate_button = gr.Button(
        " Generate Research Report",
        variant="primary"
    )

    with gr.Tab("Research Summary"):

        summary_output = gr.Markdown()

    with gr.Tab("Final Research Report"):

        report_output = gr.Markdown()

    with gr.Tab("Research Sources"):

        sources_output = gr.Markdown()

    generate_button.click(
        fn=generate_research,
        inputs=topic_input,
        outputs=[
            summary_output,
            report_output,
            sources_output
        ]
    )


# =====================================
# LAUNCH APPLICATION
# =====================================

if __name__ == "__main__":

    demo.launch()