import asyncio
from acp_sdk.client import Client

async def main():
    async with Client(base_url="http://localhost:8001") as years_client, \
               Client(base_url="http://localhost:8002") as series_client:
        
        # Query Best Gaming Years Agent
        years_result = await years_client.run_sync(agent='best_gaming_years_agent', input="What are the best years in gaming history?")
        print("Best Gaming Years Agent:", years_result.output[0].parts[0].content)
        
        # Pass result to Best Game Series Agent
        series_result = await series_client.run_sync(agent='best_game_series_agent', input=years_result.output[0].parts[0].content)
        print("Best Game Series Agent:", series_result.output[0].parts[0].content)

if __name__ == "__main__":
    asyncio.run(main())
