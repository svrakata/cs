first_name = "kamen"
last_name = "kamenov"

full_name = f"{first_name} {last_name}"

print(full_name.title())

not_trimmed = "   rerell     "
print(not_trimmed)

trimmed = not_trimmed.strip()

print(trimmed)


print(full_name.upper())
print(full_name.lower())
print(full_name.title())

quote = f"""
    multi line string

    

    {full_name}
"""

print(quote)