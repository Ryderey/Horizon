"""Feishu/Lark collapsible daily summary cards."""

import json
from typing import Any

from ..ai.localization import get_labels
from ..ai.markdown_utils import clean_app_summary_markdown
from ..ai.summarizer import DailySummarizer
from ..models import ContentItem


def _text(value: str) -> dict[str, str]:
    return {"tag": "plain_text", "content": value}


def _markdown(content: str) -> dict[str, str]:
    return {"tag": "markdown", "content": content}


def _truncate_panel(content: str, limit: int = 900) -> str:
    """Cap a collapsible panel's body at *limit* characters.

    Feishu rejects custom-robot bodies over ~20KB; a 15-item day renders well
    past that.  Split on item headings so truncation drops whole later panels'
    worth of content instead of cutting mid-sentence, and point readers at the
    hosted digest for the full text.
    """
    cleaned = clean_app_summary_markdown(content)
    if len(cleaned) <= limit:
        return cleaned
    cut = cleaned[:limit]
    marker = "\n\n###"
    if marker in cut:
        cut = cut.rsplit(marker, 1)[0]
    return cut.rstrip() + "\n\n……全文见站点"


def _collapsible_panel(title: str, content: str) -> dict[str, Any]:
    return {
        "tag": "collapsible_panel",
        "expanded": False,
        "header": {
            "title": _text(title),
            "icon": {
                "tag": "standard_icon",
                "token": "down-small-ccm_outlined",
                "size": "16px 16px",
            },
            "icon_position": "right",
            "icon_expanded_angle": -180,
        },
        "border": {"color": "grey", "corner_radius": "5px"},
        "elements": [_markdown(clean_app_summary_markdown(content))],
    }


# Card for messages that are not a daily summary; placeholders are filled by
# the webhook renderer.
TEXT_CARD_TEMPLATE: dict[str, Any] = {
    "msg_type": "interactive",
    "card": {
        "schema": "2.0",
        "config": {"wide_screen_mode": True},
        "header": {"title": _text("#{message_title}"), "template": "blue"},
        "body": {"elements": [_markdown("#{summary}")]},
    },
}


def _overview(
    labels: dict[str, str], date: str, item_count: int, all_items_count: int
) -> str:
    """Summarize the selection without repeating the items listed in panels."""
    header = f"# {labels['header']} - {date}\n\n"
    if item_count == 0:
        return header + f"> {labels['collapsible_empty'].format(total=all_items_count)}"
    selected = labels["overview_selected"].format(
        selected=item_count, total=all_items_count
    )
    return header + f"> {selected}\n\n{labels['collapsible_details']}"


def build_collapsible_message(
    important_items: list[ContentItem],
    all_items_count: int,
    date: str,
    lang: str,
    summarizer: DailySummarizer,
) -> dict[str, Any]:
    """Render the webhook variables and Card JSON 2.0 body for one daily summary."""
    labels = get_labels(lang)
    title = labels["title_collapsible"].format(date=date)
    overview = _overview(labels, date, len(important_items), all_items_count)

    def _elements(limit: int) -> list[dict[str, Any]]:
        elements: list[dict[str, Any]] = [_markdown(overview)]
        view = summarizer.build_view(important_items, lang)
        for group in view.groups:
            elements.append(_markdown(f"## {group.name}"))
            for view_item in group.items:
                panel_title = f"{view_item.index}. {view_item.title}"
                if view_item.score != "?":
                    panel_title += f" ⭐️ {view_item.score}/10"
                content = summarizer.generate_webhook_item(
                    view_item.item,
                    language=lang,
                    index=view_item.index,
                    total=view_item.group_count,
                    title=view_item.title,
                    score=view_item.score,
                )
                # Feishu custom robots reject request bodies over ~20KB; cap
                # each panel and verify the serialized size below. The full
                # text remains on the hosted digest site.
                content = _truncate_panel(content, limit=limit)
                elements.append(_collapsible_panel(panel_title, content))
        return elements

    # Serialize the whole body and shrink panels until it fits, so any day's
    # volume (and any upstream content change) stays under the robot limit.
    card: dict[str, Any] | None = None
    for limit in (600, 450, 350, 250, 180, 120):
        card = {
            "schema": "2.0",
            "config": {"wide_screen_mode": True, "update_multi": True},
            "header": {"title": _text(title), "template": "blue"},
            "body": {"elements": _elements(limit)},
        }
        body = json.dumps({"msg_type": "interactive", "card": card}, ensure_ascii=False)
        if len(body.encode("utf-8")) <= 18_000:
            break
    assert card is not None
    return {
        "message_title": title,
        "message_kind": "collapsible",
        "summary": overview,
        "_request_body_override": {"msg_type": "interactive", "card": card},
    }
