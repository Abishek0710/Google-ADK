import uuid # For generating unique session IDs
from dotenv import load_dotenv # To load environment variables from a .env file
from google.adk.runners import Runner # Runner to execute the agent within a session
from google.adk.sessions import InMemorySessionService # In-memory session service for managing session state
from google.genai import types # For creating message content types
from question_answering_agent import agent  # Import the agent defined in question_answering_agent/agent.py


load_dotenv() # Load environment variables from .env file if present


session_service = InMemorySessionService() # Using in-memory session service for state management 

initial_state = {
    'user_name':'Abi', 
    'user_preference':"""
        I like to play Pickleball, Disc Golf, and Tennis.
        My favorite food is Mexican.
        My favorite TV show is Game of Thrones.
        Loves it when people like and subscribe to his YouTube channel.
    """,
    }


# Create a session

APP_NAME = 'ABI BOT'
USER_ID = 'user_123'
SESSION_ID = str(uuid.uuid4())  # Generating a unique session ID
session = session_service.create_session(
    app_name=APP_NAME,
    user_id=USER_ID,
    session_id=SESSION_ID,
    state=initial_state,
)

print('Created New Session')
print('Session ID:', SESSION_ID)


runner = Runner(
    agent = agent,
    app_name = APP_NAME,
    session_service = session_service,
)

# content is a message that we want to send to the agent within the session
new_message = types.Content(
    role="user", parts=[types.Part(text="What is Abi's favorite TV show?")]
)


# Run the agent with the new message and session

for event in runner.run(
    user_id=USER_ID,
    session_id=SESSION_ID,
    new_message=new_message,
):
    if event.is_final_response():
        if event.content and event.content.parts:
            print(f"Final Response: {event.content.parts[0].text}")


# Explore session events and state changes
print("==== Session Event Exploration ====")
session = session_service.get_session(
    app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
)

# Log final Session state
print("=== Final Session State ===")
for key, value in session.state.items():
    print(f"{key}: {value}")
# this store the session state in memory for the duration of the program execution. In a production application, consider using a persistent storage solution.


