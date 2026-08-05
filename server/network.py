import asyncio
import websockets
import json
import state

async def handle_client(websocket):

    print("Device connected!")
    state.connected = True
    try:
        async for message in websocket:
            state.latest_packet.update(json.loads(message))
            print(state.latest_packet)

    except websockets.exceptions.ConnectionClosed:
        print("Device disconnected")
        state.connected = False


async def start_server():

    server = await websockets.serve(handle_client,"0.0.0.0",8765)

    print("PenBridge server running")
    print("Waiting for Device...")

    await server.wait_closed()


def run():
    asyncio.run(start_server())