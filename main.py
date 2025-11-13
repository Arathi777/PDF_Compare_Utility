import csv
from multiprocessing import Pool, cpu_count
from tqdm import tqdm
from compare_utils.diff_engine import compare_pair
from compare_utils.storage import init_db, save_results

def load_pairs(csv_path="data/input_pairs.csv"):
    pairs = []
    with open(csv_path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            pairs.append((row["PolicyNumber"], row["FileA"], row["FileB"]))
    return pairs

def run_parallel(pairs):
    print(f"Running on {cpu_count()-1} cores...")
    with Pool(cpu_count()-1) as pool:
        results = list(tqdm(pool.imap(compare_pair, pairs), total=len(pairs)))
    return results

if __name__ == "__main__":
    pairs = load_pairs()
    db_conn = init_db()

    results = run_parallel(pairs)
    save_results(db_conn, results)

    db_conn.close()
    print(f"✅ Comparison complete! Results saved to output/results.db")
