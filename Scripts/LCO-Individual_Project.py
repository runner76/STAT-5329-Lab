from dash import Dash, html, dcc, callback, Output, Input
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
import pandas as pd

import os
os.chdir("/Users/lcorozco/")

df = pd.read_csv('FEDFUNDS.csv')
fig1 = px.scatter(df, x="FEDFUNDS", y="T10YIE", trendline="ols")
fig2 = px.scatter(df, x="FEDFUNDS", y="VIX", trendline="ols")

def generate_table(dataframe, max_rows=10):
    return html.Table([
        html.Thead(
            html.Tr([html.Th(col) for col in dataframe.columns])
        ),
        html.Tbody([
            html.Tr([
                html.Td(dataframe.iloc[i][col]) for col in dataframe.columns
            ]) for i in range(min(len(dataframe), max_rows))
        ])
    ])

external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

app = Dash(__name__, external_stylesheets=external_stylesheets)

app.layout = html.Div([
    html.H1('Economic Analysis: Influence of Fed Interest Rates over Treasury Bond Rates and the VIX Index'),
    dcc.Tabs(id='tabs', value='tab-1', children=[
        dcc.Tab(label='Fed Funds / T-Bill', value='tab-1'),
        dcc.Tab(label='Fed Funds / VIX', value='tab-2'),
        dcc.Tab(label='Visualize', value ='tab-3'),
    ]),
    html.Div(id='tabs-content')
])

@callback(
    Output('tabs-content', 'children'),
    Input('tabs', 'value')
)

def render_content(tab):
    if tab == 'tab-1':
        return html.Div([
          html.H4('Fed Funds Rate / 10 Year T-Bill Correlation'), dcc.Graph(figure=fig1), 'Positive correlation seems to exist between the Fed Funds Rate and the 10 Year Treasury Bill securities.'
        ])
    elif tab == 'tab-2':
        return html.Div([
          html.H4('Fed Funds Rate / VIX Index Correlation'), dcc.Graph(figure=fig2), 'Negative correlation seems to exist between the Fed Funds Rate and the VIX Volatility Index.'
        ])
    elif tab == 'tab-3':
      return html.Div([
        html.H4('Data Preview'),
        "Number of entries: ", dcc.Dropdown(['10', '50', '100', '265'], '10', id='rows'),
        html.Div(id='dd-output-container')
    ])
        
@callback(
    Output('dd-output-container', 'children'),
    Input('rows', 'value')
)
def update_table(value):
  return generate_table(df, int(value))
  
if __name__ == '__main__':
    app.run(debug=False)
