import tkinter as tk
from tkinter import messagebox
from knight_tour import KnightTour

# --- Constants for easy configuration ---
# Aesthetics
MAX_CANVAS_SIZE = 600  # The canvas will not exceed this size in pixels
BOARD_COLOR_1 = "#DDB88C"
BOARD_COLOR_2 = "#A66D4F"
TEXT_COLOR = "white"
LINE_COLOR = "#B91C1C"
FONT_DEFAULT = ("Helvetica", 12)

# Functionality
ANIMATION_DELAY_MS = 50 # Speeding it up a bit for larger boards

class KnightTourGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Knight's Tour Visualizer")
        self.master.resizable(False, False)

        self.path = None
        self.step = 0
        self.cell_size = 0  # NEW: This will be calculated dynamically
        self.n = 0          # Will be set from user input

        self.status_var = tk.StringVar()
        self.status_var.set("Ready. Enter settings and press Start.")

        self._create_widgets()
        self.draw_board(8) # Draw a default 8x8 board

    def _create_widgets(self):
        """Creates and arranges all the GUI widgets."""
        settings_frame = tk.Frame(self.master, padx=10, pady=10)
        settings_frame.pack()

        # --- NEW: Dropdown for Board Size ---
        tk.Label(settings_frame, text="Board Size:", font=FONT_DEFAULT).grid(row=0, column=0, sticky="w", padx=5)
        self.n_var = tk.StringVar(self.master)
        board_size_options = [str(i) for i in range(5, 26)] # Options from 5x5 to 25x25
        self.n_var.set("8") # Default value
        self.option_menu_n = tk.OptionMenu(settings_frame, self.n_var, *board_size_options)
        self.option_menu_n.config(font=FONT_DEFAULT, width=5)
        self.option_menu_n.grid(row=0, column=1, padx=5)

        tk.Label(settings_frame, text="Start X:", font=FONT_DEFAULT).grid(row=0, column=2, sticky="w", padx=5)
        self.entry_x = tk.Entry(settings_frame, width=5, font=FONT_DEFAULT)
        self.entry_x.grid(row=0, column=3, padx=5)
        self.entry_x.insert(0, "0")

        tk.Label(settings_frame, text="Start Y:", font=FONT_DEFAULT).grid(row=0, column=4, sticky="w", padx=5)
        self.entry_y = tk.Entry(settings_frame, width=5, font=FONT_DEFAULT)
        self.entry_y.grid(row=0, column=5, padx=5)
        self.entry_y.insert(0, "0")
        
        self.start_button = tk.Button(settings_frame, text="Start Tour", font=FONT_DEFAULT, command=self.start_tour)
        self.start_button.grid(row=0, column=6, padx=20)

        self.canvas = tk.Canvas(self.master, width=8*50, height=8*50, bg="white")
        self.canvas.pack(pady=10, padx=10)
        
        status_bar = tk.Label(self.master, textvariable=self.status_var, font=("Helvetica", 10), bd=1, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def draw_board(self, n):
        """Draws the board with dynamically calculated cell size."""
        # --- MODIFIED: Dynamic Cell Size Calculation ---
        self.cell_size = MAX_CANVAS_SIZE // n # Use integer division
        
        self.canvas.delete("all")
        canvas_size = n * self.cell_size
        self.canvas.config(width=canvas_size, height=canvas_size)

        for row in range(n):
            for col in range(n):
                x1, y1 = col * self.cell_size, row * self.cell_size
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size
                color = BOARD_COLOR_1 if (row + col) % 2 == 0 else BOARD_COLOR_2
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")

    def start_tour(self):
        """Validates input, prepares the board, and starts the tour."""
        try:
            # --- MODIFIED: Get n from the dropdown variable ---
            n = int(self.n_var.get())
            start_x = int(self.entry_x.get())
            start_y = int(self.entry_y.get())
            
            if not (0 <= start_x < n and 0 <= start_y < n):
                messagebox.showerror("Invalid Input", f"Start coordinates must be between 0 and {n-1}.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid integers for start coordinates.")
            return

        self.n = n
        self.start_button.config(state=tk.DISABLED)
        self.draw_board(n)
        
        self.status_var.set(f"Calculating path for {n}x{n} board...")
        self.master.update_idletasks()

        solver = KnightTour(n, start_x, start_y)
        self.path = solver.solve()
        
        if self.path is None:
            self.status_var.set("Tour failed. Algorithm could not find a solution.")
            messagebox.showinfo("Result", "The algorithm could not find a complete tour from this starting position.")
            self.start_button.config(state=tk.NORMAL)
            return

        self.step = 0
        self.update_animation()

    def update_animation(self):
        """Draws one step of the tour, using the dynamic cell_size."""
        if self.step >= len(self.path):
            self.status_var.set("Tour complete!")
            self.start_button.config(state=tk.NORMAL)
            return

        self.status_var.set(f"Animating move {self.step + 1}/{self.n * self.n}")
        
        # --- MODIFIED: Dynamic Font and Coordinate Calculation ---
        row, col = self.path[self.step]
        center_x = col * self.cell_size + self.cell_size / 2
        center_y = row * self.cell_size + self.cell_size / 2
        
        # Adjust font size based on cell size for readability
        font_size = max(8, int(self.cell_size / 3))
        font_bold = ("Helvetica", font_size, "bold")
        
        self.canvas.create_text(
            center_x, center_y, text=str(self.step), font=font_bold, fill=TEXT_COLOR
        )
        
        if self.step > 0:
            prev_row, prev_col = self.path[self.step - 1]
            prev_center_x = prev_col * self.cell_size + self.cell_size / 2
            prev_center_y = prev_row * self.cell_size + self.cell_size / 2
            
            self.canvas.create_line(
                prev_center_x, prev_center_y, center_x, center_y,
                fill=LINE_COLOR, width=max(2, self.cell_size/15), capstyle=tk.ROUND
            )
        
        self.step += 1
        self.master.after(ANIMATION_DELAY_MS, self.update_animation)

# --- Main application entry point ---
if __name__ == "__main__":
    root = tk.Tk()
    app = KnightTourGUI(root)
    root.mainloop()