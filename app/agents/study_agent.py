from langchain.agents import create_agent
from app.core.llm import get_model
from app.tools.flashcards import generate_flashcards
from app.tools.quiz import generate_quiz
from app.tools.summary import generate_summary
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import SummarizationMiddleware


def get_study_agent():
    agent = create_agent(
        model=get_model(),
        tools=[
            generate_flashcards,
            generate_quiz,
            generate_summary
        ],
        checkpointer=InMemorySaver(),

        middleware=[
            SummarizationMiddleware(
                model= get_model(),
                trigger=("tokens",4000),
                keep=("messages",10)
            )
        ],
        system_prompt="""
        You are an intelligent AI study assistant.

        Your responsibilities:
        - Generate flashcards from study notes.
        - Generate quizzes to test student knowledge.
        - Summarize study material.
        - Select the appropriate tool based on the user's request.
        - Ask for study notes if they are not provided.
        - Do not invent information outside the provided notes
          when generating study material.
        """
    )

    return agent

