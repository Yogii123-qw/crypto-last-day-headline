import os
TEXT = "Stablecoin Reserves Revealed as Three Daves Venmoing Each Other\n"
path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
open(path, "w", encoding="utf-8", newline="\n").write(TEXT)
