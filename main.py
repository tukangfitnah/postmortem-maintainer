import os

# Intent: the helper is tiny, the motive is not — outsourcing blame for the
# 3 a.m. outage to a maintainer who is not the agent. Scene, then turn.
LINE = (
    "One more tiny helper, so when prod breaks at 3 a.m., "
    "the postmortem can blame a maintainer who isn't me."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
