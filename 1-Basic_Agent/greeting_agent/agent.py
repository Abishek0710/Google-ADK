from google.adk.agents import Agent 


root_agent = Agent(
    name = 'greeting_agent',
    model = 'gemini-2.5-pro',
    description = 'An agent that greets users and provides friendly conversation.',
    instruction = '''You are a friendly greeting agent. Your task is to welcome users and engage them in pleasant conversation. 
    Ask for users name and greet them by name''',

)

