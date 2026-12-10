# w36-2 Lab — Python Foundations I
#
# A plain script. Fill in every TODO, then run the whole thing top-to-bottom with
# `uv run lab.py` (or the Positron "Run" button) and check the output.
# Uses only built-in Python — no libraries needed.
# When you finish, `git commit` your work (see the bottom of this file).

# --- 0. Console vs script  (objective 1) -----------------------------------
# A bare expression only echoes in the interactive Console — never in a script.
# In a script you must print() anything you want to see:
print(2 + 2)

100 * 3          # computed, then discarded — no output
print(100 * 3)   # 300  <- this is what you see when you RUN the script

# TODO: write ONE line that prints the result of 7 * 6.


# --- 1. Scalar types & f-strings  (objective 2) -----------------------------
region  = "East"
revenue = 51.4        # float
units   = 1200        # int
is_open = True        # bool

# type() tells you what something is:
print(type(region), type(revenue), type(units), type(is_open))

# f-strings glue values into text. Anything in { } is evaluated.
print(f"{region} sold {revenue} mDKK across {units} units")

# TODO: make three variables of your own — a store name (str), a price (float),
# and a quantity (int). Then print one f-string sentence using all three,
# and also print the total value (price * quantity).


# --- 2. Strings: indexing & slicing  (objective 2) --------------------------
# Remember: indexing starts at 0, and a slice EXCLUDES its stop index.
code = "DK-EAST-2026"
#       0123456789...        (index each character from 0)
print(code[0])       # first char
print(code[-1])       # last char
print(code[3:7])      # a slice — which characters? predict before running

# TODO: from `code`, use slicing to pull out:
#   (a) just "DK"      -> print it
#   (b) just "EAST"    -> print it
#   (c) the string reversed  (hint: [::-1])


# --- 3. Lists — ordered & mutable  (objective 2) ----------------------------
sales = [42, 30, 51, 22, 38]     # revenue per region, mDKK
print("first:", sales[0], " last:", sales[-1])
print("middle three:", sales[1:4])
print("count:", len(sales), " total:", sum(sales), " best:", max(sales))

# Lists can change in place:
sales.append(45)     # add a new region at the end
sales[0] = 40         # correct the first value
print(sales)

# TODO: create a list `regions` with these 5 names (same order as `sales`):
#   "North", "South", "East", "West", "Central"
# Then print the FIRST region, the LAST region, and the number of regions.


# --- 4. Dicts — look up by key  (objective 2) -------------------------------
# A dict pairs each region name with its revenue — labelled, not positional.
revenue = {"North": 42, "South": 30, "East": 51, "West": 22, "Central": 38}
print("East:", revenue["East"])           # look up by key
revenue["North"] = 44                       # update a value
print("has West?", "West" in revenue)      # membership test

# TODO: build a dict `units_sold` mapping each of the 5 region names to a
# number of units (make the numbers up). Then:
#   (a) print the units for "South"
#   (b) add a new region "Online" with some units
#   (c) print all the region names (hint: list(units_sold.keys()))


# --- 5. Tuples — a fixed group  (objective 2) -------------------------------
# A tuple groups values that belong together and shouldn't change.
hq = (56.16, 10.20)          # (latitude, longitude) of the office
lat, lon = hq                 # unpack into two names at once
print(f"HQ is at lat={lat}, lon={lon}")

# TODO: make a tuple `best_region` holding a name and its revenue,
# e.g. ("East", 51). Unpack it into two variables `name` and `value`,
# then print: "East is the top region with 51 mDKK" (using your values).


# --- 6. Control flow: if / elif / else  (objective 3) -----------------------
value = 51
if value >= 50:
    label = "high"
elif value >= 30:
    label = "medium"
else:
    label = "low"
print(f"{value} is {label}")

# TODO: write a classifier for a single number `x`.
# Set x = 27, then use if/elif/else to print "high" (>=50),
# "medium" (>=30), or "low" (otherwise). Change x and re-run to test each branch.


# --- 7. Control flow: for-loops  (objective 3) ------------------------------
regions = ["North", "South", "East"]
for region in regions:
    print("processing", region)

# Loop over a dict's keys AND values with .items():
revenue = {"North": 44, "South": 30, "East": 51, "West": 22, "Central": 38}
for name, val in revenue.items():
    print(f"{name}: {val} mDKK")

# TODO: loop over `revenue` and print ONLY the regions whose revenue is >= 40.
# (Combine a for-loop with an if.)


# --- 8. Put it together: total + filter  (objectives 2 & 3) ----------------
# TODO: using the `revenue` dict above, in ONE loop:
#   - keep a running `total` of all revenue
#   - collect into a list `strong` every region with revenue >= 40
# Then print the total and the `strong` list.
#
# Skeleton to fill in:
total = 0
strong = []
for name, val in revenue.items():
    ...   # add to total; if val >= 40, append name to strong
print("total:", total)
print("strong regions:", strong)


# --- 9. Save your work  (objective 1 — the git habit) -----------------------
# In a terminal, from your course project folder:
#
#   git add -A
#   git commit -m "Complete w36-2 lab: types and control flow"
#
# You committed your first Python lab. Do this at the end of every hands-on session.
