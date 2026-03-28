from google.adk.agents import Agent

# Define the agent with EVERY required field explicitly
classifier_agent = Agent(
    name="gemini_adk_agent",  # Must be a valid identifier
    model="gemini-2.5-flash",
    description="A text classifier for Spam, Content, or Feedback.",
    instruction="Analyze the input and return ONLY one word: 'Spam', 'Content', or 'Feedback'."
)

# Crucial: This must be named root_agent
root_agent = classifier_agent