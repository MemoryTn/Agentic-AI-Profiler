"""UI Styles - Complete CSS"""

CSS = """
<style>
    /* Main Theme Colors */
    :root {
        --primary-blue: #1e88e5;
        --success-green: #43a047;
        --warning-orange: #fb8c00;
        --danger-red: #e53935;
        --bg-light: #f5f7fa;
        --text-dark: #2c3e50;
    }
    
    /* Agent Info Box */
    .agent-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        padding: 25px;
        margin-bottom: 25px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* KPI Cards */
    .kpi-card {
        background-color: #ffffff;
        border: 2px solid #e0e0e0;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        margin-bottom: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        transition: transform 0.2s;
    }
    
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    .kpi-card, .kpi-card * {
        color: #1a1a1a !important;
        font-weight: 600 !important;
    }
    
    .kpi-card h2 {
        color: #000000 !important;
        font-weight: 800 !important;
        font-size: 2.5em !important;
        margin: 10px 0 !important;
    }
    
    .kpi-card h4 {
        color: #000000 !important;
        font-weight: 700 !important;
        margin: 10px 0 !important;
    }
    
    .kpi-success { 
        border-left: 6px solid #43a047;
        background: linear-gradient(to right, #f1f8e9 0%, #ffffff 100%);
    }
    .kpi-warning { 
        border-left: 6px solid #fb8c00;
        background: linear-gradient(to right, #fff8e1 0%, #ffffff 100%);
    }
    .kpi-critical { 
        border-left: 6px solid #e53935;
        background: linear-gradient(to right, #ffebee 0%, #ffffff 100%);
    }
    .kpi-info {
        border-left: 6px solid #1e88e5;
        background: linear-gradient(to right, #e3f2fd 0%, #ffffff 100%);
    }
    
    /* Reasoning Box */
    .reasoning-box {
        background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
        border-left: 5px solid #e17055;
        padding: 20px;
        margin: 15px 0;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: #2d3436;
    }
    
    /* Log Box */
    .log-box {
        background-color: #2c3e50;
        color: #ecf0f1;
        border-left: 4px solid #3498db;
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
        font-family: 'Courier New', monospace;
        font-size: 12px;
        max-height: 300px;
        overflow-y: auto;
    }
    
    .log-info { color: #3498db; }
    .log-success { color: #2ecc71; }
    .log-warning { color: #f39c12; }
    .log-error { color: #e74c3c; }
    
    /* Skill Tags */
    .skill-tag {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 5px 12px;
        border-radius: 15px;
        margin: 3px;
        font-size: 13px;
        font-weight: 500;
    }
    
    .hidden-skill-tag {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
</style>
"""
