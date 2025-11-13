from pathlib import Path
from tqdm import tqdm
from calc_package_kv.calculator import Calculator


class FileCalculator(Calculator):
    def sum_file(self, path=None):
        if path is None:
            path = Path(__file__).parent / "nums.csv"
        with tqdm(total=100_000_000, desc="summing file") as pbar:
            total = 0
            with path.open() as f:
                for line in f:
                    if total is None:
                        total = int(line)
                        continue
                    total += int(line.strip())
            return total
        raise NotImplementedError
