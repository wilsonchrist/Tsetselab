import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
from continuous_model import continuous_model_layout, register_callbacks as register_continuous_callbacks
from periodic_model import periodic_model_layout, register_callbacks as register_periodic_callbacks

# Initialize Dash app
app = dash.Dash(
    __name__, 
    suppress_callback_exceptions=True,
    external_stylesheets=[dbc.themes.BOOTSTRAP]
)

# Custom CSS to match Tkinter style with enhancements and MathJax for LaTeX rendering
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>Tsetse Fly Control Decision Tool</title>
        {%favicon%}
        {%css%}
        <script type="text/javascript" async
            src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/2.7.7/MathJax.js?config=TeX-MML-AM_CHTML">
        </script>
        <style>
            body {
                font-family: Helvetica, Arial, sans-serif;
                background-color: #e8f5e9;
                margin: 0;
                padding: 0;
                height: 100vh;
            }
            .app-container {
                height: 100vh;
                display: flex;
                flex-direction: column;
                background-color: #e8f5e9;
            }
            .header-frame {
                background-color: #e8f5e9;
                width: 100%;
                padding: 20px 0;
                text-align: center;
            }
            .title-box {
                font-family: Helvetica, Arial, sans-serif;
                font-size: 28px;
                font-weight: bold;
                color: #2e7d32;
                background-color: white;
                border: 2px solid #cccccc;
                border-radius: 4px;
                padding: 10px;
                margin: 0 auto 10px auto;
                width: 80%;
                max-width: 800px;
            }
            .desc-box {
                font-family: Helvetica, Arial, sans-serif;
                font-size: 16px;
                color: #1b5e20;
                background-color: white;
                border: 2px solid #cccccc;
                border-radius: 4px;
                padding: 8px;
                margin: 0 auto;
                width: 80%;
                max-width: 800px;
            }
            .content-frame {
                display: flex;
                flex: 1;
                padding: 20px;
                background-color: #e8f5e9;
                overflow: hidden;
            }
            .left-panel {
                width: 35%;
                padding: 0 20px;
                display: flex;
                flex-direction: column;
            }
            .right-panel {
                width: 65%;
                padding: 0 20px;
                display: flex;
            }
            .image-container {
                border: -10px solid #2e7d32;
                border-radius: 8px;
                padding: 0px;
                background-color: white;
                margin-bottom: 30px;
                height: 300px;
                width: 100%;
                overflow: hidden;
                position: relative;
            }
            .tsetse-image {
                width: 100%;
                height: 100%;
                object-fit: cover;
                border-radius: 6px;
                display: block;
            }
            .image-frame {
                border: 2px solid #cccccc;
                border-radius: 4px;
                background-color: white;
                margin-bottom: 30px;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 285px;
                overflow: hidden;
            }
            .image-frame img {
                width: 100%;
                height: 100%;
                object-fit: cover;
            }
            .button-frame {
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 15px;
            }
            .model-button {
                width: 250px;
                padding: 12px;
                font-family: Helvetica, Arial, sans-serif;
                font-size: 16px;
                font-weight: bold;
                background-color: #4caf50;
                color: white;
                border: none;
                border-radius: 4px;
                cursor: pointer;
                text-align: center;
                text-decoration: none;
                display: flex;
                justify-content: center;
                align-items: center;
            }
            .model-button:hover {
                background-color: #388e3c;
                color: white;
                text-decoration: none;
            }
            .desc-frame {
                border: 2px solid #cccccc;
                border-radius: 4px;
                padding: 20px;
                background-color: #e8f5e9;
                flex: 1;
                display: flex;
                flex-direction: column;
            }
            .desc-content {
                width: 75%;
                margin: 0 auto;
            }
            .desc-title {
                font-family: Helvetica, Arial, sans-serif;
                font-size: 20px;
                font-weight: bold;
                color: #2e7d32;
                margin-bottom: 15px;
            }
            .desc-text {
                font-family: Helvetica, Arial, sans-serif;
                font-size: 14px;
                line-height: 1.5;
                color: #000000;
                white-space: pre-line;
                margin-bottom: 10px;
            }
            .model-section {
                display: flex;
                justify-content: space-between;
                margin-bottom: 20px;
            }
            .model-text {
                width: 45%;
                font-family: Helvetica, Arial, sans-serif;
                font-size: 14px;
                line-height: 1.5;
                color: #000000;
            }
            .model-equations {
                width: 50%;
                font-family: Helvetica, Arial, sans-serif;
                font-size: 14px;
                color: #000000;
            }
            .model-title {
                font-family: Helvetica, Arial, sans-serif;
                font-size: 16px;
                font-weight: bold;
                color: #2e7d32;
                margin-bottom: 10px;
            }
            .math-equations {
                margin: 5px 0;
            }
            .footer-frame {
                background-color: #e8f5e9;
                padding: 10px;
                text-align: center;
                width: 100%;
            }
            .footer-text {
                font-family: Helvetica, Arial, sans-serif;
                font-size: 12px;
                color: #000000;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
            <script type="text/javascript">
                // Ensure MathJax re-processes equations after page load
                document.addEventListener("DOMContentLoaded", function() {
                    if (typeof MathJax !== "undefined") {
                        MathJax.Hub.Queue(["Typeset", MathJax.Hub, "continuous-equations"]);
                        MathJax.Hub.Queue(["Typeset", MathJax.Hub, "periodic-equations"]);
                    }
                });
            </script>
        </footer>
    </body>
</html>
'''

# Main layout with routing
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content', className='app-container')
])

# Main App Page
def main_app_layout():
    return html.Div([
        # Header
        html.Div([
            html.H1("Tsetse Fly Population Control", className='title-box'),
            html.P("Advanced Decision Support Tool for Sterile Insect Technique (SIT)", 
                   className='desc-box')
        ], className='header-frame'),
        
        # Content
        html.Div([
            # Left panel
            html.Div([
                # Image display
                html.Div([
                    html.Div([
                        html.Img(src='/assets/tsetse_fly.png', className='tsetse-image'),
                        html.Div(
                            "© Jennifer Frazer",
                            style={
                                'position': 'absolute',
                                'bottom': '15px',
                                'right': '15px',
                                'color': 'rgba(255, 255, 255, 0.8)',
                                'fontSize': '14px',
                                'fontFamily': 'Helvetica, Arial, sans-serif',
                                'textShadow': '1px 1px 2px rgba(0, 0, 0, 0.7)',
                                'backgroundColor': 'rgba(0, 0, 0, 0.3)',
                                'padding': '4px 10px',
                                'borderRadius': '4px',
                                'zIndex': '10'
                            }
                        )
                    ], style={'position': 'relative', 'width': '100%', 'height': '100%'})
                ], className='image-container'),
                
                # Model buttons
                html.Div([
                    dcc.Link(
                        html.Button("Continuous Release Model", className='model-button'),
                        href='/continuous',
                        style={'textDecoration': 'none'}
                    ),
                    dcc.Link(
                        html.Button("Periodic Impulsive Release Model", className='model-button'),
                        href='/periodic',
                        style={'textDecoration': 'none'}
                    )
                ], className='button-frame')
            ], className='left-panel'),
            
            # Right panel - Description and Equations
            html.Div([
                html.Div([
                    html.H2("About the Models:", className='desc-title'),
                    html.P("This application provides two mathematical models for tsetse fly population control:", 
                           className='desc-text'),
                    # Continuous Model Section
                    html.Div([
                        # Text on the left
                        html.Div([
                            html.P("1. Continuous Release Model:", className='model-title'),
                            dcc.Markdown("""
                                - Simulates constant release of sterile males  
                                - Tracks female and male population dynamics  
                                - Useful for evaluating long-term control strategies
                                """, className='model-text')
                        ], style={'width': '75%'}),
                        
                        # Equations on the right
                        html.Div([
                            dcc.Markdown(r"""
                            $$
                            \begin{align}
                            \frac{dF}{dt} &= br\frac{M}{M + \gamma M_S}\frac{C}{F + M + M_S + 1} F - \mu_F F, \\
                            \frac{dM}{dt} &= b(1-r)\frac{M}{M + \gamma M_S}\frac{C}{F + M + M_S + 1} F - \mu_M M, \\
                            \frac{dM_S}{dt} &= u(t) - \mu_S M_S
                            \end{align}
                            $$
                            """, mathjax=True, className='math-equations')
                        ], id='continuous-equations', className='model-equations')
                    ], className='model-section'),

                    # Periodic Model Section
                    html.Div([
                        # Text on the left
                        html.Div([
                            html.P("2. Periodic Impulsive Release Model:", className='model-title'),
                            dcc.Markdown("""
                            - Simulates scheduled releases of sterile males
                            - Tracks females, males, and sterile males separately
                            - Better represents real-world intervention programs
                                    """, className='model-text')
                        ], style={'width': '75%'}),
                        
                        # Equations on the right
                        html.Div([
                            dcc.Markdown(r"""
                            $$
                            \begin{align}
                            \frac{dF}{dt} &= br\frac{M}{M + \gamma M_S}\frac{C}{F + M + M_S^* + 1} F - \mu_F F, \\
                            \frac{dM}{dt} &= b(1-r)\frac{M}{M + \gamma M_S}\frac{C}{F + M + M_S^* + 1} F - \mu_M M, \\
                            \frac{dM_S}{dt} &= -\mu_S M_S, \quad \text{for } t \neq n\tau, \quad n = 1, 2, \cdots, \\
                            M_S(n\tau^+) &= M_S(n\tau^-) + u_n \tau, \quad n = 1, 2, \cdots
                            \end{align}
                            $$
                            """, mathjax=True, className='math-equations')
                        ], id='periodic-equations', className='model-equations')
                    ], className='model-section'),

                    html.Div([
                        html.P("Both models incorporate:", className='model-title'),
                        dcc.Markdown("""                       
                            - Birth and mortality rates
                            - Sterile male efficacy
                            - Host population effects
                            - Customizable initial conditions
                        """, className='desc-text')],
                        id='periodic-equations', className='model-equations')
                ], className='desc-content')
            ], className='desc-frame')
        ], className='content-frame'),
        
        # Footer
        html.Div([
            html.P("Developed for Biologists - © Likeufack Wilson 2025", className='footer-text')
        ], className='footer-frame')
    ], className='app-container')

# Routing callback
@app.callback(
    Output('page-content', 'children'),
    [Input('url', 'pathname')]
)
def display_page(pathname):
    if pathname == '/continuous':
        return continuous_model_layout()
    elif pathname == '/periodic':
        return periodic_model_layout()
    else:
        return main_app_layout()

# Register model callbacks
register_continuous_callbacks(app)
register_periodic_callbacks(app)

# Run the app
if __name__ == '__main__':
    app.run(debug=True, port=8080)