from src.utils.config import FIGURES_DIR
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import pandas as pd
from scipy.stats import pearsonr


def save_plotly(fig, name):
    """Save Plotly figure as HTML and PNG."""

    fig.write_html(FIGURES_DIR / f"{name}.html")

    fig.write_image(
        FIGURES_DIR / f"{name}.png",
        width=1400,
        height=900,
        scale=2
    )


def save_matplotlib(fig, name):
    fig.savefig(
        FIGURES_DIR / f"{name}.png",
        dpi=300,
        bbox_inches="tight"
    )


def apply_layout(fig, title):
    fig.update_layout(
        title={
            "text": f"<b>{title}</b>",
            "x": 0.5,
            "font": {"size": 24, "family": "Arial"},
        },
        xaxis=dict(tickfont_size=18),
        yaxis=dict(tickfont_size=18),
        xaxis_title_font=dict(size=18),
        yaxis_title_font=dict(size=18),
    )
    return fig


def corr_matrix_p_value(df, pollutants, weather_feat, size):
    # full_corr = df[weather_feat + pollutants].corr()
    # corr_subset = full_corr.loc[weather_feat, pollutants]

    # p_matrix = pd.DataFrame(index=weather_feat, columns=pollutants)

    # for pol in pollutants:
    #     for wea in weather_feat:
    #         mask = ~(df[pol].isna() | df[wea].isna())
    #         if mask.sum() < 2:
    #             p_matrix.loc[wea, pol] = np.nan
    #         else:
    #             _, p = pearsonr(df[pol][mask], df[wea][mask])
    #             p_matrix.loc[wea, pol] = p

    # p_matrix = p_matrix.loc[corr_subset.index, corr_subset.columns]
    # p_matrix_str = p_matrix.map(lambda x: f"{x:.6f}")

    # annot_labels = corr_subset.round(2).astype(str) + "\n(p=" + p_matrix_str.astype(str) + ")"

    # fig, ax = plt.figure(figsize=size)
    # sns.heatmap(
    #     corr_subset,
    #     annot=annot_labels,
    #     fmt='', 
    #     cmap='coolwarm',
    #     center=0,
    #     vmin=-1,
    #     vmax=1,
    #     ax=ax
    # )

    # plt.xticks(fontsize=16)
    # plt.yticks(fontsize=14)

    # plt.title('Correlation Matrix with P-values', fontsize=18, fontfamily='Arial', fontweight='bold')

    full_corr = df[weather_feat + pollutants].corr()
    corr_subset = full_corr.loc[weather_feat, pollutants]

    p_matrix = pd.DataFrame(index=weather_feat, columns=pollutants)

    for pol in pollutants:
        for wea in weather_feat:
            mask = ~(df[pol].isna() | df[wea].isna())

            if mask.sum() < 2:
                p_matrix.loc[wea, pol] = np.nan
            else:
                _, p = pearsonr(df[pol][mask], df[wea][mask])
                p_matrix.loc[wea, pol] = p

    p_matrix = p_matrix.loc[corr_subset.index, corr_subset.columns]
    p_matrix_str = p_matrix.map(lambda x: f"{x:.6f}")

    annot_labels = (
        corr_subset.round(2).astype(str)
        + "\n(p="
        + p_matrix_str.astype(str)
        + ")"
    )

    fig, ax = plt.subplots(figsize=size)

    sns.heatmap(
        corr_subset,
        annot=annot_labels,
        fmt="",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        ax=ax
    )

    ax.tick_params(axis="x", labelsize=16)
    ax.tick_params(axis="y", labelsize=14)

    ax.set_title(
        "Correlation Matrix with P-values",
        fontsize=18,
        fontfamily="Arial",
        fontweight="bold"
    )

    return fig


def scatter_plot(df, pollutant, weather_var):
    fig = px.scatter(
        df,
        x=weather_var,
        y=pollutant,
        trendline='ols',
        opacity=0.5
    )

    apply_layout(fig, f"{pollutant} vs {weather_var}")

    # fig.update_layout(
    #     title={
    #         'text': f"<b>{pollutant} vs {weather_var}</b>",
    #         'y': 0.98,
    #         'x': 0.5, 
    #         'xanchor': 'center',
    #         'yanchor': 'top',
    #         'font': {
    #             'size': 24, 
    #             'family': "Arial",
    #             'color': "black"
    #         }
    #     },
    #     xaxis=dict(tickfont_size=18),
    #     yaxis=dict(tickfont_size=18),
    #     xaxis_title_font=dict(size=18, family="Arial"),
    #     yaxis_title_font=dict(size=18, family="Arial")
    # )

    return fig
  

  
def box_plot(df, pollutant, weather_var):
    fig = px.box(
        df,
        x=weather_var,
        y=pollutant,
        points="outliers"
    )

    apply_layout(fig, f"{pollutant} vs {weather_var}")

    # fig.update_layout(
    #     title={
    #         "text": f"<b>Boxplot {pollutant} vs {weather_var}</b>",
    #         "y": 0.98,
    #         "x": 0.5,
    #         "xanchor": "center",
    #         "yanchor": "top",
    #         "font": {
    #             "size": 24,
    #             "family": "Arial",
    #             "color": "black",
    #         },
    #     },
    #     xaxis=dict(tickfont_size=18),
    #     yaxis=dict(tickfont_size=18),
    #     xaxis_title_font=dict(size=18, family="Arial"),
    #     yaxis_title_font=dict(size=18, family="Arial"),
    # )

    fig.update_xaxes(
        tickvals=[0, 1],
        ticktext=["No rain", "Rain"]
    ),

    return fig


def line_plot(df, pollutants):
    fig = px.line(
        df,
        y=pollutants,
        color_discrete_map={
            'O3': 'blue',
            'NO2': 'green',
            'CO': 'darkorange',
            'PM2.5': 'orchid'
        },
            height=800
        )

    fig.add_hline(y=60, line_dash="dot", line_color="blue", 
                annotation_text="Target O3", annotation_position="bottom left", annotation_font_size=16)

    fig.add_hline(y=10, line_dash="dot", line_color="green", 
                annotation_text="Target NO2", annotation_position="bottom left", annotation_font_size=16)

    fig.add_hline(y=4, line_dash="dot", line_color="darkorange", 
                annotation_text="Target CO", annotation_position="bottom right", annotation_font_size=16)

    fig.add_hline(y=5, line_dash="dot", line_color="orchid", 
                annotation_text="Target PM2.5", annotation_position="bottom left", annotation_font_size=16)

    apply_layout(fig, "Monthly Pollution Trends")
    
    fig.update_layout(
        # title={
        #     'text': "<b>Monthly Pollution Trends</b>",
        #     'y': 0.98,
        #     'x': 0.5, 
        #     'xanchor': 'center',
        #     'yanchor': 'top',
        #     'font': {
        #         'size': 24, 
        #         'family': "Arial",
        #         'color': "black"
        #     }
        # },
        # xaxis_title="",
        # yaxis_title="Concentration (µg/m³)",
        # xaxis=dict(tickfont_size=18),
        # yaxis=dict(tickfont_size=18),
        # xaxis_title_font=dict(size=18, family="Arial"),
        # yaxis_title_font=dict(size=18, family="Arial"),

        legend_font=dict(
            size=16,
            family="Arial"
        ),
        legend_title="POLLUTANT",
        legend_title_font=dict(size=18),
        margin={"t": 100} 
    )

    return fig


def matrix_month_hour(df):
    fig = px.imshow(
        df,
        aspect='auto',
        color_continuous_scale='Blues'
    )

    apply_layout(fig, "Heatmap Air contamination (month x hour)")

    # fig.update_layout(
    #     title={
    #         'text': "<b>Heatmap Air contamination (month x hour)</b>",
    #         'y': 0.98,
    #         'x': 0.5, 
    #         'xanchor': 'center',
    #         'yanchor': 'top',
    #         'font': {
    #             'size': 24, 
    #             'family': "Arial",
    #             'color': "black"
    #         }
    #     },
    #     xaxis_title="Hour",
    #     yaxis_title="Month",
    #     xaxis=dict(tickfont_size=18),
    #     yaxis=dict(tickfont_size=18),
    #     xaxis_title_font=dict(size=18, family="Arial", weight='bold'),
    #     yaxis_title_font=dict(size=18, family="Arial", weight='bold')
    # )
    return fig


def bar_plot(df, x, y, color):
    fig = px.bar(
        df,
        x=x,
        y=y,
        color=color,
        orientation="h",
        barmode="group",
    )

    apply_layout(fig, "Model Performance (R^2)")
    # fig.update_layout(
    #     title={
    #         'text': "<b>Model Performance (R^2)</b>",
    #         'y': 0.98,
    #         'x': 0.5, 
    #         'xanchor': 'center',
    #         'yanchor': 'top',
    #         'font': {
    #             'size': 24, 
    #             'family': "Arial",
    #             'color': "black"
    #         }
    #     },
    #     yaxis_title="Pollutant",
    #     xaxis_title="R²",
    #     xaxis=dict(tickfont_size=18),
    #     yaxis=dict(tickfont_size=18),
    #     xaxis_title_font=dict(size=18, family="Arial", weight='bold'),
    #     yaxis_title_font=dict(size=18, family="Arial", weight='bold')
    # )
    return fig

