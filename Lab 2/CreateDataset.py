import pandas as pd
import numpy as np

data = {
    'A': [1, 2, np.nan, 4, 5, 6, 7, 8, np.nan, 10],
    'B': ['a', 'b', np.nan, 'd', 'e', 'f', 'g', 'h', 'i', np.nan],
    'C': [1.1, 2.2, 3.3, np.nan, 5.5, 6.6, np.nan, 8.8, 9.9, 10.0],
    'D': [
        '2021-01-01',
        '2021-02-01',
        '2021-03-01',
        '2021-04-01',
        np.nan,
        '2021-06-01',
        '2021-07-01',
        '2021-08-01',
        '2021-09-01',
        np.nan
    ]
}

df = pd.DataFrame(data)

df.to_csv('dataset.csv', index=False)

print("CSV file created successfully!")
print(df)