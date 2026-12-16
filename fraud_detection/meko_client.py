
import os
import asyncio
import httpx2

from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

load_dotenv()

MEKO_API_KEY = os.getenv("MEKO_API_KEY")

CONVERSATION_ID = "46dca78b61704fa1a35b59c5ffa692b0"
DATAPACK_ID = "db3f5823-dea3-483b-875f-b2d59c73eec1"

AGENT_ID = "fraudshield_ai"

MEKO_URL = "https://mcp.mekodata.ai/mcp"


# Connect to Meko
async def get_meko_session():

    headers = {
        "Authorization": f"Bearer {MEKO_API_KEY}",
        "User-Agent": "meko-mcp-installer/1.0"
    }

    http_client = httpx2.AsyncClient(headers=headers)

    transport = streamable_http_client(
        MEKO_URL,
        http_client=http_client
    )

    return http_client, transport


# Search previous fraud memories
async def search_fraud_memory(query):

    if not MEKO_API_KEY:
        return "Meko API key not configured."

    http_client, transport = await get_meko_session()

    try:
        async with http_client:

            async with transport as (read_stream, write_stream):

                async with ClientSession(read_stream, write_stream) as session:

                    await session.initialize()

                    result = await session.call_tool(
                        "memory_search",
                        arguments={
                            "query": query,
                            "conversation_id": CONVERSATION_ID,
                            "datapack_id": DATAPACK_ID,
                            "limit": 5,
                            "agent_id": AGENT_ID
                        }
                    )

                    memories = []

                    for item in result.content:
                        if hasattr(item, "text"):
                            memories.append(item.text)

                    return "\n".join(memories)

    except Exception as e:
        print("Meko Search Error:", e)
        return ""


# Save newly detected fraud patterns
async def save_fraud_memory(text):

    if not MEKO_API_KEY:
        return "Meko API key not configured."

    http_client, transport = await get_meko_session()

    try:
        async with http_client:

            async with transport as (read_stream, write_stream):

                async with ClientSession(read_stream, write_stream) as session:

                    await session.initialize()

                    result = await session.call_tool(
                        "memory_add",
                        arguments={
                            "text": text,
                            "conversation_id": CONVERSATION_ID,
                            "datapack_id": DATAPACK_ID,
                            "agent_id": AGENT_ID
                        }
                    )

                    print("Meko Memory Saved Successfully!")

                    return result

    except Exception as e:
        print("Meko Save Error:", e)
        return None


# Synchronous functions for Django
def get_fraud_memory(query):

    return asyncio.run(search_fraud_memory(query))


def add_fraud_memory(text):

    return asyncio.run(save_fraud_memory(text))
