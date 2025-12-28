import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data = {
    'month': ['Jan', 'Feb', 'Mar', 'Apr'],
    'product': ['Laptop', 'Mobile', 'Tablet', 'Headphones'],
    'sales': [120, 200, 150, 90],
    'profit': [30000, 40000, 25000, 10000]
}
df = pd.DataFrame(data)
total_sales = np.sum(df['sales'])
average_sales = np.mean(df['sales'])
total_profit = np.sum(df['profit'])
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Total Profit:", total_profit)
forecast_sales = average_sales
print("Forecast Sales for Next Month:", forecast_sales)
plt.plot(df['month'], df['sales'], marker='o', label='Sales')
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Pattern")
plt.legend()
plt.show()
plt.bar(df['month'], df['profit'])
plt.xlabel("Month")
plt.ylabel("Profit")
plt.title("Monthly Profit Analysis")
plt.show()