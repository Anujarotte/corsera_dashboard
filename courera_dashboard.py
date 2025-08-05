# #question_1 Use yfinance to Extract Stock Data
# # import yfinance as yf
# # import pandas as pd

# # # Create a Ticker object for Tesla
# # tesla = yf.Ticker("TSLA")

# # # Extract historical stock information for the maximum period
# # tesla_data = tesla.history(period="max")

# # # Reset the index of the DataFrame
# # tesla_data.reset_index(inplace=True)

# # # Display the first five rows of the DataFrame
# # print(tesla_data.head())

# import pandas as pd
# import requests
# from bs4 import BeautifulSoup

# # Define the URL for Tesla's revenue data
# url = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"

# # Download the webpage content
# html_data = requests.get(url).text

# # Parse the HTML data with BeautifulSoup
# soup = BeautifulSoup(html_data, "html5lib")

# # Find the table containing the "Tesla Quarterly Revenue"
# tesla_revenue_table = soup.find_all('table')[1] # The revenue table is usually the second table on the page

# # Create an empty DataFrame to store the data
# tesla_revenue = pd.DataFrame(columns=["Date", "Revenue"])

# # Loop through each row of the table and extract the data
# for row in tesla_revenue_table.find("tbody").find_all("tr"):
#     col = row.find_all("td")
#     if len(col) != 0:
#         date = col[0].text
#         revenue = col[1].text.replace('$', '').replace(',', '')
        
#         # Append the data to the DataFrame
#         tesla_revenue = pd.concat([tesla_revenue, pd.DataFrame([{'Date': date, 'Revenue': revenue}])], ignore_index=True)

# # Drop any rows with empty revenue values
# tesla_revenue.dropna(inplace=True)
# tesla_revenue = tesla_revenue[tesla_revenue['Revenue'] != ""]

# # Display the last five rows of the DataFrame
# print(tesla_revenue.tail())

# import yfinance as yf
# import pandas as pd

# # Create a Ticker object for GameStop
# gme = yf.Ticker("GME")

# # Extract historical stock information for the maximum period
# gme_data = gme.history(period="max")

# # Reset the index of the DataFrame
# gme_data.reset_index(inplace=True)

# # # Display the first five rows of the DataFrame
# # print(gme_data.head())

# import pandas as pd
# import requests
# from bs4 import BeautifulSoup

# url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
# html_data = requests.get(url).text
# soup = BeautifulSoup(html_data, 'html5lib')

# gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])

# for row in soup.find("tbody").find_all('tr'):
#     col = row.find_all("td")
#     date = col[0].text
#     revenue = col[1].text

#     gme_revenue = gme_revenue.append({"Date":date, "Revenue":revenue}, ignore_index=True)

# gme_revenue["Revenue"] = gme_revenue['Revenue'].str.replace(',|\$',"")
# gme_revenue.dropna(inplace=True)
# gme_revenue = gme_revenue[gme_revenue['Revenue'] != ""]

# print(gme_revenue.tail())

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

# The following code assumes that the 'tesla_data' and 'tesla_revenue' DataFrames
# from Question 1 and Question 2 have been created and are in the current environment.
# 'tesla_data' should have a 'Date' and 'Close' column.
# 'tesla_revenue' should have a 'Date' and 'Revenue' column.

# Assuming the dataframes are already loaded, we proceed with the plotting function.

# Define the make_graph function
# def make_graph(stock_data, revenue_data, stock_name):
#     fig = make_subplots(rows=2, cols=1, shared_xaxes=True, subplot_titles=("Historical Share Price", "Historical Revenue"), vertical_spacing = .3)
#     fig.add_trace(go.Scatter(x=pd.to_datetime(stock_data.Date, infer_datetime_format=True), y=stock_data.Close.astype("float"), name="Share Price"), row=1, col=1)
#     fig.add_trace(go.Scatter(x=pd.to_datetime(revenue_data.Date, infer_datetime_format=True), y=revenue_data.Revenue.astype("float"), name="Revenue"), row=2, col=1)
#     fig.update_xaxes(title_text="Date", row=1, col=1)
#     fig.update_xaxes(title_text="Date", row=2, col=1)
#     fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
#     fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)
#     fig.update_layout(showlegend=False,
#     height=900,
#     title=stock_name,
#     xaxis_rangeslider_visible=True)
#     fig.show()

# # Now, call the function with the Tesla data
# # You would need to make sure the dataframes are loaded and cleaned before this step
# # For example, you might need to run the code from Question 1 and 2 here if the notebook was restarted.
# #
# # tesla_data['Date'] = pd.to_datetime(tesla_data['Date'])
# # tesla_revenue['Revenue'] = pd.to_numeric(tesla_revenue['Revenue'])
# # tesla_revenue['Date'] = pd.to_datetime(tesla_revenue['Date'])

# make_graph(tesla_data, tesla_revenue, 'Tesla')

# import plotly.graph_objects as go
# from plotly.subplots import make_subplots
# import pandas as pd

# # The following code assumes that the 'gme_data' and 'gme_revenue' DataFrames
# # from Question 3 and Question 4 have been created and are in the current environment.
# # 'gme_data' should have a 'Date' and 'Close' column.
# # 'gme_revenue' should have a 'Date' and 'Revenue' column.

# # Define the make_graph function (if not already defined)
# def make_graph(stock_data, revenue_data, stock_name):
#     fig = make_subplots(rows=2, cols=1, shared_xaxes=True, subplot_titles=("Historical Share Price", "Historical Revenue"), vertical_spacing = .3)
#     fig.add_trace(go.Scatter(x=pd.to_datetime(stock_data.Date, infer_datetime_format=True), y=stock_data.Close.astype("float"), name="Share Price"), row=1, col=1)
#     fig.add_trace(go.Scatter(x=pd.to_datetime(revenue_data.Date, infer_datetime_format=True), y=revenue_data.Revenue.astype("float"), name="Revenue"), row=2, col=1)
#     fig.update_xaxes(title_text="Date", row=1, col=1)
#     fig.update_xaxes(title_text="Date", row=2, col=1)
#     fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
#     fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)
#     fig.update_layout(showlegend=False,
#     height=900,
#     title=stock_name,
#     xaxis_rangeslider_visible=True)
#     fig.show()

# # Now, call the function with the GameStop data
# make_graph(gme_data, gme_revenue, 'GameStop')