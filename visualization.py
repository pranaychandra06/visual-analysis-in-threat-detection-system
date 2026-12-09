import plotly.express as px


def plot_attack_distribution(stats):
    fig = px.bar(
        stats,
        x="Category",
        y="Count",
        color="Category",
        text="Count",
        title="Cyber Threat Distribution",
        template="plotly_dark"
    )

    fig.update_layout(showlegend=False)
    return fig


def plot_attack_pie(stats):
    fig = px.pie(
        stats,
        names="Category",
        values="Count",
        hole=0.45,
        title="Traffic Class Distribution",
        template="plotly_dark"
    )

    fig.update_traces(
        textinfo="percent+label"
    )

    return fig
