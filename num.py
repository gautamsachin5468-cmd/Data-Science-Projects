import numpy as np
import pandas as pd
df=pd.read_csv("projects/froud.csv",encoding="latin1")
ac=df["Class"].to_numpy()
normal=df[df["Class"]==0]
froud=df[df["Class"]==1]
amounts=df["Amount"].to_numpy()
mean=np.mean(amounts)
print("normal: ",np.mean(normal))
print("froud: ",np.mean(froud))
print("froud : ",np.max(froud))
std=np.std(amounts)
zscore=np.abs(amounts-mean)/std
predict_froud=np.abs(zscore)>3
print("outliners:  ",np.sum(predict_froud))
cf=np.sum((predict_froud==1)&(ac==1))
falsealarm=np.sum((predict_froud==1)&(ac==0))
totalfroud=np.sum(ac==1)


print(f"total froud: ",totalfroud)
print(f"{cf}")
print(f"{falsealarm}")
