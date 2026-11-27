import dash
import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.graph_objs as go

app = dash.Dash(__name__)

data = pd.read_csv("Titanic.csv")
n = len(data)
total_survived = sum(data.SURVIVE=="Yes")

app.layout = html.Div([
    html.H1("Descriptive Statistics for the Titanic Sinking", style={'text-align': 'center'}),

    dcc.Markdown('''
    Titanic had a total of {} passengers and crew members. Out of them, {} survived.  
    See this link for more information on Titanic: [The Titanic: Sinking & Facts - HISTORY](https://www.history.com/topics/early-20th-century-us/titanic).
    
    Choose two categories to make a cross-table and a double bar chart.
    '''.format(n, total_survived)),

    html.Div(["First category: ",
              dcc.Dropdown(
                  id='cat1_dropdown',
                  options=[
                      {'label': 'CLASS', 'value': 'CLASS'},
                      {'label': 'AGE', 'value': 'AGE'},
                      {'label': 'SEX', 'value': 'SEX'},
                      {'label': 'SURVIVE', 'value': 'SURVIVE'}
                  ],
                  value='CLASS',
                  style={"width": "35%", 'display': 'inline-block'},
              ),

              "Second category: ",
              dcc.Dropdown(
                  id='cat2_dropdown',
                  options=[
                      {'label': 'CLASS', 'value': 'CLASS'},
                      {'label': 'AGE', 'value': 'AGE'},
                      {'label': 'SEX', 'value': 'SEX'},
                      {'label': 'SURVIVE', 'value': 'SURVIVE'}
                  ],
                  value='AGE',
                  style={"width": "35%", 'display': 'inline-block'},
              )]),

    html.Br(),
    html.Br(),

    html.Div([
        dcc.Graph(id='my-table', style={"width": "40%", 'display': 'inline-block'}),
        dcc.Graph(id='my-output', style={"width": "55%", 'display': 'inline-block'})
    ])
])


@app.callback(
    Output(component_id='cat2_dropdown', component_property='options'),
    Output(component_id='cat2_dropdown', component_property='value'),
    Input(component_id='cat1_dropdown', component_property='value')
)
def adjust_input(category1):
    if category1 is None:
        raise dash.exceptions.PreventUpdate

    group = ["CLASS", "AGE", "SEX", "SURVIVE"]
    group.remove(category1)

    cat2_option = [
        {'label': group[0], 'value': group[0]},
        {'label': group[1], 'value': group[1]},
        {'label': group[2], 'value': group[2]}
    ]
    cat2_value = group[0]
    return cat2_option, cat2_value


@app.callback(
    Output(component_id='my-output', component_property='figure'),
    Output(component_id='my-table', component_property='figure'),
    Input(component_id='cat1_dropdown', component_property='value'),
    Input(component_id='cat2_dropdown', component_property='value')
)
def draw_bar(category1, category2):
    if category1 is None or category2 is None:
        raise dash.exceptions.PreventUpdate

    T = pd.crosstab(data[category1], data[category2])

    fig_layout = go.Layout(
        title=f"A bar chart showing the {category1} and {category2} distributions.",
        xaxis=dict(title=category2),
        yaxis=dict(title="Count")
    )

    tab_data = [T.index]
    tab_cols = [category1 + "\\" + category2]
    fig_data = []
    for i in range(len(T.columns)):
        fig_bar = go.Bar(name=T.columns[i], x=T.index, y=T[T.columns[i]])
        tab_data.append(T[T.columns[i]])
        tab_cols.append(T.columns[i])
        fig_data.append(fig_bar)

    fig = go.Figure(data=fig_data, layout=fig_layout)

    tab_layout = go.Layout(title=f"A cross table showing the {category1} and {category2} distributions.")

    tab = go.Figure(data=[go.Table(
        header=dict(values=tab_cols),
        cells=dict(values=tab_data))
    ], layout=tab_layout)

    return fig, tab


if __name__ == '__main__':
    app.run_server(debug=True)
