import pandas as pd
import matplotlib.pyplot as plt
data = {
    'Month':['Jan','Feb','Mar','Apr','May'],
    'Sales':[15000,18000,22000,20000,25000]
}
df = pd.DataFrame(data)
print(df)
plt.plot(df['Month'], df['Sales'])
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Analysis")
plt.show()
