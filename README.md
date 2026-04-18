# Hollywood Hacker Simulator

A highly entertaining, immersive terminal simulation built with Python and Flet. This application makes you look like a cinematic hacker by instantly generating complex-looking C++ code on a dark terminal screen every time you press a key. 

## Features

* **Cinematic Typing Speed:** Pressing a single key outputs a large chunk of highly technical code like memory allocation, sockets, hex arrays, giving the illusion of superhuman typing speed.
* **Immersive UI:** A dark terminal aesthetic featuring a monospace "Consolas" font and bright green text.
* **Auto-Scrolling:** Utilizes a dynamic `ListView` that automatically scrolls to the bottom as new lines of code are injected.
* **Dramatic Reveal:** A hidden "ACCESS GRANTED" message dynamically overlays the terminal when the 'Enter' key is pressed, completing the cinematic experience.
* **Global Keyboard Listener:** Captures keystrokes anywhere within the application window without needing a dedicated text input field.

## Technologies Used

Python 3: Core programming language.
flet: UI framework used to render the application.
Specifically utilizes page.on_keyboard_event for global input interception.
Uses Stack to layer UI elements that is overlaying the success message on top of the terminal.


## Prerequisites

Before running this application, ensure you have **Python 3.8+** installed on your system. 
You will also need to install the Flet library:

```bash
pip install flet
