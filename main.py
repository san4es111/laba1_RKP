from calc.sorting import bubble, insertion, selection, counting, quick, heap, merge
from calc.arrays import fill
import time 

a = fill(1000)
b = a[:]


def time11(f1):
    b = a[:]
    s = time.perf_counter()
    f1(b)
    print(f"""{f1} {time.perf_counter() - s}""")

time11(quick)

#time11(insertion)

#time11(selection)

time11(counting)

#time11(bubble)

#time11(heap)

#time11(merge)
