import numpy as np
import sys
data = np.fromstring(sys.stdin.buffer.read(), dtype=int, sep=' ')
print(sum(data))