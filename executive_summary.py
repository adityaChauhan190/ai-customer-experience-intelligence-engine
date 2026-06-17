import json

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)


def generate_summary():

    try:

        with open(
            "feedback_history.json",
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

    except:

        return "No feedback history found."

    prompt = f"""
    You are a senior business analyst.

    Analyze this customer feedback dataset:

    {data}

    Generate:

    1. Executive Summary

    2. Common Complaint Categories

    3. Customer Sentiment Overview

    4. Business Risks

    5. Recommended Actions

    6. Priority Action Plan

    Use bullet points.
    """

    response = llm.invoke(prompt)

    return response.content