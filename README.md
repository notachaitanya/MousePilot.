# MousePilot

A Python-based, context-aware mouse automation tool that turns additional mouse buttons into desktop shortcuts and application controls.

MousePilot is designed to make everyday computer interactions faster by allowing a single mouse to perform different actions depending on the active application.

**Repository:** [github.com/notachaitanya/MousePilot](https://github.com/notachaitanya/MousePilot)

## Hardware

- **Mouse:** Zebronics Jaguar V
- **Connectivity:** 2.4 GHz Wireless and Bluetooth
- **Additional buttons:** Forward (X2), Backward (X1), Middle Click

## Features

- Launch Visual Studio Code directly from the desktop.
- Run code in VS Code using a mouse shortcut.
- Stop code execution using a mouse shortcut.
- Activate the Helen AI assistant using the middle mouse button.
- Detect the active application and execute context-specific actions.
- Simulate keyboard shortcuts through mouse inputs.

## Mouse Button Mapping

| Mouse Button | Action | Application Context |
|---|---|---|
| X2 (Forward) | Open Visual Studio Code | Desktop |
| X2 (Forward) | Run Code (`Ctrl + Alt + N`) | VS Code |
| X1 (Backward) | Stop Code (`Ctrl + Alt + M`) | VS Code |
| Middle Button (Hold) | Activate Helen (`Ctrl + .`) | Global |

## Technologies Used

- **Python** – Core programming language.
- **pynput** – Mouse event detection and keyboard input simulation.
- **PyWin32** – Windows API integration for detecting active applications and window information.
- **subprocess** – Launching external applications.

## How It Works

MousePilot continuously listens for mouse events in the background.

When a mouse button is pressed:

1. Detects which mouse button was pressed or released.
2. Identifies the currently active Windows application.
3. Retrieves the active window title and window class.
4. Determines which action corresponds to the button and application.
5. Executes the appropriate keyboard shortcut or application launch command.

This makes the mouse context-aware: the same physical button can perform different actions depending on which application is active.

## Installation

### Requirements

- Windows 10 / Windows 11
- Python 3.10 or newer
- Zebronics Jaguar V or a mouse with compatible additional buttons

### Clone the Repository

```bash
git clone https://github.com/notachaitanya/MousePilot.git
cd MousePilot
```

### Install Dependencies

```bash
pip install pynput pywin32
```

## Configuration

Set the Visual Studio Code executable path in the Python script according to your installation:

```python
vscode_path = r"C:\Users\YOUR_USERNAME\AppData\Local\Programs\Microsoft VS Code\Code.exe"
```

Make sure the configured keyboard shortcuts match your VS Code setup.

## Run

```bash
python mouseController.py
```

Keep the script running while using the mouse automation features.

## Future Improvements

- Support for more desktop applications.
- Customizable mouse button mappings.
- Application-specific automation profiles.
- Background startup and system tray support.
- Configuration interface for managing shortcuts.
- Deeper integration with Helen AI.

## Project Status

Currently under development. Core mouse event detection, active-window identification, and context-aware shortcut automation are being implemented and tested.

## Contributing

Suggestions, bug reports, and contributions are welcome.

Feel free to open an issue or submit a pull request.

## Author

**NotaChaitanya**

GitHub: [@notachaitanya](https://github.com/notachaitanya)

---

Built to make a mouse do more than just click.
