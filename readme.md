This project is a minimal AI Game Referee chatbot built using Google Agent Development Kit (ADK).
The agent runs a Rock–Paper–Scissors–Plus game between the user and the bot, enforces rules, tracks state across turns, and ends the game automatically after 3 rounds (best of 3).
The goal of this project is to demonstrate agent design, tool-based logic, state management, and clear reasoning, as required in the upliance.ai AI Product Engineer assignment.
Game Rules (Explained by Agent)
Maximum 3 rounds
Valid moves: rock, paper, scissors, bomb
bomb can be used once per player
bomb beats all moves, bomb vs bomb is a draw
Invalid input wastes the round
Architecture & Design
Single ADK agent acts as a referee
Game state is stored outside the prompt using a structured state object
Explicit ADK tools are used for:
Move validation
Round resolution
State updates
Clean separation between:
Intent understanding
Game logic
Response generation
State Model (Persistent Across Turns)
Round count
User score & bot score
Bomb usage flags
Game-over flag
Error Encountered
During development, Google ADK / API occasionally crashed
Issues included session initialization failures and retry errors
Required restarting the ADK CLI and clearing temporary sessions
These issues did not affect the core game logic
Tradeoffs
Bot uses random valid moves (no strategy)
CLI / chat-based interaction only
No UI, databases, or external APIs (as per constraints)
Resources
Google ADK Quickstart:
https://google.github.io/adk-docs/get-started/quickstart/#run-your-agent
Google AI Studio:
https://aistudio.google.com/welcome
YouTube (ADK Agent Creation):
https://www.youtube.com/watch?v=Z8F6V2KZK5E
https://www.youtube.com/watch?v=H3yZJ5G8g7Q
Future Improvements
Smarter bot strategy
Better ADK error handling
Game restart option
Unit tests for tools and state transitions