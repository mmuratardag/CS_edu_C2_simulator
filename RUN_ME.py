import subprocess
import platform
import time
import os
import signal
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from pynput.keyboard import Key, Controller

# --- Configuration ---
SERVER_SCRIPT = "server.py"
CLIENT_SCRIPT = "client.py"
SIMULATOR_SCRIPT = "type_simulator.py"
PYTHON_EXEC = "python" # or "python3" depending on your system

# --- UI Setup ---
console = Console()
processes = {}

def get_start_command(script_name):
    """Returns the platform-specific command to open a new terminal."""
    system = platform.system()
    command = f"{PYTHON_EXEC} {script_name}"
    
    if system == "Windows":
        return f"start cmd /k {command}"
    elif system == "Darwin": # macOS
        return f"""osascript -e 'tell app "Terminal" to do script "{command}"'"""
    elif system == "Linux":
        # This assumes GNOME Terminal. Users might need to change it.
        # Other options: "konsole -e", "xterm -e"
        return f"gnome-terminal -- {command}"
    else:
        return None

def open_text_editor():
    """Opens a default text editor to act as a safe typing target."""
    system = platform.system()
    editor_command = ""
    if system == "Windows":
        editor_command = "notepad.exe"
    elif system == "Darwin":
        editor_command = "open -a TextEdit"
    elif system == "Linux":
        editor_command = "lowriter" 

    if editor_command:
        console.print(f"\n[bold cyan]📝 Opening a text editor as a safe target...[/bold cyan]")
        try:
            # Use Popen to run in the background without blocking
            subprocess.Popen(editor_command, shell=True)
            return True
        except Exception as e:
            console.print(f"[bold red]❌ Failed to open text editor: {e}[/bold red]")
            return False
    return False

def start_all_services():
    """Starts the server, client, a text editor, and the simulator."""
    console.print("\n[bold cyan]🚀 Starting all services...[/bold cyan]")
    
    # --- Start Server and Client First ---
    services_to_start = {"Server": SERVER_SCRIPT, "Client": CLIENT_SCRIPT}
    for name, script in services_to_start.items():
        command = get_start_command(script)
        if not command:
            console.print(f"[bold red]Unsupported OS for automatic terminal launch.[/bold red]")
            return
        try:
            p = subprocess.Popen(command, shell=True, preexec_fn=os.setsid if platform.system() != "Windows" else None)
            processes[name] = p.pid
            console.print(f"  ✅ Started [bold green]{name}[/bold green] (PID: {p.pid})")
            time.sleep(1)
        except Exception as e:
            console.print(f"  ❌ Failed to start [bold red]{name}[/bold red]: {e}")
            return

    # --- Open Text Editor as a Target ---
    if not open_text_editor():
        console.print("[bold red]Could not open a text editor. Aborting simulator start.[/bold red]")
        return
    
    console.print("[bold cyan]⏳ Waiting for editor to gain focus...[/bold cyan]")
    for i in range(5, 0, -1):
        console.print(f"   Starting simulator in {i}...", end="\r")
        time.sleep(1)
    console.print("                                 ", end="\r") # Clear the line
    
    # --- Start the Simulator Last ---
    console.print("[bold cyan]🤖 Starting the typing simulator in the background...[/bold cyan]")
    try:
        # Run simulator as a direct child process, not in a new terminal
        sim_command = [PYTHON_EXEC, SIMULATOR_SCRIPT]
        p = subprocess.Popen(sim_command, preexec_fn=os.setsid if platform.system() != "Windows" else None)
        processes["Simulator"] = p.pid
        console.print(f"  ✅ Started [bold green]Simulator[/bold green] (PID: {p.pid})")
    except Exception as e:
        console.print(f"  ❌ Failed to start [bold red]Simulator[/bold red]: {e}")
    
    console.print("\n[bold green]All services are running.[/bold green]")


def stop_all_services():
    """Stops all tracked services using platform-specific commands."""
    console.print("\n[bold yellow]🛑 Stopping all services...[/bold yellow]")

    # On Linux/macOS, pkill is more reliable for processes started in new terminals.
    if platform.system() != "Windows":
        scripts_to_kill = [SERVER_SCRIPT, CLIENT_SCRIPT, SIMULATOR_SCRIPT]
        for script in scripts_to_kill:
            try:
                # Use pkill to find and kill processes running the specific scripts.
                # The '-f' flag matches against the full command line.
                command = f"pkill -f {script}"
                # We run this and ignore the output. If it fails, the process wasn't running.
                subprocess.run(command, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                console.print(f"  ✅ Sent stop signal to processes for [bold green]{script}[/bold green]")
            except Exception as e:
                console.print(f"  ❌ Error trying to stop {script}: {e}")
    else:
        # The original PID-based method for Windows is generally effective.
        if not processes:
            console.print("[italic]No services are currently being tracked.[/italic]")
            return
        for name, pid in processes.items():
            try:
                subprocess.run(f"taskkill /PID {pid} /F /T", check=True, capture_output=True)
                console.print(f"  ✅ Stopped [bold green]{name}[/bold green] (PID: {pid})")
            except subprocess.CalledProcessError:
                console.print(f"  [italic yellow]Service {name} (PID: {pid}) was already stopped or couldn't be found.[/italic yellow]")
            except Exception as e:
                console.print(f"  ❌ Error stopping {name} (PID: {pid}): {e}")

    processes.clear()
    console.print("\n[bold green]All tracked services have been stopped.[/bold green]")


def save_and_close_editor():
    """Saves the content in LibreOffice Writer and closes it on Linux."""
    if platform.system() == "Linux":
        console.print("\n[bold cyan]💾 Saving and closing the text editor...[/bold cyan]")
        try:
            keyboard = Controller()
            
            # Give focus to the editor window. This is crucial.
            time.sleep(2)

            # Simulate Ctrl+S to trigger the 'Save' or 'Save As' dialog
            console.print("  - Sending 'Save' command (Ctrl+S)...")
            keyboard.press(Key.ctrl)
            keyboard.press('s')
            keyboard.release('s')
            keyboard.release(Key.ctrl)
            time.sleep(2)  # Wait for the save dialog to appear

            # Type the filename.
            console.print("  - Typing filename 'text_logs.txt'...")
            keyboard.type("text_logs.txt")
            time.sleep(1)

            # Press Enter to confirm the save operation
            console.print("  - Confirming save...")
            keyboard.press(Key.enter)
            keyboard.release(Key.enter)
            time.sleep(2)  # Wait for the file to be saved

            # Press Alt+F4 to close the application
            console.print("  - Sending 'Close' command (Alt+F4)...")
            keyboard.press(Key.alt)
            keyboard.press(Key.f4)
            keyboard.release(Key.f4)
            keyboard.release(Key.alt)
            console.print("  ✅ Editor close command sent.")

        except Exception as e:
            console.print(f"[bold red]❌ Failed to automate saving and closing the editor: {e}[/bold red]")
            console.print("[bold yellow]Please close LibreOffice Writer manually.[/bold yellow]")


def print_menu():
    """Prints the main menu panel."""
    menu_text = """
[bold]1.[/bold] Start All Services
   [italic yellow](This will open 2 new terminal windows & a text editor.
   Another terminal process will run in the background.
   NOTE THAT anything you type in the text editor will be logged.
   That means your keyboard strokes will be stored on a .csv file and will also be displayed on the dashboard for demonstration purposes.
   ⚡ ⚡ ⛔ Typing sensitive info is NOT RECOMMENDED 💀 ☣️ ☢️ 💀 ⛔ ⚡ ⚡ 
   The dashboard available at http://127.0.0.1:5000/ will display your keystrokes.)[/italic yellow]
[bold]2.[/bold] Stop All Services
    [italic yellow](This will stop the processes in all opened terminals and the text editor.
    Come back to this terminal window; choose 2 and press Enter.)[/italic yellow]
[bold]3.[/bold] Exit
    [italic yellow](This will close all opened terminals and the text editor.)[/italic yellow]
    """
    console.print(Panel(menu_text, title="[bold blue]C2 Project Manager[/bold blue]", subtitle="Choose an option"))

def main():
    """Main application loop."""
    try:
        while True:
            print_menu()
            choice = Prompt.ask("[bold]Enter your choice >[/bold]", choices=["1", "2", "3"], show_choices=True)
            
            if choice == "1":
                start_all_services()
            elif choice == "2":
                stop_all_services()
            elif choice == "3":
                if processes:
                    save_and_close_editor()
                    stop_all_services()
                console.print("\n[bold]Goodbye![/bold] 👋")
                break
            console.print("\n" + "="*40 + "\n")
    except KeyboardInterrupt:
        if processes:
            stop_all_services()
        console.print("\n[bold]Interrupted. Shutting down. Goodbye![/bold] 👋")


if __name__ == "__main__":
    main()