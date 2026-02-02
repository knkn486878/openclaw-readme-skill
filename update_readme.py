import os
import glob

SKILLS_DIR = r"C:\Users\User\AppData\Roaming\npm\node_modules\openclaw\skills"
README_PATH = "README.md"

def get_installed_skills():
    # In a real scenario, we might check a config file.
    # For now, we'll assume folders in the workspace's agent config are active,
    # or just hardcode/check key binaries.
    # This is a placeholder logic for the demo skill.
    return ["bluebubbles", "coding-agent", "himalaya", "skill-creator"]

def get_available_skills():
    if not os.path.exists(SKILLS_DIR):
        return []
    skills = [os.path.basename(f) for f in glob.glob(os.path.join(SKILLS_DIR, "*")) if os.path.isdir(f)]
    return sorted(skills)

def generate_readme():
    installed = get_installed_skills()
    available = get_available_skills()
    
    # Simple template filling
    content = f"""# 🦞 OpenClaw Agent Manual
**Owner:** User
**Host:** Local Windows Machine
**Generated:** {os.popen('date /t').read().strip()}

## 🟢 System Status
*   **Brain:** Google Gemini 3 Pro
*   **Hands:** OpenCode
*   **Eyes:** Himalaya (Email)

## 📦 Skills

### Installed
{', '.join(installed)}

### Available (Not Installed)
"""
    for skill in available:
        if skill not in installed:
            content += f"*   {skill}\n"
            
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"Updated {README_PATH}")

if __name__ == "__main__":
    generate_readme()
