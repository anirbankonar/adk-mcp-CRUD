
import asyncio
import multiprocessing
import time
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from app.agent import root_agent
from app.mcp_server import mcp_server
from google.genai import types as genai_types
import uvicorn

def run_server():
    mcp_server.run(transport="streamable-http")

async def main():
    """Runs the agent with a sample query."""
    # Run the server in a separate process
    server_process = multiprocessing.Process(target=run_server)
    server_process.start()
    # Wait for the server to start
    time.sleep(5)

    session_service = InMemorySessionService()
    await session_service.create_session(
        app_name="app", user_id="test_user", session_id="test_session"
    )
    runner = Runner(
        agent=root_agent, app_name="app", session_service=session_service
    )
    queries = [
        "Add a new employee with id 1 and name John Doe and role Engineer",
        "Get the employee with id 1",
        "Update the employee with id 1 to have the name Jane Doe",
        "Get all employees",
        "Delete the employee with id 1",
        "Get all employees",
    ]
    for query in queries:
        print(f">>> {query}")
        async for event in runner.run_async(
            user_id="test_user",
            session_id="test_session",
            new_message=genai_types.Content(
                role="user", 
                parts=[genai_types.Part.from_text(text=query)]
            ),
        ):
            if event.is_final_response():
                print(event.content.parts[0].text)
        print()

    # Terminate the server process
    server_process.terminate()
    server_process.join()

if __name__ == "__main__":
    asyncio.run(main())
