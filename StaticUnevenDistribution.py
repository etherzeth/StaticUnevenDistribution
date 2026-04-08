import random

NUM_PROCESSORS = 4
NUM_TASKS = 20
WEIGHT_MIN = 1
WEIGHT_MAX = 10
IDEAL_THRESHOLD = 0.15
RANDOM_SEED = 42

# Membuat daftar task dengan bobot acak untuk simulasi static uneven distribution.
def generate_tasks(n, low, high, seed):
    random.seed(seed)
    return [random.randint(low, high) for _ in range(n)]


# Membagi task secara statis ke prosesor dengan beban terkecil saat itu.
def static_uneven_distribution(tasks, num_processors):
    processors = [[] for _ in range(num_processors)]
    loads = [0] * num_processors

    for task in sorted(tasks, reverse=True):
        index = loads.index(min(loads))
        processors[index].append(task)
        loads[index] += task

    return processors, loads


# Menganalisis apakah hasil distribusi sudah mendekati kondisi ideal.
def analyze(loads):
    total = sum(loads)
    ideal_load = total / len(loads)
    max_load = max(loads)
    min_load = min(loads)
    threshold = ideal_load * IDEAL_THRESHOLD
    ideal = all(abs(load - ideal_load) <= threshold for load in loads)
    efficiency = (ideal_load / max_load) * 100 if max_load else 0
    imbalance = ((max_load - min_load) / ideal_load) * 100 if ideal_load else 0

    return {
        "total": total,
        "ideal_load": ideal_load,
        "max_load": max_load,
        "min_load": min_load,
        "threshold": threshold,
        "ideal": ideal,
        "efficiency": efficiency,
        "imbalance": imbalance,
    }


# Menampilkan hasil pembagian task dan metrik evaluasinya.
def print_distribution(processors, loads, result):
    print("\nHasil distribusi statis:")
    for i, tasks in enumerate(processors):
        print(f"P{i}: tasks={tasks}, load={loads[i]}")

    print(f"\nTotal beban        : {result['total']}")
    print(f"Ideal load         : {result['ideal_load']:.2f}")
    print(f"Makespan           : {result['max_load']}")
    print(f"Imbalance ratio    : {result['imbalance']:.2f}%")
    print(f"Efficiency         : {result['efficiency']:.2f}%")
    print(f"Batas ideal        : +/- {result['threshold']:.2f}")
    print("Status             : IDEAL" if result["ideal"] else "Status             : BELUM IDEAL")


# Mencari jumlah task pertama ketika distribusi mencapai status ideal.
def find_first_ideal():
    print("\nPencarian kapan distribusi ideal tercapai:")
    for n in range(NUM_PROCESSORS, NUM_TASKS * 2 + 1, NUM_PROCESSORS):
        tasks = generate_tasks(n, WEIGHT_MIN, WEIGHT_MAX, RANDOM_SEED + n)
        _, loads = static_uneven_distribution(tasks, NUM_PROCESSORS)
        result = analyze(loads)

        status = "IDEAL" if result["ideal"] else "BELUM"
        print(f"N={n:2d} | load={loads} | imbalance={result['imbalance']:.2f}% | {status}")

        if result["ideal"]:
            print(f"\nDistribusi ideal pertama tercapai saat jumlah task = {n}")
            return n

    print("\nBelum ada distribusi yang ideal pada rentang pengujian.")
    return None


# Menjalankan seluruh alur program dari generate task sampai evaluasi hasil.
def main():
    print("STATIC UNEVEN DISTRIBUTION")
    print("NRP: 152024068 (Genap) => Static load balancing")

    tasks = generate_tasks(NUM_TASKS, WEIGHT_MIN, WEIGHT_MAX, RANDOM_SEED)
    processors, loads = static_uneven_distribution(tasks, NUM_PROCESSORS)
    result = analyze(loads)

    print(f"\nTask awal: {tasks}")
    print_distribution(processors, loads, result)
    find_first_ideal()


if __name__ == "__main__":
    main()
