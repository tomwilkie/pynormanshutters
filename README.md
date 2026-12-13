# Client Library and CLI for Norman PerfectTilt Motorized Shutters
[![CI](https://github.com/tomwilkie/pynormanshutters/actions/workflows/ci.yml/badge.svg)](https://github.com/tomwilkie/pynormanshutters/actions/workflows/ci.yml) [![Coverage](https://codecov.io/gh/tomwilkie/pynormanshutters/graph/badge.svg)](https://codecov.io/gh/tomwilkie/pynormanshutters)

This project provides a client library and command-line interface (CLI) to interact with
Norman PerfectTilt motorized shutters. The CLI allows you to perform various actions such 
as retrieving information about windows, rooms, scenes, schedules, and controlling the 
shutters to open or close them fully.

## Requirements
* Python 3.x
* requests library

## Installation
1. Clone the repository or download the script:
```sh
git clone https://github.com/tomwilkie/pynormanshutters.git
cd pynormanshutters
```
1. Install the required Python library:
```sh
pip install requests
```

## Usage
To use the CLI, run the motorized_shutters_cli.py script with the appropriate arguments:
```sh
python main.py <address> <command>
```

## Commands
* get_window_info: Retrieve information about the windows.
* get_room_info: Retrieve information about the rooms.
* get_scene_info: Retrieve information about the scenes.
* get_schedule_info: Retrieve information about the schedules.
* fullclose: Fully close the shutters.
* fullopen: Fully open the shutters.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any changes.
