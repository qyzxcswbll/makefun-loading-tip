import os

line = "Tip: Adulting is just laundry, dishes, and inbox reloading forever — press nothing, the progress bar is decorative."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
print(line)
