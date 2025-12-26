"""
╔══════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                                      ║
║    █████╗  ██████╗ ███████╗███╗   ██╗████████╗██╗ ██████╗      ████████╗ ██████╗ ██████╗  ██████╗   ║
║   ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝██║██╔════╝      ╚══██╔══╝██╔═══██╗██╔══██╗██╔═══██╗  ║
║   ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║   ██║██║    █████╗   ██║   ██║   ██║██║  ██║██║   ██║  ║
║   ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║   ██║██║    ╚════╝   ██║   ██║   ██║██║  ██║██║   ██║  ║
║   ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║   ██║╚██████╗        ██║   ╚██████╔╝██████╔╝╚██████╔╝  ║
║   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝ ╚═════╝        ╚═╝    ╚═════╝ ╚═════╝  ╚═════╝   ║
║                                                                                                      ║
║                         🚀 AI-Powered Productivity & Task Management System                         ║
║                                   ──────────────────────────────                                    ║
║                                      P H A S E   I  •  v1.0                                        ║
║                                                                                                      ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import time
import shlex
import os
from datetime import datetime
from typing import List
from .services.task_service import TaskService
from .ui.cli import TodoCLI


# Enhanced color constants with proper definitions
class Colors:
    # Terminal control
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'
    HIDDEN = '\033[8m'
    STRIKETHROUGH = '\033[9m'
    
    # Standard foreground colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    GRAY = '\033[90m'
    
    # Bright foreground colors
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    BG_GRAY = '\033[100m'
    
    # 256-color palette (vibrant colors)
    ORANGE = '\033[38;5;208m'
    PINK = '\033[38;5;213m'
    TEAL = '\033[38;5;51m'
    LIME = '\033[38;5;154m'
    PURPLE = '\033[38;5;129m'
    LAVENDER = '\033[38;5;183m'
    CORAL = '\033[38;5;209m'
    MINT = '\033[38;5;121m'
    GOLD = '\033[38;5;220m'
    SILVER = '\033[38;5;250m'
    PLATINUM = '\033[38;5;255m'
    VIOLET = '\033[38;5;99m'
    EMERALD = '\033[38;5;47m'
    SKY_BLUE = '\033[38;5;117m'
    RUBY = '\033[38;5;160m'
    AMBER = '\033[38;5;214m'
    
    # Gradients (for text effects)
    GRADIENT_BLUE = [
        '\033[38;5;27m',   # Deep blue
        '\033[38;5;39m',   # Bright blue
        '\033[38;5;51m',   # Cyan
        '\033[38;5;87m',   # Light cyan
        '\033[38;5;123m',  # Pale cyan
    ]
    
    GRADIENT_PURPLE = [
        '\033[38;5;93m',   # Deep purple
        '\033[38;5;129m',  # Purple
        '\033[38;5;165m',  # Magenta
        '\033[38;5;201m',  # Pink
        '\033[38;5;213m',  # Light pink
    ]
    
    GRADIENT_GREEN = [
        '\033[38;5;28m',   # Forest green
        '\033[38;5;46m',   # Bright green
        '\033[38;5;118m',  # Lime green
        '\033[38;5;154m',  # Yellow-green
        '\033[38;5;190m',  # Light lime
    ]
    
    GRADIENT_GOLD = [
        '\033[38;5;214m',  # Dark gold
        '\033[38;5;220m',  # Gold
        '\033[38;5;226m',  # Bright gold
        '\033[38;5;228m',  # Light gold
    ]
    
    GRADIENT_RAINBOW = [
        '\033[38;5;196m',  # Red
        '\033[38;5;208m',  # Orange
        '\033[38;5;226m',  # Yellow
        '\033[38;5;46m',   # Green
        '\033[38;5;51m',   # Cyan
        '\033[38;5;21m',   # Blue
        '\033[38;5;129m',  # Purple
    ]
    
    GRADIENT_FIRE = [
        '\033[38;5;196m',  # Red
        '\033[38;5;208m',  # Orange
        '\033[38;5;220m',  # Yellow
        '\033[38;5;226m',  # Bright yellow
    ]
    
    GRADIENT_OCEAN = [
        '\033[38;5;17m',   # Deep blue
        '\033[38;5;27m',   # Blue
        '\033[38;5;39m',   # Bright blue
        '\033[38;5;51m',   # Cyan
        '\033[38;5;87m',   # Light cyan
    ]


def print_gradient_text(text: str, gradient: list = None, bg_color: str = None) -> str:
    """Print text with smooth gradient color effect"""
    if gradient is None:
        gradient = Colors.GRADIENT_BLUE
    
    result = []
    text_len = len(text)
    
    for i, char in enumerate(text):
        # Calculate color index based on position
        color_idx = int((i / text_len) * (len(gradient) - 1))
        color = gradient[color_idx]
        
        if bg_color:
            result.append(f"{bg_color}{color}{char}{Colors.RESET}")
        else:
            result.append(f"{color}{char}{Colors.RESET}")
    
    return ''.join(result)


def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_dashboard():
    """Print productivity dashboard with statistics"""
    now = datetime.now()
    
    print(f"\n{Colors.BOLD}{Colors.BG_BLUE}{Colors.WHITE}{' ' * 20}🚀 PRODUCTIVITY DASHBOARD v2.0{' ' * 20}{Colors.RESET}")
    print(f"{Colors.BLUE}{'═' * 78}{Colors.RESET}")
    
    # Time and date
    print(f"{Colors.CYAN}📅 Date:{Colors.RESET} {Colors.BOLD}{now.strftime('%A, %B %d, %Y')}{Colors.RESET}")
    print(f"{Colors.CYAN}🕐 Time:{Colors.RESET} {Colors.BOLD}{now.strftime('%I:%M:%S %p')}{Colors.RESET}")
    
    print(f"{Colors.BLUE}{'─' * 78}{Colors.RESET}")
    
    # Productivity tips
    tips = [
        f"{Colors.GREEN}✅{Colors.RESET} Break large tasks into smaller ones",
        f"{Colors.YELLOW}🎯{Colors.RESET} Set clear priorities for today",
        f"{Colors.MAGENTA}⏱️{Colors.RESET} Use time blocking for focus",
        f"{Colors.CYAN}📊{Colors.RESET} Review progress daily",
    ]
    
    print(f"{Colors.BOLD}💡 Productivity Tips:{Colors.RESET}")
    for tip in tips:
        print(f"  {tip}")
    
    print(f"{Colors.BLUE}{'─' * 78}{Colors.RESET}\n")


def print_enhanced_header():
    """Print enhanced header with dashboard"""
    clear_screen()
    
    # Top border with decorative corners
    print(f"{Colors.SKY_BLUE}{'╔'}{'═' * 78}{'╗'}{Colors.RESET}")
    
    # Main ASCII art title
    title_lines = [
        f"{Colors.BOLD}{Colors.GRADIENT_BLUE[0]}   █████╗  ██████╗ ███████╗███╗   ██╗████████╗██╗ ██████╗    ████████╗ ██████╗ ██████╗  ██████╗   {Colors.RESET}",
        f"{Colors.BOLD}{Colors.GRADIENT_BLUE[1]}  ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝██║██╔════╝    ╚══██╔══╝██╔═══██╗██╔══██╗██╔═══██╗  {Colors.RESET}",
        f"{Colors.BOLD}{Colors.GRADIENT_BLUE[2]}  ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║   ██║██║    █████╗   ██║   ██║   ██║██║  ██║██║   ██║  {Colors.RESET}",
        f"{Colors.BOLD}{Colors.GRADIENT_BLUE[3]}  ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║   ██║██║    ╚════╝   ██║   ██║   ██║██║  ██║██║   ██║  {Colors.RESET}",
        f"{Colors.BOLD}{Colors.GRADIENT_BLUE[4]}  ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║   ██║╚██████╗        ██║   ╚██████╔╝██████╔╝╚██████╔╝  {Colors.RESET}",
        f"{Colors.BOLD}{Colors.GRADIENT_BLUE[0]}  ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝ ╚═════╝        ╚═╝    ╚═════╝ ╚═════╝  ╚═════╝   {Colors.RESET}",
    ]
    
    for line in title_lines:
        print(f"{Colors.SKY_BLUE}║ {Colors.RESET}{line}{Colors.SKY_BLUE} ║{Colors.RESET}")
    
    print(f"{Colors.SKY_BLUE}║{Colors.RESET}{' ' * 80}{Colors.SKY_BLUE}║{Colors.RESET}")
    
    # Subtitle
    subtitle = "AI-Powered Task Management System"
    sub_pad = (80 - len(subtitle)) // 2
    print(f"{Colors.SKY_BLUE}║{Colors.RESET}{' ' * sub_pad}", end="")
    print(f"{Colors.BOLD}{Colors.GOLD}{subtitle}{Colors.RESET}", end="")
    print(f"{' ' * (80 - sub_pad - len(subtitle))} {Colors.SKY_BLUE}║{Colors.RESET}")
    
    # Version info
    version = "Phase I • v1.0 • Interactive Mode"
    ver_pad = (80 - len(version)) // 2
    print(f"{Colors.SKY_BLUE}║{Colors.RESET}{' ' * ver_pad}", end="")
    print(f"{Colors.DIM}{Colors.SILVER}{version}{Colors.RESET}", end="")
    print(f"{' ' * (80 - ver_pad - len(version))} {Colors.SKY_BLUE}║{Colors.RESET}")
    
    # Bottom border
    print(f"{Colors.SKY_BLUE}{'╚'}{'═' * 78}{'╝'}{Colors.RESET}")
    print()


def print_animated_welcome():
    """Print animated welcome sequence"""
    welcome_frames = [
        f"""
{Colors.CYAN}
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║    {Colors.BOLD}{Colors.GOLD}✨  W E L C O M E  T O  A G E N T I C  T O D O  ✨    {Colors.CYAN}      ║
    ║                                                                  ║
    ║        {Colors.GREEN}Your journey to productivity begins now!{Colors.CYAN}           ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝{Colors.RESET}
        """,
        
        f"""
{Colors.MAGENTA}
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║    {Colors.BOLD}{Colors.WHITE}🚀  F E A T U R E S  &  C A P A B I L I T I E S  🚀  {Colors.MAGENTA}  ║
    ║                                                                  ║
    ║    {Colors.GREEN}✓  Smart Task Management{Colors.MAGENTA}                            ║
    ║    {Colors.YELLOW}✓  AI-Powered Organization{Colors.MAGENTA}                          ║
    ║    {Colors.CYAN}✓  Real-time Analytics{Colors.MAGENTA}                               ║
    ║    {Colors.BLUE}✓  Interactive Command Line{Colors.MAGENTA}                          ║
    ║    {Colors.PURPLE}✓  Beautiful Visual Interface{Colors.MAGENTA}                        ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝{Colors.RESET}
        """,
        
        f"""
{Colors.GREEN}
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║    {Colors.BOLD}{Colors.WHITE}🎯  G E T T I N G   S T A R T E D  🎯  {Colors.GREEN}              ║
    ║                                                                  ║
    ║    {Colors.YELLOW}›  Type '{Colors.WHITE}help{Colors.YELLOW}' for commands{Colors.GREEN}                            ║
    ║    {Colors.YELLOW}›  Use '{Colors.WHITE}add \"Your Task\"{Colors.YELLOW}' to begin{Colors.GREEN}                      ║
    ║    {Colors.YELLOW}›  Try '{Colors.WHITE}list{Colors.YELLOW}' to view tasks{Colors.GREEN}                            ║
    ║    {Colors.YELLOW}›  Press '{Colors.WHITE}Ctrl+C{Colors.YELLOW}' for options{Colors.GREEN}                          ║
    ║    {Colors.YELLOW}›  Type '{Colors.WHITE}quit{Colors.YELLOW}' or '{Colors.WHITE}exit{Colors.YELLOW}' to leave{Colors.GREEN}                   ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝{Colors.RESET}
        """
    ]
    
    for frame in welcome_frames:
        clear_screen()
        print_enhanced_header()
        print(frame)
        time.sleep(1.5)
    
    # Final welcome message
    print(f"\n{Colors.BOLD}{print_gradient_text('✦' * 60, Colors.GRADIENT_RAINBOW)}")
    print(f"{Colors.BOLD}{Colors.CYAN}        Ready to transform your productivity workflow!        {Colors.RESET}")
    print(f"{Colors.DIM}{Colors.SILVER}        Type 'help' anytime for command reference        {Colors.RESET}")
    print(f"{Colors.BOLD}{print_gradient_text('✦' * 60, Colors.GRADIENT_RAINBOW)}{Colors.RESET}\n")
    time.sleep(1)


def print_command_palette():
    """Print command help with beautiful formatting"""
    print(f"\n{Colors.BOLD}{print_gradient_text('╔══════════════════════════════════════════════════════════════════╗', Colors.GRADIENT_PURPLE)}")
    print(f"{print_gradient_text('║                    📚  COMMAND HELP  📚                    ║', Colors.GRADIENT_PURPLE)}")
    print(f"{print_gradient_text('╚══════════════════════════════════════════════════════════════════╝', Colors.GRADIENT_PURPLE)}{Colors.RESET}")
    
    categories = [
        {
            "name": "📋 TASK OPERATIONS",
            "color": Colors.BLUE,
            "commands": [
                (f"{Colors.GREEN}add \"task\" [desc]{Colors.RESET}", "Add new task"),
                (f"{Colors.CYAN}list / ls{Colors.RESET}", "List all tasks"),
                (f"{Colors.MAGENTA}update id field value{Colors.RESET}", "Update task"),
                (f"{Colors.YELLOW}complete id{Colors.RESET}", "Mark as done"),
                (f"{Colors.ORANGE}incomplete id{Colors.RESET}", "Mark as pending"),
                (f"{Colors.RED}delete id{Colors.RESET}", "Delete task"),
            ]
        },
        {
            "name": "🔍 SEARCH & FILTER",
            "color": Colors.PURPLE,
            "commands": [
                (f"{Colors.CYAN}search query{Colors.RESET}", "Search tasks"),
                (f"{Colors.BLUE}filter status{Colors.RESET}", "Filter by status"),
                (f"{Colors.TEAL}sort field [order]{Colors.RESET}", "Sort tasks"),
                (f"{Colors.EMERALD}stats{Colors.RESET}", "Show statistics"),
            ]
        },
        {
            "name": "⚙️  SYSTEM & INTERFACE",
            "color": Colors.GREEN,
            "commands": [
                (f"{Colors.YELLOW}help{Colors.RESET}", "Show this help"),
                (f"{Colors.WHITE}clear / cls{Colors.RESET}", "Clear screen"),
                (f"{Colors.LAVENDER}history{Colors.RESET}", "Command history"),
                (f"{Colors.PINK}theme [light|dark]{Colors.RESET}", "Change theme"),
                (f"{Colors.RED}quit / exit / q{Colors.RESET}", "Exit app"),
            ]
        },
    ]
    
    for category in categories:
        print(f"\n{category['color']}{category['name']}{Colors.RESET}")
        print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
        
        for cmd, desc in category["commands"]:
            print(f"  {cmd:<30} {Colors.DIM}→{Colors.RESET} {desc}")
    
    # Quick tips
    print(f"\n{Colors.BOLD}{Colors.GOLD}💡 Quick Tips:{Colors.RESET}")
    print(f"  {Colors.WHITE}•{Colors.RESET} Use quotes for multi-word tasks")
    print(f"  {Colors.WHITE}•{Colors.RESET} Press {Colors.CYAN}Ctrl+C{Colors.RESET} for interrupt menu")
    print(f"  {Colors.WHITE}•{Colors.RESET} Type {Colors.GREEN}!!{Colors.RESET} to repeat last command")
    
    print(f"\n{Colors.DIM}{Colors.SILVER}{'═' * 60}{Colors.RESET}")


def print_prompt(history_count: int, last_command: str = None):
    """Print interactive prompt"""
    # Dynamic colors based on history
    colors = [
        (Colors.CYAN, Colors.BLUE),
        (Colors.MAGENTA, Colors.PURPLE),
        (Colors.GREEN, Colors.EMERALD),
        (Colors.YELLOW, Colors.ORANGE),
        (Colors.PINK, Colors.LAVENDER),
    ]
    
    primary_color, secondary_color = colors[history_count % len(colors)]
    
    # Time display
    current_time = datetime.now().strftime("%H:%M:%S")
    
    # Command count
    if history_count > 0:
        count_display = f"[{Colors.SILVER}{history_count:03d}{Colors.RESET}]"
    else:
        count_display = f"[{Colors.SILVER}NEW{Colors.RESET}]"
    
    # Last command hint
    hint = ""
    if last_command:
        truncated = last_command[:25] + "..." if len(last_command) > 25 else last_command
        hint = f"{Colors.DIM}{Colors.GRAY}↶ Last: {truncated}{Colors.RESET}\n"
    
    # Print prompt
    print(f"{hint}", end="")
    print(f"{Colors.DIM}{current_time}{Colors.RESET} ", end="")
    print(f"{count_display} ", end="")
    print(f"{primary_color}▶{Colors.RESET} ", end="")
    print(f"{Colors.BOLD}agentic-todo{Colors.RESET}{Colors.WHITE}@{Colors.RESET}", end="")
    print(f"{secondary_color}phase1{Colors.RESET} ", end="")
    print(f"{Colors.WHITE}»{Colors.RESET} ", end="")


def print_success(message: str):
    """Print success message"""
    print(f"\n{Colors.BOLD}{Colors.BG_GREEN}{Colors.WHITE} ✅ SUCCESS {Colors.RESET} {Colors.GREEN}{message}{Colors.RESET}")


def print_error(message: str):
    """Print error message"""
    print(f"\n{Colors.BOLD}{Colors.BG_RED}{Colors.WHITE} ✗ ERROR {Colors.RESET} {Colors.RED}{message}{Colors.RESET}")


def print_warning(message: str):
    """Print warning message"""
    print(f"\n{Colors.BOLD}{Colors.BG_YELLOW}{Colors.BLACK} ⚠ WARNING {Colors.RESET} {Colors.YELLOW}{message}{Colors.RESET}")


def print_info(message: str):
    """Print info message"""
    print(f"\n{Colors.BOLD}{Colors.BG_BLUE}{Colors.WHITE} ℹ INFO {Colors.RESET} {Colors.CYAN}{message}{Colors.RESET}")


def main(argv: List[str] = None) -> int:
    """
    Application Entry Point
    """
    # Initialize services
    service = TaskService()
    cli = TodoCLI(service)
    
    # Parse arguments
    args = argv or sys.argv[1:]
    
    # Check for interactive mode
    interactive_mode = '--interactive' in args or '-i' in args
    
    # Remove interactive flag if present
    if '--interactive' in args:
        args.remove('--interactive')
    if '-i' in args:
        args.remove('-i')
    
    # If interactive mode or no args, launch interactive
    if interactive_mode or not args:
        if args:
            # Run initial command
            cli.run(args)
        
        return run_interactive_mode(service, cli)
    else:
        # Single command mode
        return cli.run(args)


def run_interactive_mode(service: TaskService, cli: TodoCLI) -> int:
    """
    Run Interactive Mode
    """
    # Show welcome sequence
    print_enhanced_header()
    print_animated_welcome()
    print_dashboard()
    
    # Command history and state
    command_history = []
    last_command = ""
    session_start = time.time()
    
    # Command aliases
    aliases = {
        'l': 'list', 'ls': 'list',
        'a': 'add', 'new': 'add',
        'c': 'complete', 'done': 'complete',
        'd': 'delete', 'rm': 'delete',
        'u': 'update', 'edit': 'update',
        's': 'search', 'find': 'search',
        'f': 'filter',
        'h': 'help', '?': 'help',
        'q': 'quit', 'exit': 'quit',
        'cls': 'clear',
        'hist': 'history',
    }
    
    # Main interactive loop
    while True:
        try:
            # Print prompt
            print_prompt(len(command_history), last_command)
            
            # Get user input
            try:
                user_input = input().strip()
            except KeyboardInterrupt:
                raise KeyboardInterrupt
            except EOFError:
                raise EOFError
            
            # Handle empty input
            if not user_input:
                continue
            
            # Handle special commands
            if user_input == "!!":
                if last_command:
                    user_input = last_command
                    print_info(f"Repeating last command: {user_input}")
                else:
                    print_warning("No previous command found")
                    continue
            elif user_input == "?":
                user_input = "help"
            
            # Save to history
            command_history.append(user_input)
            if len(command_history) > 100:
                command_history.pop(0)
            
            # Parse command
            parts = user_input.split()
            base_cmd = parts[0].lower()
            
            # Apply aliases
            if base_cmd in aliases:
                parts[0] = aliases[base_cmd]
                user_input = " ".join(parts)
                base_cmd = parts[0].lower()
            
            # Update last command
            last_command = user_input
            
            # Handle exit
            if base_cmd in ['quit', 'exit']:
                return handle_exit(command_history, session_start)
            
            # Handle help
            elif base_cmd == 'help':
                print_command_palette()
                continue
            
            # Handle clear
            elif base_cmd == 'clear':
                clear_screen()
                print_enhanced_header()
                print_dashboard()
                continue
            
            # Handle history
            elif base_cmd == 'history':
                print(f"\n{Colors.BOLD}{Colors.PURPLE}📜 Command History:{Colors.RESET}")
                print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
                for i, cmd in enumerate(command_history[-20:], 1):
                    num = len(command_history) - 20 + i
                    print(f"{Colors.DIM}{num:3d}.{Colors.RESET} {cmd}")
                print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
                continue
            
            # Handle search
            elif base_cmd == 'search':
                if len(parts) < 2:
                    print_error("Provide search query")
                    continue
                query = " ".join(parts[1:])
                results = service.search_tasks(query)
                if results:
                    print(f"\n{Colors.BOLD}{Colors.CYAN}🔍 Search Results for '{query}':{Colors.RESET}")
                    formatted = cli.formatter.format_task_list(results)
                    print(formatted)
                else:
                    print_warning(f"No tasks found for '{query}'")
                continue
            
            # Handle filter
            elif base_cmd == 'filter':
                if len(parts) < 2:
                    print_error("Specify filter: completed/incomplete/all")
                    continue
                status = parts[1].lower()
                results = service.filter_tasks(status)
                if results:
                    print(f"\n{Colors.BOLD}{Colors.BLUE}⚡ Filtered Tasks ({status}):{Colors.RESET}")
                    formatted = cli.formatter.format_task_list(results)
                    print(formatted)
                else:
                    print_warning(f"No {status} tasks found")
                continue
            
            # Handle stats
            elif base_cmd == 'stats':
                total, completed = service.get_task_count()
                incomplete = total - completed
                rate = (completed / total * 100) if total > 0 else 0
                
                print(f"\n{Colors.BOLD}{Colors.PURPLE}📊 Task Statistics:{Colors.RESET}")
                print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
                print(f"{Colors.CYAN}Total:{Colors.RESET} {Colors.BOLD}{total}{Colors.RESET}")
                print(f"{Colors.GREEN}Completed:{Colors.RESET} {Colors.BOLD}{completed}{Colors.RESET}")
                print(f"{Colors.YELLOW}Incomplete:{Colors.RESET} {Colors.BOLD}{incomplete}{Colors.RESET}")
                print(f"{Colors.MAGENTA}Completion:{Colors.RESET} {Colors.BOLD}{rate:.1f}%{Colors.RESET}")
                print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
                continue
            
            # Parse arguments
            try:
                args = shlex.split(user_input)
            except Exception as e:
                print_error(f"Parse error: {str(e)}")
                print_info("Use quotes for multi-word arguments")
                continue
            
            # Execute command
            try:
                result = cli.run(args, interactive=True)
                if result == 0:
                    print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
                else:
                    print(f"{Colors.DIM}{Colors.RED}{'─' * 60}{Colors.RESET}")
            except Exception as e:
                print_error(f"Command failed: {str(e)}")
                print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
        
        except KeyboardInterrupt:
            return handle_keyboard_interrupt()
        
        except EOFError:
            return handle_eof(command_history, session_start)


def handle_exit(command_history: list, session_start: float) -> int:
    """Handle graceful exit"""
    duration = time.time() - session_start
    
    print(f"\n{Colors.BOLD}{print_gradient_text('╔══════════════════════════════════════════════════════════════════╗', Colors.GRADIENT_GOLD)}")
    print(f"{print_gradient_text('║                   📊  SESSION SUMMARY  📊                   ║', Colors.GRADIENT_GOLD)}")
    print(f"{print_gradient_text('╚══════════════════════════════════════════════════════════════════╝', Colors.GRADIENT_GOLD)}{Colors.RESET}")
    
    print(f"{Colors.CYAN}Commands:{Colors.RESET} {Colors.BOLD}{len(command_history)}{Colors.RESET}")
    print(f"{Colors.GREEN}Duration:{Colors.RESET} {Colors.BOLD}{duration:.1f} seconds{Colors.RESET}")
    
    print(f"\n{Colors.BOLD}{Colors.GOLD}✨ Thank you for using Agentic Todo! ✨{Colors.RESET}")
    print(f"{Colors.DIM}{Colors.CYAN}Your productivity journey continues...{Colors.RESET}\n")
    
    return 0


def handle_keyboard_interrupt() -> int:
    """Handle Ctrl+C interruption"""
    print(f"\n\n{Colors.BOLD}{Colors.YELLOW}⚠  INTERRUPT DETECTED{Colors.RESET}")
    print(f"{Colors.WHITE}Options:{Colors.RESET}")
    print(f"  {Colors.GREEN}[C]{Colors.RESET}ontinue  {Colors.RED}[Q]{Colors.RESET}uit  {Colors.BLUE}[H]{Colors.RESET}elp")
    
    try:
        choice = input(f"{Colors.CYAN}choice » {Colors.RESET}").strip().lower()
        if choice in ['q', 'quit']:
            print(f"\n{Colors.GREEN}Exiting...{Colors.RESET}")
            return 0
        elif choice in ['h', 'help']:
            print_command_palette()
            return 0
        else:
            print(f"\n{Colors.GREEN}Resuming...{Colors.RESET}")
            return 0
    except:
        return 1


def handle_eof(command_history: list, session_start: float) -> int:
    """Handle Ctrl+D (EOF)"""
    print(f"\n\n{Colors.BOLD}{Colors.BLUE}📭  END OF INPUT{Colors.RESET}")
    print(f"{Colors.GREEN}Session saved.{Colors.RESET}")
    print(f"{Colors.CYAN}Goodbye!{Colors.RESET}\n")
    return 0


if __name__ == '__main__':
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"\n{Colors.BOLD}{Colors.BG_RED}{Colors.WHITE} 💥  FATAL ERROR  💥 {Colors.RESET}")
        print(f"{Colors.RED}{str(e)}{Colors.RESET}")
        sys.exit(1)