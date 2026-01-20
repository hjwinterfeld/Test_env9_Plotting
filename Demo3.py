import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Temperature": [18, 20, 22, 19, 23, 24, 28, 26, 17, 25],
    "Humidity": [32, 31, 30, 22, 17, 29, 32, 37, 20, 19],
    "Wind": [12, 20, 8, 9, 20, 27, 22, 33, 37, 35],
    "Precipitation": [17, 25, 20, 19, 18, 20, 28, 26, 29, 22]
}

df = pd.DataFrame(data, index=['City1', 'City2', 'City3', 'City4', 'City5', 'City6', 'City7', 'City8', 'City9', 'City10'])

df.plot.pie(y="Humidity")

plt.show()