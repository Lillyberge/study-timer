from tkinter import ttk  # Import ttk so we can configure the application's visual styles


# -----------------------------
# COLORS
# -----------------------------

BACKGROUND_COLOR = "#EEEEEE"  # Light grey application background
CARD_COLOR = "#FFFFFF"  # White background used for cards

TEXT_COLOR = "#404346"  # Main dark text color
MUTED_TEXT_COLOR = "#83878E"  # Softer text color for secondary information

BUTTON_COLOR = "#F7C6D9"  # Light pink default button color
BUTTON_HOVER_COLOR = "#E88FAF"  # Darker pink when hovering over a button
BUTTON_PRESSED_COLOR = "#C94F70"  # Dark pink/red when pressing a button


def configure_styles(window):  # Function to configure all visual styles used by the application
    window.configure(
        bg=BACKGROUND_COLOR
    )  # Set the background color of the main window

    style = ttk.Style()  # Create a ttk Style object used to control widget appearance

    if "clam" in style.theme_names():
        style.theme_use("clam")  # Use a theme that gives us more control over widget colors


    # -----------------------------
    # FRAMES
    # -----------------------------

    style.configure(
        "App.TFrame",
        background=BACKGROUND_COLOR
    )  # Style for frames that use the main application background


    style.configure(
        "Card.TFrame",
        background=CARD_COLOR
    )  # Style for white card sections


    # -----------------------------
    # LABELS
    # -----------------------------

    style.configure(
        "Title.TLabel",
        background=BACKGROUND_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 21, "bold")
    )  # Style for the main application title


    style.configure(
        "Subtitle.TLabel",
        background=BACKGROUND_COLOR,
        foreground=MUTED_TEXT_COLOR,
        font=("Helvetica Neue", 12)
    )  # Style for secondary text below the main title


    style.configure(
        "Section.TLabel",
        background=BACKGROUND_COLOR,
        foreground=MUTED_TEXT_COLOR,
        font=("Helvetica Neue", 11, "bold")
    )  # Style for section headings such as FAG and PROGRESJON


    style.configure(
        "SubjectName.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 18, "bold")
    )  # Style for subject names and statistics card titles


    style.configure(
        "Timer.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 32, "bold")
    )  # Style for the large timer display


    style.configure(
        "CardText.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 12)
    )  # Style for normal text inside cards


    style.configure(
        "MutedCardText.TLabel",
        background=CARD_COLOR,
        foreground=MUTED_TEXT_COLOR,
        font=("Helvetica Neue", 11)
    )  # Style for secondary text inside cards


    # -----------------------------
    # SUBJECT BUTTONS
    # -----------------------------

    
    style.configure(
        "Subject.TButton",
        font=("Helvetica Neue", 11),
        padding=(9, 5),
        foreground=TEXT_COLOR,
        background=BUTTON_COLOR
    )  # Style for normal subject buttons


    style.map(
        "Subject.TButton",
        background=[
            ("pressed", BUTTON_PRESSED_COLOR),
            ("active", BUTTON_HOVER_COLOR),
            ("!disabled", BUTTON_COLOR)
        ],
        foreground=[
            ("pressed", "white"),
            ("!disabled", TEXT_COLOR)
        ]
    )  # Change the subject button color when hovering or pressing


    style.configure(
        "SelectedSubject.TButton",
        font=("Helvetica Neue", 11, "bold"),
        padding=(9, 5),
        foreground="white",
        background=BUTTON_PRESSED_COLOR
    )  # Use a darker pink for the currently selected subject


    style.map(
        "SelectedSubject.TButton",
        background=[
            ("pressed", BUTTON_PRESSED_COLOR),
            ("active", BUTTON_PRESSED_COLOR),
            ("!disabled", BUTTON_PRESSED_COLOR)
        ],
        foreground=[
            ("!disabled", "white")
        ]
    )  # Keep the selected subject dark pink


    # -----------------------------
    # ACTION BUTTONS
    # -----------------------------

    style.configure(
        "Primary.TButton",
        font=("Helvetica Neue", 12, "bold"),
        padding=(12, 6),
        foreground=TEXT_COLOR,
        background=BUTTON_COLOR
    )  # Style for important action buttons such as Start and Save


    style.map(
        "Primary.TButton",
        background=[
            ("pressed", BUTTON_PRESSED_COLOR),
            ("active", BUTTON_HOVER_COLOR),
            ("!disabled", BUTTON_COLOR)
        ],
        foreground=[
            ("pressed", "white"),
            ("!disabled", TEXT_COLOR)
        ]
    )  # Make primary buttons darker when hovering or pressing


    style.configure(
        "Secondary.TButton",
        font=("Helvetica Neue", 11),
        padding=(9, 5),
        foreground=TEXT_COLOR,
        background=BUTTON_COLOR
    )  # Style for secondary buttons


    style.map(
        "Secondary.TButton",
        background=[
            ("pressed", BUTTON_PRESSED_COLOR),
            ("active", BUTTON_HOVER_COLOR),
            ("!disabled", BUTTON_COLOR)
        ],
        foreground=[
            ("pressed", "white"),
            ("!disabled", TEXT_COLOR)
        ]
    )  # Make secondary buttons darker when hovering or pressing
    
    
    style.configure(
        "Toolbar.TButton",
        font=("Helvetica Neue", 11),
        padding=(4, 5),
        foreground=TEXT_COLOR,
        background=BUTTON_COLOR
    )  # Buttons with less padding, so four of them fit on one row


    style.map(
        "Toolbar.TButton",
        background=[
            ("pressed", BUTTON_PRESSED_COLOR),
            ("active", BUTTON_HOVER_COLOR),
            ("!disabled", BUTTON_COLOR)
        ],
        foreground=[
            ("pressed", "white"),
            ("!disabled", TEXT_COLOR)
        ]
    )  # Make the row buttons darker when hovering or pressing
    
    
    style.configure(
        "Statistics.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 10)
    )  # Compact text used inside statistics cards
    
    
    style.configure(
        "StatisticsTitle.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 12, "bold")
    )  # Compact title for statistics cards

# -----------------------------
# STATISTICS PAGE
# -----------------------------

SUBJECT_COLORS = [
    "#2a78d6",  # Blue
    "#eb6834",  # Orange
    "#1baf7a",  # Aqua
    "#eda100",  # Yellow
    "#e87ba4",  # Pink
    "#008300",  # Green
    "#6250d6",  # Violet
    "#e34948"   # Red
]  # Colors for subjects in the charts, in a fixed order that is easy to tell apart (also for colorblind people)

OTHER_SUBJECT_COLOR = "#898781"  # Grey used if there are more subjects than colors

GRID_COLOR = "#e1e0d9"  # Very light grey for the chart's helper lines


def get_subject_color(app_data, subject_id):  # Function to find a subject's color (always the same color for the same subject)
    for subject_index, subject in enumerate(app_data["subjects"]):
        if subject["id"] != subject_id:
            continue

        if subject.get("color"):  # Use the color the subject has saved
            return subject["color"]

        if subject_index < len(SUBJECT_COLORS):  # Older subjects without a saved color keep their old color
            return SUBJECT_COLORS[subject_index]

    return OTHER_SUBJECT_COLOR  # Grey if the subject has no color of its own


def pick_free_subject_color(app_data):  # Function to choose a color for a new subject that no active subject uses
    used_colors = {
        get_subject_color(app_data, subject["id"]).lower()
        for subject in app_data["subjects"]
        if not subject["archived"]
    }  # Colors already used by subjects on the main screen

    for color in SUBJECT_COLORS:
        if color.lower() not in used_colors:
            return color

    return SUBJECT_COLORS[len(app_data["subjects"]) % len(SUBJECT_COLORS)]  # All colors are used, so reuse one


def configure_statistics_styles():  # Function to configure the styles used on the statistics page
    style = ttk.Style()  # Get the ttk Style object

    style.configure(
        "Hero.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 28, "bold")
    )  # Style for the big number at the top of the statistics page

    style.configure(
        "Period.TLabel",
        background=CARD_COLOR,
        foreground=TEXT_COLOR,
        font=("Helvetica Neue", 12, "bold")
    )  # Style for the week shown above the chart

    style.configure(
        "Navigation.TButton",
        font=("Helvetica Neue", 12, "bold"),
        padding=(6, 2),
        foreground=TEXT_COLOR,
        background=BUTTON_COLOR
    )  # Style for the small arrow buttons used to switch weeks

    style.map(
        "Navigation.TButton",
        background=[
            ("disabled", CARD_COLOR),
            ("pressed", BUTTON_PRESSED_COLOR),
            ("active", BUTTON_HOVER_COLOR),
            ("!disabled", BUTTON_COLOR)
        ],
        foreground=[
            ("disabled", "#D0D2D5"),
            ("pressed", "white"),
            ("!disabled", TEXT_COLOR)
        ]
    )  # Make the arrow buttons fade out when you can't go further
