import os
import re

public_dir = r"c:\Users\ASUS\Downloads\parkingSystem\public"

find_str = r'<a href="payment.html">💳 Payments</a>\s*<hr>\s*<a href="profile.html">👤 Profile</a>'
replace_str = r'<a href="payment.html">💳 Payments</a>\n<hr>\n<a href="car-wash.html">🧽 Car Wash</a>\n<hr>\n<a href="profile.html">👤 Profile</a>'

for filename in os.listdir(public_dir):
    if filename.endswith(".html") and filename != "car-wash.html":
        filepath = os.path.join(public_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        if re.search(find_str, content):
            new_content = re.sub(find_str, replace_str, content)
            if new_content != content:
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"Updated {filename}")
        else:
            print(f"Pattern not found in {filename}")

print("Done")
