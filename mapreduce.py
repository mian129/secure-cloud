from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import re


# SPLIT PHASE
def split_data(lines, chunk_size=100):
    chunks = []

    for i in range(0, len(lines), chunk_size):
        chunks.append(lines[i:i + chunk_size])

    return chunks


# MAP PHASE
def mapper(chunk):
    mapped = []

    for line in chunk:

        # Detect HTTP errors
        if "404" in line:
            mapped.append(("HTTP_404", 1))

        if "500" in line:
            mapped.append(("HTTP_500", 1))

        # Extract hour
        hour_match = re.search(r":(\d{2}):\d{2}:\d{2}", line)

        if hour_match:
            hour = hour_match.group(1)
            mapped.append((f"Hour_{hour}", 1))

    return mapped


# SHUFFLE PHASE
def shuffle_sort(mapped_results):
    grouped = defaultdict(list)

    for result in mapped_results:
        for key, value in result:
            grouped[key].append(value)

    return grouped


# REDUCE PHASE
def reducer(grouped_data):
    reduced = {}

    for key, values in grouped_data.items():
        reduced[key] = sum(values)

    return reduced


# COMPLETE MAPREDUCE
def run_mapreduce(log_lines):

    chunks = split_data(log_lines)

    with ThreadPoolExecutor() as executor:
        mapped_results = list(executor.map(mapper, chunks))

    grouped_data = shuffle_sort(mapped_results)

    reduced_data = reducer(grouped_data)

    return reduced_data