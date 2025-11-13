from pathlib import Path

from calc_package_kv.calculator import Calculator
from calc_package_kv.file_calculator import FileCalculator
print(Calculator().add(1,2))
print(FileCalculator().sum_file(Path("~/nums.csv").expanduser()))
