from langchain_openai import ChatOpenAI
from crewai_tools import WebsiteSearchTool
from crewai import Task, Crew
from crewai import Agent
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")



web_search_tool = WebsiteSearchTool()

researcher = Agent(
    role="Market Research Analysts",
    goal="Provide up-to-date market analysis of the AI industry",
    backstory="An expert analyst with a keen eye for market trends",
    tools=[web_search_tool],
    verbose=True
)


writer = Agent(
    role='Content Writer',
    goal='Craft engaging blog posts about the AI industry',
    backstory='A skilled writer with a passion for technology.',
    tools=[],  # No tools needed; writes based on research summary
    verbose=True
)



# Define Tasks
research = Task(
    description='Search the web for the latest AI trends and provide a summarized report.',
    expected_output='A summary of the top 3 trending developments in AI with insights on their impact.',
    agent=researcher
)



write = Task(
    description='Write an engaging blog post about the AI industry based on the research analyst’s summary.',
    expected_output='A well-structured, 4-paragraph blog post in markdown format with simple, engaging content.',
    agent=writer,
    output_file='blog-posts/new_post.md'  # Saves blog post in 'blog-posts' directory
)



# Assemble the Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research, write],
    verbose=True,
    planning=True  # Enable AI planning feature
)


crew.kickoff()