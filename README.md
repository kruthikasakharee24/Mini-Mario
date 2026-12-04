Comp Project Game

A small 2D platform game built with Pygame. Guide the player through four levels, collect coins, avoid enemies and hazards, and reach each exit. The repository also includes a tile based level editor. A MySQL scoreboard is optional; the game can be played without configuring a database.

Technologies

- Python 3
- Pygame
- MySQL Connector/Python (optional score history)
- MySQL (optional)

Features

- Four platform levels with coins, enemies, moving platforms, lava, and exits
- Keyboard controls and animated player sprites
- Score and elapsed time display
- Optional persistent scoreboard stored in MySQL
- Level editor for placing tiles and saving/loading level layouts
- Included image assets and saved level data

Run the game

1. Install Python 3.10 or newer.
2. From this folder, create and activate a virtual environment if desired, then install dependencies:

2. python3 -m venv .venv
3. source .venv/bin/activate
4. pip install -r requirements.txt

3. Start the game:

3. python mario.py

Use the left and right arrow keys to move and Space to jump. Choose Start from the opening screen. Collect coins, avoid hazards, and reach the exit to advance.

Optional MySQL scoreboard

1. Install and start MySQL.
2. Create the database and scoreboard table by running database.sql in your MySQL client.
3. Set connection details in your shell. Do not commit database passwords:

3. export DB_HOST=localhost
4. export DB_USER=your_mysql_user
5. export DB_PASSWORD=your_mysql_password
6. export DB_NAME=proj

4. Launch the game with python mario.py from the project folder. If the database is not configured or unavailable, gameplay continues without persistent scores.

Run the level editor

python level_editor.py

In the editor, left click cycles the tile at the pointer and right click cycles backward. Use the Up and Down arrow keys to change the selected level. The Save and Load buttons write/read the corresponding levelN_data file.

Project files

- mario.py — game loop, player, enemies, collision, scoring, and level loading
- level_editor.py — tile based level editor
- level1_data to level4_data — bundled level layouts
- database.sql — optional MySQL scoreboard schema
- PNG files — game and editor artwork
