import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

filename = 'phase2_population_experimental_data.csv'

df = pd.read_csv(filename)
print(df.head())
df_batch = df[df['t']<=2.5].copy()
df_batch['lnX'] = np.log(df_batch['X'])
df_batch.to_csv('final_data')

result = linregress(df_batch['S'], df_batch['X'])
slope_y = result[0]
intercept_y= result[1]
y_est = -slope_y

slope_rho, intercept_rho, r_value_rho, p_value_rho, std_err_rho = linregress(df_batch['t'], df_batch['lnX'])

print(f"Estimated rho: {slope_rho}")
print(f"Estimated y: {y_est}")

def make_X_graph(df_batch:pd.DataFrame):
    plt.figure(figsize=(12,5))

    x = np.arange(0,3,.5)
    plt.xticks(x)
    plt.scatter(df_batch['t'],df_batch['lnX'],label='Experimental Data')
    plt.plot(df_batch['t'],slope_rho*df_batch['t']+intercept_rho,color='b',label=f'Line of best fit (rho = {slope_rho:.3f})')
    plt.title('ln(X) over time')
    plt.xlabel('Time (Days)')
    plt.ylabel('ln(X)')
    plt.legend()
    plt.show()
    plt.savefig('test_fig')

def make_S_graph(df_batch:pd.DataFrame):
    plt.figure(figsize=(12,5))

    x = np.arange(0,3,.5)
    plt.scatter(df_batch['S'],df_batch['X'],label='Experimental Data')
    plt.plot((df_batch['S']),slope_y*df_batch['S'] + intercept_y,color='red',label=f'Change in X per Change in S: (y = {y_est:.3f})')
    plt.xlabel('S Concentration')
    plt.ylabel('X Biovolume')
    plt.title('Population vs. Nutrient Concentration over Time')
    plt.legend()
    plt.show()
    plt.savefig('S_test')

def main(df_batch):
    make_X_graph(df_batch)
    make_S_graph(df_batch)

if __name__ == '__main__':
    main(df_batch)