import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

DARK = dict(
    paper_bgcolor="#060e1c",
    plot_bgcolor="#0d1a2e",
    font=dict(color="#e2e8f0", size=12),
    margin=dict(l=40, r=20, t=40, b=40),
)

def frontier_chart(frontier: list, best: dict):
    risks   = [p["risk"]   for p in frontier]
    returns = [p["return"] for p in frontier]
    sharpes = [p["sharpe"] for p in frontier]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=risks, y=returns, mode="lines+markers",
        marker=dict(color=sharpes, colorscale="Plasma", size=7,
                    colorbar=dict(title="Sharpe", thickness=12)),
        line=dict(color="#3b82f6", width=2),
        hovertemplate="Risk: %{x:.1f}%<br>Return: %{y:.1f}%<extra></extra>",
        name="Efficient frontier",
    ))
    fig.add_trace(go.Scatter(
        x=[best["risk"]], y=[best["return"]], mode="markers",
        marker=dict(color="#22c55e", size=14, symbol="star"),
        name="Best portfolio (Max Sharpe)",
        hovertemplate=f"Return: {best['return']}%<br>Risk: {best['risk']}%<br>Sharpe: {best['sharpe']}<extra></extra>",
    ))
    fig.update_layout(
        **DARK,
        title="Efficient Frontier",
        xaxis_title="Risk (Annual Std Dev %)",
        yaxis_title="Expected Return (Annual %)",
        legend=dict(x=0.01, y=0.99, bgcolor="rgba(0,0,0,0)"),
        height=420,
    )
    return fig

def pie_chart(weights: dict, threshold=0.01):
    filtered = {k: v for k, v in weights.items() if v >= threshold}
    tickers  = [k.replace(".NS","") for k in filtered]
    vals     = list(filtered.values())
    fig = go.Figure(go.Pie(
        labels=tickers, values=vals,
        hole=0.45,
        textinfo="label+percent",
        marker=dict(colors=px.colors.qualitative.Plotly),
    ))
    fig.update_layout(
        **DARK,
        title="Portfolio Allocation",
        height=380,
        showlegend=False,
    )
    return fig

def price_history_chart(closes: pd.DataFrame, selected: list):
    fig = go.Figure()
    colors = px.colors.qualitative.Plotly
    for i, ticker in enumerate(selected[:10]):
        if ticker in closes.columns:
            norm = closes[ticker] / closes[ticker].iloc[0] * 100
            fig.add_trace(go.Scatter(
                x=closes.index, y=norm,
                name=ticker.replace(".NS",""),
                line=dict(color=colors[i % len(colors)], width=1.5),
                hovertemplate="%{y:.1f}<extra>" + ticker.replace(".NS","") + "</extra>",
            ))
    fig.update_layout(
        **DARK,
        title="Normalised Price History (Base = 100)",
        xaxis_title="Date",
        yaxis_title="Normalised Price",
        height=380,
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    return fig

def bar_weights_chart(weights: dict, threshold=0.01):
    filtered = {k.replace(".NS",""): v*100
                for k, v in weights.items() if v >= threshold}
    sorted_w = dict(sorted(filtered.items(), key=lambda x: x[1], reverse=True))
    fig = go.Figure(go.Bar(
        x=list(sorted_w.keys()),
        y=list(sorted_w.values()),
        marker_color="#3b82f6",
        hovertemplate="%{x}: %{y:.1f}%<extra></extra>",
    ))
    fig.update_layout(
        **DARK,
        title="Stock Weights (%)",
        xaxis_title="Stock",
        yaxis_title="Weight (%)",
        height=340,
    )
    return fig
