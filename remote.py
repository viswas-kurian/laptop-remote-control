import pyautogui
import sys
import os
import platform

def execute_command(command):
    if command == "volume_up":
        # This simulates pressing the 'volume up' key on your keyboard
        pyautogui.press('volumeup')
        print("Increasing Volume...")
        
    elif command == "volume_down":
        pyautogui.press('volumedown')
        print("Decreasing Volume...")
        
    elif command == "mute":
        pyautogui.press('volumemute')
        print("Toggling Mute...")

    elif command == "screenshot":
        # Takes a screenshot and saves it in the folder
        my_screenshot = pyautogui.screenshot()
        my_screenshot.save('screen.png')
        print("Screenshot saved!")

    elif command == "shutdown":
        print("Shutdown requested...")
        try:
            if platform.system() == "Windows":
                # Immediate shutdown on Windows
                os.system("shutdown /s /t 0")
            else:
                # Unix-like systems
                os.system("shutdown -h now")
        except Exception as e:
            print("Shutdown failed:", e)

    elif command == "sleep":
        print("Sleep requested...")
        try:
            if platform.system() == "Windows":
                # Try to use the Windows API to suspend
                try:
                    import ctypes
                    # SetSuspendState(hibernate, forceCritical, disableWakeEvent)
                    ctypes.windll.powrprof.SetSuspendState(False, True, False)
                except Exception:
                    # Fallback to rundll32 if the API call fails
                    os.system("rundll32.exe powrprof.dll,SetSuspendState Sleep")
            else:
                # Try systemctl, then pm-suspend as a fallback
                if os.system("systemctl suspend") != 0:
                    os.system("pm-suspend")
        except Exception as e:
            print("Sleep failed:", e)

# This part allows Node.js to send words to this script later
if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_command = sys.argv[1]
        execute_command(target_command)
    else:
        print("No command received.")