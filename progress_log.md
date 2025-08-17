# Progress Log for Market Marker Simulator

The intention of this document is to log decisions made and progress as it happens, so that I can look back and switch things if they become problematic later. I am starting this doc 4 days after starting the Project, so the first few days of decision making are excluded.

## August 16th - Sunday

- Today you got your UI client talking to your engine over sockets (the connection refused error was fixed). Then when the graph window popped up, you hit a Matplotlib GTK4 crash, so we tried switching the backend to TkAgg. That led to missing tkinter/ImageTk issues, which we fixed by explaining how to install python3-tk and either use the system’s python3-pil.imagetk package or reinstall Pillow with pip so ImageTk is available.

Command I used `sudo apt install python3-tk & sudo apt install python3-pil.imagetk` alternative for second command that is allegedly cleaner as pip likely has a newer version `pip install --upgrade --force-reinstall pillow`. Sticking with first command for now because it works.


