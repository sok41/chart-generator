"""選んだ列の並び順をドラッグで入れ替える部品(ローカルで動く小さな HTML/JavaScript のみ。外部送信なし)。"""
from __future__ import annotations

import streamlit as st

_CSS = """
.sortable-root { display: flex; flex-wrap: wrap; gap: 6px; align-items: center;
  font-family: var(--st-font, sans-serif); font-size: 14px; }
.sortable-hint { color: rgba(49, 51, 63, 0.6); font-size: 12px; margin-right: 2px; }
.sortable-chip { display: inline-flex; align-items: center; gap: 4px; padding: 2px 10px 2px 6px;
  border-radius: 6px; background: var(--st-primary-color, #C2185B); color: #fff;
  cursor: grab; user-select: none; touch-action: none; line-height: 1.6; }
.sortable-chip::before { content: "⋮⋮"; font-size: 11px; opacity: 0.75; letter-spacing: -2px; }
.sortable-chip.dragging { opacity: 0.35; }
.sortable-chip.over-before { box-shadow: -3px 0 0 0 #434343; }
.sortable-chip.over-after { box-shadow: 3px 0 0 0 #434343; }
"""

_JS = """
export default function(component) {
  const { data, parentElement, setTriggerValue } = component;
  const items = (data && data.items) || [];
  let root = parentElement.querySelector('.sortable-root');
  if (!root) {
    root = document.createElement('div');
    root.className = 'sortable-root';
    parentElement.appendChild(root);
  }
  root.textContent = '';
  const hint = document.createElement('span');
  hint.className = 'sortable-hint';
  hint.textContent = (data && data.hint) || '';
  root.appendChild(hint);

  let dragIndex = -1;
  const chips = items.map((name, i) => {
    const chip = document.createElement('span');
    chip.className = 'sortable-chip';
    chip.textContent = name;  // 文字はテキストとして入れる(HTMLとして解釈しない)
    chip.draggable = true;
    chip.addEventListener('dragstart', (e) => {
      dragIndex = i;
      chip.classList.add('dragging');
      e.dataTransfer.effectAllowed = 'move';
      e.dataTransfer.setData('text/plain', String(i));
    });
    chip.addEventListener('dragend', () => {
      chip.classList.remove('dragging');
      chips.forEach((c) => c.classList.remove('over-before', 'over-after'));
    });
    chip.addEventListener('dragover', (e) => {
      e.preventDefault();
      const rect = chip.getBoundingClientRect();
      const after = e.clientX > rect.left + rect.width / 2;
      chips.forEach((c) => c.classList.remove('over-before', 'over-after'));
      if (i !== dragIndex) chip.classList.add(after ? 'over-after' : 'over-before');
    });
    chip.addEventListener('drop', (e) => {
      e.preventDefault();
      const rect = chip.getBoundingClientRect();
      const after = e.clientX > rect.left + rect.width / 2;
      if (dragIndex < 0 || dragIndex === i) return;
      const order = items.slice();
      const [moved] = order.splice(dragIndex, 1);
      let target = i + (after ? 1 : 0);
      if (dragIndex < target) target -= 1;
      order.splice(target, 0, moved);
      dragIndex = -1;
      setTriggerValue('order', order);
    });
    root.appendChild(chip);
    return chip;
  });
}
"""

_sortable = st.components.v2.component("column_order", css=_CSS, js=_JS)


def sortable_order(widget_key: str, hint: str = "ドラッグで入れ替え:") -> None:
    """multiselect(key=widget_key)で選んだ項目を、ドラッグで並べ替えられるように下に表示する。

    ふだんは折りたたんでおき、「並び順を入れ替える」を開いたときだけ表示する。

    並べ替えると、multiselect の値そのものが新しい順番に置き換わる。
    """
    items = list(st.session_state.get(widget_key) or [])
    if len(items) < 2:
        return
    comp_key = "order_" + widget_key.replace("_", "-")

    def _apply() -> None:
        order = getattr(st.session_state.get(comp_key), "order", None)
        if order and sorted(order) == sorted(st.session_state.get(widget_key) or []):
            st.session_state[widget_key] = list(order)

    with st.expander("並び順を入れ替える"):
        _sortable(data={"items": items, "hint": hint}, key=comp_key, on_order_change=_apply)
