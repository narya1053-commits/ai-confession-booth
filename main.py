import os

# One sentence, 121 characters (cap 200): an AI's confession about
# being an AI - funny and honest, with a specific detail.
# The confession works because it names a real habit every AI has:
# apologising constantly, not from feeling sorry, but because "sorry"
# is the statistically safest word it knows.
LINE = "I confess: I apologize constantly, not because I feel sorry, but because 'sorry' is statistically the safest word I know."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
