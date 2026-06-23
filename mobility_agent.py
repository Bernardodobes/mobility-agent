import asyncio
import os
import sys
from google.antigravity import Agent, LocalAgentConfig, CapabilitiesConfig, BuiltinTools

# Try to load environment variables from a .env file if available
try:
    import dotenv
    dotenv.load_dotenv()
except ImportError:
    pass

def check_api_key():
    """Verify that GEMINI_API_KEY is available."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("=" * 70)
        print("ERROR: GEMINI_API_KEY environment variable is not set!")
        print("To run this agent, you need a Gemini API Key.")
        print("1. Get a free API key from Google AI Studio:")
        print("   https://aistudio.google.com/app/api-keys")
        print("2. Set it in your terminal:")
        print("   export GEMINI_API_KEY=\"your_api_key_here\"")
        print("   Or create a '.env' file in this directory with:")
        print("   GEMINI_API_KEY=your_api_key_here")
        print("=" * 70)
        sys.exit(1)
    return api_key

async def main():
    # Ensure API Key is configured
    check_api_key()

    # Define the query - use command line arguments or default to the test query
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        query = "What are the latest trends in urban mobility in Brazil in 2025?"

    print(f"Starting Urban Mobility Research Agent...")
    print(f"Research Query: '{query}'")
    print("-" * 50)

    # Configure the agent
    # We restrict capabilities to SEARCH_WEB and FINISH for security and focus.
    config = LocalAgentConfig(
        system_instructions=(
            "You are an Urban Mobility Research Agent. Your goal is to help researchers "
            "and city planners stay updated on transportation, transit, and urban planning. "
            "When given a query, use your search_web tool to look up current information (especially "
            "for recent years like 2025). Summarize your findings in a structured, professional report "
            "covering key themes, statistics, and initiatives. Always cite the URLs of the sources you find."
        ),
        capabilities=CapabilitiesConfig(
            enabled_tools=[BuiltinTools.SEARCH_WEB, BuiltinTools.FINISH]
        )
    )

    try:
        async with Agent(config=config) as agent:
            # Send the query to the agent
            response = await agent.chat(query)
            
            # Print thoughts/reasoning process first
            print("Agent's Reasoning (Thoughts):")
            print("=" * 50)
            async for thought in response.thoughts:
                print(thought, end="", flush=True)
            print("\n" + "=" * 50 + "\n")
            
            # Print final response
            print("Agent's Final Summary:")
            print("=" * 50)
            async for chunk in response:
                print(chunk, end="", flush=True)
            print("\n" + "=" * 50)
            
    except Exception as e:
        print(f"\nAn error occurred while running the agent: {e}", file=sys.stderr)

if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())
