

import tkinter as tk
from tkinter import ttk
import time
import threading
from collections import deque


# SECTION 1 — PUZZLE DATASET
# 0 = empty cell. (Easy/Medium/Hard) × 4 puzzles each.


PUZZLES = {
    "Easy": [
        # Easy Puzzle 1
        [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9],
        ],
        # Easy Puzzle 2
        [
            [0, 0, 3, 0, 2, 0, 6, 0, 0],
            [9, 0, 0, 3, 0, 5, 0, 0, 1],
            [0, 0, 1, 8, 0, 6, 4, 0, 0],
            [0, 0, 8, 1, 0, 2, 9, 0, 0],
            [7, 0, 0, 0, 0, 0, 0, 0, 8],
            [0, 0, 6, 7, 0, 8, 2, 0, 0],
            [0, 0, 2, 6, 0, 9, 5, 0, 0],
            [8, 0, 0, 2, 0, 3, 0, 0, 9],
            [0, 0, 5, 0, 1, 0, 3, 0, 0],
        ],
        # Easy Puzzle 3
        [
            [2, 0, 0, 3, 0, 0, 0, 0, 0],
            [8, 0, 4, 0, 6, 2, 0, 0, 3],
            [0, 1, 3, 8, 0, 0, 2, 0, 0],
            [0, 0, 0, 0, 2, 0, 3, 9, 0],
            [5, 0, 7, 0, 0, 0, 6, 2, 1],
            [0, 3, 2, 0, 0, 6, 0, 0, 0],
            [0, 2, 0, 0, 0, 9, 1, 4, 0],
            [6, 0, 1, 2, 5, 0, 8, 0, 9],
            [0, 0, 0, 0, 0, 1, 0, 0, 2],
        ],
        # Easy Puzzle 4
        [
            [0, 0, 0, 2, 6, 0, 7, 0, 1],
            [6, 8, 0, 0, 7, 0, 0, 9, 0],
            [1, 9, 0, 0, 0, 4, 5, 0, 0],
            [8, 2, 0, 1, 0, 0, 0, 4, 0],
            [0, 0, 4, 6, 0, 2, 9, 0, 0],
            [0, 5, 0, 0, 0, 3, 0, 2, 8],
            [0, 0, 9, 3, 0, 0, 0, 7, 4],
            [0, 4, 0, 0, 5, 0, 0, 3, 6],
            [7, 0, 3, 0, 1, 8, 0, 0, 0],
        ],
    ],
    "Medium": [
        # Medium Puzzle 1
        [
            [0, 0, 0, 6, 0, 0, 4, 0, 0],
            [7, 0, 0, 0, 0, 3, 6, 0, 0],
            [0, 0, 0, 0, 9, 1, 0, 8, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 5, 0, 1, 8, 0, 0, 0, 3],
            [0, 0, 0, 3, 0, 6, 0, 4, 5],
            [0, 4, 0, 2, 0, 0, 0, 6, 0],
            [9, 0, 3, 0, 0, 0, 0, 0, 0],
            [0, 2, 0, 0, 0, 0, 1, 0, 0],
        ],
        # Medium Puzzle 2
        [
            [0, 2, 0, 6, 0, 8, 0, 0, 0],
            [5, 8, 0, 0, 0, 9, 7, 0, 0],
            [0, 0, 0, 0, 4, 0, 0, 0, 0],
            [3, 7, 0, 0, 0, 0, 5, 0, 0],
            [6, 0, 0, 0, 0, 0, 0, 0, 4],
            [0, 0, 8, 0, 0, 0, 0, 1, 3],
            [0, 0, 0, 0, 2, 0, 0, 0, 0],
            [0, 0, 9, 8, 0, 0, 0, 3, 6],
            [0, 0, 0, 3, 0, 6, 0, 9, 0],
        ],
        # Medium Puzzle 3
        [
            [0, 0, 0, 0, 0, 0, 9, 0, 7],
            [0, 0, 0, 4, 2, 0, 1, 8, 0],
            [0, 0, 0, 7, 0, 5, 0, 2, 6],
            [1, 0, 0, 9, 0, 4, 0, 0, 0],
            [0, 5, 0, 0, 0, 0, 0, 4, 0],
            [0, 0, 0, 5, 0, 7, 0, 0, 9],
            [9, 2, 0, 1, 0, 8, 0, 0, 0],
            [0, 3, 4, 0, 5, 9, 0, 0, 0],
            [5, 0, 7, 0, 0, 0, 0, 0, 0],
        ],
        # Medium Puzzle 4
        [
            [0, 0, 5, 3, 0, 0, 0, 0, 0],
            [8, 0, 0, 0, 0, 0, 0, 2, 0],
            [0, 7, 0, 0, 1, 0, 5, 0, 0],
            [4, 0, 0, 0, 0, 5, 3, 0, 0],
            [0, 1, 0, 0, 7, 0, 0, 0, 6],
            [0, 0, 3, 2, 0, 0, 0, 8, 0],
            [0, 6, 0, 5, 0, 0, 0, 0, 9],
            [0, 0, 4, 0, 0, 0, 0, 3, 0],
            [0, 0, 0, 0, 0, 9, 7, 0, 0],
        ],
    ],
    "Hard": [
        # Hard Puzzle 1
        [
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 3, 0, 8, 5],
            [0, 0, 1, 0, 2, 0, 0, 0, 0],
            [0, 0, 0, 5, 0, 7, 0, 0, 0],
            [0, 0, 4, 0, 0, 0, 1, 0, 0],
            [0, 9, 0, 0, 0, 0, 0, 0, 0],
            [5, 0, 0, 0, 0, 0, 0, 7, 3],
            [0, 0, 2, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 4, 0, 0, 0, 9],
        ],
        # Hard Puzzle 2
        [
            [0, 0, 0, 0, 0, 0, 0, 1, 2],
            [0, 0, 0, 0, 3, 5, 0, 0, 0],
            [0, 0, 0, 6, 0, 0, 0, 7, 0],
            [7, 0, 0, 0, 0, 0, 3, 0, 0],
            [0, 0, 0, 4, 0, 0, 8, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 2, 0, 0, 0, 0],
            [0, 8, 0, 0, 0, 0, 0, 4, 0],
            [0, 5, 0, 0, 0, 0, 6, 0, 0],
        ],
        # Hard Puzzle 3
        [
            [8, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 3, 6, 0, 0, 0, 0, 0],
            [0, 7, 0, 0, 9, 0, 2, 0, 0],
            [0, 5, 0, 0, 0, 7, 0, 0, 0],
            [0, 0, 0, 0, 4, 5, 7, 0, 0],
            [0, 0, 0, 1, 0, 0, 0, 3, 0],
            [0, 0, 1, 0, 0, 0, 0, 6, 8],
            [0, 0, 8, 5, 0, 0, 0, 1, 0],
            [0, 9, 0, 0, 0, 0, 4, 0, 0],
        ],
        # Hard Puzzle 4  ← FIX: was all zeros (blank board); replaced with a real hard puzzle
        [
            [0, 0, 0, 7, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 4, 3, 0, 2, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 3, 0],
            [7, 5, 0, 0, 0, 0, 0, 6, 4],
            [0, 4, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 4, 0, 0, 9, 0, 0, 5],
            [0, 0, 0, 0, 0, 0, 0, 0, 8],
            [0, 0, 0, 0, 8, 6, 0, 0, 0],
        ],
    ],
}


# =============================================================================
# SECTION 2 — CSP STRUCTURE
# =============================================================================

def build_neighbors():
    """
    Pre-compute every cell's peers (same row, column, and 3×3 box).
    Returns a dict: {(row, col): set of (row2, col2)}.
    """
    neighbors = {}
    for row in range(9):
        for col in range(9):
            cell = (row, col)
            peers = set()
            for c in range(9):
                if c != col:
                    peers.add((row, c))
            for r in range(9):
                if r != row:
                    peers.add((r, col))
            br, bc = (row // 3) * 3, (col // 3) * 3
            for r in range(br, br + 3):
                for c in range(bc, bc + 3):
                    if (r, c) != cell:
                        peers.add((r, c))
            neighbors[cell] = peers
    return neighbors



NEIGHBORS = build_neighbors()


def grid_to_domains(grid):
    """
    Convert a 9×9 grid to a domain dict.
    Given cells get a singleton domain; empty cells get {1..9}.
    """
    domains = {}
    for row in range(9):
        for col in range(9):
            v = grid[row][col]
            domains[(row, col)] = {v} if v != 0 else set(range(1, 10))
    return domains



# SECTION 3 — AC-3

def revise(domains, cell_i, cell_j):
    """
    Remove from cell_i's domain any value x with no valid y != x in cell_j's domain.
    Returns True if the domain was pruned.
    """
    to_remove = set()
    for x in domains[cell_i]:
        if not any(y != x for y in domains[cell_j]):
            to_remove.add(x)
    domains[cell_i] -= to_remove
    return bool(to_remove)


def ac3(domains):
    """
    Run AC-3 to enforce arc consistency across all cells.
    Returns False immediately if any domain becomes empty (contradiction).
    Modifies domains in place.
    """
    queue = deque(
        (cell, neighbor)
        for cell in domains
        for neighbor in NEIGHBORS[cell]
    )
    while queue:
        cell_i, cell_j = queue.popleft()
        if revise(domains, cell_i, cell_j):
            if not domains[cell_i]:
                return False
            for cell_k in NEIGHBORS[cell_i] - {cell_j}:
                queue.append((cell_k, cell_i))
    return True


def solve_ac3(grid):
    """
    Attempt to solve using AC-3 constraint propagation alone.
    If AC-3 cannot fully determine every cell, fall back to backtracking
    (with AC-3 used as the pre-processing step).
    Returns the solved 9×9 grid, or None on failure.
    """
    domains = grid_to_domains(grid)
    if not ac3(domains):
        return None
    if all(len(d) == 1 for d in domains.values()):
        return domains_to_grid(domains)
    # AC-3 alone could not finish — continue with backtracking
    initial = {cell: next(iter(d)) for cell, d in domains.items() if len(d) == 1}
    result = backtrack(initial, domains)
    return assignment_to_grid(result) if result else None



# SECTION 4 — BACKTRACKING SEARCH

def select_unassigned_variable(assignment, domains):
    """
    MRV heuristic: choose the unassigned cell with the fewest candidates.
    Fails fast by exposing contradictions early.
    """
    unassigned = [c for c in domains if c not in assignment]
    return min(unassigned, key=lambda c: len(domains[c]))


def is_consistent(cell, value, assignment):
    """Return True if no neighbor of 'cell' already holds 'value'."""
    return all(assignment.get(nb) != value for nb in NEIGHBORS[cell])


def backtrack(assignment, domains):
    """
    Recursive backtracking with MRV variable selection and Forward Checking.
    Domains are mutated in place and restored on failure — no deep-copy needed.
    Returns a complete assignment dict, or None on failure.
    """
    if len(assignment) == 81:
        return assignment

    cell = select_unassigned_variable(assignment, domains)

    for value in sorted(domains[cell]):
        if not is_consistent(cell, value, assignment):
            continue

        # Assign and lock domain
        assignment[cell] = value
        saved_domain = domains[cell]
        domains[cell] = {value}

        # Forward checking: prune 'value' from all unassigned neighbours
        pruned = {}
        conflict = False
        for nb in NEIGHBORS[cell]:
            if nb in assignment:
                continue
            if value in domains[nb]:
                domains[nb] = domains[nb] - {value}
                pruned.setdefault(nb, set()).add(value)
                if not domains[nb]:
                    conflict = True
                    break

        if not conflict:
            result = backtrack(assignment, domains)
            if result is not None:
                return result

        # Undo assignment and restore pruned domains
        del assignment[cell]
        domains[cell] = saved_domain
        for nb, vals in pruned.items():
            domains[nb] |= vals

    return None


def solve_backtracking(grid):
    """
    Solve using Backtracking Search with AC-3 pre-processing, MRV, and
    Forward Checking. Returns the solved 9×9 grid, or None on failure.
    """
    domains = grid_to_domains(grid)
    if not ac3(domains):
        return None
    if all(len(d) == 1 for d in domains.values()):
        return domains_to_grid(domains)
    initial = {cell: next(iter(d)) for cell, d in domains.items() if len(d) == 1}
    result = backtrack(initial, domains)
    return assignment_to_grid(result) if result else None



# SECTION 5 — UTILITY

def domains_to_grid(domains):
    """Convert a fully-solved domain dict (all singletons) to a 9×9 list."""
    grid = [[0] * 9 for _ in range(9)]
    for (r, c), d in domains.items():
        grid[r][c] = next(iter(d))
    return grid


def assignment_to_grid(assignment):
    """Convert a complete {(r,c): value} assignment to a 9×9 list."""
    grid = [[0] * 9 for _ in range(9)]
    for (r, c), v in assignment.items():
        grid[r][c] = v
    return grid


def copy_grid(grid):
    """Return a shallow row-copy of a 9×9 grid."""
    return [row[:] for row in grid]



# SECTION 6 — COLOUR CONSTANTS

BG_DARK      = "#0f0f1a"
BG_PANEL     = "#1a1a2e"
CELL_BG      = "#1e1e35"
CELL_GIVEN   = "#252540"
CELL_SOLVED  = "#0d2b3e"
CELL_HINT    = "#1a3a1a"
CELL_SELECT  = "#2a2a50"
ACCENT_BLUE  = "#4fc3f7"
ACCENT_GOLD  = "#ffd54f"
ACCENT_GREEN = "#81c784"
ACCENT_RED   = "#ef5350"
TEXT_BRIGHT  = "#e8eaf6"
TEXT_DIM     = "#7986cb"
TEXT_GIVEN   = "#ffffff"
TEXT_SOLVED  = "#4fc3f7"
TEXT_HINT    = "#a5d6a7"
TEXT_USER    = "#f48fb1"
BOX_BORDER   = "#4fc3f7"
CELL_BORDER  = "#2e2e4e"

FONT_CELL    = ("Courier New", 18, "bold")
FONT_LABEL   = ("Segoe UI", 10)
FONT_BTN     = ("Segoe UI", 10, "bold")
FONT_TIME    = ("Courier New", 11, "bold")
FONT_HEADING = ("Segoe UI", 9, "bold")



# SECTION 7 — GUI

class SudokuGUI:
    """Main application: manages the window, widgets, puzzle state, and solvers."""

    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku CSP Solver")
        self.root.configure(bg=BG_DARK)
        self.root.resizable(False, False)

        self.level_var     = tk.StringVar(value="Easy")
        self.puzzle_var    = tk.IntVar(value=0)
        self.algorithm_var = tk.StringVar(value="AC-3")

        self.current_puzzle_grid = None   # Original clue grid
        self.solution_grid       = None   # Cached solver result for Hint

        self.cell_vars      = [[tk.StringVar() for _ in range(9)] for _ in range(9)]
        self.cell_entries   = [[None] * 9  for _ in range(9)]
        self.cell_is_given  = [[False] * 9 for _ in range(9)]
        # "solved" | "hint" | "user" | ""
        self.cell_fill_type = [[""] * 9   for _ in range(9)]

        self._build_layout()
        self._load_puzzle()

    #  Layout 

    def _build_layout(self):
        outer = tk.Frame(self.root, bg=BG_DARK, padx=18, pady=18)
        outer.pack()

        # Title
        title_frame = tk.Frame(outer, bg=BG_DARK)
        title_frame.grid(row=0, column=0, columnspan=2, pady=(0, 14))
        tk.Label(title_frame, text="⬛ SUDOKU", font=("Courier New", 22, "bold"),
                 fg=ACCENT_BLUE, bg=BG_DARK).pack(side="left", padx=(0, 8))
        tk.Label(title_frame, text="CSP SOLVER", font=("Segoe UI", 14),
                 fg=TEXT_DIM, bg=BG_DARK).pack(side="left", pady=(6, 0))

        # Grid (left) + controls (right)
        grid_frame = tk.Frame(outer, bg=BG_DARK)
        grid_frame.grid(row=1, column=0, padx=(0, 20))
        self._build_grid(grid_frame)

        panel = tk.Frame(outer, bg=BG_PANEL, padx=16, pady=16)
        panel.grid(row=1, column=1, sticky="ns")
        self._build_controls(panel)

    def _build_grid(self, parent):
        """Create the 9×9 grid of Entry widgets, grouped into 3×3 boxes."""
        container = tk.Frame(parent, bg=BOX_BORDER, padx=2, pady=2)
        container.pack()

        for box_row in range(3):
            for box_col in range(3):
                box = tk.Frame(container, bg=BOX_BORDER,
                               highlightbackground=BOX_BORDER,
                               highlightthickness=2)
                box.grid(row=box_row, column=box_col,
                         padx=(0 if box_col == 0 else 2),
                         pady=(0 if box_row == 0 else 2))

                for lr in range(3):
                    for lc in range(3):
                        row, col = box_row * 3 + lr, box_col * 3 + lc
                        vcmd = (self.root.register(self._validate_cell_input), "%P")

                        entry = tk.Entry(
                            box,
                            textvariable=self.cell_vars[row][col],
                            width=2, font=FONT_CELL, justify="center",
                            bg=CELL_BG, fg=TEXT_BRIGHT,
                            insertbackground=ACCENT_BLUE,
                            relief="flat", bd=0,
                            highlightthickness=1,
                            highlightbackground=CELL_BORDER,
                            highlightcolor=ACCENT_BLUE,
                            validate="key", validatecommand=vcmd,
                        )
                        entry.grid(row=lr, column=lc, padx=1, pady=1, ipady=6)
                        entry.bind("<FocusIn>",
                                   lambda e, r=row, c=col: self._on_cell_focus(r, c))
                        entry.bind("<FocusOut>",
                                   lambda e, r=row, c=col: self._on_cell_blur(r, c))
                        entry.bind("<KeyRelease>",
                                   lambda e, r=row, c=col: self._on_cell_key(r, c))
                        self.cell_entries[row][col] = entry

    def _build_controls(self, parent):
        """Build difficulty selector, puzzle picker, algorithm picker, and buttons."""

        def section(text):
            tk.Label(parent, text=text, font=FONT_HEADING,
                     fg=ACCENT_BLUE, bg=BG_PANEL, anchor="w").pack(fill="x", pady=(14, 4))

        # Difficulty
        section("DIFFICULTY")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox",
                         fieldbackground=CELL_BG, background=CELL_BG,
                         foreground=TEXT_BRIGHT, arrowcolor=ACCENT_BLUE,
                         bordercolor=ACCENT_BLUE, darkcolor=BG_PANEL,
                         lightcolor=BG_PANEL, selectbackground=CELL_SELECT,
                         selectforeground=TEXT_BRIGHT)
        combo = ttk.Combobox(parent, textvariable=self.level_var,
                              values=["Easy", "Medium", "Hard"],
                              state="readonly", width=16, font=FONT_LABEL)
        combo.pack(fill="x")
        combo.bind("<<ComboboxSelected>>", self._on_level_changed)

        # Puzzle
        section("PUZZLE")
        for idx, label in enumerate(["Puzzle 1", "Puzzle 2", "Puzzle 3", "Puzzle 4"]):
            tk.Radiobutton(parent, text=label, variable=self.puzzle_var, value=idx,
                           command=self._on_puzzle_changed,
                           bg=BG_PANEL, fg=TEXT_BRIGHT, selectcolor=BG_DARK,
                           activebackground=BG_PANEL, activeforeground=ACCENT_BLUE,
                           font=FONT_LABEL, anchor="w",
                           highlightthickness=0, bd=0).pack(fill="x")

        # Algorithm
        section("ALGORITHM")
        for algo in ["AC-3", "Backtracking"]:
            tk.Radiobutton(parent, text=algo, variable=self.algorithm_var, value=algo,
                           bg=BG_PANEL, fg=TEXT_BRIGHT, selectcolor=BG_DARK,
                           activebackground=BG_PANEL, activeforeground=ACCENT_BLUE,
                           font=FONT_LABEL, anchor="w",
                           highlightthickness=0, bd=0).pack(fill="x")

        # Buttons
        section("ACTIONS")
        self._make_button(parent, "▶  SOLVE",  self._on_solve,
                          "#1a3a5c", ACCENT_GOLD,  "#1e4570")
        self._make_button(parent, "💡  HINT",  self._on_hint,
                          "#1a3d1a", ACCENT_GREEN, "#1e471e")
        self._make_button(parent, "↺  RESET",  self._on_reset,
                          "#3d1a1a", ACCENT_RED,   "#471e1e")

        # Time / status
        tk.Frame(parent, bg=BG_PANEL, height=12).pack()
        tk.Frame(parent, bg=CELL_BORDER, height=1).pack(fill="x")
        tk.Frame(parent, bg=BG_PANEL, height=8).pack()

        self.time_label = tk.Label(parent, text="Time: — seconds",
                                   font=FONT_TIME, fg=ACCENT_GOLD,
                                   bg=BG_PANEL, anchor="w")
        self.time_label.pack(fill="x")

        self.status_label = tk.Label(parent, text="", font=FONT_LABEL,
                                     fg=TEXT_DIM, bg=BG_PANEL, anchor="w",
                                     wraplength=180)
        self.status_label.pack(fill="x", pady=(4, 0))

    def _make_button(self, parent, text, command, bg, fg, active_bg):
        tk.Button(parent, text=text, command=command,
                  font=FONT_BTN, bg=bg, fg=fg,
                  activebackground=active_bg, activeforeground=fg,
                  relief="flat", bd=0, cursor="hand2",
                  padx=10, pady=8).pack(fill="x", pady=3)

    #  Cell interaction 

    def _validate_cell_input(self, new_value):
        """Allow only empty string or a single digit 1-9."""
        return new_value == "" or (len(new_value) == 1 and new_value in "123456789")

    def _on_cell_focus(self, row, col):
        if not self.cell_is_given[row][col]:
            self.cell_entries[row][col].configure(bg=CELL_SELECT)

    def _on_cell_blur(self, row, col):
        self._refresh_cell_style(row, col)

    def _on_cell_key(self, row, col):
        """
        Update fill_type when user types in a cell.
        FIX: correctly handles deletion — clears fill_type when the cell is empty.
        """
        if not self.cell_is_given[row][col]:
            value = self.cell_vars[row][col].get().strip()
            self.cell_fill_type[row][col] = "user" if value else ""
            self.solution_grid = None   # Board changed; cached solution is stale

    #  Puzzle loading 

    def _load_puzzle(self):
        """Fetch the selected puzzle and populate every cell widget."""
        level  = self.level_var.get()
        p_idx  = self.puzzle_var.get()
        puzzle = PUZZLES[level][p_idx]

        self.current_puzzle_grid = copy_grid(puzzle)
        self.solution_grid = None
        self.time_label.configure(text="Time: — seconds")
        self.status_label.configure(text="")

        for row in range(9):
            for col in range(9):
                v = puzzle[row][col]
                self.cell_fill_type[row][col] = ""
                if v != 0:
                    self.cell_vars[row][col].set(str(v))
                    self.cell_is_given[row][col] = True
                    self.cell_entries[row][col].configure(
                        state="disabled",
                        disabledforeground=TEXT_GIVEN,
                        bg=CELL_GIVEN)
                else:
                    self.cell_vars[row][col].set("")
                    self.cell_is_given[row][col] = False
                    self.cell_entries[row][col].configure(
                        state="normal", fg=TEXT_USER, bg=CELL_BG)

    def _on_level_changed(self, _=None):
        self.puzzle_var.set(0)
        self._load_puzzle()

    def _on_puzzle_changed(self):
        self._load_puzzle()

    #  Grid read/write 

    def _read_current_grid(self):
        """Return the current board state as a 9×9 list (0 for empty)."""
        grid = [[0] * 9 for _ in range(9)]
        for row in range(9):
            for col in range(9):
                raw = self.cell_vars[row][col].get().strip()
                grid[row][col] = int(raw) if raw.isdigit() else 0
        return grid

    def _write_solution_to_grid(self, solved_grid, fill_type="solved"):
        """Write solver output into the GUI, only touching originally-empty cells."""
        for row in range(9):
            for col in range(9):
                if not self.cell_is_given[row][col]:
                    v = solved_grid[row][col]
                    self.cell_vars[row][col].set(str(v) if v else "")
                    self.cell_fill_type[row][col] = fill_type
                    self._refresh_cell_style(row, col)

    def _refresh_cell_style(self, row, col):
        """Reapply the correct colour to a cell based on its fill_type."""
        if self.cell_is_given[row][col]:
            return
        ftype = self.cell_fill_type[row][col]
        entry = self.cell_entries[row][col]
        if ftype == "solved":
            entry.configure(bg=CELL_SOLVED, fg=TEXT_SOLVED)
        elif ftype == "hint":
            entry.configure(bg=CELL_HINT,   fg=TEXT_HINT)
        else:
            entry.configure(bg=CELL_BG,     fg=TEXT_USER)

    # ── Solver selection ──────────────────────────────────────────────────────

    def _get_solver(self):
        """Return the solver function matching the current radio-button selection."""
        return solve_ac3 if self.algorithm_var.get() == "AC-3" else solve_backtracking

    #  Action handlers 

    def _on_solve(self):
        """Run the selected solver in a background thread and display the result."""
        current_grid = self._read_current_grid()
        solver = self._get_solver()
        self.status_label.configure(text="Solving…")
        self.time_label.configure(text="Time: — seconds")
        self.root.update_idletasks()

        def run():
            t0 = time.perf_counter()
            result = solver(current_grid)
            elapsed = time.perf_counter() - t0
            self.root.after(0, lambda: self._display_solve_result(result, elapsed))

        threading.Thread(target=run, daemon=True).start()

    def _display_solve_result(self, solved_grid, elapsed):
        if solved_grid is None:
            self.status_label.configure(text="No solution found.")
        else:
            self.solution_grid = solved_grid
            self._write_solution_to_grid(solved_grid, fill_type="solved")
            self.status_label.configure(text="Solved!")
        self.time_label.configure(text=f"Time: {elapsed:.4f} seconds")

    def _on_hint(self):
        """Reveal the correct value for one empty cell, solving in background if needed."""
        current_grid = self._read_current_grid()
        if self.solution_grid is not None:
            self._apply_hint(current_grid, self.solution_grid)
            return

        solver = self._get_solver()
        self.status_label.configure(text="Computing hint…")
        self.root.update_idletasks()

        def run():
            result = solver(current_grid)
            self.root.after(0, lambda: self._finish_hint(current_grid, result))

        threading.Thread(target=run, daemon=True).start()

    def _finish_hint(self, current_grid, solved_grid):
        if solved_grid is None:
            self.status_label.configure(text="Cannot find a solution to hint from.")
            return
        self.solution_grid = solved_grid
        self._apply_hint(current_grid, solved_grid)

    def _apply_hint(self, current_grid, solved_grid):
        """Insert the correct value into the first empty cell found."""
        for row in range(9):
            for col in range(9):
                if current_grid[row][col] == 0 and not self.cell_is_given[row][col]:
                    val = solved_grid[row][col]
                    self.cell_vars[row][col].set(str(val))
                    self.cell_fill_type[row][col] = "hint"
                    self._refresh_cell_style(row, col)
                    self.status_label.configure(
                        text=f"Hint: placed {val} at row {row+1}, col {col+1}.")
                    return
        self.status_label.configure(text="Board is already complete!")

    def _on_reset(self):
        """Reload the original puzzle, discarding all user input and solver output."""
        self._load_puzzle()



#  ENTRY POINT

def main():
    root = tk.Tk()
    root.configure(bg=BG_DARK)
    root.update_idletasks()
    w, h = 780, 610
    x = (root.winfo_screenwidth()  - w) // 2
    y = (root.winfo_screenheight() - h) // 2
    root.geometry(f"{w}x{h}+{x}+{y}")
    SudokuGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()