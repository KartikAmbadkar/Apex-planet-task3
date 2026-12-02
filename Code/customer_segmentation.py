import pandas as pd, numpy as np, json
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
P='ApexPlanet_DataAnalytics_Dataset.xlsx'  # put the file next to this script
d=pd.read_excel(P)
d['Order_Date']=pd.to_datetime(d.Order_Date)
d['Age_Imputed']=d.Age.isna()
d['Age']=d.Age.fillna(d.Age.median())
d['City']=d.City.fillna('Unknown')
d['Month']=d.Order_Date.dt.to_period('M').astype(str)
d['Age_Group']=pd.cut(d.Age,[17,25,35,45,55,65],labels=['18-25','26-35','36-45','46-55','56-65'])
snap=d.Order_Date.max()+pd.Timedelta(days=1)
c=d.groupby('Customer_ID').agg(Recency=('Order_Date',lambda x:(snap-x.max()).days),Frequency=('Order_ID','count'),Monetary=('Total_Sales','sum'),Orders_Units=('Quantity','sum'),City=('City','first'),Age=('Age','first')).reset_index()
# KPI
rev=d.Total_Sales.sum(); n=len(d); cust=c.shape[0]
kpi=dict(revenue=rev,orders=n,customers=cust,aov=rev/n,repeat_rate=(c.Frequency>1).mean(),rev_per_cust=rev/cust,
 repeat_rev_share=c[c.Frequency>1].Monetary.sum()/rev, units_per_order=d.Quantity.mean())
m=d.groupby('Month').Total_Sales.sum(); full=m.iloc[:-1]
kpi['h2_vs_h1']=full.iloc[6:].sum()/full.iloc[:6].sum()-1
print(kpi)
# Rule-based RFM
c['R']=pd.qcut(c.Recency,4,labels=[4,3,2,1]).astype(int)
c['F']=np.where(c.Frequency>=2,2,1)  # only 5% repeat -> binary
c['M']=pd.qcut(c.Monetary,4,labels=[1,2,3,4]).astype(int)
def seg(r):
    if r.F==2 and r.M>=3: return 'Champions'
    if r.F==2: return 'Loyal Repeaters'
    if r.M==4 and r.R>=3: return 'Big Spenders - Recent'
    if r.M==4: return 'Big Spenders - At Risk'
    if r.R>=3: return 'Recent Low-Value'
    return 'Lapsed Low-Value'
c['Segment']=c.apply(seg,axis=1)
s=c.groupby('Segment').agg(Customers=('Customer_ID','count'),Revenue=('Monetary','sum'),Avg_Spend=('Monetary','mean'),Avg_Recency=('Recency','mean')).reset_index()
s['Cust_Share']=s.Customers/cust; s['Rev_Share']=s.Revenue/rev
print(s.sort_values('Revenue',ascending=False).round(3).to_string())
# KMeans validation
X=StandardScaler().fit_transform(np.log1p(c[['Recency','Frequency','Monetary']]))
for k in range(2,7): print(k,round(silhouette_score(X,KMeans(k,n_init=10,random_state=42).fit_predict(X)),3))
# Pareto
cs=c.Monetary.sort_values(ascending=False).cumsum()/rev
print('top20% cust rev share',cs.iloc[int(.2*cust)-1])
# category/city/age cuts
print(d.groupby('Category').Total_Sales.agg(['sum','mean','count']).round(0).to_string())
print(d.groupby('City').Total_Sales.agg(['sum','mean','count']).round(0).to_string())
print(d.groupby('Age_Group',observed=True).Total_Sales.agg(['sum','mean','count']).round(0).to_string())
print(d.groupby('Gender').Total_Sales.agg(['sum','mean','count']).round(0).to_string())
rep=c[c.Frequency>1].Customer_ID; print('repeat AOV',d[d.Customer_ID.isin(rep)].Total_Sales.mean(),'single AOV',d[~d.Customer_ID.isin(rep)].Total_Sales.mean())
print(m.round(0).to_dict())
d.to_csv('cleaned.csv',index=False); c.to_csv('rfm.csv',index=False)
