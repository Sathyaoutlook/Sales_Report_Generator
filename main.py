import pandas as pd
import matplotlib.pyplot as plt

def generate_report(file_path):
    try:
        df = pd.read_csv(file_path)
        print("✅ Basic Sales Stats:")
        print(df.describe(include='all'))

        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'])
            df.set_index('Date', inplace=True)
            df['Sales'].plot(title='Sales Over Time')
            plt.xlabel('Date')
            plt.ylabel('Sales')
            plt.grid()
            plt.show()
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    file = input("Enter sales CSV file path: ").strip()
    generate_report(file)