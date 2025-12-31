import re
import time
from collections import Counter
from multiprocessing import Pool, cpu_count

def clean_and_count(text: str) -> Counter:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    words = text.split()
    return Counter(words)

def split_to_chunks(text: str, sentences_per_chunk: int = 30):
    # basic sentence split
    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks = []
    for i in range(0, len(sentences), sentences_per_chunk):
        chunk = " ".join(sentences[i:i + sentences_per_chunk])
        if chunk.strip():
            chunks.append(chunk)
    return chunks

def merge_counters(counters):
    total = Counter()
    for c in counters:
        total.update(c)
    return total

def single_thread_count(chunks):
    total = Counter()
    for ch in chunks:
        total.update(clean_and_count(ch))
    return total

def multi_process_count(chunks):
    with Pool(processes=max(2, cpu_count() - 1)) as pool:
        counters = pool.map(clean_and_count, chunks)
    return merge_counters(counters)

if __name__ == "__main__":
    path = "pg2701.txt"  # put pg2701 here
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    chunks = split_to_chunks(text, sentences_per_chunk=30)

    t0 = time.perf_counter()
    c1 = single_thread_count(chunks)
    t1 = time.perf_counter()

    t2 = time.perf_counter()
    c2 = multi_process_count(chunks)
    t3 = time.perf_counter()

    print("Single-thread time:", round(t1 - t0, 4), "seconds")
    print("Multi-process time:", round(t3 - t2, 4), "seconds")
    print("Same total words?", sum(c1.values()) == sum(c2.values()))
    print("Top 10 words:", c2.most_common(10))
