# Alarm

A simple Python alarm clock script that plays a sound when the current system time matches the alarm time.

## Files

- `alarm.py` - main Python script.
- `mixkit-classic-alarm-995.wav` - alarm sound file used by the script.

## Requirements

- Python 3.x
- `playsound` Python package

## Installation

1. Install Python 3 if it is not already installed.
2. Install the required package:

```bash
pip install playsound
```

## Usage

1. Open a terminal in the project folder.
2. Run the script:

```bash
python alarm.py
```

3. Enter the alarm time in `HH:MM:SS` format when prompted.
4. Keep the terminal open until the alarm time is reached.
5. When the time matches, the script prints `Wake Up!` and plays the alarm sound.

## Notes

- Ensure `mixkit-classic-alarm-995.wav` is in the same folder as `alarm.py`.
- The script compares the alarm time against your system clock.
- If you want to use a different sound file, update the filename in `alarm.py`.

## License

This project is provided as-is for learning and personal use.
