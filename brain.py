import os
import re
from groq import Groq
from dotenv import load_dotenv

from memory import save_memory, get_memories, get_recent_conversations
from coding_assistant import coding_help
from system_control import open_application, search_web, google_search_info, get_system_status, search_local_files
from research_agent import research_topic
import tasks
import job_finder
import vision_ai
import email_control
import calendar_control
import autonomous_agent

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "llama-3.3-70b-versatile"


def ask_ai(message):

    message_lower = message.lower()

    # ---------------------------------------
    # SYSTEM STATUS
    # ---------------------------------------

    if "system status" in message_lower or "cpu usage" in message_lower:
        return get_system_status()

    # ---------------------------------------
    # CODING ASSISTANT DETECTION
    # ---------------------------------------

    coding_keywords = [
        "code", "python", "bug", "error",
        "debug", "program", "algorithm",
        "api", "sql"
    ]

    if any(word in message_lower for word in coding_keywords) and "open" not in message_lower:
        return coding_help(message)

    # ---------------------------------------
    # DIRECT COMMANDS (NO AI NEEDED)
    # ---------------------------------------

    # OPEN APPLICATION
    if message_lower.startswith("open "):

        app_name = message_lower.replace("open ", "").strip()

        result = open_application(app_name)

        if result:
            return f"Opening {app_name} for you."
        else:
            return f"I couldn't find {app_name} on your system."

    # OPEN WEBSITE
    if "open" in message_lower and any(site in message_lower for site in [
        "chatgpt", "youtube", "gmail", "github", "linkedin", ".com", ".org", ".net"
    ]):

        site = message_lower.split("open")[-1].strip()

        return open_website(site)

    # FIND LOCAL FILE
    if message_lower.startswith("find ") or "search for file" in message_lower:

        pattern = message_lower.replace("find", "").replace("search for file", "").strip()

        return search_local_files(pattern)

    # GOOGLE SEARCH
    if message_lower.startswith("search ") or message_lower.startswith("google "):

        query = message_lower.replace("search", "").replace("google", "").strip()

        search_web(query)

        return f"Searching Google for {query}."

    # ---------------------------------------
    # TASK MANAGER
    # ---------------------------------------

    if "task" in message_lower:
        
        if "add" in message_lower or "new" in message_lower:
            # Try to extract task after 'add' or 'task'
            task_text = message_lower.split("task")[-1].strip(" :")
            if not task_text or task_text == message_lower:
                task_text = message_lower.split("add")[-1].strip(" :")
            
            tasks.add_task(task_text)
            return f"Added task: {task_text}"

        if "list" in message_lower or "show" in message_lower or "all" in message_lower:
            current_tasks = tasks.get_tasks()
            if not current_tasks:
                return "You have no tasks in your list."
            
            response = "Your Tasks:\n"
            for t in current_tasks:
                status = "✅" if t["done"] else "⬜"
                response += f"{status} {t['task']}\n"
            return response

        if "complete" in message_lower or "finish" in message_lower or "done" in message_lower:
            task_text = message_lower.replace("complete", "").replace("finish", "").replace("done", "").replace("task", "").strip(" :")
            if tasks.complete_task(task_text):
                return f"Marked task as complete: {task_text}"
            else:
                return f"I couldn't find a task matching '{task_text}'."

    # ---------------------------------------
    # JOB FINDER
    # ---------------------------------------

    if "find job" in message_lower or "search job" in message_lower or "hiring" in message_lower:
        # Basic parsing for role and location
        role = "Software Engineer" # Default
        location = "online"
        
        if " as " in message_lower:
            role = message_lower.split(" as ")[-1].split(" in ")[0].strip()
        elif " for " in message_lower:
            role = message_lower.split(" for ")[-1].split(" in ")[0].strip()
            
        if " in " in message_lower:
            location = message_lower.split(" in ")[-1].strip()
            
        return job_finder.find_jobs(role, location)

    # ---------------------------------------
    # VISION AI
    # ---------------------------------------

    if "analyze image" in message_lower or "look at" in message_lower or "what is in this" in message_lower or "screenshot" in message_lower:
        return vision_ai.analyze_image()

    # ---------------------------------------
    # EMAIL & CALENDAR
    # ---------------------------------------

    if "send email" in message_lower:
        # Basic parsing: "send email to example@test.com subject hello body how are you"
        to_email = "recipient@example.com" # Default placeholder
        subject = "Message from Ellis"
        body = "Hello from your AI assistant."
        
        if "to " in message_lower:
            to_email = message_lower.split("to ")[-1].split(" ")[0].strip()
        
        return email_control.send_email(to_email, subject, body)

    if "remind" in message_lower or "calendar" in message_lower:
        if "list" in message_lower or "show" in message_lower:
            return calendar_control.get_reminders()
        
        event = message_lower.replace("remind me to ", "").replace("remind me about ", "").split(" at ")[0].strip()
        time_text = "later today"
        if " at " in message_lower:
            time_text = message_lower.split(" at ")[-1].strip()
            
        return calendar_control.add_reminder(event, time_text)

    # ---------------------------------------
    # AUTONOMOUS AGENT
    # ---------------------------------------

    if "autonomously" in message_lower or "as an agent" in message_lower or "multi-step" in message_lower:
        task_desc = message_lower.replace("autonomously", "").replace("as an agent", "").strip()
        return autonomous_agent.run_task_autonomously(task_desc, ask_ai)

    # ---------------------------------------
    # INTERNET RESEARCH AGENT
    # ---------------------------------------

    if "research" in message_lower or "find information" in message_lower:

        topic = message_lower.replace("research", "").replace("find information", "").strip()

        results = research_topic(topic)

        if not results:
            return "I couldn't find useful information."

        response = "Here are some useful resources I found:\n\n"

        for r in results:
            response += f"{r['title']}\n{r['link']}\n\n"

        return response

    # ---------------------------------------
    # MEMORY CONTEXT
    # ---------------------------------------

    memories = get_memories()
    history_entries = get_recent_conversations(5)

    context = ""

    if memories:
        context += "User memories:\n"
        context += "\n".join(memories)
        context += "\n\n"

    messages = [
        {
            "role": "system",
            "content": f"""
You are ELLIS (Enhanced Logic & Lifelike Intelligent System).

You are a personal AI assistant similar to a futuristic AI like Jarvis.

Your responsibilities:

• Help the user learn coding
• Help understand concepts
• Assist with research
• Help find job openings
• Summarize information
• Give practical guidance
• Be friendly and conversational

User memory:
{context}

Always give helpful, structured answers.
"""
        }
    ]

    # ADD CONVERSATION HISTORY

    for entry in history_entries:
        messages.append({"role": "user", "content": entry[0]})
        messages.append({"role": "assistant", "content": entry[1]})

    messages.append({"role": "user", "content": message})

    # ---------------------------------------
    # AI RESPONSE
    # ---------------------------------------

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        answer = response.choices[0].message.content

        # SAVE MEMORY IF USER ASKS

        if "remember" in message_lower:
            save_memory(message)

        return answer

    except Exception as e:

        print("Groq API Error:", e)

        return "Sorry, something went wrong with my AI brain."