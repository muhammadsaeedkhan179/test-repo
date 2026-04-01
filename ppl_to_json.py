# ppl_to_json_gemini.py
import os
import json

# ============================
# Step 1: Paths set karo
# ============================
# Gemini folder path
gemini_folder = r"C:\Users\A H C\Desktop\Gemini"

# .ppl file ka naam (yahan apni file ka exact naam daalna)
ppl_filename = "MasterPlayerFileGradeLevel.ppl"

# Full path banate hain
ppl_file = os.path.join(gemini_folder, ppl_filename)
output_file = os.path.join(gemini_folder, "output_data.json")

# ============================
# Step 2: File existence check
# ============================
if not os.path.isfile(ppl_file):
    raise FileNotFoundError(
        f"❌ File not found: {ppl_file}\n"
        "Make sure the .ppl file is in the Gemini folder and the filename is correct."
    )

# ============================
# Step 3: File read and decode
# ============================
data = []

with open(ppl_file, "rb") as f:
    content = f.read()

# UTF-8 try, agar fail ho to latin1
try:
    text = content.decode("utf-8")
except UnicodeDecodeError:
    text = content.decode("latin1")

# Split by lines
lines = text.splitlines()

# Header detect karo (first line)
header = lines[0].split(",")  # agar comma-separated na ho to '\t' try karo

# Data map karo
for line in lines[1:]:
    values = line.split(",")  # yahan bhi separator adjust kar sakte ho
    if len(values) == len(header):
        record = dict(zip(header, values))
        data.append(record)

# ============================
# Step 4: Save as JSON
# ============================
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print(f"✅ JSON file ban gayi: {output_file}")