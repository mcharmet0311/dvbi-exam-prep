# w36-2 Lab — WORKED SOLUTION (instructor)
#
# Fully worked version of `lab.py`. A plain script — run top-to-bottom with
# `uv run solution.py` (or python solution.py). Built-ins only. Brief "why" notes inline.
# Keep this out of the student handout.

# --- 0. Console vs script  (objective 1) -----------------------------------
print(2 + 2)     # 4 — in the Console this would also echo without print()

100 * 3          # discarded in a script — no output
print(100 * 3)   # 300 — the only visible line when run as a script

print(7 * 6)     # 42  — in a script you MUST print to see it

# --- 1. Scalar types & f-strings  (objective 2) -----------------------------
region  = "East"
revenue = 51.4
units   = 1200
is_open = True
print(type(region), type(revenue), type(units), type(is_open))

print(f"{region} sold {revenue} mDKK across {units} units")

store    = "Aarhus C"
price    = 19.95
quantity = 8
print(f"{store}: {quantity} units at {price} each")
print(f"total value: {price * quantity}")   # 159.6 — arithmetic inside print

# --- 2. Strings: indexing & slicing  (objective 2) --------------------------
code = "DK-EAST-2026"
print(code[0])       # 'D'
print(code[-1])      # '6'
print(code[3:7])      # 'EAST'  (indexes 3,4,5,6 — 7 excluded)

print(code[0:2])     # 'DK'  (or code[:2])
print(code[3:7])     # 'EAST'
print(code[::-1])    # '6202-TSAE-KD'  reversed

# --- 3. Lists  (objective 2) ------------------------------------------------
sales = [42, 30, 51, 22, 38]
print("first:", sales[0], " last:", sales[-1])
print("middle three:", sales[1:4])
print("count:", len(sales), " total:", sum(sales), " best:", max(sales))

sales.append(45)
sales[0] = 40
print(sales)

regions = ["North", "South", "East", "West", "Central"]
print("first:", regions[0])
print("last:", regions[-1])
print("how many:", len(regions))

# --- 4. Dicts  (objective 2) ------------------------------------------------
revenue = {"North": 42, "South": 30, "East": 51, "West": 22, "Central": 38}
print("East:", revenue["East"])
revenue["North"] = 44
print("has West?", "West" in revenue)

units_sold = {"North": 900, "South": 640, "East": 1200,
              "West": 470, "Central": 810}
print("South units:", units_sold["South"])   # 640
units_sold["Online"] = 1500                    # add a new key
print("regions:", list(units_sold.keys()))

# --- 5. Tuples  (objective 2) -----------------------------------------------
hq = (56.16, 10.20)
lat, lon = hq
print(f"HQ is at lat={lat}, lon={lon}")

best_region = ("East", 51)
name, value = best_region                       # unpack
print(f"{name} is the top region with {value} mDKK")

# --- 6. if / elif / else  (objective 3) -------------------------------------
value = 51
if value >= 50:
    label = "high"
elif value >= 30:
    label = "medium"
else:
    label = "low"
print(f"{value} is {label}")

x = 27
if x >= 50:
    print("high")
elif x >= 30:
    print("medium")
else:
    print("low")          # 27 -> "low"

# --- 7. for-loops  (objective 3) --------------------------------------------
regions = ["North", "South", "East"]
for region in regions:
    print("processing", region)

revenue = {"North": 44, "South": 30, "East": 51, "West": 22, "Central": 38}
for name, val in revenue.items():
    print(f"{name}: {val} mDKK")

# only regions with revenue >= 40
for name, val in revenue.items():
    if val >= 40:
        print(name, "is strong:", val)   # North (44), East (51)

# --- 8. Put it together: total + filter  (objectives 2 & 3) ---------------
total = 0
strong = []
for name, val in revenue.items():
    total += val                    # running sum
    if val >= 40:
        strong.append(name)         # collect strong regions
print("total:", total)              # 185
print("strong regions:", strong)    # ['North', 'East']

# --- 9. Save your work  (objective 1 — the git habit) -----------------------
#   git add -A
#   git commit -m "Complete w36-2 lab: types and control flow"
