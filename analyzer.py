from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
import json

load_dotenv()
from pydantic import BaseModel, Field

class Feedback(BaseModel):

    category: str = Field(
        description="Category of complaint"
    )

    urgency: str = Field(
        description="Low, Medium or High urgency"
    )

    summary: str = Field(
        description="Short summary"
    )

    sentiment: str = Field(
        description="Positive, Neutral or Negative"
    )

    customer_emotion: str = Field(
        description="Emotion expressed by customer"
    )

    root_cause: str = Field(
        description="Underlying issue"
    )

    business_impact: str = Field(
        description="Impact on business"
    )

    recommended_action: str = Field(
        description="Action to solve issue"
    )

    sentiment_score: float = Field(
        description="Sentiment score between -1 and 1"
    )
parser = PydanticOutputParser(pydantic_object=Feedback)

prompt = PromptTemplate(
    template="""
You are an expert Customer Experience Analyst.

Analyze the customer feedback.

{format_instructions}

For the analysis provide:

1. category
2. urgency
3. summary
4. sentiment
5. customer_emotion
6. root_cause
7. business_impact
8. recommended_action
9. sentiment_score

Feedback:
{feedback}
""",

    input_variables=["feedback"],

    partial_variables={
        "format_instructions":
        parser.get_format_instructions()
    }
)


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

def analyze_feedback(feedback_text):

    chain = prompt | llm | parser

    result = chain.invoke({
        "feedback": feedback_text
    })

    priority = "Low"

    if result.urgency.lower() == "high" and result.sentiment.lower() == "negative":
        priority = "Critical"

    elif result.urgency.lower() == "high":
        priority = "High"

    elif result.urgency.lower() == "medium":
        priority = "Medium"

    output = result.model_dump()

    output["priority"] = priority

    return output