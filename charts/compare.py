"""コンパラマップ(左右比較の横棒)の描画関数。

中央の縦線を境に、1つ目の値の列を左へ、2つ目の値の列を右へ横棒で伸ばし、
項目ごとに2者(2社など)の件数を比べる。同じ項目で値が大きい側を濃い色で強調する。
"""
from __future__ import annotations

import math

import plotly.graph_objects as go

from charts.bar import BAR_SPAN
from core.data_loader import numeric_series

# スタイル処理でコンパラマップを見分けるための目印
COMPARE_META = "compare"


def _nice_step(max_value: float) -> float:
    """0〜max_value を4〜5目盛りに分ける、きりのよい間隔(1, 2, 2.5, 5 × 10^n)を返す。"""
    raw = max_value / 4 or 1
    power = 10 ** math.floor(math.log10(raw))
    for unit in (1, 2, 2.5, 5, 10):
        if raw <= unit * power:
            return unit * power
    return 10 * power


def add_compare_traces(
    fig: go.Figure,
    df,
    item_col: str,
    left_col: str,
    right_col: str,
    max_value: float | None = None,
    axis_title: str = "",
    highlight: bool = True,
    row: int = 1,
    col: int = 1,
) -> None:
    """指定した段(row, col)にコンパラマップを追加する。

    左側の棒は値を負にして左へ伸ばし、目盛りの文字は絶対値で表示する。
    customdata には [値, 相手より大きいか(同じなら両方 True)] を入れ、スタイル処理で濃淡を付ける。
    highlight が False のときは、すべての棒を同じ濃さにする。
    max_value を省略すると、左右の最大値に合わせて自動で決める(左右は常に同じ幅)。
    """
    items = [str(v) for v in df[item_col]]
    left = numeric_series(df, left_col).fillna(0).clip(lower=0).tolist()
    right = numeric_series(df, right_col).fillna(0).clip(lower=0).tolist()

    for name, values, others, sign in ((left_col, left, right, -1), (right_col, right, left, 1)):
        fig.add_trace(
            go.Bar(
                y=items,
                x=[sign * v for v in values],
                orientation="h",
                name=name,
                meta=COMPARE_META,
                width=BAR_SPAN,
                offset=-BAR_SPAN / 2,
                customdata=[[v, v >= o or not highlight] for v, o in zip(values, others)],
                hovertemplate=f"%{{y}}<br>{name}: %{{customdata[0]:,}}<extra></extra>",
            ),
            row=row, col=col,
        )

    top = max_value or max(left + right + [0]) * 1.05 or 1
    step = _nice_step(top)
    ticks = [i * step for i in range(int(top // step) + 1)]
    tickvals = [-t for t in reversed(ticks[1:])] + ticks
    fig.update_xaxes(
        range=[-top, top],
        tickmode="array",
        tickvals=tickvals,
        ticktext=[f"{abs(t):,g}" for t in tickvals],  # 左側も 0 から外側へ増える目盛りにする
        title_text=axis_title,
        row=row, col=col,
    )
    # 表の1行目が一番上に来るように並べ、縦軸のタイトルは項目の列名にする
    fig.update_yaxes(type="category", autorange="reversed", title_text=item_col, row=row, col=col)

    # 中央の縦線と、左右それぞれの見出し(比べる2者の名前)
    subplot = fig.get_subplot(row, col)
    x_ref = subplot.xaxis.plotly_name.replace("axis", "")
    y_ref = subplot.yaxis.plotly_name.replace("axis", "")
    fig.add_shape(type="line", xref=x_ref, x0=0, x1=0, yref=f"{y_ref} domain", y0=0, y1=1,
                  line=dict(color="#434343", width=1), name=COMPARE_META)
    for x, text in ((0.25, left_col), (0.75, right_col)):
        fig.add_annotation(text=text, xref=f"{x_ref} domain", x=x, yref=f"{y_ref} domain", y=1,
                           yanchor="bottom", showarrow=False, name=COMPARE_META)
