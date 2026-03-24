import pandas as pd

def main():
    file_name = "boeing.csv"
    df = pd.read_csv(file_name)
    for col in df.columns:
        print(col)
        print(df[col].unique())
    df = df.drop(9072)
    df["Unfilled Orders"] = df["Unfilled Orders"].fillna(0)
    for col in ["Delivery Total", "Order Total", "Unfilled Orders"]:
        df[col] = pd.to_numeric(df[col])
    grouped_data = df.groupby(["Order Year", "Order Month"])[["Delivery Total", "Order Total", "Unfilled Orders"]].sum()
    total_planes_build_process = grouped_data.sum(axis=1)
    print(total_planes_build_process)

if __name__ == '__main__':
    main()