import time
import httpx
import platform
from datetime import datetime
from config import API_URL, POLL_INTERVAL, CHILD_ID, SCHOOL_START, SCHOOL_END, BREAK_START, BREAK_END
from whitelist import is_learning

def get_active_window():
    """Get the current active window title and process name."""
    system = platform.system()

    if system == "Windows":
        try:
            import win32gui
            import win32process
            import psutil
            hwnd = win32gui.GetForegroundWindow()
            title = win32gui.GetWindowText(hwnd)
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            process = psutil.Process(pid).name()
            return title, process
        except Exception as e:
            return "unknown", "unknown"

    elif system == "Linux":
        try:
            import subprocess
            # Get active window title on Linux
            title = subprocess.check_output(
                ["xdotool", "getactivewindow", "getwindowname"],
                stderr=subprocess.DEVNULL
            ).decode().strip()
            return title, "linux-app"
        except:
            return "Focus Coach Running", "focuscoach"

    return "unknown", "unknown"

def is_school_time():
    """Check if we are within school hours and not on break."""
    now = datetime.now()
    hour = now.hour

    if hour < SCHOOL_START or hour >= SCHOOL_END:
        return False

    if BREAK_START <= hour < BREAK_END:
        return False

    return True

def send_event(event_type: str, app_name: str):
    """Send an activity event to the backend."""
    try:
        response = httpx.post(
            f"{API_URL}/events/activity",
            json={
                "child_id": CHILD_ID,
                "event_type": event_type,
                "app_name": app_name
            },
            timeout=5
        )
        print(f"Event sent: {event_type} — {app_name} — status {response.status_code}")
    except Exception as e:
        print(f"Could not reach server: {e}")

def send_heartbeat():
    """Tell the server the agent is still running."""
    try:
        httpx.post(
            f"{API_URL}/events/heartbeat",
            json={"child_id": CHILD_ID},
            timeout=5
        )
    except:
        pass

def run():
    print(f"Focus Coach Agent started — monitoring child {CHILD_ID}")
    print(f"School hours: {SCHOOL_START}:00 — {SCHOOL_END}:00")
    print(f"Break time: {BREAK_START}:00 — {BREAK_END}:00")

    last_state = None
    last_heartbeat = time.time()

    while True:
        try:
            # Send heartbeat every 30 seconds
            if time.time() - last_heartbeat >= 30:
                send_heartbeat()
                last_heartbeat = time.time()

            # Only monitor during school hours
            if not is_school_time():
                print(f"Outside school hours — sleeping...")
                time.sleep(60)
                continue

            # Get what the child is doing
            title, process = get_active_window()
            learning = is_learning(title, process)
            current_state = "focused" if learning else "distracted"

            print(f"[{datetime.now().strftime('%H:%M:%S')}] {title[:40]} — {current_state.upper()}")

            # Only send event when state changes
            if current_state != last_state:
                if current_state == "distracted":
                    send_event("TAB_SWITCH_AWAY", title)
                else:
                    send_event("RETURN_TO_TASK", title)
                last_state = current_state

            time.sleep(POLL_INTERVAL)

        except KeyboardInterrupt:
            print("Agent stopped.")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    run()