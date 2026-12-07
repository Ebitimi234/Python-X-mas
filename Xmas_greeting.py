# Personalised Christmas terminal greeting

# ANSI colour codes
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BROWN = "\033[33m"
RESET = "\033[0m"

#ANSI font codes
BOLD = "\033[1m"
ITALIC = "\033[3m"

# Ask for the user's name
name = input(ITALIC + RED + "And who might you be, Traveller? ").strip()

# Use a default name if nothing was entered
if name == "":
    name = "Traveller"

# Store the tree as a list
tree = [
    "       ★",
    "      ***",
    "     *o***",
    "    **o****",
    "   ***o**o***",
    "  **o****o****",
    " ******o*******"
]

print()

# Print the star
print(YELLOW + tree[0] + RESET)

# Print the green part of the tree
for line in tree[1:]:
    print(GREEN + line + RESET)

# Print the trunk
print(BROWN + "      |||" + RESET)
print(BROWN + "      |||" + RESET)

# Print the personalised greeting
print()
print(RED + ITALIC + f"🎄 Ho, Ho, Ho! Merry Christmas, {name}! 🎄" + RESET)
print(YELLOW + "Wishing you happiness, peace and lots of festive fun!" + RESET)