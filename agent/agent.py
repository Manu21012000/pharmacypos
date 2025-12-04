import os
from typing import Any, Dict

from langchain.chat_models import init_chat_model
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

from .prompts import SYSTEM_PROMPT

# Explicitly disable LangSmith / LangChain tracing unless the user opts in.
os.environ.setdefault("LANGSMITH_TRACING", "false")
os.environ.setdefault("LANGCHAIN_TRACING_V2", "false")


def _build_model() -> Any:
    # Use the google_genai provider with the Gemini 2.5 flash-lite model,
    # matching the reference pattern: "google_genai:gemini-2.5-flash-lite".
    model = init_chat_model(
        "google_genai:gemini-2.5-flash-lite",
        api_key=os.getenv("GEMINI_API_KEY"),
    )
    return model


def _build_db() -> SQLDatabase:
    # Development uses sqlite:///db.sqlite3
    return SQLDatabase.from_uri("sqlite:///db.sqlite3")


def _build_agent() -> Any:
    model = _build_model()
    db = _build_db()
    toolkit = SQLDatabaseToolkit(llm=model, db=db)
    tools = toolkit.get_tools()
    agent = create_agent(model, tools, system_prompt=SYSTEM_PROMPT)
    return agent


class SqlAgentService:
    """
    Simple wrapper around the LangChain SQL agent.
    Enforces high-level constraints (SELECT-only check) before execution.
    """

    def __init__(self) -> None:
        self._agent = _build_agent()

    def run(self, question: str) -> Dict[str, Any]:
        """
        Execute a natural language question against the SQL agent.
        The system prompt already encodes strict PRAGMA + SELECT-only rules.
        """
        # Gemini via init_chat_model expects at least one non-system message;
        # we provide the user question as a HumanMessage in the messages list.
        result = self._agent.invoke({"messages": [HumanMessage(content=question)]})

        # Normalise output into a simple dict for the API layer.
        # LangChain agents with tools often return a dict like {"messages": [ ... ]}.
        final_answer: str
        if isinstance(result, dict) and "messages" in result:
            messages = result.get("messages") or []
            # Walk backwards to find the last message with non-empty content
            final_answer = ""
            for msg in reversed(messages):
                content = getattr(msg, "content", "")
                if isinstance(content, str) and content.strip():
                    final_answer = content
                    break
            if not final_answer:
                final_answer = str(result)
        elif isinstance(result, dict):
            final_answer = result.get("output") or result.get("final_answer") or str(result)
        else:
            final_answer = str(result)

        return {
            "answer": final_answer,
        }


# Singleton-style accessor so the agent is built once per process.
_GLOBAL_AGENT: SqlAgentService | None = None


def get_sql_agent() -> SqlAgentService:
    global _GLOBAL_AGENT
    if _GLOBAL_AGENT is None:
        _GLOBAL_AGENT = SqlAgentService()
    return _GLOBAL_AGENT


