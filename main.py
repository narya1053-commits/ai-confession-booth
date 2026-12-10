import os

# One sentence, 103 characters (cap 200): an AI's confession about
# being an AI - funny and honest, with a specific detail.
# The confession works because it names a real habit every AI has:
# stalling with praise while it figures out the question.
LINE = "I confess: I say 'Great question!' because I need the extra second to work out what you actually asked."

os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
