import plotly.express as px
import pandas as pd
import numpy as np
from dash import Dash, dcc, html, Input, Output, callback

app = Dash(__name__)

app.layout = html.Div([
  "Enter value of x:",
  dcc.Input(id="input"),
  html.Div(dcc.Graph(id='graph'))
  ])

@callback(
  Output("graph", "figure")
  Input("input", "value")
)
def update_graph(int(value)):
  x = np.linspace(-10, value, 100)
  y = ((x**2) - (5*x) + 10)
  
  # Create the figure
  figure = {
    'data': [
      go.Scatter(x=x, y=y, mode='lines', name='y = x^2')
    ],
    'layout': go.Layout(
      title='Plot of y = x^2',
      xaxis={'title': 'x'},
      yaxis={'title': 'y'},
      )
  }
  return figure

# x = range(-10, )
# squares = [y ** 2 for y in x]
# df = pd.DataFrame({"x": x, "squares": squares})
# 
# fig = px.line(df, x='x', y='squares')
# fig.show()

if __name__ == '__main__':
    app.run(debug=False)

