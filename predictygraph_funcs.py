"""مولّد تلقائياً — مكتبة predictygraph لـ APL.

مكتبة predictygraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية predictygraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREDICTYGRAPH_FUNCS = {
    "مكتبة_انيم_بوردير_تراكس": "predictygraph.anim.border_tracks",
    "مكتبة_انيم_تراك": "predictygraph.anim.Track",
    "مكتبة_انيم_تراك_شيفتيد": "predictygraph.anim.Track.shifted",
    "مكتبة_انيم_تراك_عند": "predictygraph.anim.Track.at",
    "مكتبة_انيم_ثوانٍ": "predictygraph.anim.seconds",
    "مكتبة_انيم_داش_طول": "predictygraph.anim.dash_len",
    "مكتبة_انيم_دراو_تراكس": "predictygraph.anim.draw_tracks",
    "مكتبة_انيم_فلو_تراكس": "predictygraph.anim.flow_tracks",
    "مكتبة_انيم_لوب_طول": "predictygraph.anim.loop_length",
    "مكتبة_بارسير_بارس": "predictygraph.parser.parse",
    "مكتبة_بارسير_بارس_ارو": "predictygraph.parser.parse_arrow",
    "مكتبة_بارسير_بارس_ملف": "predictygraph.parser.parse_file",
    "مكتبة_بارسير_بارسير": "predictygraph.parser.Parser",
    "مكتبة_بارسير_بارسير_بارس": "predictygraph.parser.Parser.parse",
    "مكتبة_بارسير_بارسير_ديفين": "predictygraph.parser.Parser.define",
    "مكتبة_بارسير_بارسير_ستاتيمينت": "predictygraph.parser.Parser.statement",
    "مكتبة_بارسير_بارسير_سوبست": "predictygraph.parser.Parser.subst",
    "مكتبة_بارسير_بارسير_شغّل": "predictygraph.parser.Parser.run",
    "مكتبة_بارسير_بارسير_فينيش": "predictygraph.parser.Parser.finish",
    "مكتبة_بارسير_بارسير_ق": "predictygraph.parser.Parser.q",
    "مكتبة_بارسير_بارسير_وس": "predictygraph.parser.Parser.use",
    "مكتبة_بارسير_بارسير_يدج": "predictygraph.parser.Parser.edge",
    "مكتبة_بارسير_بدج_سينتاكس_خطأ": "predictygraph.parser.PdgSyntaxError",
    "مكتبة_بارسير_توكينيز": "predictygraph.parser.tokenize",
    "مكتبة_بارسير_ستريب_كومينت": "predictygraph.parser.strip_comment",
    "مكتبة_بارسير_قسّم_ستاتيمينتس": "predictygraph.parser.split_statements",
    "مكتبة_بارسير_ونكوت": "predictygraph.parser.unquote",
    "مكتبة_بويلد_سين": "predictygraph.build_scene",
    "مكتبة_ثيم_ثيم_خطأ": "predictygraph.theme.ThemeError",
    "مكتبة_ثيم_ثيم_روليس": "predictygraph.theme.theme_roles",
    "مكتبة_ثيم_ثيم_كس": "predictygraph.theme.theme_css",
    "مكتبة_ثيم_ثيم_كولاورس": "predictygraph.theme.theme_colours",
    "مكتبة_ثيم_جد_ثيم": "predictygraph.theme.find_theme",
    "مكتبة_ثيم_جينيريك_روليس": "predictygraph.theme.generic_rules",
    "مكتبة_ثيم_حمّل_ثيم": "predictygraph.theme.load_theme",
    "مكتبة_ثيم_عند_كولاور": "predictygraph.theme.on_colour",
    "مكتبة_ثيم_قائمة_ثيميس": "predictygraph.theme.list_themes",
    "مكتبة_ثيم_وتيليتي_روليس": "predictygraph.theme.utility_rules",
    "مكتبة_راوت_باونداري_بوينت": "predictygraph.route.boundary_point",
    "مكتبة_راوت_بورت": "predictygraph.route.port",
    "مكتبة_راوت_بوس_يدج": "predictygraph.route.bus_edge",
    "مكتبة_راوت_بومب": "predictygraph.route.bump",
    "مكتبة_راوت_دياجونال": "predictygraph.route.Diagonal",
    "مكتبة_راوت_دياجونال_فروم_ستيل": "predictygraph.route.Diagonal.from_style",
    "مكتبة_راوت_راوتير": "predictygraph.route.Router",
    "مكتبة_راوت_راوتير_بوليلين": "predictygraph.route.Router.polyline",
    "مكتبة_راوت_راوتير_جيوميتري": "predictygraph.route.Router.geometry",
    "مكتبة_راوت_راوتير_راوت": "predictygraph.route.Router.route",
    "مكتبة_راوت_راوتير_سبان_عناصر": "predictygraph.route.Router.span_items",
    "مكتبة_راوت_راوتير_ليفيل": "predictygraph.route.Router.level",
    "مكتبة_راوت_راوتير_مسار_سيجس": "predictygraph.route.Router.path_segs",
    "مكتبة_راوت_راونديد": "predictygraph.route.rounded",
    "مكتبة_راوت_سبريد": "predictygraph.route.spread",
    "مكتبة_راوت_ستريغتين": "predictygraph.route.straighten",
    "مكتبة_راوت_عند_اوتلين": "predictygraph.route.on_outline",
    "مكتبة_راوت_فلو_دير": "predictygraph.route.flow_dir",
    "مكتبة_راوت_فيا_بورت": "predictygraph.route.via_port",
    "مكتبة_راوت_لكا": "predictygraph.route.lca",
    "مكتبة_راوت_وكتيلينير": "predictygraph.route.octilinear",
    "مكتبة_ريسولف_تارجيت": "predictygraph.resolve_target",
    "مكتبة_ريندير": "predictygraph.render",
    "مكتبة_ريندير_ملف": "predictygraph.render_file",
    "مكتبة_ساف_أرقام": "predictygraph.safe.numbers",
    "مكتبة_ساف_رقم": "predictygraph.safe.number",
    "مكتبة_ساف_ساف_مسار": "predictygraph.safe.safe_path",
    "مكتبة_ساف_ونساف_مسار_خطأ": "predictygraph.safe.UnsafePathError",
    "مكتبة_ستيل_ابلي_ستيليس": "predictygraph.style.apply_styles",
    "مكتبة_ستيل_بارس_سيليكتور": "predictygraph.style.parse_selector",
    "مكتبة_ستيل_بكس": "predictygraph.style.px",
    "مكتبة_ستيل_بوكس_4": "predictygraph.style.box4",
    "مكتبة_ستيل_بوكس_اترس": "predictygraph.style.box_attrs",
    "مكتبة_ستيل_جزء_ستيل": "predictygraph.style.part_style",
    "مكتبة_ستيل_رقم_ستيبس": "predictygraph.style.number_steps",
    "مكتبة_ستيل_ريل_حجم": "predictygraph.style.rel_size",
    "مكتبة_ستيل_ستيل_شيت": "predictygraph.style.StyleSheet",
    "مكتبة_ستيل_ستيل_شيت_أضف": "predictygraph.style.StyleSheet.add",
    "مكتبة_ستيل_ستيل_شيت_أضف_روليس": "predictygraph.style.StyleSheet.add_rules",
    "مكتبة_ستيل_ستيل_شيت_تارجيت_مطابقات": "predictygraph.style.StyleSheet.target_matches",
    "مكتبة_ستيل_ستيل_شيت_ريسولف_فارس": "predictygraph.style.StyleSheet.resolve_vars",
    "مكتبة_ستيل_ستيل_شيت_كومبوت": "predictygraph.style.StyleSheet.compute",
    "مكتبة_ستيل_سيليكتور": "predictygraph.style.Selector",
    "مكتبة_ستيل_طابق_سيمبل": "predictygraph.style.match_simple",
    "مكتبة_ستيل_مطابقات": "predictygraph.style.matches",
    "مكتبة_ستيليوتيل_اكسينت": "predictygraph.styleutil.accent",
    "مكتبة_ستيليوتيل_اكسينت_ويدث": "predictygraph.styleutil.accent_width",
    "مكتبة_ستيليوتيل_تيتل_بوسيتيون": "predictygraph.styleutil.title_position",
    "مكتبة_ستيليوتيل_فونت_حجم": "predictygraph.styleutil.font_size",
    "مكتبة_ستيليوتيل_نص_بلوك": "predictygraph.styleutil.text_block",
    "مكتبة_ستيليوتيل_نود_بادينج": "predictygraph.styleutil.node_padding",
    "مكتبة_ستيليوتيل_هل_بولد": "predictygraph.styleutil.is_bold",
    "مكتبة_ستيليوتيل_يملك_تيتل_باند": "predictygraph.styleutil.has_title_band",
    "مكتبة_سكيتش_اوتلين": "predictygraph.sketch.outline",
    "مكتبة_سكيتش_راوغ_سيجس": "predictygraph.sketch.rough_segs",
    "مكتبة_سكيتش_سطّح": "predictygraph.sketch.flatten",
    "مكتبة_سكيتش_سكيتشيفي": "predictygraph.sketch.sketchify",
    "مكتبة_سكيتش_هاتش": "predictygraph.sketch.hatch",
    "مكتبة_سين_اكسينت_سيجس": "predictygraph.scene.accent_segs",
    "مكتبة_سين_بولي_طول": "predictygraph.scene.poly_len",
    "مكتبة_سين_بوينت_الونج": "predictygraph.scene.point_along",
    "مكتبة_سين_سين_بويلدير": "predictygraph.scene.SceneBuilder",
    "مكتبة_سين_سين_بويلدير_اكسينت": "predictygraph.scene.SceneBuilder.accent",
    "مكتبة_سين_سين_بويلدير_براكيتس": "predictygraph.scene.SceneBuilder.brackets",
    "مكتبة_سين_سين_بويلدير_بويلد": "predictygraph.scene.SceneBuilder.build",
    "مكتبة_سين_سين_بويلدير_جريد": "predictygraph.scene.SceneBuilder.grid",
    "مكتبة_سين_سين_بويلدير_جمّع": "predictygraph.scene.SceneBuilder.group",
    "مكتبة_سين_سين_بويلدير_رأس": "predictygraph.scene.SceneBuilder.head",
    "مكتبة_سين_سين_بويلدير_ستيب_بادج": "predictygraph.scene.SceneBuilder.step_badge",
    "مكتبة_سين_سين_بويلدير_سكيتشيد": "predictygraph.scene.SceneBuilder.sketched",
    "مكتبة_سين_سين_بويلدير_شاب": "predictygraph.scene.SceneBuilder.shape",
    "مكتبة_سين_سين_بويلدير_كورنير_ماركس": "predictygraph.scene.SceneBuilder.corner_marks",
    "مكتبة_سين_سين_بويلدير_ليجيند": "predictygraph.scene.SceneBuilder.legend",
    "مكتبة_سين_سين_بويلدير_نص": "predictygraph.scene.SceneBuilder.text",
    "مكتبة_سين_سين_بويلدير_نص_بينت": "predictygraph.scene.SceneBuilder.text_paint",
    "مكتبة_سين_سين_بويلدير_نود": "predictygraph.scene.SceneBuilder.node",
    "مكتبة_سين_سين_بويلدير_هاتشيد": "predictygraph.scene.SceneBuilder.hatched",
    "مكتبة_سين_سين_بويلدير_يدج": "predictygraph.scene.SceneBuilder.edge",
    "مكتبة_سين_سين_بويلدير_يدج_لابيل": "predictygraph.scene.SceneBuilder.edge_label",
    "مكتبة_سين_سين_بويلدير_يدج_يماج": "predictygraph.scene.SceneBuilder.edge_image",
    "مكتبة_سين_فروم_ملف": "predictygraph.scene_from_file",
    "مكتبة_سين_كورنير_راديوس": "predictygraph.scene.corner_radius",
    "مكتبة_سين_لير": "predictygraph.scene.layer",
    "مكتبة_فونتس_بوندليد": "predictygraph.fonts.bundled",
    "مكتبة_فونتس_فاميليس": "predictygraph.fonts.families",
    "مكتبة_فونتس_فونت_تشويك": "predictygraph.fonts.FontChoice",
    "مكتبة_فونتس_فونت_ريسولفير": "predictygraph.fonts.FontResolver",
    "مكتبة_فونتس_فونت_ريسولفير_ابروكسيمات": "predictygraph.fonts.FontResolver.approximate",
    "مكتبة_فونتس_فونت_ريسولفير_بلاتفورم": "predictygraph.fonts.FontResolver.platform",
    "مكتبة_فونتس_فونت_ريسولفير_تشوس": "predictygraph.fonts.FontResolver.choose",
    "مكتبة_فونتس_فونت_ريسولفير_هوست": "predictygraph.fonts.FontResolver.host",
    "مكتبة_فونتس_فونت_ريسولفير_وارن": "predictygraph.fonts.FontResolver.warn",
    "مكتبة_فونتس_فونت_وارنينج": "predictygraph.fonts.FontWarning",
    "مكتبة_كلي_مين": "predictygraph.cli.main",
    "مكتبة_موديل_براكيت": "predictygraph.model.Bracket",
    "مكتبة_موديل_جمّع": "predictygraph.model.Group",
    "مكتبة_موديل_دوكومينت": "predictygraph.model.Document",
    "مكتبة_موديل_دوكومينت_والك": "predictygraph.model.Document.walk",
    "مكتبة_موديل_عنصر": "predictygraph.model.Item",
    "مكتبة_موديل_عنصر_انسيستورس": "predictygraph.model.Item.ancestors",
    "مكتبة_موديل_نود": "predictygraph.model.Node",
    "مكتبة_موديل_يدج": "predictygraph.model.Edge",
    "مكتبة_نص_حمّل_يكون": "predictygraph.text.load_icon",
    "مكتبة_نص_حمّل_يماج": "predictygraph.text.load_image",
    "مكتبة_نص_ميسور": "predictygraph.text.measure",
    "مكتبة_نص_وس_تارجيت": "predictygraph.text.use_target",
    "مكتبة_ير_سين": "predictygraph.ir.Scene",
    "مكتبة_ير_سين_دوراتيونس": "predictygraph.ir.Scene.durations",
    "مكتبة_ير_سين_والك": "predictygraph.ir.Scene.walk",
    "مكتبة_ير_سين_يفيكتس": "predictygraph.ir.Scene.effects",
    "مكتبة_ير_يليم": "predictygraph.ir.Elem",
    "مكتبة_ير_يليم_والك": "predictygraph.ir.Elem.walk",
}

PREDICTYGRAPH_CONSTS = {
    "مكتبة_MAX_باسيس": "predictygraph.MAX_PASSES",
    "مكتبة_انيم_NUM": "predictygraph.anim.NUM",
    "مكتبة_بارسير_MAX_EDGES": "predictygraph.parser.MAX_EDGES",
    "مكتبة_بارسير_MAX_USE_DEPTH": "predictygraph.parser.MAX_USE_DEPTH",
    "مكتبة_بارسير_MAX_انوتاتيونس": "predictygraph.parser.MAX_ANNOTATIONS",
    "مكتبة_راوت_CLEAR": "predictygraph.route.CLEAR",
    "مكتبة_راوت_LANE": "predictygraph.route.LANE",
    "مكتبة_راوت_ستريغت_TOL": "predictygraph.route.STRAIGHT_TOL",
    "مكتبة_ساف_MAX_EDGES": "predictygraph.safe.MAX_EDGES",
    "مكتبة_ساف_MAX_NUM": "predictygraph.safe.MAX_NUM",
    "مكتبة_ساف_MAX_VAR_LEN": "predictygraph.safe.MAX_VAR_LEN",
    "مكتبة_ساف_NUM": "predictygraph.safe.NUM",
    "مكتبة_ستيل_MAX_VAR_LEN": "predictygraph.style.MAX_VAR_LEN",
    "مكتبة_ستيل_بويلتين": "predictygraph.style.BUILTIN",
    "مكتبة_ستيليوتيل_LINE_H": "predictygraph.styleutil.LINE_H",
    "مكتبة_سين_LINE_H": "predictygraph.scene.LINE_H",
    "مكتبة_سين_SUB_GAP": "predictygraph.scene.SUB_GAP",
    "مكتبة_سين_TITLE_PAD": "predictygraph.scene.TITLE_PAD",
    "مكتبة_سين_سين_بويلدير_STEP_ROOM": "predictygraph.scene.SceneBuilder.STEP_ROOM",
    "مكتبة_نص_MAX_FONT": "predictygraph.text.MAX_FONT",
    "مكتبة_نص_NUM": "predictygraph.text.NUM",
}

IMPORT_MODULES = ['predictygraph', 'predictygraph.anim', 'predictygraph.cli', 'predictygraph.fonts', 'predictygraph.ir', 'predictygraph.layout', 'predictygraph.model', 'predictygraph.parser', 'predictygraph.render.apng', 'predictygraph.render.svg', 'predictygraph.route', 'predictygraph.safe', 'predictygraph.scene', 'predictygraph.sketch', 'predictygraph.style', 'predictygraph.styleutil', 'predictygraph.text', 'predictygraph.theme']
IMPORT_CHECK = r"(?<![\w.])(?:predictygraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREDICTYGRAPH_HELP = [
    "# predictygraph - مكتبة predictygraph للغة APL",
]

_PREDICTYGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _predictygraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREDICTYGRAPH_CONSTS:
        return PREDICTYGRAPH_CONSTS[word]
    if word in PREDICTYGRAPH_FUNCS:
        return PREDICTYGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREDICTYGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREDICTYGRAPH_TOKEN.sub(_predictygraph_replace, text)
