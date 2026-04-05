import os

directory = r"c:\Users\ASUS\Downloads\parkingSystem"
link_tag = '<link rel="stylesheet" href="global.css">'

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            if link_tag not in content and "</head>" in content:
                content = content.replace("</head>", f"    {link_tag}\n</head>")
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"Injected global.css into {filename}")
            else:
                print(f"Skipped {filename} (already injected or no </head> tag)")
        except Exception as e:
            print(f"Error processing {filename}: {e}")
