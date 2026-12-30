import numpy as np
import pandas as pd

data = pd.DataFrame({
    "pulse_width_us": [1.2, 2.5, 1.8, 3.1],
    "snr_db": [14.5, 18.2, 12.0, 21.]
})

print("Docker container running with NumPy:", np.__version__, "and Pandas:", pd.__version__)
print("Mean SNR (dB):", round(float(np.mean(data["snr_db"])), 2))
print(data)
