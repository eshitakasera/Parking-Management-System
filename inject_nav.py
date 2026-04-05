import os

directory = r"c:\Users\ASUS\Downloads\parkingSystem"
files_to_inject = [
    "parking.html",
    "analytics.html",
    "notifications.html",
    "settings.html",
    "live-map.html",
    "payment.html",
    "emergency.html",
    "paynow.html",
    "help.html",
    "booking.html"
]

fab_html = """
<!-- INJECTED BACK BUTTON -->
<a href="dashboard.html" style="position:fixed; bottom:20px; left:20px; background:#38bdf8; color:black; padding:12px 20px; border-radius:30px; text-decoration:none; font-weight:bold; box-shadow:0 4px 10px rgba(0,0,0,0.5); z-index:9999; display:flex; align-items:center; gap:8px; transition:0.3s;" onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">⬅ Back</a>
</body>
"""

for filename in os.listdir(directory):
    if filename in files_to_inject:
        filepath = os.path.join(directory, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            # Prevent double injection
            if "INJECTED BACK BUTTON" not in content and "</body>" in content:
                content = content.replace("</body>", fab_html)
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"Injected Back Button into {filename}")
            else:
                print(f"Skipped {filename} (already injected or no </body> tag)")
        except Exception as e:
            print(f"Error processing {filename}: {e}")
