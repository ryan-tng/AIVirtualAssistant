"""
WebSocket endpoint for real-time AI chat and notifications.
"""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict
import json

websocket_router = APIRouter()

# Store active connections
active_connections: Dict[str, WebSocket] = {}


class ConnectionManager:
    """Manages WebSocket connections for real-time communication."""
    
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str):
        """Accept and store a new WebSocket connection."""
        await websocket.accept()
        self.active_connections[user_id] = websocket
    
    def disconnect(self, user_id: str):
        """Remove a WebSocket connection."""
        if user_id in self.active_connections:
            del self.active_connections[user_id]
    
    async def send_personal_message(self, message: dict, user_id: str):
        """Send a message to a specific user."""
        if user_id in self.active_connections:
            await self.active_connections[user_id].send_json(message)
    
    async def broadcast(self, message: dict):
        """Broadcast a message to all connected users."""
        for connection in self.active_connections.values():
            await connection.send_json(message)


manager = ConnectionManager()


@websocket_router.websocket("/chat/{user_id}")
async def websocket_chat(websocket: WebSocket, user_id: str):
    """
    WebSocket endpoint for AI chat.
    
    Enables:
    - Real-time AI responses with streaming
    - Push notifications for urgent items
    - Approval requests
    """
    await manager.connect(websocket, user_id)
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # Process the message based on type
            message_type = message.get("type", "chat")
            
            if message_type == "chat":
                # AI chat message
                user_message = message.get("content", "")
                
                # TODO: Process with AI engine
                # For now, send acknowledgment
                await manager.send_personal_message({
                    "type": "chat_response",
                    "content": f"Processing: {user_message}",
                    "status": "processing",
                }, user_id)
                
                # TODO: Stream AI response
                # TODO: Check for actions and queue approvals
                
            elif message_type == "approval_response":
                # User responding to an approval request
                approval_id = message.get("approval_id")
                action = message.get("action")  # approve, reject, modify
                
                # TODO: Process approval
                await manager.send_personal_message({
                    "type": "approval_processed",
                    "approval_id": approval_id,
                    "status": "success",
                }, user_id)
                
            elif message_type == "ping":
                # Heartbeat
                await manager.send_personal_message({
                    "type": "pong",
                }, user_id)
                
    except WebSocketDisconnect:
        manager.disconnect(user_id)


async def send_notification(user_id: str, notification: dict):
    """
    Send a push notification to a user via WebSocket.
    
    Used by background workers to notify users of:
    - Urgent emails
    - Pending approvals
    - Completed automations
    - Staff messages
    """
    await manager.send_personal_message({
        "type": "notification",
        **notification,
    }, user_id)


async def send_approval_request(user_id: str, approval: dict):
    """
    Send an approval request to a user via WebSocket.
    
    Used when automation engine queues an action for approval.
    """
    await manager.send_personal_message({
        "type": "approval_request",
        **approval,
    }, user_id)
