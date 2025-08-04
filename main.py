import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df_tesla = pd.read_csv('sample_data/TESLA Search Trend vs Price.csv')

df_btc_search = pd.read_csv('sample_data/Bitcoin Search Trend.csv')
df_btc_price = pd.read_csv('sample_data/Daily Bitcoin Price.csv')

df_unemployment = pd.read_csv('sample_data/UE Benefits Search vs UE Rate 2004-19.csv')

tesla_search_max = df_tesla["TSLA_WEB_SEARCH"].max()
tesla_search_min = df_tesla["TSLA_WEB_SEARCH"].min()
print(f'Largest value for Tesla in Web Search: {tesla_search_max}')
print(f'Smallest value for Tesla in Web Search: {tesla_search_min}')

df_unemployment.head()
df_unemployment.describe()

print('Largest value for "Unemployemnt Benefits" '
      f'in Web Search: {df_unemployment.UE_BENEFITS_WEB_SEARCH.max()}')

print(f'largest BTC News Search: {df_btc_search.BTC_NEWS_SEARCH.max()}')

print(f'Missing values for Tesla?: {df_tesla.isnull().sum().sum()}')
print(f'Missing values for U/E?: {df_unemployment.isnull().sum().sum()}')
print(f'Missing values for BTC Search?: {df_btc_search.isnull().sum().sum()}')

print(f'Missing values for BTC price?: {df_btc_price.isnull().sum().sum()}')

print(f'Number of missing values: ')

df_btc_price[df_btc_price.isnull().any(axis=1)]
df_btc_price = df_btc_price.dropna()

df_tesla["MONTH"] = pd.to_datetime(df_tesla["MONTH"])
df_btc_price["DATE"] = pd.to_datetime(df_btc_price["DATE"])
df_btc_search["MONTH"] = pd.to_datetime(df_btc_search["MONTH"])
df_unemployment["MONTH"] = pd.to_datetime(df_unemployment["MONTH"])

plt.figure(figsize=(14,8), dpi=150)

plt.xticks(fontsize=14, rotation=45)
plt.yticks(fontsize=14)

df_btc_monthly = df_btc_price.resample("M", on="DATE").mean()
ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.set_ylabel("Stock Price (USD)", color='#E6232E', fontsize=14)
ax2.set_ylabel("Web Search Interest", color='skyblue', fontsize=14)

ax1.set_xlabel("Date", fontsize=15)
plt.title("Tesla Stock Price vs Web Search Interest Over Time", fontsize=16)
plt.xticks(rotation=45)
plt.tight_layout()

# ax1.set_ylim([0, 600])   # Adjust stock price range
# ax2.set_ylim([0, 40])

years = mdates.YearLocator()
months = mdates.MonthLocator()
years_fmt = mdates.DateFormatter('%Y')
ax1.xaxis.set_major_locator(years)
ax1.xaxis.set_major_formatter(years_fmt)
ax1.xaxis.set_minor_locator(months)


ax1.plot(df_btc_monthly.index, df_btc_monthly.CLOSE,
         color='#F08F2E', linewidth=3, linestyle='--')
ax2.plot(df_btc_monthly.index, df_btc_search.BTC_NEWS_SEARCH,
         color='skyblue', linewidth=3, marker='o')
plt.show()

plt.figure(figsize=(14,8), dpi=150)

plt.xticks(fontsize=14, rotation=45)
plt.yticks(fontsize=14)

ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.set_ylabel("Bitcoin News Search", color='#E6232E', fontsize=14)
ax2.set_ylabel("Resampled Price", color='skyblue', fontsize=14)

ax1.set_xlabel("Date", fontsize=15)
plt.title("Bitcoin News Search vs Resampled Price", fontsize=16)
plt.tight_layout()

# ax1.set_ylim([0, 600])   # Adjust stock price range
# ax2.set_ylim([0, 40])

years = mdates.YearLocator()
months = mdates.MonthLocator()
years_fmt = mdates.DateFormatter('%Y')
ax1.xaxis.set_major_locator(years)
ax1.xaxis.set_major_formatter(years_fmt)
ax1.xaxis.set_minor_locator(months)

ax1.plot(df_btc_search.MONTH, df_btc_search.BTC_NEWS_SEARCH, color='#E6232E', linestyle='--')
ax2.plot(df_btc_monthly.index, df_btc_monthly["CLOSE"], color='skyblue', linestyle='-')
plt.show()


plt.figure(figsize=(14, 8), dpi=150)

ax1 = plt.gca()
ax2 = ax1.twinx()

# Grid and labels
ax1.grid(color='grey', linestyle='--', alpha=0.5)
ax1.set_ylabel("Search Interest: 'Unemployment Benefits'", color='#E6232E', fontsize=14)
ax2.set_ylabel("FRED U/E Rate (%)", color='skyblue', fontsize=14)
ax1.set_xlabel("Date", fontsize=15)

# Title
plt.title("Monthly Search of 'Unemployment Benefits' vs U.S. Unemployment Rate", fontsize=16)

# Ticks
ax1.tick_params(axis='x', labelrotation=45, labelsize=14)
ax1.tick_params(axis='y', labelsize=14, colors='#E6232E')
ax2.tick_params(axis='y', labelsize=14, colors='skyblue')

# Date formatting
years = mdates.YearLocator()
months = mdates.MonthLocator()
years_fmt = mdates.DateFormatter('%Y')
ax1.xaxis.set_major_locator(years)
ax1.xaxis.set_major_formatter(years_fmt)
ax1.xaxis.set_minor_locator(months)

df_unemployment["WEB_SEARCH_6MA"] = df_unemployment["UE_BENEFITS_WEB_SEARCH"].rolling(window=6).mean()

# Plotting data
ax1.plot(df_unemployment["MONTH"], df_unemployment["UE_BENEFITS_WEB_SEARCH"],
         color='#E6232E', linestyle='--', linewidth=2)
ax2.plot(df_unemployment["MONTH"], df_unemployment["UNRATE"],
         color='skyblue', linestyle='-', linewidth=2)

# Layout
plt.tight_layout()
plt.show()