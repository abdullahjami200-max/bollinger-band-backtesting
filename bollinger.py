import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.DataFrame({'Price': np.random.randn(100).cumsum() + 24000})
data['Mean'] = data['Price'].rolling(20).mean()
data['Std'] = data['Price'].rolling(20).std()
data['Upper'] = data['Mean'] + (2 * data['Std'])
data['Lower'] = data['Mean'] - (2 * data['Std'])

capital = 100000
position = 0

for i in range(20, len(data)):
    price = data['Price'].iloc[i]
    lower = data['Lower'].iloc[i]
    upper = data['Upper'].iloc[i]
    if price < lower and position == 0:
        position = capital / price
        print(f"Day {i}: BUY @ {price:.2f}")
    elif price > upper and position > 0:
        capital = position * price
        position = 0
        print(f"Day {i}: SELL @ {price:.2f} | Capital: {capital:.2f}")

print(f"Final Capital: {capital:.2f}")

plt.figure(figsize=(12,6))
plt.plot(data['Price'], label='Nifty Price')
plt.plot(data['Upper'], label='Upper Band', color='red')
plt.plot(data['Lower'], label='Lower Band', color='green')
plt.plot(data['Mean'], label='Mean', color='black')
plt.legend()
plt.title("Bollinger Bands -  Quant Project")
plt.show()