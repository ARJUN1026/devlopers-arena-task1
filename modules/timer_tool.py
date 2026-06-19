"""Timer and stopwatch module."""
import time
from modules.utils import clear_screen, pause, print_header, get_menu_choice


class TimerTool:
    def menu(self):
        while True:
            clear_screen(); print_header("TIMER & STOPWATCH")
            print("1. Countdown Timer")
            print("2. Stopwatch")
            print("3. Back to Main Menu")
            choice = get_menu_choice("Enter choice (1-3): ", 1, 3)
            if choice == 1: self.countdown()
            elif choice == 2: self.stopwatch()
            else: break

    def countdown(self):
        clear_screen(); print_header("COUNTDOWN TIMER")
        try:
            seconds = int(input("Enter seconds: ").strip())
            if seconds <= 0: raise ValueError
        except ValueError:
            print("Please enter a positive integer."); pause(); return
        print("Timer started. Press Ctrl+C to stop early.")
        try:
            while seconds > 0:
                mins, secs = divmod(seconds, 60)
                print(f"\rTime left: {mins:02d}:{secs:02d}", end="")
                time.sleep(1)
                seconds -= 1
            print("\n⏰ Time's up!")
        except KeyboardInterrupt:
            print("\nTimer stopped.")
        pause()

    def stopwatch(self):
        clear_screen(); print_header("STOPWATCH")
        input("Press Enter to start stopwatch...")
        start = time.time()
        input("Stopwatch running. Press Enter to stop...")
        elapsed = time.time() - start
        mins, secs = divmod(int(elapsed), 60)
        print(f"Elapsed time: {mins:02d}:{secs:02d}.{int((elapsed % 1)*100):02d}")
        pause()
