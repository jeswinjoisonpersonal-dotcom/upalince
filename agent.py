import random
from google.adk.agents import Agent

# -------------------------
# GLOBAL GAME STATE
# -------------------------

state = {
    "round": 0,
    "user": 0,
    "bot": 0,
    "user_bomb": False,
    "bot_bomb": False,
}

MOVES = ["rock", "paper", "scissors", "bomb"]

# -------------------------
# TOOL: VALIDATE MOVE
# -------------------------

def validate_move(move: str) -> str:
    move = move.lower().strip()

    if move not in MOVES:
        return "INVALID"

    if move == "bomb" and state["user_bomb"]:
        return "BOMB_USED"

    return move

# -------------------------
# TOOL: PLAY ROUND
# -------------------------

def play_round(user_move: str) -> str:
    if state["round"] >= 3:
        return "Game over."

    bot_move = random.choice(MOVES)

    if bot_move == "bomb" and state["bot_bomb"]:
        bot_move = random.choice(["rock", "paper", "scissors"])

    if user_move == "bomb":
        state["user_bomb"] = True
    if bot_move == "bomb":
        state["bot_bomb"] = True

    if user_move == bot_move:
        result = "Draw"
    elif user_move == "bomb":
        state["user"] += 1
        result = "User wins"
    elif bot_move == "bomb":
        state["bot"] += 1
        result = "Bot wins"
    elif (
        (user_move == "rock" and bot_move == "scissors") or
        (user_move == "paper" and bot_move == "rock") or
        (user_move == "scissors" and bot_move == "paper")
    ):
        state["user"] += 1
        result = "User wins"
    else:
        state["bot"] += 1
        result = "Bot wins"

    state["round"] += 1

    return (
        f"Round {state['round']}\n"
        f"User: {user_move}, Bot: {bot_move}\n"
        f"{result}\n"
        f"Score → User {state['user']} | Bot {state['bot']}"
    )

# -------------------------
# AGENT
# -------------------------

root_agent = Agent(
    name="rps_plus_referee",
    model="gemini-1.5-flash",
    description="Rock–Paper–Scissors–Plus referee",
    instruction=(
        "Rules:\n"
        "• Best of 3 rounds\n"
        "• Moves: rock, paper, scissors, bomb\n"
        "• Bomb usable once\n"
        "• Invalid input wastes round\n"
        "Ask for the user's move."
    ),
    tools=[validate_move, play_round],
)
