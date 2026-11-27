from dash import Dash, html, dcc, callback, Output, Input
import plotly.express as px
import pandas as pd

import os
os.chdir("/Users/lcorozco/")

df = pd.read_csv('diamonds.csv')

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

variables=['price = price in US dollars ($338-$18,791)', 'carat = weight of the diamond (0.2–3.00)', 'clarity = a measurement of how clear the diamond is (I1 (worst), SI2, SI1, VS2, VS1, VVS2, VVS1, IF (best))',
'cut = quality of the cut (Fair, Good, Very Good, Premium, Ideal)',
'color = diamond color, from J (worst) to D (best)', 'depth = total depth percentage = z / mean(x, y) = 2 * z / (x + y) (54.2–70.80)', 'table = width of top of diamond relative to widest point (50–69)', 'x = length in mm (3.73–9.42)',
'y = width in mm (3.71–9.29)', 'z = depth in mm (2.33–5.58)', 'date = shipment date']

app.layout = html.Div([
    html.H1('Descriptive Statistics for the Diamond Data'),
    dcc.Tabs(id='tabs', value='tab-1', children=[
        dcc.Tab(label='Data', value='tab-1'),
        dcc.Tab(label='Description', value='tab-2'),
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
            html.H4('Data Preview'),
            "Number of entries: ", dcc.Dropdown(['10', '25', '50', '100'], '10', id='rows'),
            html.Div(id='dd-output-container')
        ])
    elif tab == 'tab-2':
        return html.Div([
            html.H3('Diamond Prices'),
            'Prices of 3,000 round cut diamonds',
            html.H3('Description'),
            'A dataset containing the prices and other attributes of a sample of 3000 diamonds. The variables are as follows:',
            html.H3('Variables'),
            html.Div(
              className="variable",
              children=[
                html.Ul(id='my-list', children=[html.Li(i) for i in variables])
              ]
            )
        ])
    elif tab == 'tab-3':
      return html.Div([
        html.H4('Select a column:'),
        dcc.Dropdown(list(df.columns.values), 'price', id='columns'),
        html.Div([
            dcc.Graph(id='my-output', figure={})
        ])
      ])
        
@callback(
    Output('dd-output-container', 'children'),
    Input('rows', 'value'),
)
def update_table(value):
  return generate_table(df, int(value))

@callback(
    Output('my-output', 'figure'),
    Input('columns', 'value')
)
def draw_bar(column):
  fig = px.histogram(df, x=column)
  return fig
  
if __name__ == '__main__':
    app.run(debug=False)
