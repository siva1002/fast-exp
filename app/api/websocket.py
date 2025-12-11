from app import app
from app import manager
from fastapi import WebSocket, WebSocketDisconnect
import asyncio

@app.websocket("/communicate")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    await manager.send_personal_message("Your connection will terminated after 10 sec",websocket)
    asyncio.create_task(force_disconnect(websocket))
    try:
        while True:
            data = await websocket.receive_text()
            await manager.send_personal_message(f"Received:{data}",websocket)
    except WebSocketDisconnect as e:
        print(e)
        await manager.disconnect(websocket)
        # await manager.send_personal_message("Bye!!!",websocket)

async def force_disconnect(websocket:WebSocket):
    await asyncio.sleep(10)
    print("force_disconnect")
    await manager.send_personal_message("Closing Connection",websocket)
    await websocket.close(1000,"Hello")


# @app.websocket("/communicate")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
#     try:
#         # Start a background task to close the connection after 30 seconds
#         close_task = asyncio.create_task(close_after_delay(websocket, 30))

#         while True:
#             # You can send/receive messages here
#             data = await websocket.receive_text()
#             await websocket.send_text(f"Message text was: {data}")

#     except Exception as e:
#         print(f"WebSocket closed with error: {e}")
#     finally:
#         # Ensure the close task is cancelled if the connection closes prematurely
#         close_task.cancel()
#         print("WebSocket connection closed.")

# async def close_after_delay(websocket: WebSocket, delay_seconds: int):
#     await asyncio.sleep(delay_seconds)
#     await websocket.close(code=1000) # 1000 is for normal closure

#     if not websocket.client_state.disconnected: # Check if already disconnected
#         print(f"WebSocket closed automatically after {delay_seconds} seconds.")