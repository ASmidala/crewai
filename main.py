import os
from crewai import Agent, Task, Crew, Process
from langchain_community.tools import DuckDuckGoSearchRun

# 1. Setup API Keys
# Get your OpenAI key from platform.openai.com
os.environ["OPENAI_API_KEY"] = "your-openai-key-here"

# 2. Define the Search Tool (This gives the agent "Hands" to work with)
search_tool = DuckDuckGoSearchRun()

# 3. Create your Personal Assistant Agent
melinda_agent = Agent(
    role='Executive Personal Assistant',
    goal='Execute any task provided by the user with high precision and research-backed data.',
    backstory="""You are Melinda, the world's most advanced AI assistant. 
    You are known for being efficient, professional, and capable of handling 
    everything from complex research to drafting emails and planning schedules.""",
    tools=[search_tool],
    verbose=True,  # This lets you see the agent "thinking" in the console
    allow_delegation=False,
    memory=True
)


def ask_melinda(user_request):
    # 4. Define the Task based on what YOU want
    execution_task = Task(
        description=f"Direct Request from User: {user_request}. Please complete this task thoroughly.",
        expected_output="A detailed and completed result of the requested work.",
        agent=melinda_agent
    )

    # 5. Form the Crew (The team)
    my_assistant_crew = Crew(
        agents=[melinda_agent],
        tasks=[execution_task],
        process=Process.sequential
    )

    # 6. Run the work
    result = my_assistant_crew.kickoff()
    return result


# --- Example Usage ---
if __name__ == "__main__":
    print("--- Melinda CrewAI Agent Active ---")
    work_to_do = input("What work should I do for you today? ")

    final_answer = ask_melinda(work_to_do)

    print("\n\n########################")
    print("## MELINDA'S WORK OUTPUT:")
    print("########################\n")
    print(final_answer)