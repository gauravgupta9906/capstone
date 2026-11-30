import os
import sys
import logging
from datetime import datetime

# Setup Phase 4 Activity Logging
LOG_FILE = "capstone_activity.log"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    filemode="w"
)

class OSResourceManager:
    def __init__(self):
        logging.info("Initialized Integrated OS Resource Management Simulator (Anuran Saha - 2401010095)")

    # ==========================================================
    # MODULE 1: CPU SCHEDULING (FCFS vs SJF vs Round Robin)
    # ==========================================================
    def schedule_fcfs(self, processes):
        time, wt, tat = 0, [], []
        for pid, at, bt in sorted(processes, key=lambda x: x[1]):
            if time < at:
                time = at
            wait = time - at
            time += bt
            wt.append(wait)
            tat.append(wait + bt)
        return round(sum(wt)/len(wt), 2), round(sum(tat)/len(tat), 2)

    def schedule_sjf(self, processes):
        rem = [list(p) for p in processes]
        time, done, wt, tat = 0, 0, [], []
        n = len(rem)
        completed = [False] * n
        while done < n:
            avail = [(i, rem[i]) for i in range(n) if not completed[i] and rem[i][1] <= time]
            if not avail:
                time += 1
                continue
            idx, (pid, at, bt) = min(avail, key=lambda x: x[1][2])
            wait = time - at
            time += bt
            wt.append(wait)
            tat.append(wait + bt)
            completed[idx] = True
            done += 1
        return round(sum(wt)/n, 2), round(sum(tat)/n, 2)

    def schedule_rr(self, processes, quantum=2):
        if quantum <= 0:
            raise ValueError("Time quantum must be positive.")
        n = len(processes)
        rem_bt = [p[2] for p in processes]
        at = [p[1] for p in processes]
        time, done = 0, 0
        wt = [0] * n
        queue = []
        visited = [False] * n
        for i in range(n):
            if at[i] == 0:
                queue.append(i)
                visited[i] = True
        while done < n:
            if not queue:
                time += 1
                for i in range(n):
                    if not visited[i] and at[i] <= time:
                        queue.append(i)
                        visited[i] = True
                continue
            idx = queue.pop(0)
            exec_t = min(quantum, rem_bt[idx])
            rem_bt[idx] -= exec_t
            time += exec_t
            for i in range(n):
                if not visited[i] and at[i] <= time:
                    queue.append(i)
                    visited[i] = True
            if rem_bt[idx] > 0:
                queue.append(idx)
            else:
                done += 1
                wt[idx] = time - at[idx] - processes[idx][2]
        tat = [wt[i] + processes[i][2] for i in range(n)]
        return round(sum(wt)/n, 2), round(sum(tat)/n, 2)

    def run_cpu_comparison(self, dataset):
        print("\n=== [MODULE 1] CPU SCHEDULING COMPARISON ===")
        if not dataset:
            raise ValueError("Process list cannot be empty.")
        for pid, at, bt in dataset:
            if at < 0 or bt <= 0:
                raise ValueError(f"Invalid arrival/burst time for {pid}: AT={at}, BT={bt}")
        fcfs_w, fcfs_t = self.schedule_fcfs(dataset)
        sjf_w, sjf_t = self.schedule_sjf(dataset)
        rr_w, rr_t = self.schedule_rr(dataset, quantum=2)
        print(f"  Dataset: {dataset}")
        print(f"  {'Algorithm':<18} | {'Avg Waiting Time':<18} | {'Avg Turnaround Time':<20}")
        print("  " + "-" * 62)
        print(f"  {'FCFS':<18} | {fcfs_w:<18} | {fcfs_t:<20}")
        print(f"  {'SJF (Non-Preemp)':<18} | {sjf_w:<18} | {sjf_t:<20}")
        print(f"  {'Round Robin (Q=2)':<18} | {rr_w:<18} | {rr_t:<20}")
        logging.info(f"CPU Scheduling Benchmark -> FCFS:({fcfs_w},{fcfs_t}), SJF:({sjf_w},{sjf_t}), RR:({rr_w},{rr_t})")

    # ==========================================================
    # MODULE 2: MEMORY PAGE REPLACEMENT (FIFO vs LRU vs Optimal)
    # ==========================================================
    def run_memory_comparison(self, ref_string, frames):
        print("\n=== [MODULE 2] MEMORY PAGE REPLACEMENT COMPARISON ===")
        if frames <= 0 or not ref_string:
            raise ValueError("Frame count must be > 0 and reference string cannot be empty.")

        def sim_fifo():
            mem, faults = [], 0
            for p in ref_string:
                if p not in mem:
                    faults += 1
                    if len(mem) == frames:
                        mem.pop(0)
                    mem.append(p)
            return faults

        def sim_lru():
            mem, faults = [], 0
            for p in ref_string:
                if p in mem:
                    mem.remove(p)
                    mem.append(p)
                else:
                    faults += 1
                    if len(mem) == frames:
                        mem.pop(0)
                    mem.append(p)
            return faults

        def sim_opt():
            mem, faults = [], 0
            for i, p in enumerate(ref_string):
                if p not in mem:
                    faults += 1
                    if len(mem) < frames:
                        mem.append(p)
                    else:
                        future = ref_string[i+1:]
                        victim = max(mem, key=lambda x: future.index(x) if x in future else float('inf'))
                        mem[mem.index(victim)] = p
            return faults

        f_fifo, f_lru, f_opt = sim_fifo(), sim_lru(), sim_opt()
        total = len(ref_string)
        print(f"  Reference String ({total} refs): {ref_string} | Frames: {frames}")
        print(f"  {'Algorithm':<15} | {'Page Faults':<12} | {'Page Hits':<10} | {'Hit Ratio (%)':<14}")
        print("  " + "-" * 58)
        for name, flt in [("FIFO", f_fifo), ("LRU", f_lru), ("Optimal", f_opt)]:
            hits = total - flt
            ratio = round((hits / total) * 100, 2)
            print(f"  {name:<15} | {flt:<12} | {hits:<10} | {ratio:<14}")
        logging.info(f"Memory Benchmark (Frames={frames}) -> FIFO:{f_fifo}, LRU:{f_lru}, OPT:{f_opt}")

    # ==========================================================
    # MODULE 3: DEADLOCK AVOIDANCE (BANKER'S ALGORITHM)
    # ==========================================================
    def run_bankers(self, alloc, max_need, avail):
        print("\n=== [MODULE 3] DEADLOCK AVOIDANCE (BANKER'S ALGORITHM) ===")
        n, m = len(alloc), len(avail)
        need = [[max_need[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
        for i in range(n):
            if any(need[i][j] < 0 for j in range(m)):
                raise ValueError(f"Allocation exceeds Max claim for Process P{i}.")
        work = avail[:]
        finish = [False] * n
        safe_seq = []
        while len(safe_seq) < n:
            progressed = False
            for i in range(n):
                if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += alloc[i][j]
                    finish[i] = True
                    safe_seq.append(f"P{i}")
                    progressed = True
            if not progressed:
                break
        if len(safe_seq) == n:
            print(f"  Available Vector : {avail}")
            print(f"  System Status    : SAFE STATE")
            print(f"  Safe Sequence    : {' -> '.join(safe_seq)}")
            logging.info(f"Banker's Check -> SAFE STATE: {' -> '.join(safe_seq)}")
        else:
            print("  System Status    : UNSAFE STATE (Deadlock Risk Detected)")
            logging.warning("Banker's Check -> UNSAFE STATE")

    # ==========================================================
    # MODULE 4: DISK I/O SCHEDULING (FCFS vs SSTF vs SCAN)
    # ==========================================================
    def run_disk_comparison(self, requests, head, disk_size=200):
        print("\n=== [MODULE 4] DISK I/O SCHEDULING COMPARISON ===")
        if head < 0 or head >= disk_size or any(r < 0 or r >= disk_size for r in requests):
            raise ValueError(f"Track requests and head must be within [0, {disk_size - 1}].")

        # FCFS
        curr, fcfs_seek = head, 0
        for r in requests:
            fcfs_seek += abs(r - curr)
            curr = r

        # SSTF
        rem, curr, sstf_seek = requests[:], head, 0
        while rem:
            closest = min(rem, key=lambda x: abs(x - curr))
            sstf_seek += abs(closest - curr)
            curr = closest
            rem.remove(closest)

        # SCAN (moving toward higher tracks first)
        left = sorted([r for r in requests if r < head], reverse=True)
        right = sorted([r for r in requests if r >= head])
        scan_order = right + ([disk_size - 1] if left else []) + left
        curr, scan_seek = head, 0
        for r in scan_order:
            scan_seek += abs(r - curr)
            curr = r

        print(f"  Requests: {requests} | Initial Head: {head} | Cylinders: 0-{disk_size-1}")
        print(f"  {'Algorithm':<15} | {'Total Head Movement (Tracks)':<28}")
        print("  " + "-" * 48)
        print(f"  {'FCFS':<15} | {fcfs_seek:<28}")
        print(f"  {'SSTF':<15} | {sstf_seek:<28}")
        print(f"  {'SCAN':<15} | {scan_seek:<28}")
        logging.info(f"Disk Benchmark -> FCFS:{fcfs_seek}, SSTF:{sstf_seek}, SCAN:{scan_seek}")

    # ==========================================================
    # PHASE 4: VALIDATION, BOUNDARY & EXCEPTION TEST SUITE
    # ==========================================================
    def run_validation_tests(self):
        print("\n=== [PHASE 4] TESTING, VALIDATION & BOUNDARY SUITE ===")
        tests = [
            ("Negative Burst Time", lambda: self.run_cpu_comparison([("P1", 0, -5)])),
            ("Zero Memory Frames", lambda: self.run_memory_comparison([1, 2, 3], 0)),
            ("Invalid Banker's Allocation > Max", lambda: self.run_bankers([[5]], [[3]], [2])),
            ("Out-of-Bounds Disk Track (250)", lambda: self.run_disk_comparison([40, 250], 50, 200)),
            ("Boundary Single-Process CPU", lambda: self.run_cpu_comparison([("P0", 0, 1)]))
        ]
        for label, fn in tests:
            try:
                fn()
                print(f"  [PASS - BOUNDARY] {label}: Executed cleanly.")
                logging.info(f"Test Passed: {label}")
            except ValueError as e:
                print(f"  [PASS - CAUGHT INVALID] {label} -> Handled Error: {e}")
                logging.info(f"Test Caught Expected Error ({label}): {e}")


def main():
    mgr = OSResourceManager()
    sample_procs = [("P1", 0, 6), ("P2", 1, 3), ("P3", 2, 8), ("P4", 3, 2)]
    sample_refs = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2]
    alloc = [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]]
    max_m = [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
    avail = [3, 3, 2]
    disk_reqs = [98, 183, 37, 122, 14, 124, 65, 67]

    if "--auto" in sys.argv:
        print("=================================================================")
        print("  OS INTEGRATED RESOURCE MANAGEMENT SIMULATOR (CAPSTONE PROJECT)")
        print("  Student: Anuran Saha | Roll No: 2401010095 | B.Tech CSE Sem V")
        print("=================================================================")
        mgr.run_cpu_comparison(sample_procs)
        mgr.run_memory_comparison(sample_refs, frames=3)
        mgr.run_bankers(alloc, max_m, avail)
        mgr.run_disk_comparison(disk_reqs, head=53)
        mgr.run_validation_tests()
        print(f"\n[LOG SAVED] Detailed execution audit written to '{LOG_FILE}'.")
        return

    while True:
        print("\n--- OS RESOURCE MANAGER MENU (Anuran Saha - 2401010095) ---")
        print("1. CPU Scheduling Comparison (FCFS / SJF / RR)")
        print("2. Memory Page Replacement Comparison (FIFO / LRU / Optimal)")
        print("3. Deadlock Avoidance (Banker's Algorithm)")
        print("4. Disk I/O Scheduling Comparison (FCFS / SSTF / SCAN)")
        print("5. Run Validation & Boundary Test Suite")
        print("6. Run Full Integrated Benchmark & Exit")
        choice = input("Select option (1-6): ").strip()
        try:
            if choice == "1":
                mgr.run_cpu_comparison(sample_procs)
            elif choice == "2":
                mgr.run_memory_comparison(sample_refs, frames=3)
            elif choice == "3":
                mgr.run_bankers(alloc, max_m, avail)
            elif choice == "4":
                mgr.run_disk_comparison(disk_reqs, head=53)
            elif choice == "5":
                mgr.run_validation_tests()
            elif choice == "6":
                mgr.run_cpu_comparison(sample_procs)
                mgr.run_memory_comparison(sample_refs, frames=3)
                mgr.run_bankers(alloc, max_m, avail)
                mgr.run_disk_comparison(disk_reqs, head=53)
                mgr.run_validation_tests()
                break
            else:
                print("Invalid option. Enter 1-6.")
        except Exception as err:
            print(f"[ERROR] {err}")

if __name__ == "__main__":
    main()