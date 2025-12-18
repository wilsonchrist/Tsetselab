from dash import dcc, html, Input, Output, State, callback_context
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from scipy.integrate import solve_ivp
import dash

# Store simulation data
continuous_simulation_data = []

# Continuous Model Layout
def continuous_model_layout():
    return html.Div([
        # Header with back button
        html.Div([
            html.H1("Continuous Release Model", 
                   style={'fontFamily': 'Helvetica', 'fontSize': '20px', 'fontWeight': 'bold', 
                         'color': 'white', 'margin': '0'}),
            dcc.Link(
                html.Button("Back to Main", 
                           style={'fontFamily': 'Helvetica', 'fontSize': '12px', 'padding': '5px 10px',
                                 'backgroundColor': '#f5f5f5', 'color': '#333', 'border': '1px solid #ccc',
                                 'cursor': 'pointer'}),
                href='/'
            )
        ], style={'backgroundColor': '#2e7d32', 'padding': '10px', 'display': 'flex', 
                 'justifyContent': 'space-between', 'alignItems': 'center'}),
        
        # Main content
        html.Div([
            # Left panel - Controls
            html.Div([
                # Graph mode selection
                html.Div([
                    html.H3("Graph Type", 
                           style={'fontFamily': 'Helvetica', 'fontSize': '16px', 'fontWeight': 'bold',
                                 'marginBottom': '10px'}),
                    dcc.RadioItems(
                        id='graph-mode-cont',
                        options=[
                            {'label': ' Population Time Graph', 'value': 'time'},
                            {'label': ' Phase Portrait', 'value': 'phase'}
                        ],
                        value='time',
                        style={'fontFamily': 'Helvetica', 'fontSize': '12px'}
                    ),
                    html.H3("Curve Mode", 
                           style={'fontFamily': 'Helvetica', 'fontSize': '16px', 'fontWeight': 'bold',
                                 'marginTop': '20px', 'marginBottom': '10px'}),
                    dcc.RadioItems(
                        id='curve-mode-cont',
                        options=[
                            {'label': ' Single Curve', 'value': 'one'},
                            {'label': ' Multiple Curves', 'value': 'many'}
                        ],
                        value='one',
                        style={'fontFamily': 'Helvetica', 'fontSize': '12px'}
                    )
                ], style={'backgroundColor': 'white', 'padding': '15px', 'border': '2px solid #ccc',
                         'marginBottom': '15px'}),
                
                # Parameters
                html.Div([
                    html.H3("Model Parameters", 
                           style={'fontFamily': 'Helvetica', 'fontSize': '16px', 'fontWeight': 'bold',
                                 'marginBottom': '15px'}),
                    html.Div([
                        html.Div([
                            html.Label(param[1], 
                                      style={'fontFamily': 'Helvetica', 'fontSize': '12px',
                                            'display': 'block', 'marginBottom': '5px'}),
                            dcc.Input(
                                id=f'param-cont-{param[0]}', 
                                type='number', 
                                value=param[2],
                                style={'width': '100%', 'padding': '5px', 'fontSize': '12px',
                                      'border': '1px solid #ccc', 'fontFamily': 'Helvetica'}
                            )
                        ], style={'marginBottom': '10px'})
                        for param in [
                            ("b", "Birth rate (b)", "0.0463"),
                            ("r", "Sex ratio (r)", "0.55"),
                            ("muF", "Female mortality (μF)", "0.0307"),
                            ("muM", "Male mortality (μM)", "0.0614"),
                            ("muS", "Sterile mortality (μS)", "0.11"),
                            ("gamma", "Sterile efficacy (γ)", "1.0"),
                            ("C", "Host population (C)", "500000"),
                            ("u", "Release rate (u)", "5000"),
                            ("F0", "Initial females (F₀)", "50000"),
                            ("M0", "Initial males (M₀)", "50000")
                        ]
                    ], style={'display': 'grid', 'gridTemplateColumns': '1fr 1fr', 'gap': '10px'})
                ], style={'backgroundColor': 'white', 'padding': '15px', 'border': '2px solid #ccc',
                         'marginBottom': '15px'}),
                
                # Critical values
                html.Div([
                    html.H3("Critical Values Analysis", 
                           style={'fontFamily': 'Helvetica', 'fontSize': '16px', 'fontWeight': 'bold',
                                 'marginBottom': '15px'}),
                    html.Div([
                        html.Div([
                            html.Label(text, 
                                      style={'fontFamily': 'Helvetica', 'fontSize': '12px',
                                            'display': 'block', 'marginBottom': '5px'}),
                            html.Div(id=f'cv-cont-{var}', 
                                    style={'fontFamily': 'Helvetica', 'fontSize': '12px', 'fontWeight': 'bold',
                                          'color': 'red' if 'crit' in var else 'black'})
                        ], style={'marginBottom': '10px'})
                        for text, var in [
                            ("Female basic offspring (ηf):", "neta"),
                            ("Male basic offspring (ηm):", "meta"),
                            ("Critical γ (γ_crit):", "gamma_crit"),
                            ("Critical u (u_crit):", "u_crit"),
                            ("Elimination time:", "elimination_time")
                        ]
                    ])
                ], style={'backgroundColor': 'white', 'padding': '15px', 'border': '2px solid #ccc',
                         'marginBottom': '15px'}),
                
                # Buttons
                html.Div([
                    html.Button("Run Simulation", id='run-sim-cont', 
                               style={'width': '100%', 'padding': '10px', 'marginBottom': '10px',
                                     'backgroundColor': '#4caf50', 'color': 'white', 'border': 'none',
                                     'fontFamily': 'Helvetica', 'fontSize': '12px', 'fontWeight': 'bold',
                                     'cursor': 'pointer'}),
                    html.Button("Reset Simulation", id='reset-sim-cont', 
                               style={'width': '100%', 'padding': '10px',
                                     'backgroundColor': '#f5f5f5', 'color': '#333', 'border': '1px solid #ccc',
                                     'fontFamily': 'Helvetica', 'fontSize': '12px', 'fontWeight': 'bold',
                                     'cursor': 'pointer'})
                ])
            ], style={'width': '35%', 'padding': '10px', 'backgroundColor': '#e8f5e9'}),
            
            # Right panel - Graphs
            html.Div([
                dcc.Graph(id='continuous-plots', 
                         style={'height': '600px', 'backgroundColor': '#f8f9fa'})
            ], style={'width': '65%', 'padding': '10px', 'backgroundColor': '#e8f5e9'})
        ], style={'display': 'flex', 'backgroundColor': '#e8f5e9', 'minHeight': '700px'})
    ])

# Continuous Model Logic
def calculate_critical_values_cont(b, r, muF, muM, muS, gamma, C):
    """Calculate all critical values using the exact formulas provided"""
    # Basic offspring numbers
    meta = b * (1 - r) / muM  # Male basic offspring number
    neta = b * r / muF        # Female basic offspring number
    
    # Critical gamma value
    gamma_crit = meta / (meta + neta)
    
    # Calculate critical u using the provided formula
    aa = meta * (meta + neta)
    bb = (neta / muS) * (meta + gamma * (meta + neta))
    cc = meta * neta * (1 - C * neta)
    
    alpha = (neta**2 / muS**2) * (meta - gamma * (meta + neta))**2
    beta = 2 * bb * cc - (4 * aa * gamma * neta**2) / muS
    delt1 = beta**2 - 4 * alpha * cc**2
    
    if delt1 >= 0 and alpha != 0:
        u_crit = (-beta - np.sqrt(delt1)) / (2 * alpha)
    else:
        u_crit = float('nan')  # No real solution
    
    return {
        'neta': neta,
        'meta': meta,
        'gamma_crit': gamma_crit,
        'u_crit': u_crit,
        'alpha': alpha,
        'beta': beta,
        'delta': delt1
    }

def model_continu(t, Y, b, r, muF, muM, muS, gamma, C, u):
    F, M = Y
    MS_star = u / muS
    ratio = M / (M + gamma * MS_star)
    C_ratio = C / (F + M + MS_star + 1)
    dFdt = b * r * ratio * C_ratio * F - muF * F
    dMdt = b * (1 - r) * ratio * C_ratio * F - muM * M
    return [dFdt, dMdt]

def find_elimination_time(t, F):
    """Find the time when female population drops below 1 (elimination)"""
    # Find where female population crosses below 1
    for i in range(1, len(F)):
        if F[i] < 1 and F[i-1] >= 1:
            # Linear interpolation for more precise time
            t_elim = t[i-1] + (t[i] - t[i-1]) * (1 - F[i-1]) / (F[i] - F[i-1])
            return t_elim
    return None

def register_callbacks(app):
    @app.callback(
        [Output('continuous-plots', 'figure'),
         Output('cv-cont-neta', 'children'),
         Output('cv-cont-meta', 'children'),
         Output('cv-cont-gamma_crit', 'children'),
         Output('cv-cont-u_crit', 'children'),
         Output('cv-cont-elimination_time', 'children')],
        [Input('run-sim-cont', 'n_clicks'),
         Input('reset-sim-cont', 'n_clicks'),
         Input('graph-mode-cont', 'value'),
         Input('curve-mode-cont', 'value')],
        [State(f'param-cont-{param}', 'value') for param in ['b', 'r', 'muF', 'muM', 'muS', 'gamma', 'C', 'u', 'F0', 'M0']],
        prevent_initial_call=True
    )
    def update_continuous(run_clicks, reset_clicks, graph_mode, curve_mode, b, r, muF, muM, muS, gamma, C, u, F0, M0):
        global continuous_simulation_data
        ctx = callback_context
        
        if not ctx.triggered:
            return go.Figure(), "N/A", "N/A", "N/A", "N/A", "N/A"
            
        triggered_id = ctx.triggered[0]['prop_id'].split('.')[0]

        if triggered_id == 'reset-sim-cont':
            continuous_simulation_data = []
            fig = go.Figure()
            fig.update_layout(
                template='plotly_white', 
                paper_bgcolor='#f8f9fa', 
                plot_bgcolor='#f8f9fa',
                height=600
            )
            return fig, "N/A", "N/A", "N/A", "N/A", "N/A"

        if triggered_id == 'run-sim-cont' or triggered_id.startswith('graph-mode-cont') or triggered_id.startswith('curve-mode-cont'):
            try:
                # Convert parameters to floats
                params = {
                    'b': float(b), 'r': float(r), 'muF': float(muF), 'muM': float(muM), 
                    'muS': float(muS), 'gamma': float(gamma), 'C': float(C), 
                    'u': float(u), 'F0': float(F0), 'M0': float(M0)
                }
                
                # Validate parameters
                if any(x <= 0 for x in [params['b'], params['muF'], params['muM'], params['muS'], params['C'], params['F0'], params['M0']]):
                    return go.Figure(), "Invalid", "Invalid", "Invalid", "Invalid", "Invalid"
                
                if params['r'] <= 0 or params['r'] >= 1:
                    return go.Figure(), "Invalid", "Invalid", "Invalid", "Invalid", "Invalid"
                
                # Calculate critical values
                critical_values = calculate_critical_values_cont(
                    params['b'], params['r'], params['muF'], params['muM'], 
                    params['muS'], params['gamma'], params['C']
                )
                
                # Handle curve mode
                if curve_mode == 'one':
                    continuous_simulation_data = []
                
                # Run simulation if parameters are valid
                if not np.isnan(critical_values['u_crit']):
                    # Simulation parameters
                    t_max = 5000
                    t_points = np.linspace(0, t_max, 5000)
                    
                    # Solve ODE
                    sol = solve_ivp(
                        model_continu, 
                        [0, t_max], 
                        [params['F0'], params['M0']],
                        args=(
                            params['b'], params['r'], params['muF'], params['muM'], 
                            params['muS'], params['gamma'], params['C'], params['u']
                        ),
                        t_eval=t_points,
                        method='RK45'
                    )
                    
                    # Calculate elimination time
                    elimination_time = find_elimination_time(t_points, sol.y[0])
                    
                    # Store simulation data
                    simulation = {
                        't': t_points,
                        'F': sol.y[0],
                        'M': sol.y[1],
                        'F0': params['F0'],
                        'M0': params['M0'],
                        'elimination_time': elimination_time
                    }
                    
                    if curve_mode == 'one':
                        continuous_simulation_data = [simulation]
                    else:
                        continuous_simulation_data.append(simulation)
                
                # Create appropriate plot based on graph mode
                fig = go.Figure()
                colors = ['#e63946', '#1d3557', '#2a9d8f', '#e9c46a', '#f4a261', '#e76f51']
                
                if graph_mode == 'time':
                    # Create subplots for time series
                    fig = make_subplots(
                        rows=2, cols=1,
                        subplot_titles=("Female Population Dynamics", "Male Population Dynamics"),
                        vertical_spacing=0.1
                    )
                    
                    for i, sim in enumerate(continuous_simulation_data):
                        color = colors[i % len(colors)]
                        # Female population
                        fig.add_trace(
                            go.Scatter(
                                x=sim['t'], 
                                y=sim['F'], 
                                mode='lines',
                                name=f'Females (F₀={sim["F0"]})',
                                line=dict(color=color, width=2),
                                legendgroup=f'group{i}'
                            ),
                            row=1, col=1
                        )
                        
                        # Male population
                        fig.add_trace(
                            go.Scatter(
                                x=sim['t'], 
                                y=sim['M'], 
                                mode='lines',
                                name=f'Males (M₀={sim["M0"]})',
                                line=dict(color=color, width=2),
                                legendgroup=f'group{i}',
                                showlegend=True
                            ),
                            row=2, col=1
                        )
                        
                        # Add elimination time marker if applicable
                        if sim['elimination_time'] is not None:
                            fig.add_vline(
                                x=sim['elimination_time'],
                                line=dict(color=color, dash='dash', width=1),
                                row=1, col=1
                            )
                    
                    # Add horizontal line at y=1 for elimination threshold
                    fig.add_hline(y=1, line=dict(color='gray', dash='dot', width=1), row=1, col=1)
                    
                    # Update layout
                    fig.update_layout(
                        height=600,
                        showlegend=True,
                        template='plotly_white',
                        paper_bgcolor='#f8f9fa',
                        plot_bgcolor='#f8f9fa',
                        font=dict(family='Helvetica', size=12)
                    )
                    
                    fig.update_xaxes(title_text="Time (days)", row=2, col=1)
                    fig.update_yaxes(title_text="Population", row=1, col=1)
                    fig.update_yaxes(title_text="Population", row=2, col=1)
                    
                else:  # Phase portrait
                    for i, sim in enumerate(continuous_simulation_data):
                        color = colors[i % len(colors)]
                        fig.add_trace(
                            go.Scatter(
                                x=sim['F'], 
                                y=sim['M'], 
                                mode='lines',
                                name=f'F₀={sim["F0"]}, M₀={sim["M0"]}',
                                line=dict(color=color, width=2)
                            )
                        )
                        
                        # Mark the starting point
                        fig.add_trace(
                            go.Scatter(
                                x=[sim['F'][0]], 
                                y=[sim['M'][0]], 
                                mode='markers',
                                marker=dict(color=color, size=8),
                                showlegend=False
                            )
                        )
                        
                        # Mark the ending point if it's not at zero
                        if sim['F'][-1] > 0.1 or sim['M'][-1] > 0.1:
                            fig.add_trace(
                                go.Scatter(
                                    x=[sim['F'][-1]], 
                                    y=[sim['M'][-1]], 
                                    mode='markers',
                                    marker=dict(color=color, size=8, symbol='square'),
                                    showlegend=False
                                )
                            )
                    
                    fig.update_layout(
                        title="Phase Portrait (F vs M)",
                        xaxis_title="Female Population",
                        yaxis_title="Male Population",
                        height=600,
                        showlegend=True,
                        template='plotly_white',
                        paper_bgcolor='#f8f9fa',
                        plot_bgcolor='#f8f9fa',
                        font=dict(family='Helvetica', size=12)
                    )
                
                # Format critical values for display
                u_crit_text = f"{critical_values['u_crit']:.6f}" if not np.isnan(critical_values['u_crit']) else "No valid solution"
                elimination_time_text = f"{elimination_time:.2f} days" if elimination_time else "Not achieved"
                
                # Check if current gamma is less than critical gamma
                gamma_crit_text = f"{critical_values['gamma_crit']:.6f}"
                if params['gamma'] < critical_values['gamma_crit']:
                    gamma_crit_text += f" (Warning: Current γ ({params['gamma']:.4f}) < critical)"
                
                return (
                    fig,
                    f"{critical_values['neta']:.6f}",
                    f"{critical_values['meta']:.6f}",
                    gamma_crit_text,
                    u_crit_text,
                    elimination_time_text
                )
            
            except Exception as e:
                fig = go.Figure()
                fig.update_layout(
                    template='plotly_white', 
                    paper_bgcolor='#f8f9fa', 
                    plot_bgcolor='#f8f9fa',
                    height=600
                )
                return fig, "Error", "Error", "Error", "Error", "Error"
        
        return go.Figure(), "N/A", "N/A", "N/A", "N/A", "N/A"