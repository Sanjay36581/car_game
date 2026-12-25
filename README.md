# Sancar Racing

Sancar Racing is a browser-based arcade driving game built with Python and Streamlit. Race through bright daytime roads or a moonlit night scene, dodge oncoming traffic, and see how far you can travel.

## Screenshots

<p align="center">
  <img src="screenshots/start_game.png" alt="Sancar Racing day mode start screen" width="48%">
  <img src="screenshots/playing_game.png" alt="Sancar Racing daytime gameplay" width="48%">
</p>
<p align="center">
  <img src="screenshots/Night_mode.png" alt="Sancar Racing night mode gameplay" width="80%">
</p>

## Requirements

- Python 3.12
- The project virtual environment (`.car_venv`)
- Packages listed in `requirements.txt`

## Start the application

Open a terminal in the project folder (the folder containing `app.py`).

### Windows PowerShell

Activate the virtual environment:

```powershell
.\.car_venv\Scripts\Activate.ps1
```

If PowerShell blocks activation scripts, run this once in the current terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.car_venv\Scripts\Activate.ps1
```

Then start the game:

```powershell
python -m streamlit run app.py
```

### Git Bash / UCRT64

Activate the virtual environment:

```bash
source .car_venv/Scripts/activate
```

Then start the game:

```bash
python -m streamlit run app.py
```

You can also start the app without activating the environment:

```bash
./.car_venv/Scripts/python.exe -m streamlit run app.py
```

Streamlit prints a local URL, usually `http://localhost:8501`. Open it in your browser to play. Keep the terminal open while playing; press **Ctrl+C** in that terminal to stop the server.

## How to play

- Select **Start Game** to begin. Traffic, road markings, and roadside scenery move toward your car automatically.
- The game starts in Day Mode. Use the **🌙 Night mode** button to switch to Night Mode; use the sun button to return to Day Mode. The lighting and scenery blend smoothly, and switching modes does not reset or change the race.
- Use only **←** and **→** on your keyboard to change lanes. Click inside the game if the keys do not respond.
- Select **Pause Game** to pause, then **Resume Game** to continue. Start Game begins a fresh run.
- Avoid the oncoming cars. Your speed gradually increases, and your best distance is saved in this browser.
- The game ends with a crash effect and **Game Over** screen before the cars visually overlap. Cars that have passed are removed from collision checks.
- After a collision, choose **Race Again** to restart.

The game runs in the browser inside Streamlit. Keep the terminal open while you play; press **Ctrl+C** in the terminal to stop it.

## Reinstall dependencies

If you need to recreate or repair the environment, run these commands from the project folder:

```powershell
python -m venv .car_venv
.\.car_venv\Scripts\python.exe -m pip install -r requirements.txt
```
