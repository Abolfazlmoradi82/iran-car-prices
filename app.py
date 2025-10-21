import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Car Price Search - Demo")

df = pd.read_csv("iran_car_clean.csv", sep=',', thousands=',')
df.columns = df.columns.str.strip()
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

df['model'] = df['model'].str.replace('\u200c', '').str.strip()

model_input = st.text_input("Car model (e.g., Peugeot 206 Type 2)")
model_input = model_input.replace('\u200c', '').strip()
year_built_input = st.number_input("Year built", min_value=1390, max_value=1404, value=1402)
year_target_input = st.number_input("Target year", min_value=1402, max_value=1404, value=1403)
car_type = st.radio("Car type", ["Domestic"])

if st.button("Search"):
    if car_type == "Domestic":
    
        filtered = df[(df['model'].str.contains(model_input, case=False)) &
                      (df['YearBuilt'] == year_built_input)]

        if not filtered.empty:
           
            month_cols = [col for col in filtered.columns if f"-{year_target_input}" in col]
            if month_cols:
                prices = []
                for c in month_cols:
                    val = str(filtered.iloc[0][c]).split()[0].replace(',', '')
                    prices.append(int(val))
                price = sum(prices) // len(prices) 
            else:
                price = "Not available"

            st.success(f"Car model: {filtered.iloc[0]['model']}\n"
                       f"Price in {year_target_input}: {price} IRR\n"
                       f"Type: Domestic")

           
            years = list(range(year_built_input, year_target_input + 1))
            yearly_prices = []
            for y in years:
                cols = [col for col in filtered.columns if f"-{y}" in col]
                if cols:
                    vals = [int(str(filtered.iloc[0][c]).split()[0].replace(',', '')) for c in cols]
                    yearly_prices.append(sum(vals) // len(vals))
                else:
                    yearly_prices.append(None)

            plt.figure(figsize=(8, 4))
            plt.plot(years, yearly_prices, marker='o')
            plt.title(f"Price trend of {filtered.iloc[0]['model']}")
            plt.xlabel("Year")
            plt.ylabel("Price (IRR)")
            plt.grid(True)
            st.pyplot(plt)
        else:
            st.warning("Car model or year built not found.")
    else:
        st.info("Only domestic cars are supported in this demo.")
