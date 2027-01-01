import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
file_path = Path(__file__).parent / "sales.csv.xls"


df = pd.read_excel(file_path)
print(df)