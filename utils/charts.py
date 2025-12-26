import plotly.graph_objects as go

def generate_radar_chart(df_student):
    categories = ["Note_DS", "Note_Examen", "Note_Finale"]
    values = [df_student[c].mean() for c in categories]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself'
    ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True)),
        showlegend=False
    )
    return fig
