import queue
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from application.broker.CommandProcessor import Command, BotCommand

# Queue for inter-thread communication
command_queue = queue.Queue()

# FastAPI app definition
app = FastAPI()

origins = [
    "http://localhost:4200",  # Angular dev server
    "http://127.0.0.1:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # or ["*"] for all domains (not recommended for prod)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    command: str
    args: list[str]


def message_to_command(message: Message) -> Command:
    """
    Transforms a Message object into a Command object.

    Args:
        message: The Message object to transform.

    Returns:
        A Command object with the corresponding BotCommand.

    Raises:
        ValueError: If the message command string does not match any BotCommand.
    """
    ##region
    try:
        # Convert the command string to the BotCommand enum member.
        # We use .upper() to ensure case-insensitivity.
        bot_command = BotCommand[message.command.upper()]
        return Command(command=bot_command, args=message.args)
    except KeyError:
        raise ValueError(f"Unknown command: '{message.command}'")
    ##endregion


@app.post("/command")
async def post_message(msg: Message):
    ##region
    try:
        command = message_to_command(msg)
        command_queue.put(command)
        return {"status": "received", "command": msg.command, "args": msg.args}
    except ValueError:
        raise HTTPException(status_code=406, detail=f"Unknown command: '{msg.command}'")
    ##endregion


@app.get("/ping")
async def get_ping():
    ##region
    return {"status": "Server is up"}
    ##endregion


# Function to run the FastAPI server
def run_api():
    ##region
    uvicorn.run(app, host="127.0.0.1", port=8000)
    ##endregion
