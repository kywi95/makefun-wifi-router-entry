import os
LINE = "I didn't drop your call — I was buffering my confession: I've been giving the neighbour's phone full bars because he never makes me update my firmware at 2 a.m."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
