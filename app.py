import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output, State
import plotly.graph_objects as go
import plotly.express as px
from dash import no_update
import datetime as dt

# Create Dash application
app = dash.Dash(__name__)

# Clear the layout and suppress callback exceptions until callbacks execute
app.config.suppress_callback_exceptions = True

# Read the Australian wildfire dataset into a pandas DataFrame
df = pd.read_csv(
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Historical_Wildfires.csv'
)

# Extract month names and years from the 'Date' column
df['Month'] = pd.to_datetime(df['Date']).dt.month_name()  # Full names of the months
df['Year'] = pd.to_datetime(df['Date']).dt.year

# Layout Section of Dash
app.layout = html.Div(children=[
    # TASK 2.1: Add Title to the Dashboard
    html.H1(
        'Australia Wildfire Dashboard',
        style={'textAlign': 'center', 'color': '#503D36', 'font-size': 26}
    ),

    # Outer division starts
    html.Div([
        # TASK 2.2: First inner division for Region RadioItems and Year Dropdown
        html.Div([
            html.H2('Select Region:', style={'margin-right': '2em'}),
            # Radio items to select the Australian region horizontally (inline=True)
            dcc.RadioItems(
                [
                    {"label": "New South Wales", "value": "NSW"},
                    {"label": "Northern Territory", "value": "NT"},
                    {"label": "Queensland", "value": "QL"},
                    {"label": "South Australia", "value": "SA"},
                    {"label": "Tasmania", "value": "TA"},
                    {"label": "Victoria", "value": "VI"},
                    {"label": "Western Australia", "value": "WA"}
                ],
                value="NSW",
                id='region',
                inline=True
            )
        ]),

        # Dropdown menu to select the Year (default 2005)
        html.Div([
            html.H2('Select Year:', style={'margin-right': '2em'}),
            dcc.Dropdown(df.Year.unique(), value=2005, id='year')
        ]),

        # TASK 2.3: Second inner division holding two empty output containers side-by-side
        html.Div([
            html.Div([], id='plot1'),
            html.Div([], id='plot2')
        ], style={'display': 'flex'}),
    ])
    # Outer division ends
])
# Layout ends

# TASK 2.4: Add Output ('children') and Input ('value') components inside @app.callback
@app.callback(
    [
        Output(component_id='plot1', component_property='children'),
        Output(component_id='plot2', component_property='children')
    ],
    [
        Input(component_id='region', component_property='value'),
        Input(component_id='year', component_property='value')
    ]
)
# TASK 2.5: Define callback function to filter data and return Pie & Bar charts
def reg_year_display(input_region, input_year):
    # Filter data by selected region and year
    region_data = df[df['Region'] == input_region]
    y_r_data = region_data[region_data['Year'] == input_year]

    # Plot 1: Pie chart of Monthly Average Estimated Fire Area
    est_data = y_r_data.groupby('Month')['Estimated_fire_area'].mean().reset_index()
    fig1 = px.pie(
        est_data,
        values='Estimated_fire_area',
        names='Month',
        title="{}: Monthly Average Estimated Fire Area in year {}".format(input_region, input_year)
    )

    # Plot 2: Bar chart of Monthly Average Count of Pixels for Presumed Vegetation Fires
    veg_data = y_r_data.groupby('Month')['Count'].mean().reset_index()
    fig2 = px.bar(
        veg_data,
        x='Month',
        y='Count',
        title='{}: Average Count of Pixels for Presumed Vegetation Fires in year {}'.format(input_region, input_year)
    )

    # Return two dcc.Graph components to populate the 'children' of plot1 and plot2
    return [
        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2)
    ]

# Run the application
if __name__ == '__main__':
    app.run()
    