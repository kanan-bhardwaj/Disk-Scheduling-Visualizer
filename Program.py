import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

# -------- Algorithms --------
def fcfs(requests, head):
    seq = [head] + requests
    seek = sum(abs(seq[i+1] - seq[i]) for i in range(len(seq)-1))
    return seq, seek

def sstf(requests, head):
    req = requests.copy()
    seq = [head]
    seek = 0

    while req:
        closest = min(req, key=lambda x: abs(x - head))
        seek += abs(closest - head)
        head = closest
        seq.append(head)
        req.remove(closest)

    return seq, seek

def scan(requests, head, disk_size=200):
    left = sorted([r for r in requests if r < head], reverse=True)
    right = sorted([r for r in requests if r >= head])
    seq = [head] + right + [disk_size-1] + left
    seek = sum(abs(seq[i+1] - seq[i]) for i in range(len(seq)-1))
    return seq, seek

def look(requests, head):
    left = sorted([r for r in requests if r < head], reverse=True)
    right = sorted([r for r in requests if r >= head])
    seq = [head] + right + left
    seek = sum(abs(seq[i+1] - seq[i]) for i in range(len(seq)-1))
    return seq, seek

def cscan(requests, head, disk_size=200):
    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])
    seq = [head] + right + [disk_size-1, 0] + left
    seek = sum(abs(seq[i+1] - seq[i]) for i in range(len(seq)-1))
    return seq, seek

# -------- Movement Graph --------
def plot_movement(seq, title):
    plt.figure()
    y = list(range(len(seq)))

    for i in range(len(seq)-1):
        x1, x2 = seq[i], seq[i+1]
        y1, y2 = y[i], y[i+1]
        plt.plot([x1, x2], [y1, y2], marker='o')
        plt.annotate("", xy=(x2, y2), xytext=(x1, y1),
                     arrowprops=dict(arrowstyle="->"))

    for i in range(len(seq)):
        plt.text(seq[i], y[i], str(seq[i]))

    plt.xlabel("Disk Tracks")
    plt.ylabel("Step Number")
    plt.title(title)
    plt.gca().invert_yaxis()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------- Comparison Graph --------
def plot_compare(results):
    plt.figure()

    for algo, (seq, _) in results.items():
        y = list(range(len(seq)))
        plt.plot(seq, y, marker='o', label=algo)

    plt.xlabel("Disk Tracks")
    plt.ylabel("Step Number")
    plt.title("Disk Scheduling Comparison")
    plt.gca().invert_yaxis()
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# -------- Run Selected --------
def run_selected():
    try:
        requests = list(map(int, entry_req.get().split()))
        head = int(entry_head.get())
        algo = algo_var.get()

        algos = {
            "FCFS": fcfs,
            "SSTF": sstf,
            "SCAN": scan,
            "LOOK": look,
            "C-SCAN": cscan
        }

        if algo not in algos:
            messagebox.showerror("Error", "Select algorithm")
            return

        seq, seek = algos[algo](requests, head)
        result.set(f"{algo} Seek Time: {seek}\nSequence: {seq}")
        plot_movement(seq, f"{algo} Disk Movement")

    except:
        messagebox.showerror("Error", "Invalid input!")

# -------- Run Compare --------
def run_compare():
    try:
        requests = list(map(int, entry_req.get().split()))
        head = int(entry_head.get())

        results = {
            "FCFS": fcfs(requests, head),
            "SSTF": sstf(requests, head),
            "SCAN": scan(requests, head),
            "LOOK": look(requests, head),
            "C-SCAN": cscan(requests, head)
        }

        text = ""
        for algo, (seq, seek) in results.items():
            text += f"{algo} -> Seek Time: {seek}\n"

        # Best algorithm
        best = min(results.items(), key=lambda x: x[1][1])
        text += f"\nBest Algorithm: {best[0]} (Seek Time = {best[1][1]})"

        result.set(text)
        plot_compare(results)

    except:
        messagebox.showerror("Error", "Invalid input!")

# -------- Load Sample --------
def load_sample():
    entry_req.delete(0, tk.END)
    entry_req.insert(0, "98 183 37 122 14 124 65 67")
    entry_head.delete(0, tk.END)
    entry_head.insert(0, "53")

# -------- UI --------
bg = "#1e1e1e"
fg = "white"
entry_bg = "#2d2d2d"

root = tk.Tk()
root.title("Disk Scheduling Visualizer")
root.geometry("650x550")
root.configure(bg=bg)

tk.Label(root, text="Disk Scheduling Visualizer",
         font=("Arial", 16, "bold"), bg=bg, fg=fg).pack(pady=10)

tk.Label(root, text="Enter Requests:", bg=bg, fg=fg).pack()
entry_req = tk.Entry(root, width=45, bg=entry_bg, fg=fg, insertbackground="white")
entry_req.pack(pady=5)

tk.Label(root, text="Initial Head Position:", bg=bg, fg=fg).pack()
entry_head = tk.Entry(root, width=20, bg=entry_bg, fg=fg, insertbackground="white")
entry_head.pack(pady=5)

tk.Label(root, text="Select Algorithm:", bg=bg, fg=fg).pack()
algo_var = tk.StringVar()
dropdown = ttk.Combobox(root, textvariable=algo_var,
                        values=["FCFS", "SSTF", "SCAN", "LOOK", "C-SCAN"])
dropdown.set("Select Algorithm")
dropdown.pack(pady=5)

tk.Button(root, text="Run Selected", command=run_selected,
          bg="#007acc", fg="white").pack(pady=8)

tk.Button(root, text="Compare All", command=run_compare,
          bg="#00c853", fg="black").pack(pady=5)

tk.Button(root, text="Load Sample", command=load_sample,
          bg="#ffaa00", fg="black").pack(pady=5)

result = tk.StringVar()
tk.Label(root, textvariable=result, bg=bg, fg="#00ff9c",
         wraplength=600, justify="left").pack(pady=15)

root.mainloop()
