import importlib.util, statistics, timeit, tracemalloc, platform, sys
spec = importlib.util.spec_from_file_location("ab", "check_anagrams1.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
print(f"Python {sys.version.split()[0]} | {platform.platform()}", flush=True)
print("Warmup x2; 5 repeats; median timings; memory measured separately.", flush=True)
for label, (a,b,lower) in m.make_test_cases().items():
    expected = m.anagram_sort(a,b)
    rows = []
    print("\\n== " + label + " ==", flush=True)
    for name,fn,lo in m.SOLUTIONS:
        if not lower and lo: continue
        assert fn(a,b) == expected, name + " failed correctness"
        fn(a,b); fn(a,b)
        timer = timeit.Timer(lambda: fn(a,b))
        number = timer.autorange()[0]
        median_us = statistics.median(timer.repeat(repeat=5, number=number)) / number * 1e6
        tracemalloc.start(); fn(a,b); peak = tracemalloc.get_traced_memory()[1] / 1024; tracemalloc.stop()
        rows.append((median_us,name,peak))
    rows.sort(); fastest=rows[0][0]
    for us,name,kib in rows:
        print(f"  {name:<16}{us:9.2f} us ({us/fastest:5.2f}x) | peak traced {kib:7.1f} KiB", flush=True)
print("\\nAll results matched sorted() reference.", flush=True)
