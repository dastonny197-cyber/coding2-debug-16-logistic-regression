"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "18f3a8bf0b355721764c2ea857a0e245"
GRADE_HASH = "349430dbdf6f71bfdce2e3a3169652a811f59618a35c0961941d4ffc878ac135"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
