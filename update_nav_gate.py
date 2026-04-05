import os
import re

public_dir = r"c:\Users\ASUS\Downloads\parkingSystem\public"

find_str = r'<a href="car-wash.html">🧽 Car Wash</a>'
replace_str = r'<a href="gate-monitor.html">⏱ Gate Monitor</a>\n<a href="car-wash.html">🧽 Car Wash</a>'

for filename in os.listdir(public_dir):
    if filename.endswith(".html") and filename != "gate-monitor.html":
        filepath = os.path.join(public_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        if "<a href=\"gate-monitor.html\">⏱ Gate Monitor</a>" not in content:
            new_content = re.sub(find_str, replace_str, content)
            if new_content != content:
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"Updated {filename}")

print("Done")
