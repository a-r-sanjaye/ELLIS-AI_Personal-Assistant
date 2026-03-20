import webbrowser

websites = {
    "chatgpt": "https://chat.openai.com",
    "youtube": "https://youtube.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "linkedin": "https://linkedin.com",
    "google": "https://google.com",
    "whatsapp": "https://web.whatsapp.com"
}

def open_website(name):

    name = name.lower()

    for site in websites:
        if site in name:
            webbrowser.open(websites[site])
            return f"Opening {site}"

    webbrowser.open(f"https://www.google.com/search?q={name}")
    return f"Searching for {name}"