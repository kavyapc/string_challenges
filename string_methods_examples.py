# ============================================================
# 15 Examples of Manipulating Multiline Strings with String Methods
# Covers: find, split, upper, lower, replace, strip, join, count,
#         startswith, endswith, title, center, zfill, partition,
#         concatenation (+) and repetition (*)
# ============================================================


# --- Example 1: upper() and lower() — Transforming Case ---
# upper() converts every character to uppercase, lower() to lowercase.
# Useful for normalising user input or creating visual emphasis.
poem = """roses are red,
violets are blue,
python is awesome,
and so are you."""

print("\n--- Example 1: upper() and lower() ---")
print("\nOriginal poem:\n" + poem)
print("\nAll uppercase:\n" + poem.upper())
print("\nAll lowercase:\n" + poem.lower())


# --- Example 2: title() — Title Case Formatting ---
# title() capitalises the first letter of every word.
# Great for formatting names, headings, or book titles entered by users.
raw_title = """the hitchhiker's guide to the galaxy:
a novel by douglas adams"""

print("\n--- Example 2: title() ---")
print("\nRaw text:\n" + raw_title)
print("\nTitle case:\n" + raw_title.title())


# --- Example 3: strip(), lstrip(), rstrip() — Removing Whitespace ---
# strip() removes leading and trailing whitespace (spaces, tabs, newlines).
# lstrip() removes only from the left; rstrip() only from the right.
messy_text = """
   \tThis paragraph has unwanted spaces and tabs on both sides.   \t
   \tClean it up with strip() to get just the content you need.   \t
"""

print("\n--- Example 3: strip() ---")
print("Before strip():")
print(repr(messy_text))          # repr() shows hidden characters
print("\nAfter strip():")
print(messy_text.strip())


# --- Example 4: replace() — Swapping Words in a Text ---
# replace(old, new) substitutes every occurrence of a substring with another.
# Here we update an old announcement by replacing outdated details.
announcement = """Dear students,
\tThe exam scheduled for Monday has been postponed.
\tThe new date for the Monday exam is Wednesday.
\tPlease update your Monday calendars accordingly."""

print("\n--- Example 4: replace() ---")
print("\nOriginal announcement:\n" + announcement)
updated = announcement.replace("Monday", "Friday")
print("\nUpdated announcement (Monday → Friday):\n" + updated)


# --- Example 5: find() and index() — Locating Substrings ---
# find() returns the index of the first match, or -1 if not found.
# index() does the same but raises a ValueError if not found.
log = """ERROR: Disk space critically low.
WARNING: Memory usage above 80%.
INFO: Backup completed successfully.
ERROR: Network connection timed out."""

print("\n--- Example 5: find() ---")
print("\nSystem log:\n" + log)
first_error = log.find("ERROR")
second_error = log.find("ERROR", first_error + 1)   # start search after first match
print(f"\nPosition of 1st ERROR:\t{first_error}")
print(f"Position of 2nd ERROR:\t{second_error}")
print(f"Is there a CRITICAL entry? {'Yes' if log.find('CRITICAL') != -1 else 'No'}")


# --- Example 6: count() — Counting Occurrences ---
# count(sub) returns how many times a substring appears in the string.
# Useful for basic text analysis or frequency checks.
speech = """We shall fight on the beaches,
we shall fight on the landing grounds,
we shall fight in the fields and in the streets,
we shall fight in the hills;
we shall never surrender."""

print("\n--- Example 6: count() ---")
print("\nSpeech excerpt:\n" + speech)
fight_count = speech.count("fight")
shall_count = speech.count("shall")
print(f"\n\t'fight' appears:\t{fight_count} times")
print(f"\t'shall' appears:\t{shall_count} times")


# --- Example 7: split() — Breaking a String into a List ---
# split(sep) divides the string at each separator and returns a list.
# Without a separator it splits on any whitespace, including newlines.
csv_data = """Alice,30,Engineer,New York
Bob,25,Designer,Los Angeles
Carol,35,Manager,Chicago"""

print("\n--- Example 7: split() ---")
print("\nRaw CSV data:\n" + csv_data)
rows = csv_data.split("\n")          # split into individual lines
print(f"\nNumber of records:\t{len(rows)}")
for row in rows:
    fields = row.split(",")          # split each line by comma
    print(f"\tName: {fields[0]}\t| Age: {fields[1]}\t| Role: {fields[2]}\t| City: {fields[3]}")


# --- Example 8: join() — Assembling a String from a List ---
# join(iterable) is the reverse of split(): it glues list items together
# using the string it is called on as the separator.
words = ["Python", "is", "simple", "powerful", "and", "fun"]

print("\n--- Example 8: join() ---")
print("\nWord list:\t" + str(words))
one_line   = " ".join(words)                  # join with a space
bulleted   = "\n\t• ".join(words)             # join with newline + bullet + tab
print("\nJoined as sentence:\n\t" + one_line)
print("\nJoined as bullet list:\n\t• " + bulleted)


# --- Example 9: startswith() and endswith() — Checking Boundaries ---
# startswith(prefix) and endswith(suffix) return True/False.
# Both accept a tuple of options to check multiple prefixes/suffixes at once.
files = """report_2024.pdf
summary_2024.docx
data_export.csv
presentation.pptx
archive_2023.pdf"""

print("\n--- Example 9: startswith() and endswith() ---")
print("\nFile list:\n" + files)
for filename in files.split("\n"):
    if filename.endswith((".pdf", ".docx")):
        tag = "📄 Document"
    elif filename.endswith(".csv"):
        tag = "📊 Spreadsheet"
    else:
        tag = "📁 Other"
    prefix = "✅ Current" if filename.startswith(("report", "summary", "data")) else "🗂  Archive"
    print(f"\t{filename:<25}\t{tag}\t{prefix}")


# --- Example 10: partition() — Splitting at the First Occurrence ---
# partition(sep) splits the string into exactly three parts:
# (before, separator, after). Unlike split(), it always returns 3 elements.
config_lines = """host=localhost
port=5432
database=myapp_db
user=admin
password=s3cr3t!"""

print("\n--- Example 10: partition() ---")
print("\nConfig file:\n" + config_lines)
print("\nParsed key-value pairs:")
for line in config_lines.split("\n"):
    key, sep, value = line.partition("=")
    print(f"\tKey: {key:<12}\tValue: {value}")


# --- Example 11: center() — Centring Text for Display ---
# center(width, fillchar) centres the string within a field of given width,
# padding both sides with the fill character (default is a space).
width = 50

print("\n--- Example 11: center() ---")
header = "MONTHLY SALES REPORT"
divider = "=" * width                          # string REPETITION with *
sub     = "January 2024"

print("\n" + divider)
print(header.center(width))                    # centre the title
print(sub.center(width, "-"))                  # centre with dashes
print(divider)
# Simulate a mini table using center and concatenation
for product, sales in [("Laptops", 142), ("Phones", 310), ("Tablets", 87)]:
    row = product.ljust(20) + str(sales).rjust(10) + " units"
    print("\t" + row)
print(divider)


# --- Example 12: String Concatenation with + ---
# The + operator joins two or more strings into one.
# You can build complex multiline strings step by step this way.
first_name  = "Ada"
last_name   = "Lovelace"
birth_year  = "1815"
profession  = "Mathematician & first computer programmer"

# Build a formatted bio by concatenating fragments
bio  = "\n" + "=" * 45 + "\n"
bio += "\tName:\t\t"  + first_name + " " + last_name + "\n"
bio += "\tBorn:\t\t"  + birth_year                   + "\n"
bio += "\tProfession:\t" + profession                 + "\n"
bio += "=" * 45

print("\n--- Example 12: String Concatenation with + ---")
print(bio)


# --- Example 13: String Repetition with * ---
# The * operator repeats a string a given number of times.
# Handy for creating separators, patterns, or loading-bar visuals.
print("\n--- Example 13: String Repetition with * ---")

# Progress bar simulation
for percent in [0, 25, 50, 75, 100]:
    filled  = "█" * (percent // 5)          # filled portion
    empty   = "░" * (20 - percent // 5)     # empty portion
    bar     = "[" + filled + empty + "]"
    print(f"\tProgress: {bar} {percent:>3}%")

# Decorative banner using repetition + concatenation
banner = "\n" + ("~" * 10 + " DONE " + "~" * 10) + "\n"
print(banner)


# --- Example 14: Combining split(), replace(), and join() ---
# A powerful pattern: split a text into parts, transform each part,
# then rejoin — effectively a find-and-transform pipeline.
template = """Dear [NAME],
\tThank you for your order of [PRODUCT].
\tYour [PRODUCT] will arrive by [DATE].
\tIf you have questions, reply to this email, [NAME].
\tBest regards,\n\tThe [COMPANY] Team"""

print("\n--- Example 14: split() + replace() + join() pipeline ---")
print("\nTemplate:\n" + template)

# Fill in the placeholders via chained replace() calls
filled = (template
          .replace("[NAME]",    "Maria")
          .replace("[PRODUCT]", "Wireless Keyboard")
          .replace("[DATE]",    "March 5, 2024")
          .replace("[COMPANY]", "TechShop"))

print("\nFilled template:\n" + filled)


# --- Example 15: zfill() + Concatenation — Generating Formatted IDs ---
# zfill(width) pads a numeric string with leading zeros on the left.
# Combined with concatenation we can auto-generate structured identifiers.
departments = """HR
Engineering
Marketing
Finance
Support"""

print("\n--- Example 15: zfill() + Concatenation — Formatted ID Generator ---")
print("\nDepartments:\n" + departments)
print("\nGenerated Employee IDs:")

dept_list = departments.split("\n")
header_line = "\t" + "-" * 40
print(header_line)
for index, dept in enumerate(dept_list, start=1):
    # Build ID: first 3 letters of dept (upper) + "-" + zero-padded number
    code  = dept[:3].upper()
    number = str(index * 100).zfill(6)          # e.g. "000100"
    emp_id = "EMP-" + code + "-" + number        # concatenation with +
    print(f"\t{dept:<15}\t→\t{emp_id}")
print(header_line + "\n")
