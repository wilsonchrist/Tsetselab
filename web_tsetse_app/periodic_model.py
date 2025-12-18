from dash import dcc, html, Input, Output, State, callback_context
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import dash

# Store simulation data
periodic_simulation_data = []

# Periodic Model Layout
def periodic_model_layout():
    return html.Div([
        # Header with back button
        html.Div([
            html.H1("Periodic Impulsive Release Model", 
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
                        id='graph-mode-periodic',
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
                        id='curve-mode-periodic',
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
                                id=f'param-periodic-{param[0]}', 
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
                            ("tau", "Release period (τ)", "7"),
                            ("u", "Release quantity (u)", "10000"),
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
                            html.Div(id=f'cv-periodic-{var}', 
                                    style={'fontFamily': 'Helvetica', 'fontSize': '12px', 'fontWeight': 'bold',
                                          'color': 'red' if 'crit' in var else 'black'})
                        ], style={'marginBottom': '10px'})
                        for text, var in [
                            ("Female basic offspring (η):", "neta"),
                            ("Male basic offspring (μ):", "meta"),
                            ("Critical u (u_crit):", "u_crit"),
                            ("Time in days for Elimination:", "critical_time")
                        ]
                    ])
                ], style={'backgroundColor': 'white', 'padding': '15px', 'border': '2px solid #ccc',
                         'marginBottom': '15px'}),
                
                # Buttons
                html.Div([
                    html.Button("Run Simulation", id='run-sim-periodic', 
                               style={'width': '100%', 'padding': '10px', 'marginBottom': '10px',
                                     'backgroundColor': '#4caf50', 'color': 'white', 'border': 'none',
                                     'fontFamily': 'Helvetica', 'fontSize': '12px', 'fontWeight': 'bold',
                                     'cursor': 'pointer'}),
                    html.Button("Reset Simulation", id='reset-sim-periodic', 
                               style={'width': '100%', 'padding': '10px',
                                     'backgroundColor': '#f5f5f5', 'color': '#333', 'border': '1px solid #ccc',
                                     'fontFamily': 'Helvetica', 'fontSize': '12px', 'fontWeight': 'bold',
                                     'cursor': 'pointer'})
                ])
            ], style={'width': '35%', 'padding': '10px', 'backgroundColor': '#e8f5e9'}),
            
            # Right panel - Graphs
            html.Div([
                dcc.Graph(id='periodic-plots', 
                         style={'height': '600px', 'backgroundColor': '#f8f9fa'})
            ], style={'width': '65%', 'padding': '10px', 'backgroundColor': '#e8f5e9'})
        ], style={'display': 'flex', 'backgroundColor': '#e8f5e9', 'minHeight': '700px'})
    ])

# Periodic Model Logic
def calculate_critical_values_periodic(b, r, muF, muM, muS, gamma, C, tau):
    """Calculate critical values for periodic release"""
    # Basic offspring numbers
    meta = b * (1 - r) / muM  # Male basic offspring number
    neta = b * r / muF        # Female basic offspring number
    
    # Calculate alpha parameter
    sqrt_gamma = np.sqrt(gamma)
    alpha = neta * sqrt_gamma / ((gamma + sqrt_gamma) * (1 + sqrt_gamma))
    
    # Calculate critical u
    cosh_term = np.cosh(muS * tau)
    u_crit = (2 * C * (cosh_term - 1) / (muS * tau**2)) * alpha
    
    return {
        'neta': neta,
        'meta': meta,
        'alpha': alpha,
        'u_crit': u_crit,
        'cosh_term': cosh_term
    }

def model_periodic(t, Y, b, r, muF, muM, muS, gamma, C, tau, u):
    F, M = Y
    Ms_val = Ms_per(t, u, tau, muS)
    ratio = M / (M + gamma * Ms_val + 1e-10)  # Add small value to avoid division by zero
    C_ratio = C / (F + M + Ms_val + 1)
    dFdt = b * r * ratio * C_ratio * F - muF * F
    dMdt = b * (1 - r) * ratio * C_ratio * F - muM * M
    return [dFdt, dMdt]

def Ms_per(t, u, tau, muS):
    """Sterile male periodic release function"""
    # Handle case where muS is zero or very small
    if muS < 1e-10:
        return u * tau
    return (u * tau * np.exp(-muS * (t - np.floor(t/tau)*tau)) / (1 - np.exp(-muS*tau)))

def register_callbacks(app):
    @app.callback(
        [Output('periodic-plots', 'figure'),
         Output('cv-periodic-neta', 'children'),
         Output('cv-periodic-meta', 'children'),
         Output('cv-periodic-u_crit', 'children'),
         Output('cv-periodic-critical_time', 'children')],
        [Input('run-sim-periodic', 'n_clicks'),
         Input('reset-sim-periodic', 'n_clicks'),
         Input('graph-mode-periodic', 'value'),
         Input('curve-mode-periodic', 'value')],
        [State(f'param-periodic-{param}', 'value') for param in ['b', 'r', 'muF', 'muM', 'muS', 'gamma', 'C', 'tau', 'u', 'F0', 'M0']],
        prevent_initial_call=True
    )
    def update_periodic(run_clicks, reset_clicks, graph_mode, curve_mode, b, r, muF, muM, muS, gamma, C, tau, u, F0, M0):
        global periodic_simulation_data
        ctx = callback_context
        
        if not ctx.triggered:
            return go.Figure(), "N/A", "N/A", "N/A", "N/A"
            
        triggered_id = ctx.triggered[0]['prop_id'].split('.')[0]

        if triggered_id == 'reset-sim-periodic':
            periodic_simulation_data = []
            fig = go.Figure()
            fig.update_layout(
                template='plotly_white', 
                paper_bgcolor='#f8f9fa', 
                plot_bgcolor='#f8f9fa',
                height=600
            )
            return fig, "N/A", "N/A", "N/A", "N/A"

        if triggered_id == 'run-sim-periodic' or triggered_id.startswith('graph-mode-periodic') or triggered_id.startswith('curve-mode-periodic'):
            try:
                # Convert parameters to floats
                params = {
                    'b': float(b), 'r': float(r), 'muF': float(muF), 'muM': float(muM), 
                    'muS': float(muS), 'gamma': float(gamma), 'C': float(C), 'tau': float(tau),
                    'u': float(u), 'F0': float(F0), 'M0': float(M0)
                }
                
                # Validate parameters
                if any(x <= 0 for x in [params['b'], params['muF'], params['muM'], params['muS'], params['C'], params['tau'], params['F0'], params['M0']]):
                    return go.Figure(), "Invalid", "Invalid", "Invalid", "Invalid"
                
                if params['r'] <= 0 or params['r'] >= 1:
                    return go.Figure(), "Invalid", "Invalid", "Invalid", "Invalid"
                
                # Calculate critical values
                critical_values = calculate_critical_values_periodic(
                    params['b'], params['r'], params['muF'], params['muM'], 
                    params['muS'], params['gamma'], params['C'], params['tau']
                )
                
                # Handle curve mode
                if curve_mode == 'one':
                    periodic_simulation_data = []
                
                # Simulation parameters
                t_max = 2000
                dt = 0.1
                t_points = np.arange(0, t_max + dt, dt)
                
                # Initialize arrays
                F_list, M_list, MS_list = [], [], []
                
                # Initial conditions
                F, M = params['F0'], params['M0']
                
                # Numerical integration
                for t in t_points:
                    # Calculate derivatives
                    derivatives = model_periodic(t, [F, M], params['b'], params['r'], params['muF'], 
                                               params['muM'], params['muS'], params['gamma'], 
                                               params['C'], params['tau'], params['u'])
                    
                    # Euler integration with constraints
                    F = max(0, F + derivatives[0] * dt)
                    M = max(0, M + derivatives[1] * dt)
                    MS = Ms_per(t, params['u'], params['tau'], params['muS'])
                    
                    # Store values
                    F_list.append(F)
                    M_list.append(M)
                    MS_list.append(MS)
                
                # Find critical time when F = 1 (elimination)
                critical_time = None
                for i, F_val in enumerate(F_list):
                    if F_val <= 1 and (i == 0 or F_list[i-1] > 1):
                        critical_time = t_points[i]
                        break
                
                # Store simulation data
                simulation = {
                    't': t_points,
                    'F': F_list,
                    'M': M_list,
                    'MS': MS_list,
                    'F0': params['F0'],
                    'M0': params['M0'],
                    'critical_time': critical_time
                }
                
                if curve_mode == 'one':
                    periodic_simulation_data = [simulation]
                else:
                    periodic_simulation_data.append(simulation)
                
                # Create appropriate plot based on graph mode
                fig = go.Figure()
                colors = ['#e63946', '#1d3557', '#2a9d8f', '#e9c46a', '#f4a261', '#e76f51']
                
                if graph_mode == 'time':
                    # Create subplots for time series
                    fig = make_subplots(
                        rows=3, cols=1,
                        subplot_titles=("Logarithm of Female Population", 
                                       "Logarithm of Male Population", 
                                       "Logarithm of Sterile Male Population"),
                        vertical_spacing=0.1
                    )
                    
                    for i, sim in enumerate(periodic_simulation_data):
                        color = colors[i % len(colors)]
                        
                        # Plot log(Females)
                        logF = [np.log(F) if F > 1e-10 else -20 for F in sim['F']]
                        fig.add_trace(
                            go.Scatter(
                                x=sim['t'], 
                                y=logF, 
                                mode='lines',
                                name=f'log(F) (F₀={sim["F0"]}, M₀={sim["M0"]})',
                                line=dict(color=color, width=2),
                                legendgroup=f'group{i}'
                            ),
                            row=1, col=1
                        )
                        
                        # Plot log(Males)
                        logM = [np.log(M) if M > 1e-10 else -20 for M in sim['M']]
                        fig.add_trace(
                            go.Scatter(
                                x=sim['t'], 
                                y=logM, 
                                mode='lines',
                                name=f'log(M) (F₀={sim["F0"]}, M₀={sim["M0"]})',
                                line=dict(color=color, width=2),
                                legendgroup=f'group{i}',
                                showlegend=False
                            ),
                            row=2, col=1
                        )
                        
                        # Plot log(Sterile Males)
                        logMS = [np.log(MS) if MS > 1e-10 else -20 for MS in sim['MS']]
                        fig.add_trace(
                            go.Scatter(
                                x=sim['t'], 
                                y=logMS, 
                                mode='lines',
                                name=f'log(MS) (F₀={sim["F0"]}, M₀={sim["M0"]})',
                                line=dict(color=color, width=2),
                                legendgroup=f'group{i}',
                                showlegend=False
                            ),
                            row=3, col=1
                        )
                        
                        # Add critical time marker if applicable
                        if sim['critical_time'] is not None:
                            fig.add_vline(
                                x=sim['critical_time'],
                                line=dict(color=color, dash='dash', width=1),
                                row=1, col=1
                            )
                    
                    # Update layout
                    fig.update_layout(
                        height=600,
                        showlegend=True,
                        template='plotly_white',
                        paper_bgcolor='#f8f9fa',
                        plot_bgcolor='#f8f9fa',
                        font=dict(family='Helvetica', size=12)
                    )
                    
                    fig.update_xaxes(title_text="Time (days)", row=3, col=1)
                    fig.update_yaxes(title_text="log(Population)", row=1, col=1)
                    fig.update_yaxes(title_text="log(Population)", row=2, col=1)
                    fig.update_yaxes(title_text="log(Population)", row=3, col=1)
                    
                else:  # Phase portrait
                    for i, sim in enumerate(periodic_simulation_data):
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
                        font=dict(family='Helvetica', size=12),
                        xaxis_range=[0, 50000],
                        yaxis_range=[0, 50000]
                    )
                
                # Format critical values for display
                u_crit_text = f"{critical_values['u_crit']:.6f}"
                critical_time_text = f"{critical_time:.2f} days" if critical_time else "Not reached"
                
                return (
                    fig,
                    f"{critical_values['neta']:.6f}",
                    f"{critical_values['meta']:.6f}",
                    u_crit_text,
                    critical_time_text
                )
            
            except Exception as e:
                fig = go.Figure()
                fig.update_layout(
                    template='plotly_white', 
                    paper_bgcolor='#f8f9fa', 
                    plot_bgcolor='#f8f9fa',
                    height=600
                )
                return fig, "Error", "Error", "Error", "Error"
        
        return go.Figure(), "N/A", "N/A", "N/A", "N/A"