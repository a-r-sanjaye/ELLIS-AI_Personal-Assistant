import os
import subprocess
import webbrowser
import psutil
import fnmatch

# -----------------------------
# Known Websites
# -----------------------------
KNOWN_WEBSITES = {
    "chatgpt": "https://chat.openai.com",
    "youtube": "https://youtube.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "linkedin": "https://linkedin.com",
    "whatsapp": "https://web.whatsapp.com",
    "google": "https://google.com",
    "stackoverflow": "https://stackoverflow.com"
}

# -----------------------------
# Known Applications
# -----------------------------
KNOWN_APPS = {
    "chrome": "chrome",
    "google chrome": "chrome",
    "vscode": "code",
    "vs code": "code",
    "visual studio code": "code",
    "notepad": "notepad",
    "spotify": "spotify",
    "calculator": "calc",
    "cmd": "cmd",
    "terminal": "cmd"
}

# -----------------------------
# Known Folders
# -----------------------------
KNOWN_FOLDERS = {
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
    "pictures": os.path.join(os.path.expanduser("~"), "Pictures"),
    "project": os.getcwd(),
}

# -----------------------------
# Open Application
# -----------------------------
def open_application(app_name):

    app_name = app_name.lower().strip()

    try:

        for app in KNOWN_APPS:

            if app in app_name:

                subprocess.Popen(KNOWN_APPS[app], shell=True)

                return f"Opening {app}"

        # fallback attempt
        subprocess.Popen(app_name, shell=True)

        return f"Opening {app_name}"

    except:

        return f"I couldn't open {app_name}"

# -----------------------------
# Open Folder
# -----------------------------
def open_folder(folder_name):

    folder_name = folder_name.lower()

    for folder in KNOWN_FOLDERS:

        if folder in folder_name:

            path = KNOWN_FOLDERS[folder]

            os.startfile(path)

            return f"Opening {folder}"

    return "I couldn't find that folder."

# -----------------------------
# Open Website
# -----------------------------
def open_website(name):

    name = name.lower().strip()

    # Check known websites first
    for site in KNOWN_WEBSITES:
        if site in name:
            webbrowser.open(KNOWN_WEBSITES[site])
            return f"Opening {site}"

    # If it looks like a URL already
    if "." in name and " " not in name:
        url = name if name.startswith("http") else f"https://{name}"
        webbrowser.open(url)
        return f"Opening {name}"

    # Otherwise, try to guess the .com version
    guess_url = f"https://www.{name.replace(' ', '')}.com"
    webbrowser.open(guess_url)
    return f"Opening {name} (guessing {guess_url})"


# -----------------------------
# Search Web
# -----------------------------
def search_web(query):

    url = f"https://www.google.com/search?q={query}"

    webbrowser.open(url)

    return f"Searching for {query}"


# -----------------------------
# Internet Info (Research Tool)
# -----------------------------
def google_search_info(query):

    # basic research simulation
    url = f"https://www.google.com/search?q={query}"

    webbrowser.open(url)

    return f"I found information for {query}. Check the browser results."


# -----------------------------
# System Status
# -----------------------------
def get_system_status():
    
    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    battery = psutil.sensors_battery()
    
    status = f"System Status Update:\n"
    status += f"• CPU Usage: {cpu_usage}%\n"
    status += f"• RAM Usage: {memory.percent}% ({round(memory.used / (1024**3), 2)} GB used)\n"
    
    if battery:
        status += f"• Battery: {battery.percent}% {'(Charging)' if battery.power_plugged else '(Discharging)'}"
    else:
        status += "• Battery: Not detected (Desktop/Plugged in)"
        
    return status


# -----------------------------
# Local File Search
# -----------------------------
def search_local_files(pattern):
    
    matches = []
    
    for folder_name, path in KNOWN_FOLDERS.items():
        if os.path.exists(path):
            for root, dirs, files in os.walk(path):
                for name in files:
                    if fnmatch.fnmatch(name.lower(), f"*{pattern.lower()}*"):
                        matches.append(os.path.join(root, name))
                
                # Limit depth for performance
                if root.count(os.sep) - path.count(os.sep) >= 2:
                    del dirs[:]
                    
                if len(matches) >= 5:
                    break
        if len(matches) >= 5:
            break
            
    if not matches:
        return f"I couldn't find any files matching '{pattern}' in your main folders."
        
    response = f"I found these files matching '{pattern}':\n\n"
    for match in matches:
        response += f"• {match}\n"
        
    return response
