from google.adk.agents import Agent
from google.adk.tools import google_search # Importing a tool for the agent to use. google search is inbulit tool works only while using gemini models.

from datetime import datetime



# A simple tool to get the current time.
# for a function tool we create a python function with a return type
# A docstring is necessary to describe the tool's functionality.
def get_current_time() -> dict:
    """A simple tool to get the current time."""
    now = datetime.now()
    return {
        "current_time": now.strftime("%H:%M:%S"),
        "current_date": now.strftime("%Y-%m-%d")
    }



root_agent = Agent(

    name = 'tool_agent',
    model = 'gemini-2.5-pro',
    description = 'An agent that can use tools to assist users with various tasks.',
    instruction = '''You are a helpful tool-using agent. Your task is to assist users by utilizing following tools :
    - get_current_time.''',
    #tools = [google_search],
    tools = [get_current_time],
    # tools = [google_search, get_current_time], -> doesn't work
)


