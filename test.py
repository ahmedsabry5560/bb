import pandas as pd 
import numpy as np 
import streamlit as st 
look_up = pd.read_csv('lookup.csv')
look_up['Mat ID'] = look_up['Mat ID'].astype(str)
saless = st.file_uploader('upload sales report')
if saless is not None and 'CR19A_DOC' in saless.name.upper():
    sales = pd.read_excel(saless)
    sales[['Route Code','Prd Code']]=sales[['Route Code','Prd Code']].astype(str)
    sales['Doc Date']=pd.to_datetime(sales['Doc Date'])
    col = ['Gross Amt','Net Amt','Qty']
    sales.loc[sales['Doc Type']!= 'Inv',col ]*= - 1
    sales['sub channel']=sales['Route Name'].str.extract(r'([A-Za-z]+)$')
    sales['sub channel']=sales['sub channel'].replace('Center','call center')
    maping = {'CV':'RET',
             'Rural':'Rural',
             'Pre':'RET',
         'OT':'RET',
         'HTS':'HTS',
         'WS':'WS',
         'call center':'call center'}
    sales['channel']=sales['sub channel'].map(maping)
    sales['year']=sales['Doc Date'].dt.year
    sales['quarter']=sales['Doc Date'].dt.quarter
    sales['Y-Q']=sales['Doc Date'].dt.to_period('Q')
    sales['month']=sales['Doc Date'].dt.month
    sales['Y-m']=sales['Doc Date'].dt.to_period('M')
    sales['day']=sales['Doc Date'].dt.day
    sales['week']=(((sales['day'])-1)//7)+1
    sales = sales.merge(look_up,left_on='Prd Code',right_on='Mat ID',how = 'left')
    sales.drop(['Mat ID','Mat Name'],axis = 1,inplace = True)
    st.dataframe(sales.head(3))
    
    