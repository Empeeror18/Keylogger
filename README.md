```text
██╗  ██╗███████╗██╗   ██╗██╗      ██████╗  ██████╗  ██████╗ ███████╗██████╗
██║ ██╔╝██╔════╝╚██╗ ██╔╝██║     ██╔═══██╗██╔════╝ ██╔════╝ ██╔════╝██╔══██╗
█████╔╝ █████╗   ╚████╔╝ ██║     ██║   ██║██║  ███╗██║  ███╗█████╗  ██████╔╝
██╔═██╗ ██╔══╝    ╚██╔╝  ██║     ██║   ██║██║   ██║██║   ██║██╔══╝  ██╔══██╗
██║  ██╗███████╗   ██║   ███████╗╚██████╔╝╚██████╔╝╚██████╔╝███████╗██║  ██║
╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝ ╚═════╝  ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═╝
```

# Keyboard Input Demo

This project is a small Python experiment that listens for keyboard events on the local machine and writes basic key data to `log.txt`.

## Important Notice

This repository should only be used for:

- Learning how keyboard event listeners work in Python
- Personal testing on a machine you own or explicitly administer
- Consent-based demonstrations in a controlled environment

Do not use this project to monitor other people, collect passwords, or capture data without clear permission.

## Project Files

- `main.py` - starts the keyboard listener and appends captured key values to `log.txt`
- `log.txt` - output file where captured keys are written

## Requirements

- Python 3.8+
- `pynput`

Install the dependency with:

```powershell
pip install pynput
```

## How To Run

Run the script from the project folder:

```powershell
python main.py
```

The script will keep listening until you stop it manually.

## Current Behavior

The listener writes pressed keys into `log.txt` and converts some special keys:

- `Space` becomes a space character
- `Enter` becomes a new line
- `Tab` becomes a tab
- Several control keys such as `Shift`, `Ctrl`, `Alt`, `Caps Lock`, `Esc`, and `Delete` are ignored

## Limitations

- This is a basic educational script and does not include error handling
- The output file grows continuously until cleared
- Key handling is minimal and may not behave consistently across all platforms

## Safer Improvement Ideas

- Add a visible console notice while the listener is running
- Record only approved test input instead of all keys
- Add a stop key or time limit
- Write logs with timestamps for debugging purposes
- Ignore sensitive fields entirely in future versions

## License

This repository includes a custom restrictive license in `LICENSE`.
It is not released under MIT or another permissive open-source license.
