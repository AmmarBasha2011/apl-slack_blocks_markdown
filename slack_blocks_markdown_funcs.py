"""مولّد تلقائياً — مكتبة slack_blocks_markdown لـ APL.

مكتبة slack_blocks_markdown للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية slack_blocks_markdown، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SLACK_BLOCKS_MARKDOWN_FUNCS = {
    "سلاك_بلوكس_ماركدون_بلوكس_تابل_بلوك": "slack_blocks_markdown.blocks.TableBlock",
    "سلاك_بلوكس_ماركدون_بلوكس_تابل_بلوك_إلى_قاموس": "slack_blocks_markdown.blocks.TableBlock.to_dict",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير": "slack_blocks_markdown.renderer.SlackBlocksRenderer",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_اوتو_لينك": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_auto_link",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_باراجراف": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_paragraph",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_بلوك_كود": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_block_code",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_تابل": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_table",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_تابل_رو": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_table_row",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_تابل_سيل": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_table_cell",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_ثيماتيك_بريك": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_thematic_break",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_دوكومينت": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_document",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_راو_نص": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_raw_text",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_سترونج": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_strong",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_ستريكيثراوغ": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_strikethrough",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_سطر_بريك": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_line_break",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_قائمة": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_list",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_قائمة_عنصر": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_list_item",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_كوت": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_quote",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_لينك": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_link",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_هيدينج": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_heading",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_يسكاب_تسلسل": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_escape_sequence",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_يماج": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_image",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_يمفاسيس": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_emphasis",
    "سلاك_بلوكس_ماركدون_رينديرير_سلاك_بلوكس_رينديرير_ريندير_ينلين_كود": "slack_blocks_markdown.renderer.SlackBlocksRenderer.render_inline_code",
    "سلاك_بلوكس_ماركدون_ماركدون_إلى_بلوك_وبجيكتس": "slack_blocks_markdown.markdown_to_block_objects",
    "سلاك_بلوكس_ماركدون_ماركدون_إلى_بلوكس": "slack_blocks_markdown.markdown_to_blocks",
}

SLACK_BLOCKS_MARKDOWN_CONSTS = {
}

IMPORT_MODULES = ['slack_blocks_markdown', 'slack_blocks_markdown.blocks', 'slack_blocks_markdown.renderer']
IMPORT_CHECK = r"(?<![\w.])(?:slack_blocks_markdown)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SLACK_BLOCKS_MARKDOWN_HELP = [
    "# slack_blocks_markdown - مكتبة slack_blocks_markdown للغة APL",
]

_SLACK_BLOCKS_MARKDOWN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _slack_blocks_markdown_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SLACK_BLOCKS_MARKDOWN_CONSTS:
        return SLACK_BLOCKS_MARKDOWN_CONSTS[word]
    if word in SLACK_BLOCKS_MARKDOWN_FUNCS:
        return SLACK_BLOCKS_MARKDOWN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SLACK_BLOCKS_MARKDOWN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SLACK_BLOCKS_MARKDOWN_TOKEN.sub(_slack_blocks_markdown_replace, text)
