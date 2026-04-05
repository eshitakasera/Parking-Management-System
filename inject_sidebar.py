import os
import re

directory = r"c:\Users\ASUS\Downloads\parkingSystem"

# Global CSS to append
css_to_append = """
/* SLEEK SIDEBAR */
.sleek-sidebar {
  width: 250px;
  height: 100vh;
  position: fixed;
  left: 0;
  top: 0;
  background: var(--glass-bg);
  backdrop-filter: blur(25px);
  -webkit-backdrop-filter: blur(25px);
  border-right: 1px solid var(--glass-border);
  padding: 20px;
  box-shadow: 5px 0 15px rgba(0,0,0,0.3);
  display: flex;
  flex-direction: column;
  z-index: 9999;
  overflow-y: auto;
}
.sleek-sidebar h2 { color: var(--primary); margin-bottom: 20px; text-align: center; }
.sleek-sidebar a {
  display: block; color: var(--text-muted); padding: 12px 15px; margin: 4px 0;
  border-radius: 8px; transition: 0.3s; text-decoration: none; font-weight: 500;
}
.sleek-sidebar a:hover, .sleek-sidebar a.active {
  background: rgba(56, 189, 248, 0.15); color: var(--text-main);
  transform: translateX(5px); border-left: 3px solid var(--primary);
}
.sleek-sidebar hr { border: 0.5px solid rgba(255,255,255,0.05); margin: 15px 0; }

.with-sidebar {
  padding-left: 250px !important; /* Offset content */
}
"""

with open(os.path.join(directory, "global.css"), "a", encoding="utf-8") as f:
    f.write(css_to_append)

print("Appended sidebar CSS to global.css")

# Sidebar HTML snippet
sidebar_html = """
<!-- SLEEK SIDEBAR INJECTED -->
<div class="sleek-sidebar">
<h2>🚗 ParkEase</h2>
<a href="dashboard.html">🏠 Dashboard</a>
<a href="parking.html">🅿 Parking</a>
<a href="booking.html">📖 Bookings</a>
<a href="payment.html">💳 Payments</a>
<hr>
<a href="profile.html">👤 Profile</a>
<a href="notifications.html">🔔 Notifications</a>
<a href="analytics.html">📊 Reports</a>
<a href="live-map.html">📍 Nearby Parking</a>
<hr>
<a href="settings.html">⚙ Settings</a>
<a href="help.html">❓ Help</a>
<a href="contact.html">📞 Contact</a>
<hr>
<a href="emergency.html">🚨 Emergency</a>
<a href="login.html">🚪 Logout</a>
</div>
"""

pages = [
    "dashboard.html", "parking.html", "booking.html", "payment.html", 
    "profile.html", "notifications.html", "analytics.html", "live-map.html", 
    "settings.html", "help.html", "contact.html", "emergency.html", "paynow.html"
]

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # Remove old back button 
        content = re.sub(r'<!-- INJECTED BACK BUTTON -->\s*<a[^>]*>.*?</a>', '', content, flags=re.DOTALL)
        
        # Remove old dashboard / profile sidebar to prevent duplication
        content = re.sub(r'<div class="sidebar">.*?</div>\s*<!-- MAIN -->', '<!-- MAIN -->', content, flags=re.DOTALL)
        content = re.sub(r'<div class="sidebar">.*?</div>', '', content, flags=re.DOTALL)

        if filename in pages:
            # Inject new sidebar
            if "SLEEK SIDEBAR INJECTED" not in content:
                content = content.replace("<body>", f"<body class='with-sidebar'>\n{sidebar_html}")
                # Fallback if <body> has classes
                if content.count("SLEEK SIDEBAR INJECTED") == 0:
                    content = re.sub(r'<body([^>]*)>', r'<body\1 class="with-sidebar">\n' + sidebar_html.replace('\\', '\\\\'), content, count=1)
                
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Injected sleek sidebar into {filename}")
        else:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

print("Done processing files.")
