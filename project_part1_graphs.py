import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress
from scipy.optimize import curve_fit

def make_malt_graph():

    t=np.array([0,1,2,3,4,5,6,7,8,9,10])
    y = np.array([10,14,19,24,28,38,55,72,85,123,136])

    model_1 = 10*np.exp(.336*t)
    model_2 = 10*np.exp(.267*t)

    result = linregress(t,y)
    print(f'Slope = {result[0]}')
    print(f'Intercept = {result[1]}')
    m =result[0]
    b= result[1] 
    plt.figure(layout='constrained',figsize=(12,5))
    plt.scatter(x=t,y=y,label='Experimental Data')
    plt.plot(t,model_1,color='red',label='Model 1')
    plt.plot(t,model_2,color='orange',label='Model 2')
    plt.plot(t,t*m+b,color='black',label='Linear Regression')
    plt.xlabel('Time (Days)')
    plt.ylabel('Population')
    plt.title('Population over Time')
    plt.legend()
    plt.show()

def logistic_model(t, K, r, P0):
    return K / (1 + ((K - P0) / P0) * np.exp(-r * t))

def make_log_graph():
    t=np.array([0,3,7,9,12,15,18,21,24,28,32])
    y= np.array([6,10,21,52,67,104,163,226,265,282,319])
    x = np.arange(0,36,step=3)

    init_guess = [300,.2,6]
    params, covariance = curve_fit(logistic_model,t,y,p0=init_guess)
    y_lsr = logistic_model(t,*params)

    K_fit, r_fit, P0_fit = params
    print(f"Fitted Parameters:\n K = {K_fit:.2f}\n r = {r_fit:.4f}\n P0 = {P0_fit:.2f}")
    
    log_model = 205.83/(1+((205.83-6)/6)*np.exp(-.269*t))
    result = linregress(t,y)
    m=result[0]
    b=result[1]

    plt.figure(layout='constrained',figsize=(12,5))
    plt.scatter(t,y,label='Experimental Data')
    plt.plot(t,log_model,color='red',label='Logistic Model')
    # plt.plot(t, m*t+b,label='Linear Model')
    plt.plot(t,y_lsr,color='orange',label='Least Squares Regression')
    plt.legend()
    plt.title('Logistic Model vs. Linear Model')
    plt.xlabel('Days')
    plt.ylabel('Population')
    plt.xticks(x)
    plt.show()

make_log_graph()