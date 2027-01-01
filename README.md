# OVERCOOKED AI Hybrid Utility-based BDL model agent

## About project
This is a project for the course ID1214 at KTH. We have created a simplified version of the popular game Overcooked, developed by Ghost Town Games, as a benchmark for a hybrid agent MAS that uses a BDI framework with utility-based decision-making. ALL visuals assets are 100% hand-drawn.

## How to run:
Requires python or python3 downloaded. There are two requirements: pytest and pygame-ce. Either download them on your computer, or download them in a venv in the root folder:

### Mac / Linux:
python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r requirements.txt

### Windows:
python -m venv .venv

.venv\Scripts\activate

python -m pip install -r requirements.txt

### Once the requirements are downloaded run the code with:
python main.py

or

python3 main.py

You can pause and unpause the game with escape.

## How to change agent:
In main, there is a comment that points to a variable `agents = [...]`. This is where the agents are initialized, and must always be a list of 2 elements. The default when cloning this repo is two utility-based agents. You can play the game with any combination of agents:

1. Human + Agent
2. Human + Human
3. Agent + Agent

To initialize an agent, call:

`HybridAgent(shared_beliefs, 1, "utility")`

where you can change the LAST argument to change the decision-making algorithm. There are three algorithms to pick between: "utility", "priority", "random". E.g.

`HybridAgent(shared_beliefs, 1, "random")`

To initialize a human player, call either:

`Player(PYGAME_KEYS_P1)`

or

`Player(PYGAME_KEYS_P2)`

P1 has movement keys WASD, interact with E

P2 has movement keys ARROWS, interact with M